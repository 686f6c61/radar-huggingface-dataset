# Dat2508/rex

## Resumen

Rex es un checkpoint especializado construido sobre el encoder `answerdotai/ModernBERT-base` y entrenado por el usuario Dat2508 para tareas de autenticación basada en riesgo (risk-based authentication, RBA) y detección de fraude. No es un modelo generativo: se trata de un encoder de 149 millones de parámetros con una arquitectura de doble cabeza (dual-head) que emite, por un lado, un conjunto de hipótesis de investigación sobre telemetría de login y, por otro, un veredicto entre cuatro causas raíz mutuamente excluyentes y colectivamente exhaustivas (MECE en la terminología del autor).

El modelo implementa lo que su autor denomina un "motor de investigación" con eliminación popperiana de hipótesis: en lugar de clasificar directamente, el sistema recoge telemetría en hasta tres rondas con presupuesto dinámico y descarta hipótesis (`H_botnet`, `H_sybil`, `H_shared`, `H_novel`) hasta llegar a un veredicto. Está entrenado sobre el dataset público Login Data Set for Risk-Based Authentication de Wiefling et al. (Zenodo, registro 6782156), publicado bajo CC BY 4.0.

Su relevancia es acotada pero específica: ofrece un ejemplo reproducible de cómo adaptar un encoder ModernBERT a un pipeline de decisión estructurada con cabezas múltiples para seguridad, en lugar de usar un LLM generativo. El repositorio es pequeño (1,8 GB), tiene 31 descargas y 1 like en el momento de la consulta, y está publicado bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder ModernBERT-base con dos cabezas: `ToolMLPHead` (4 slots de investigación) y `SharedVerdictHead` (4 causas raíz MECE) |
| Parametros totales | 149.063.424 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la información proporcionada (ModernBERT-base soporta hasta 8192 tokens, pero el autor no lo declara) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PyTorch) |
| Pipeline declarado | no disponible |
| Dataset de entrenamiento | `dasgroup/rba-dataset` (Login Data Set for Risk-Based Authentication, Zenodo 6782156, CC BY 4.0) |
| Tamaño del repositorio | 1,8 GB |

## Arquitectura y entrenamiento

El modelo parte de `answerdotai/ModernBERT-base`, un encoder transformer con atención alternativa global/local y RoPE, y le añade dos cabezas. La primera, `ToolMLPHead`, produce puntuaciones sobre cuatro "slots de investigación" que representan consultas de telemetría seleccionables; la segunda, `SharedVerdictHead`, emite la distribución sobre las cuatro causas raíz MECE: `H_botnet` (tráfico de botnet), `H_sybil` (identidades sybil), `H_shared` (credenciales o dispositivos compartidos) y `H_novel` (patrón novedoso no cubierto por las anteriores).

El entrenamiento se describe como "Popperian Process of Elimination" sobre el dataset RBA: el modelo aprende una política de investigación con presupuesto dinámico de tres rondas, en la que cada ronda selecciona telemetría adicional y actualiza las probabilidades de las hipótesis hasta converger en un veredicto. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset, ni si hubo ajuste fino con RLHF/DPO; estos datos no están disponibles.

## Capacidades

