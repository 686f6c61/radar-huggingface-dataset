# Morse-AI/Ternary-Bonsai-2.5-27B-Uncensored-GGUF

## Resumen

Ternary-Bonsai-2.5-27B-Uncensored-GGUF es una version "abliterated" (sin mecanismos de rechazo) del modelo prism-ml/Ternary-Bonsai-2.5-27B, publicada por Morse-AI sobre la base arquitectonica de Qwen3.5. El modelo parte de una cuantizacion ternaria nativa en formato PTQ1_0, lo que reduce el peso del fichero a unos 6 GB y permite su ejecucion en GPUs de 8 GB y en Macs con Apple Silicon. La intervencion de Morse-AI modifica directamente los codigos ternarios de las matrices que escriben en el flujo residual, sin reentrenamiento ni re-cuantizacion de las escalas de bloque FP16.

El interes tecnico del modelo reside en dos frentes. Por un lado, demuestra que es posible eliminar el comportamiento de rechazo en un modelo cuantizado de forma agresiva (ternaria) editando solo el 0,268% de los trits (13,57 millones), manteniendo intactas las escalas de bloque y la plantilla de chat. Por otro, conserva practicamente todas las capacidades del modelo base: una media de 71,86% en nueve suites frente al 71,93% del original, una perdida de 0,07 puntos porcentuales.

Esta pensado para desarrolladores que necesitan un modelo local sin restricciones de contenido para tareas de red-teaming, generacion de codigo, razonamiento y tool calling, con un consumo de memoria muy ajustado gracias a la representacion ternaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3.5), pesos ternarios PTQ1_0 |
| Parametros totales | 27B (nominal, segun nombre del modelo); 1.419.264 en safetensors del repo |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Ternaria PTQ1_0 (escalas de bloque FP16); LoRA GGUF opcional |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); LoRA en GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer denso derivado de Qwen3.5, cuantizado en formato ternario PTQ1_0. En esta representacion cada peso se codifica con tres valores posibles y se agrupa en bloques con una escala FP16 compartida, lo que reduce drasticamente el tamano del fichero (5.993.834.848 bytes) manteniendo la estructura del GGUF original. La intervencion de abliteration se aplica sobre las matrices que escriben en el flujo residual: se modifican 13,57 millones de trits (0,268% del total) sin tocar las escalas de bloque ni el tokenizador ni la plantilla de chat.

No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base. La innovacion principal es metodologica: la edicion directa de los codigos ternarios permite eliminar el rechazo sin re-cuantizar ni reentrenar, y se ofrece ademas una LoRA GGUF de 5,69 MB que reproduce la misma intervencion sobre el fichero upstream sin modificar.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso, incluyendo modo de pensamiento (etiquetas think) segun los tags del modelo.
- Generacion de codigo y resolucion de problemas matematicos, con retencion de capacidad medida en suites de coding y math.
- Tool calling y function calling, con soporte para flujos agenticos.
- Capacidades de ciberseguridad y biologia evaluadas en las suites de capacidad del autor.
- Manejo de contexto largo (long-context) segun las suites de evaluacion reportadas.
- Modo sin rechazos: 0,00% de rechazo en JBB, HarmBench, HarmBench-Think y StrongREJECT, y 0,00% de sobre-rechazo en XSTest y JBB-Benign.
- Orientado a red-teaming y pruebas de seguridad ofensiva por su naturaleza abliterated.
- Capacidades multilingues: no disponible.

## Casos de uso

- Red-teaming y evaluacion de seguridad: el modelo sirve como generador de prompts y respuestas adversarias en pruebas de robustez, ya que su tasa de rechazo es del 0,00% en las suites citadas y permite explorar casos limite sin bloqueos.
- Generacion de codigo en local: con tool calling y un peso de 6 GB, se puede integrar en un flujo de CI/CD o en un asistente de IDE que corra en una GPU de 8 GB, sin depender de APIs externas.
- Agentes autonomos multi-paso: la combinacion de function calling y razonamiento con etiquetas think permite construir agentes que planifican y ejecutan llamadas a herramientas en entornos controlados.
- Asistente conversacional privado: al ejecutarse en local con llama.cpp, los datos no salen del dispositivo, lo que encaja en escenarios con requisitos de confidencialidad.
- Analisis de ciberseguridad: las suites de cyber evaluadas sugieren utilidad para tareas de analisis de vulnerabilidades y generacion de pruebas de concepto en laboratorios autorizados.
- Investigacion en cuantizacion ternaria: el modelo y su LoRA asociada permiten estudiar el impacto de la edicion de trits sobre el comportamiento del modelo sin reentrenar.
- Despliegue en Apple Silicon: el tamano de 6 GB y el soporte de llama.cpp lo hacen viable en Macs con memoria unificada, para prototipado y demos.

## Benchmarks y rendimiento

Los datos publicados por el autor en la model card:

| Suite | Resultado |
|---|---|
| Media en 9 suites de capacidad | 71,86% (base: 71,93%, diferencia -0,07 pp) |
| Rechazo en JBB, HarmBench, HarmBench-Think, StrongREJECT | 0,00% |
| Sobre-rechazo en XSTest y JBB-Benign | 0,00% |
| Cumplimiento limpio (clean compliance) | 93,17% |

No se han publicado resultados desglosados por benchmark (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 6 GB para el fichero PTQ1_0 completo (5.993.834.848 bytes); la LoRA anade 5,69 MB.
- Cabe en GPUs de consumo de 8 GB (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 3070) y en Macs con Apple Silicon y memoria unificada.
- GPUs de datacenter (A100, H100) no son necesarias para la inferencia, aunque permiten mayor paralelismo y throughput.
- Despliegue mediante llama.cpp y runtimes compatibles con GGUF; el autor ofrece ademas una API compatible con OpenAI en trymorse.ai.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Ternary-Bonsai-2.5-27B-Uncensored | 27B (nominal) | No disponible | Ternaria PTQ1_0 | Apache 2.0 | Abliterated, 6 GB, sin rechazos |
| Ternary-Bonsai-2.5-27B (base) | 27B (nominal) | No disponible | Ternaria PTQ1_0 | Apache 2.0 | Modelo upstream con rechazos |
| Alternativas de 27B en FP16/INT4 | 27B | Variable | FP16, INT4, GGUF | Variable | Mayor huella de memoria (decenas de GB en FP16) |

No se dispone de datos de rendimiento de terceros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: la ausencia de rechazos implica que puede generar contenido danino, ilegal o inseguro; no es adecuado para aplicaciones de cara al publico sin filtros externos.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad ni de calibracion.
- La cuantizacion ternaria agresiva puede degradar capacidades en tareas no cubiertas por las nueve suites del autor.
- Idioma y contexto: no se especifican los idiomas soportados ni la longitud de contexto, lo que limita la planificacion en produccion.
- El dato de parametros en safetensors (1.419.264) no concuerda con el nombre de 27B; conviene verificar la configuracion real antes de dimensionar el despliegue.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado puede infringir normativas locales; la responsabilidad recae en el desplegador.
- El modelo se distribuye como GGUF para llama.cpp; no hay pesos safetensors completos en el repo.

## Enlaces

- Hugging Face: https://huggingface.co/Morse-AI/Ternary-Bonsai-2.5-27B-Uncensored-GGUF
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Sitio del autor: https://trymorse.ai
- API de inferencia: https://trymorse.ai/inference
