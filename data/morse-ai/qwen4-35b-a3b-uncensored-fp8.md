# Morse-AI/Qwen4-35B-A3B-Uncensored-FP8

## Resumen

Morse-AI/Qwen4-35B-A3B-Uncensored-FP8 es una variante "uncensored" (abliterated) del modelo Qwen4-35B-A3B-FP8, publicado por el usuario Morse-AI en Hugging Face. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con capacidades multimodales de imagen-texto a texto, derivado del modelo base Qwen4-35B-A3B-FP8 de Alibaba Qwen. El nombre indica 35B de parametros totales con aproximadamente 3B activos por token, si bien los metadatos del Hub reportan 56.823.261.843 parametros en los pesos completos (probablemente por el empaquetado en FP8 y los componentes adicionales).

El modelo se distribuye en formato FP8 (8 bits en coma flotante) y esta pensado para ejecucion en vLLM y transformers. La modificacion "uncensored/abliterated" implica que se han eliminado o atenuado los mecanismos de rechazo y alineacion del modelo original, lo que lo orienta a casos de uso de red-teaming, investigacion de seguridad y generacion sin filtros. Es relevante ahora porque combina un MoE multimodal eficiente con cuantizacion FP8 y pesos abiertos bajo licencia Apache 2.0, aunque el acceso esta restringido (gated) y requiere aceptar condiciones en Hugging Face.

La informacion publica disponible es escasa: no se detallan los datos de entrenamiento, los idiomas soportados ni resultados de benchmarks. Esta ficha se limita a lo que puede inferirse de los metadatos y del modelo base declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer multimodal (image-text-to-text), tag `qwen4_moe` |
| Parametros totales | 56.823.261.843 (metadatos del Hub); nombre comercial 35B |
| Parametros activos | ~3B por token (segun nomenclatura A3B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (pesos en 8 bits coma flotante); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8), compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B-FP8, un transformer con arquitectura Mixture-of-Experts que activa aproximadamente 3B parametros por token sobre un total de 35B (segun la nomenclatura), y que incorpora un codificador visual para tareas image-text-to-text. La variante de Morse-AI mantiene la arquitectura del base y aplica una modificacion de tipo "abliterated/uncensored", que tipicamente consiste en la ablacion de direcciones de rechazo en el espacio de activaciones o en ajustes finos que eliminan las respuestas de negativa del modelo alineado.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas de esta variante. Los tags indican soporte de razonamiento, tool calling, function calling y uso agentico, heredados presumiblemente del modelo base Qwen4. El empaquetado en FP8 reduce el peso del repositorio a 60,2 GB.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento (tag `reasoning`), presumiblemente con modo de pensamiento heredado del base.
- Capacidades multimodales de imagen-texto a texto (pipeline `image-text-to-text`).
- Tool calling y function calling (tags `tool-calling`, `function-calling`).
- Uso agentico y razonamiento multi-paso (tag `agentic`).
- Generacion sin filtros de rechazo (variante uncensored/abliterated), orientada a red-teaming.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Red-teaming y evaluacion de seguridad: el modelo, al estar abliterated, permite generar respuestas que un modelo alineado rechazaria, lo que resulta util para probar defensas y clasificadores de contenido en pipelines de moderacion.
- Investigacion sobre alineacion y refusal: comparar el comportamiento del modelo base frente a esta variante para estudiar donde residen los mecanismos de rechazo en modelos MoE multimodales.
- Generacion de codigo asistida: los tags de tool calling y function calling permiten integrarlo en entornos de desarrollo con llamadas a herramientas, aunque sin garantias de filtrado de contenido.
- Procesamiento de documentos con imagenes: al ser image-text-to-text, puede extraer y razonar sobre texto en capturas, diagramas o formularios en flujos de automatizacion documental.
- Agentes autonomos de investigacion: su soporte agentico y de razonamiento multi-paso permite encadenar llamadas a herramientas en tareas exploratorias donde no se requiere moderacion estricta.
- Despliegue local en laboratorio: el formato FP8 y el tamano de repositorio (60,2 GB) lo hacen viable en servidores con GPUs de 80 GB para experimentacion interna.
- Generacion de contenido creativo sin restricciones tematicas: util en prototipado de narrativa o guiones donde el equipo asume la responsabilidad editorial del output.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al menos ~60 GB para cargar los pesos FP8 completos; con cuantizaciones adicionales (no publicadas) podria reducirse, pero no hay datos confirmados.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para FP8 nativo; multiples RTX 4090 (24 GB) podrian no bastar para los pesos completos sin cuantizacion adicional.
- Cabe en consumer GPU: no de forma directa en una sola GPU de consumo con los pesos FP8 completos; requeriria cuantizacion a 4 bits no documentada.
- Opciones de despliegue: vLLM (tag explicito), transformers; llama.cpp/Ollama no confirmados para esta variante.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| Morse-AI/Qwen4-35B-A3B-Uncensored-FP8 | 35B (MoE, ~3B activos) | no disponible | Apache 2.0 | Gated | Variante abliterated multimodal FP8 |
| Qwen/Qwen4-35B-A3B-FP8 (base) | 35B (MoE, ~3B activos) | no disponible | Apache 2.0 | Publico | Modelo original alineado |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible | Sin datos para comparar |

## Limitaciones y advertencias

- Al ser una variante uncensored/abliterated, carece de los filtros de rechazo del modelo base; puede generar contenido danino, ofensivo o ilegal sin advertencia.
- Riesgo elevado de alucinacion, especialmente en dominios facticos, agravado por la ausencia de datos de evaluacion publicados.
- No se documentan sesgos conocidos ni la composicion del dataset de entrenamiento.
- Idiomas soportados y longitud de contexto no estan especificados; no debe asumirse un contexto largo sin verificacion.
- Licencia Apache 2.0 permite uso comercial, pero el despliegue de un modelo sin alineacion conlleva responsabilidad legal y reputacional para el operador.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar.
- No hay benchmarks ni evaluaciones de seguridad publicadas; no recomendable en produccion sin auditoria previa.
- El tamano de pesos FP8 (60,2 GB) exige infraestructura de GPU de gama alta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Morse-AI/Qwen4-35B-A3B-Uncensored-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Repositorio de vLLM: https://github.com/vllm-project/vllm
- Documentacion de transformers: https://huggingface.co/docs/transformers