- Clasificación estructurada de eventos de login en cuatro causas raíz MECE (botnet, sybil, compartido, novedoso).
- Selección de consultas de telemetría mediante la cabeza `ToolMLPHead` (4 slots de investigación), útil para pipelines de recogida activa de señales.
- Razonamiento por eliminación de hipótesis en hasta tres rondas con presupuesto dinámico.
- Detección de fraude y autenticación basada en riesgo sobre datos tabulares/secuenciales de login.
- Soporte de tool calling: implícito en el diseño de slots de investigación, no como API de function calling de un LLM generativo.
- Capacidades de agente multi-paso: limitadas al bucle de investigación de tres rondas descrito.
- Multilingüe: no; solo inglés.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Autenticación adaptativa en un servicio online: el modelo evalúa el evento de login y emite una causa raíz que el motor de políticas traduce en un step-up de autenticación (OTP, pregunta de seguridad) o en bloqueo, usando las cuatro categorías MECE como base de decisión.
- Detección de credential stuffing y botnets: la hipótesis `H_botnet` permite enrutar eventos hacia reglas específicas de rate limiting o CAPTCHA cuando la telemetría de la ronda 1 y 2 apunta a tráfico automatizado.
- Identificación de cuentas sybil en registros masivos: `H_sybil` ayuda a separar identidades sintéticas de usuarios legítimos con patrones atípicos, alimentando colas de revisión manual.
- Auditoría de cuentas compartidas: `H_shared` sirve para detectar uso de credenciales por varios usuarios (familia, reventa de accesos) y aplicar políticas de sesión o límites de dispositivos.
- Priorización de casos novedosos para analistas: `H_novel` actúa como bandeja de entrada de patrones no cubiertos, reduciendo el ruido en el equipo de fraude al separar lo conocido de lo desconocido.
- Investigación reproducible en seguridad: al estar entrenado sobre un dataset público (Zenodo 6782156) y con licencia Apache-2.0, sirve como baseline para comparar políticas de investigación activa frente a clasificadores planos.
- Integración en pipelines de scoring en tiempo real: al ser un encoder de 149 M de parámetros, puede desplegarse en CPU o GPU modesta dentro de un servicio de decisión con latencia de milisegundos, siempre que se respete el formato de entrada esperado por las cabezas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 300 MB de pesos (149 M de parámetros × 2 bytes), más overhead de activaciones y del tokenizador; en fp32, aproximadamente 600 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una NVIDIA T4, L4 o RTX 3060 es más que suficiente. Para lotes grandes, A100 o H100 no aportan ventaja significativa por el tamaño reducido del modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con 4 GB o más (GTX 1650, RTX 3050, RTX 4060, etc.), e incluso en CPU para inferencia por evento.
- Opciones de despliegue: PyTorch nativo, TorchServe, ONNX Runtime, Triton Inference Server y FastAPI con `transformers`. No hay pesos GGUF publicados, por lo que llama.cpp u Ollama requerirían conversión manual.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Por el tamaño del encoder, se espera latencia de pocos milisegundos por evento en GPU y decenas de milisegundos en CPU, pero son estimaciones, no datos publicados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rex (Dat2508/rex) | 149 M | no disponible | RBA / detección de fraude con cabezas MECE | Apache-2.0 | Hugging Face, 31 descargas |
| ModernBERT-base (answerdotai) | 149 M | 8192 tokens | Encoder generalista | Apache-2.0 | Hugging Face, ampliamente usado |
| Modelos tabulares de fraude (p. ej. XGBoost/LightGBM sobre RBA) | no aplica | no aplica | Clasificación binaria de riesgo | según implementación | no disponible como checkpoint único |
| Encoders de seguridad especializados (p. ej. SecBERT) | ~110 M | 512 tokens | NLP de seguridad (CVEs, informes) | Apache-2.0 | Hugging Face |

La comparación con modelos de la misma categoría (encoders especializados en seguridad) es limitada porque Rex no es un encoder de texto de seguridad, sino un motor de decisión sobre telemetría de login; los baselines naturales son clasificadores tabulares sobre el mismo dataset RBA, para los que no se dispone de resultados publicados en esta ficha.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre el dataset RBA de Wiefling et al.; la generalización a otros dominios, industrias o esquemas de telemetría no está validada.
- Idioma: solo inglés; no soporta entradas en castellano ni otros idiomas.
- Riesgo de alucinación: al ser un encoder discriminativo con cabezas de clasificación, no genera texto libre, pero puede producir veredictos con exceso de confianza cuando la telemetría es escasa o el evento cae fuera de la distribución de entrenamiento.
- Sesgos: el dataset RBA proviene de un único servicio online a gran escala; los patrones aprendidos pueden reflejar sesgos demográficos o de comportamiento de esa población concreta.
- Restricciones de licencia: los pesos son Apache-2.0, pero el dataset subyacente es CC BY 4.0 y exige atribución a Wiefling et al. (2022) en trabajos derivados.
- El autor no documenta el proceso de evaluación, métricas de validación, ni umbrales recomendados; no hay garantía de calibración de las probabilidades de las cabezas.
- El pipeline no está declarado en Hugging Face, por lo que la carga con `pipeline()` de `transformers` no funcionará sin código personalizado para las dos cabezas.
- Uso en producción: requiere validación propia contra datos del despliegue, monitorización de deriva y un motor de políticas externo que traduzca el veredicto en acciones; no debe usarse como único factor de bloqueo de cuentas.
- Repositorio con muy poca tracción (31 descargas, 1 like) y sin paper asociado; tratar como prototipo de investigación, no como componente listo para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Dat2508/rex
- Modelo base ModernBERT: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset RBA en Hugging Face: https://huggingface.co/datasets/dasgroup/rba-dataset
- Dataset original en Zenodo: https://doi.org/10.5281/zenodo.6782156
- Paper asociado (Wiefling et al., 2022, ACM TOPS): https://doi.org/10.1145/3546187
