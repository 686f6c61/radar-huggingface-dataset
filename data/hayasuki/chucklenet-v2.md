# Hayasuki/chuckleNet-v2

## Resumen

ChuckleNet-v2 (publicado en el repositorio de Hugging Face como Hayasuki/chuckleNet-v2 y documentado en la model card bajo el nombre ChuckleNet-Genki) es un modelo de clasificación de audio orientado a la detección de risas en grabaciones de comedia en directo. Lo desarrolla el autor Hayasuki como parte del programa de investigación ChuckleNet y se construye sobre el encoder de voz preentrenado microsoft/wavlm-base, congelado, al que se añade una cabeza lineal de clasificación.

El modelo resuelve un problema acotado: identificar segmentos de audio correlacionados con marcadores de risa en transcripciones de vídeos de monólogos. Se entrenó con 620 vídeos del dataset StandUp4AI, usando etiquetas débiles extraídas de marcadores `[laughter]` de ficheros VTT, no anotaciones verificadas por humanos. Su relevancia actual es histórica: la propia model card lo declara explícitamente como artefacto de investigación heredado, no apto para producción, y señala que StandUp4AI fue excluido del programa el 16 de noviembre de 2026 por no superar la puerta de derechos y procedencia (estado CN0 BLOCKED).

No es un modelo generativo: es un clasificador binario de audio con una arquitectura mínima (encoder WavLM de 768 dimensiones más una capa lineal 768→2) y con un rendimiento bajo en métricas de detección de eventos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder WavLM congelado (microsoft/wavlm-base) + cabeza lineal 768→2 |
| Parametros totales | No disponible (el encoder base WavLM-base ronda los 94 millones; la cabeza lineal añade 1.538 parámetros; el dato exacto del repo no se detalla) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de audio; la ventana de entrada depende del encoder WavLM base, no se especifica en la información) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (la model card no declara idiomas; el entrenamiento usa vídeos de StandUp4AI) |
| Licencia | MIT |
| Formato de pesos | PyTorch / transformers (no se detalla el formato exacto de los ficheros; el tamaño del repo figura como 0.0 GB) |

## Arquitectura y entrenamiento

La arquitectura es un probe lineal sobre un encoder congelado: se toma microsoft/wavlm-base, se congela y se extraen representaciones de 768 dimensiones, que pasan por una capa lineal de 768 a 2 salidas. No hay ajuste fino del encoder ni componentes de atención adicionales. Es, por tanto, un modelo de clasificación de audio de dos clases, no un modelo de lenguaje ni un generador.

El entrenamiento se realizó con 620 vídeos del dataset StandUp4AI. Las etiquetas son débiles: provienen de marcadores `[laughter]` en transcripciones VTT, lo que significa que el modelo aprende patrones correlacionados con la presencia de esos marcadores en la transcripción y no necesariamente con risas reales del público. No se documenta uso de RLHF, DPO ni verificación humana de etiquetas en esta versión; la verificación humana llegó en iteraciones posteriores del programa (ChuckleNet-Ten, con 87 vídeos anotados). La model card no indica número de tokens, horas de audio ni composición detallada del dataset más allá de los 620 vídeos.

## Capacidades

- Clasificación binaria de audio para detección de segmentos asociados a risas.
- Extracción de características de voz mediante el encoder WavLM base congelado.
- Integración con la librería transformers mediante la tarea `audio-classification` y el pipeline correspondiente.
- Compatible con endpoints de Hugging Face (etiqueta `endpoints_compatible`).
- No soporta generación de texto, razonamiento, código ni matemáticas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües específicas.
- No dispone de modo de razonamiento ni capacidades de visión o de audio generativo.

## Casos de uso

- Investigación académica sobre detección de risas: el modelo sirve como línea base histórica para comparar arquitecturas de probe sobre encoders de voz congelados, reproduciendo el resultado F1 ≈ 0,27 obtenido en 2024.
- Auditoría de procedencia y trazabilidad de datasets: permite estudiar cómo las etiquetas débiles derivadas de transcripciones VTT afectan al rendimiento de un clasificador, en el contexto de la exclusión de StandUp4AI del programa.
- Análisis exploratorio de grabaciones de monólogos: para prototipos internos que busquen localizar fragmentos candidatos a risa antes de pasar a anotación humana, siempre con fines de investigación.
- Estudio de sesgos de etiquetado débil: comparar las salidas del modelo con anotaciones humanas para cuantificar la brecha entre marcadores de transcripción y eventos de risa reales.
- Docencia y formación en clasificación de audio: ejemplo mínimo de pipeline `audio-classification` en transformers con un encoder preentrenado y una cabeza lineal.
- Reproducción de experimentos del programa ChuckleNet: el modelo es el punto de partida de la línea temporal documentada (Genki v1, Kage v32, Ten) y se usa para validar la evolución de las métricas dentro del propio proyecto.

