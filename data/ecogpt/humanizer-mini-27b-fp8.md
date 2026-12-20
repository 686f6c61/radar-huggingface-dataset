# ecogpt/humanizer-mini-27b-FP8

## Resumen

EcoGPT Humanizer Mini 27B (FP8 Dynamic) es un modelo denso de 27.356.728.560 parámetros derivado de Qwen/Qwen3.5-27B y destilado a partir de EcoGPT Humanizer v195b (122.6B), un modelo profesor de 122.600 millones de parámetros. Lo desarrollan Karsten Palmer (@karsten-ml) y EcoGPT, y su propósito es reescribir borradores de texto generado por IA para que suenen a escritura humana natural, conservando la voz, el registro, la estructura y los datos factuales del original.

El modelo emplea una plantilla ChatML directa en modo no-thinking (sin etiquetas think), de modo que produce la reescritura en una sola pasada, sin bloques de razonamiento previos. Está cuantizado en FP8 dinámico mediante compressed-tensors, con un repositorio de 31,9 GB. Su relevancia actual reside en que ofrece una alternativa de 27B ejecutable en una GPU de 24 GB de VRAM, con una tasa de éxito declarada superior a la de su propio profesor de 122.6B en el conjunto de evaluación interno del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen/Qwen3.5-27B) |
| Parametros totales | 27.356.728.560 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (el ejemplo de despliegue usa max-model-len 4096) |
| Tipos de cuantizacion | FP8 dinamico (compressed-tensors); el autor publica variantes GGUF y MLX 8-bit/4-bit del mismo tamano |
| Idiomas soportados | Ingles (en) |
| Licencia | MRL-0.1 (Mistral AI Research License), uso no comercial / solo investigacion |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 27B construido sobre la arquitectura de Qwen/Qwen3.5-27B (licencia Apache 2.0) y destilado a partir de EcoGPT Humanizer v195b, un modelo profesor de 122.6B que a su vez deriva de mistralai/Mistral-Large-Instruct-2411. La destilación traslada la tarea de "humanización" de borradores a un estudiante de menor tamaño, manteniendo la arquitectura del estudiante intacta y aplicando después una cuantización FP8 dinámica.

No se han publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. La innovación técnica destacable es la destilación de una tarea muy específica (reescritura con preservación estricta de hechos, números, fechas, citas y estructura) desde un profesor de 122.6B a un estudiante de 27B, con el resultado, según el autor, de una mejora en la métrica principal de detección frente al profesor.

## Capacidades

- Generación de texto orientada a reescritura: transforma borradores escritos por IA en texto con voz humana.
- Preservación de fidelidad mecánica: mantiene longitud aproximada, estructura de párrafos, elementos numerados o con viñetas, números, fechas, nombres propios, citas directas, URL, marcadores de posición y encabezados.
- Modo de una sola pasada (one-shot): plantilla ChatML directa sin etiquetas think, por lo que no genera bloques de razonamiento intermedios.
- Instrucciones en un único mensaje de usuario que combina la instrucción y el borrador.
- Capacidad multilingüe: limitada al inglés según los metadatos del modelo.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, visión, audio ni razonamiento multi-paso.

## Casos de uso

- Reescritura de memorandos y correos internos: el modelo procesa borradores de memorandos y correos generados por IA y los reescribe conservando encabezados, secciones y datos concretos, gracias a su instrucción de preservar cada hecho, nombre y número de forma literal.
- Edición de ensayos académicos: útil para estudiantes que quieren ajustar la voz de un texto manteniendo citas directas y referencias verbatim, con una ventana de contexto de al menos 4096 tokens en la configuración recomendada.
- Explicativos técnicos: reescribe documentación técnica generada por IA preservando URL, marcadores de posición y términos técnicos, sin inventar conocimiento externo ni afirmaciones nuevas.
- Pipeline de publicación de contenido: al ejecutarse en vLLM con prefix caching y una plantilla directa sin bloques de razonamiento, encaja en un servicio de reescritura en lote con temperatura 0,95 y top_p 0,96.
- Evaluación de calidad de escritura: el modelo puede usarse como componente en estudios comparativos de detección de texto IA, ya que el autor publica métricas frente a detectores calibrados como dualdet-v3-9b.
- Despliegue local en estación de trabajo: con 27B en FP8 y 31,9 GB de repositorio, puede servirse en una GPU de 24 GB de VRAM o en un Mac de 32 GB mediante las variantes MLX publicadas por el autor.
- Ajuste de registro y punto de vista: la instrucción recomienda conservar el mismo registro y punto de vista, lo que permite usarlo para adaptar la voz de un texto sin cambiar su contenido factual.

## Benchmarks y rendimiento

Evaluación del autor sobre 64 borradores escritos por IA estrictamente separados (suite "Held-Out 64-Doc AI-Draft Suite", una sola pasada K=1), puntuados con ecogpt/dualdet-v3-9b (sustituto calibrado de GPTZero 5.0b y Pangram 4.1, no puntuaciones de API en vivo) más comprobaciones automáticas de fidelidad mecánica:

