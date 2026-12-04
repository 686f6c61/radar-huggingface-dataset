# jxlog/nextt-scaling-dense-t3-l32-2k

## Resumen

NextTransformer dense-T3-L32 es un modelo de lenguaje denso de tipo transformer, desarrollado por el autor jxlog dentro del estudio de escalado NextTransformer (célula T3, protocolo de 2.000 millones de parámetros). Se trata de un checkpoint intermedio de investigación, entrenado con un presupuesto fijo de 1e20 FLOPs teóricos bajo el protocolo congelado `nextt-scale-2k-v1`, con el objetivo de estudiar leyes de escalado y servir de punto de comparación reproducible frente a otras configuraciones del mismo estudio.

El modelo cuenta con 32 capas, anchura de 2.048, 16 cabezas de atención, FFN de 8.192 y un total de 1.744.830.554 parámetros. Se entrenó sobre 8.563.720.192 tokens de ClimbMix (revisión fijada) con un vocabulario de 32.768 entradas, atención causal completa y sin value embeddings. El contexto máximo es de 2.048 tokens.

Su relevancia es fundamentalmente metodológica: no es un modelo pensado para producción ni para uso conversacional, sino una pieza verificable de un estudio de escalado. El run record, la curva de validación por paso y las puntuaciones completas de CORE-22 están publicados en el repositorio upstream y son verificables con una herramienta de exportación incluida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (NextTransformer), atención causal completa |
| Parametros totales | 1.744.830.554 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch state dict (`model.pt`) |
| Capas / anchura / cabezas / FFN | 32 / 2.048 / 16 / 8.192 |
| Vocabulario | 32.768 |
| Tokens de entrenamiento | 8.563.720.192 |
| Actualizaciones (steps) | 8.167 |
| FLOPs de entrenamiento | 9,999807e19 |
| Semilla | 42 |
| Dataset | ClimbMix (revisión fijada `c694fefb…`) |

## Arquitectura y entrenamiento

El modelo es un transformer denso con 32 capas, anchura de 2.048, 16 cabezas de atención y una FFN de 8.192. Usa atención causal completa, sin value embeddings y con un vocabulario de 32.768 tokens. No se trata de una arquitectura MoE ni híbrida: todos los parámetros se activan en cada paso. El contexto de entrenamiento es de 2.048 tokens.

El entrenamiento siguió el protocolo congelado `nextt-scale-2k-v1` con un presupuesto teórico de 1e20 FLOPs, lo que se tradujo en 8.167 actualizaciones sobre 8.563.720.192 tokens del dataset ClimbMix en una revisión fijada, con semilla 42. No se menciona en la información disponible el uso de RLHF, DPO ni fases de ajuste posteriores; el checkpoint publicado es el resultado del preentrenamiento en el paso 8.167. La configuración exacta está en `config.json`, cuyo hash (`configSha256`) figura en el run record publicado, y el checkpoint tiene un SHA-256 verificable.

## Capacidades

- Generación de texto autoregresiva básica, derivada del preentrenamiento sobre ClimbMix.
- Razonamiento y conocimiento general limitados por el tamaño y el presupuesto de entrenamiento (1,7B parámetros, 8,5B tokens).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- No se documenta modo thinking, visión, audio ni otras capacidades especiales.
- Evaluación estandarizada mediante CORE-22 (puntuación final 0,303624 con prompts completos).

## Casos de uso

- Reproducción de leyes de escalado: el checkpoint permite recalcular la curva de validación y la puntuación CORE-22 para contrastar los resultados publicados con la herramienta de exportación del repositorio upstream.
- Punto de referencia en estudios de ablación: sirve como baseline denso de 1,7B parámetros para comparar con otras células del mismo protocolo de 2.000 millones.
- Investigación sobre protocolos de entrenamiento: al estar fijados dataset, semilla, vocabulario y presupuesto de FLOPs, permite aislar el efecto de cambios en la arquitectura o en la configuración.
- Validación de infraestructura de entrenamiento: el hash del checkpoint y de la configuración permiten verificar pipelines de entrenamiento y de exportación de resultados.
- Docencia y experimentación académica: modelo pequeño (6,8 GB en el repo) que cabe en una GPU de gama alta de consumo y permite experimentar con preentrenamiento a escala reducida.
- Análisis de eficiencia de tokenizadores: con vocabulario de 32.768 y sin value embeddings, es útil para estudiar el impacto del tokenizador en la métrica BPB (0,683185 en validación).

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| BPB de validación final | 0,683185 |
| CORE-22 (prompts completos) | 0,303624 |

No se han publicado en la información disponible resultados desglosados por tarea (MMLU, HumanEval, GSM8K u otras) ni comparaciones directas con modelos de terceros.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: en torno a 7 GB solo para pesos (1,74B parámetros × 4 bytes), más overhead de activaciones y caché KV.
- VRAM estimada en FP16/BF16: en torno a 3,5 GB para pesos; cuantizaciones de 8 y 4 bits reducirían aún más el requisito, aunque no se documentan formatos de cuantización para este checkpoint.
- GPU recomendadas: cualquier GPU con al menos 8-16 GB de VRAM para FP16 con contexto completo; A100, H100 o RTX 4090 son holgadas para este tamaño.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 de 12 GB o superiores en FP16, y en GPUs de 8 GB con cuantización.
- Opciones de despliegue: al publicarse solo como state dict de PyTorch (`model.pt`) con `config.json`, requiere cargar la configuración del repositorio NextTransformer; no se proporcionan pesos en GGUF ni integración directa con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NextTransformer dense-T3-L32 | 1,74B | 2.048 | MIT | State dict en Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de modelos comparables del mismo estudio ni de terceros con los que establecer una comparación rigurosa de rendimiento.

## Limitaciones y advertencias

- Modelo de investigación: no está ajustado para instrucciones, diálogo ni uso conversacional; su salida es texto continuado a partir de un prompt.
- Contexto muy corto (2.048 tokens) para estándares actuales, lo que limita tareas de contexto largo.
- Entrenado con solo 8,5B tokens, por debajo de lo habitual en modelos de su tamaño; es probable un conocimiento factual limitado y una mayor tasa de alucinación.
- No se declaran idiomas soportados; el rendimiento fuera del inglés (y posiblemente dentro de él) no está documentado.
- Sesgos desconocidos: no se publica información sobre composición del dataset ClimbMix ni sobre filtrado.
- Licencia MIT: permite uso comercial y modificación, pero el modelo no ofrece garantías de calidad para producción.
- El checkpoint es un state dict crudo; requiere el código del repositorio NextTransformer para cargarse, lo que añade dependencia de un proyecto externo.
- Verificar la integridad del checkpoint con el SHA-256 publicado antes de reutilizarlo.

## Enlaces

- Hugging Face: https://huggingface.co/jxlog/nextt-scaling-dense-t3-l32-2k
- Repositorio NextTransformer: https://github.com/Interactive-Active-AI/NextTransformer
- Run record del estudio: `results/scaling/runs/dense-T3-L32.json` en el repositorio upstream
- Verificación: `python -m nexttransformer.scaling.export --check`