## Benchmarks y rendimiento

| Metrica | Valor | Nota |
|---|---|---|
| F1 Score | ~0,27 | Métrica con etiquetas débiles (marcadores VTT `[laughter]`), no verificada por humanos |
| Event IoU-F1@0.2 | ~0,23 | Aproximado, con particiones distintas |
| Descargas | 265+ en la model card de Genki (40 en la ficha de chuckleNet-v2) | La model card reporta 265+ en Genki y 40 en la ficha de chuckleNet-v2 |

La model card advierte explícitamente de que estos resultados se obtuvieron con etiquetas débiles sobre marcadores `[laughter]` de VTT y no representan eventos de risa reales: el modelo detecta patrones correlacionados con los marcadores de transcripción, no risas reales del público. No se publican resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K u otros) porque el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El encoder base WavLM-base (en torno a 94 millones de parámetros) más una cabeza lineal de 1.538 parámetros sugiere una huella de memoria pequeña, del orden de cientos de megabytes en precisión completa, pero no se documenta una cifra oficial.
- GPU recomendadas: no disponible. Por el tamaño del encoder, cualquier GPU con al menos unos pocos gigabytes de VRAM debería ser suficiente, pero no hay datos oficiales.
- Compatibilidad con GPU de consumo: por el tamaño del modelo es probable que quepa en GPU de consumo, incluida cualquier RTX, aunque no se confirma en la documentación.
- Opciones de despliegue: pipeline de transformers (`audio-classification`), endpoints compatibles de Hugging Face. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que son herramientas orientadas a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Etiquetas | Held-out IoU-F1 | Descargas | Uso declarado |
|---|---|---|---|---|
| ChuckleNet-Ten | Verificadas por humanos | 0,330 | Nuevo (sin cifra) | No para producción (heredado) |
| ChuckleNet-Kage | Débiles (VTT) | 0,229 | 49 | Investigación |
| ChuckleNet-v2 / Genki | Débiles (VTT) | ~0,23 | 40 (ficha v2) / 265+ (Genki) | Histórico |

Las tres alternativas pertenecen a la misma familia, comparten el encoder microsoft/wavlm-base congelado y la licencia MIT. No se dispone de información sobre modelos comparables de otras familias en la documentación proporcionada.

## Limitaciones y advertencias

- La model card declara el modelo como LEGACY RESEARCH MODEL y advierte de que no debe usarse en producción, con fines comerciales ni para decisiones de producto.
- Entrenado con StandUp4AI, dataset excluido del programa el 16 de noviembre de 2026 de todas las rutas de entrenamiento, evaluación y benchmark; las salidas son solo para procedencia e investigación histórica.
- La puerta de derechos y procedencia no ha pasado (estado CN0 BLOCKED) y ningún modelo actual del programa está promovido.
- La model card pide no redistribuir el modelo ni tratar sus cifras como evidencia del rendimiento actual.
- Las métricas (~0,27 F1, ~0,23 IoU-F1@0.2) se obtuvieron con etiquetas débiles de marcadores VTT, no verificadas por humanos; el modelo detecta correlaciones con la transcripción, no risas reales.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos y falsos negativos al confundir patrones acústicos con marcadores textuales.
- No se documentan idiomas soportados ni sesgos conocidos más allá de la dependencia del corpus de comedia en directo empleado.
- La licencia MIT se declara en la ficha, pero la propia model card restringe el uso a investigación y prohíbe redistribuir el modelo, lo que genera una tensión entre licencia y condiciones de uso que conviene resolver antes de cualquier reutilización.

## Enlaces

- Ficha del modelo: https://huggingface.co/Hayasuki/chuckleNet-v2
- Model card de ChuckleNet-Genki: https://huggingface.co/Hayasuki/ChuckleNet-Genki
- ChuckleNet-Ten: https://huggingface.co/Hayasuki/ChuckleNet-Ten
- ChuckleNet-Kage: https://huggingface.co/Hayasuki/ChuckleNet-Kage
- Repositorio del programa ChuckleNet: https://github.com/Das-rebel/ChuckleNet (PR #11)
- Dataset StandUp4AI: https://github.com/Standup4AI/dataset
- Modelo base: https://huggingface.co/microsoft/wavlm-base