| Modelo | DualDet GZ5 Pass | DualDet PG41 Pass | DualDet Joint Pass | Fidelidad mecanica | Estricto (Joint + Mech) | Ratio de longitud mediano | Retencion de numeros |
|---|---:|---:|---:|---:|---:|---:|---:|
| Profesor v195b-FP8 (122.6B) | 31/64 (48,4%) | 52/64 (81,2%) | 31/64 (48,4%) | 53,1% | 20,3% | 0,956x | 0,889 |
| Mini 27B (FP8 Dynamic) | 48/64 (75,0%) | 59/64 (92,2%) | 48/64 (75,0%) | 54,7% | 37,5% | 0,887x | 0,894 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 24 GB para la variante FP8 (repositorio de 31,9 GB en disco); el autor indica que la familia de 27B se ejecuta en 24 GB de VRAM o en un Mac de 32 GB.
- GPU recomendadas: A100, H100, L40S o cualquier GPU con 24 GB o más de VRAM; también RTX 4090 (24 GB) según el requisito indicado por el autor.
- Cabe en GPU consumer: sí, en RTX 4090 de 24 GB; para equipos con menos memoria, el autor publica variantes GGUF y MLX 8-bit/4-bit del mismo tamaño.
- Opciones de despliegue: vLLM (ejemplo oficial con `--max-model-len 4096 --enable-prefix-caching`), llama.cpp, Ollama, LM Studio y MLX.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Joint Pass del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EcoGPT Humanizer Mini 27B FP8 | 27,36B | No disponible | 48/64 (75,0%) | MRL-0.1 (no comercial) | Hugging Face (4 descargas) |
| EcoGPT Humanizer v195b FP8 (profesor) | 122,6B | No disponible | 31/64 (48,4%) | MRL-0.1 (no comercial) | Hugging Face |
| EcoGPT Humanizer Mini 9B | 9B (no confirmado) | No disponible | No disponible | MRL-0.1 (no comercial) | Hugging Face |
| EcoGPT Humanizer Mini 14B | 14B (no confirmado) | No disponible | No disponible | MRL-0.1 (no comercial) | Hugging Face |

La comparativa se limita a la propia familia del autor, ya que no se dispone de datos de modelos alternativos de humanización de texto en la información proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: MRL-0.1 (Mistral AI Research License), uso no comercial y solo para investigación; el uso comercial requiere una licencia separada de Mistral AI.
- Obligación de atribución (MRL §2.3): cualquier uso permitido, derivado, benchmark o publicación debe acreditar a EcoGPT con enlaces a ecogpt.com y al modelo.
- Idioma limitado al inglés; no se documenta soporte para español ni otros idiomas.
- Riesgo de alucinación: aunque la instrucción exige no inventar detalles ni conocimiento externo, no se publican métricas específicas de fidelidad factual más allá de la retención de números (0,894).
- La fidelidad mecánica es del 54,7%, lo que implica que aproximadamente la mitad de las reescrituras no supera todas las comprobaciones automáticas de fidelidad.
- El ratio de longitud mediano es 0,887x, por lo que las reescrituras tienden a acortar el texto original.
- Las métricas de detección proceden de un detector sustituto calibrado (dualdet-v3-9b) y no de puntuaciones de API en vivo de GPTZero o Pangram.
- Modelo muy especializado: no está pensado para generación general, código, matemáticas, tool calling ni razonamiento multi-paso.
- La longitud de contexto no está documentada; el ejemplo de despliegue limita a 4096 tokens.
- El modelo tiene 4 descargas y 0 likes en el momento de la ficha, por lo que su validación por la comunidad es mínima.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ecogpt/humanizer-mini-27b-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Modelo profesor: https://huggingface.co/ecogpt/humanizer-v195b
- Detector de evaluación: https://huggingface.co/ecogpt/dualdet-v3-9b
- Variante 9B: https://huggingface.co/ecogpt/humanizer-mini-9b
- Variante 14B: https://huggingface.co/ecogpt/humanizer-mini-14b
- Variante 27B: https://huggingface.co/ecogpt/humanizer-mini-27b
- Variante GGUF 27B: https://huggingface.co/ecogpt/humanizer-mini-27b-GGUF
- Variante MLX 8-bit 27B: https://huggingface.co/ecogpt/humanizer-mini-27b-MLX-8bit
- Variante MLX 4-bit 27B: https://huggingface.co/ecogpt/humanizer-mini-27b-MLX-4bit
- Modelo insignia 122.6B: https://huggingface.co/ecogpt/humanizer-v195b-nvfp4
- Autor: https://huggingface.co/karsten-ml
- EcoGPT: https://ecogpt.com/
- Sobre EcoGPT: https://ecogpt.com/about
- Estudio EcoGPT: https://ecogpt.com/study
- Contacto de licencias comerciales Mistral AI: https://mistral.ai/contact/
