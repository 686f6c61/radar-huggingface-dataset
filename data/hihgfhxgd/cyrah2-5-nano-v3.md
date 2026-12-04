# Hihgfhxgd/Cyrah2.5-Nano-v3

## Resumen

Cyrah2.5-Nano-v3 es un modelo de generacion de texto desarrollado por el usuario Hihgfhxgd, publicado en Hugging Face bajo licencia Apache 2.0. Se presenta como un modelo entrenado desde cero ("from-scratch") de tipo "tiny" o "small", construido sobre una base declarada como Qwen3 y orientado a generacion conversacional en ingles y castellano. Con aproximadamente 2,88 millones de parametros, se situa en la categoria de modelos miniatura, muy por debajo de los modelos de proposito general actuales.

El modelo se distribuye en formato safetensors con soporte para transformers y text-generation-inference, e incluye codigo personalizado (`custom_code`), lo que implica que su carga requiere confiar en implementaciones propias del autor y no solo en la libreria estandar. El repositorio esta marcado como acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de poder descargarlo.

Por su tamano y su naturaleza experimental, su relevancia practica es limitada para produccion real; resulta mas interesante como objeto de estudio de entrenamiento desde cero, fine-tuning de bajo coste o pruebas de concepto en entornos con recursos minimos. No hay informacion publica sobre benchmarks, composicion del dataset ni detalles de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer (base declarada Qwen3, con codigo personalizado) |
| Parametros totales | 2.885.248 (aprox. 2,88 M) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion a GGUF no confirmada) |
| Idiomas soportados | es, en (segun tags; sin evaluacion publica) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card y los metadatos indican que se trata de un modelo transformer de tipo "tiny/small" entrenado desde cero, con una base declarada Qwen3 y etiquetas que apuntan a un enfoque conversacional. El repositorio incluye `custom_code`, lo que sugiere modificaciones sobre la implementacion estandar de transformers (posiblemente capas, tokenizador o cabezas de generacion propias). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas como atencion lineal o decodificacion especulativa.

Con 2,88 millones de parametros, la capacidad de almacenar conocimiento factual es muy reducida; el modelo debe entenderse como un experimento de arquitectura y pipeline de entrenamiento mas que como un asistente generalista. Cualquier afirmacion sobre calidad de entrenamiento carece de respaldo publico verificable en la informacion disponible.

## Capacidades

- Generacion de texto autoregresiva basica en ingles y castellano (segun tags del repositorio).
- Orientacion conversacional (tag `conversational`), pensada para dialogos simples de turnos cortos.
- Integracion con el ecosistema transformers y text-generation-inference (tags `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas a es/en segun etiquetas, sin evaluacion publica.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Pruebas de concepto de pipelines de generacion de texto: util para validar integraciones con transformers o TGI en entornos de desarrollo sin consumo relevante de GPU, dado su tamano minimo.
- Educacion y experimentacion con entrenamiento desde cero: sirve como ejemplo reproducible de un modelo tiny con codigo personalizado para estudiar tokenizacion, bucle de entrenamiento y publicacion en Hugging Face.
- Fine-tuning de bajo coste: al tener menos de 3 M de parametros, se puede ajustar en CPU o en una GPU consumer modesta para tareas muy acotadas (clasificacion de texto, generacion de plantillas).
- Generacion de texto en dispositivos embebidos o edge: su huella de memoria es compatible con entornos con restricciones severas, siempre que la calidad requerida sea minima.
- Benchmarking interno de infraestructura: sirve como carga ligera para medir latencia y throughput de servidores de inferencia antes de desplegar modelos mayores.
- Demostraciones docentes de dialogo conversacional: permite ilustrar el comportamiento de un modelo conversacional sin depender de APIs externas ni de hardware especializado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (2,88 M de parametros en fp32 ocupan aproximadamente 12 MB de pesos; el resto del consumo depende del runtime y del contexto).
- GPU recomendadas: cualquier GPU moderna es suficiente; tambien es viable en CPU.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, e incluso iGPU) y en CPU.
- Opciones de despliegue: transformers (requiere `trust_remote_code` por el codigo personalizado) y text-generation-inference segun tags; llama.cpp/Ollama no confirmados por ausencia de pesos GGUF publicados.
- Latencia y throughput estimados: no disponibles; por tamano, la latencia deberia ser muy baja, pero no hay mediciones publicas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Cyrah2.5-Nano-v3 | 2,88 M | no disponible | Apache 2.0 | Gated en Hugging Face |
| Qwen2.5-0.5B | 0,5 B | 32 K (tipico en la familia) | Apache 2.0 | Publico |
| SmolLM2-135M | 135 M | 8 K (tipico) | Apache 2.0 | Publico |
| TinyLlama-1.1B | 1,1 B | 2 K (tipico) | Apache 2.0 | Publico |

La comparativa es orientativa: los modelos alternativos son ordenes de magnitud mayores en parametros y cuentan con evaluaciones publicas, mientras que Cyrah2.5-Nano-v3 no ofrece datos de rendimiento verificables.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que anade friccion a cualquier uso automatizado o en CI.
- Codigo personalizado: la carga exige `trust_remote_code`, con el riesgo de seguridad que implica ejecutar codigo del autor.
- Capacidad muy limitada: con 2,88 M de parametros no es adecuado para tareas de razonamiento, codigo o conocimiento factual; el riesgo de alucinacion es alto.
- Sin benchmarks ni evaluacion publica: no hay evidencia de calidad en ningun idioma.
- Idiomas: solo se declaran es/en en las etiquetas; no hay garantia de competencia real en castellano.
- Licencia Apache 2.0: permite uso comercial, pero al ser un modelo gated conviene revisar las condiciones adicionales del repositorio.
- Contexto desconocido: no se especifica la ventana de contexto, lo que impide planificar conversaciones multi-turno largas.
- Madurez: repositorio con pocas descargas (329) y sin likes, lo que sugiere escasa validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Hihgfhxgd/Cyrah2.5-Nano-v3
- Paper: no disponible
- Blog: no disponible
- Repositorio de codigo: no disponible
- Demo: no disponible
