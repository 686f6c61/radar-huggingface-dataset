# dennygod/comfyui-workflows

## Resumen

`dennygod/comfyui-workflows` no es un modelo de IA, sino un repositorio de 20 flujos de trabajo (workflows) en formato JSON para ComfyUI, la interfaz de nodos para generacion de imagenes. El repositorio lo mantiene el usuario `dennygod` y agrupa configuraciones listas para usar con modelos de difusion como MOSS-Image, Qwen-Image-2.1 Turbo y SDXL/Illustrious, ademas de utilidades de segmentacion (SAM 3.1) y verificacion de identidad facial.

Su relevancia practica es la portabilidad: los workflows han sido despersonalizados (sin rutas locales de Windows o Linux, sin nombres de personajes privados ni imagenes de referencia) y normalizados con rutas relativas en formato de barra inclinada, de modo que pueden desplegarse directamente en entornos como Vast.ai o Google Colab. Tambien sirven como plantillas reproducibles para tareas de generacion de imagen, edicion con dos imagenes de referencia, evaluacion de LoRA de personaje y post-procesado.

El repositorio no contiene pesos de modelo ni codigo de entrenamiento; su valor esta en la configuracion de grafos de nodos. La informacion proporcionada no incluye datos tecnicos del propio repositorio mas alla del listado de workflows, la licencia o los idiomas declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio de workflows JSON para ComfyUI, no un modelo) |
| Parametros totales | No disponible (no es un modelo de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | No aplica; los artefactos son ficheros `.json` de ComfyUI |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal propia ni proceso de entrenamiento asociado a este repositorio. Cada fichero JSON describe un grafo de nodos de ComfyUI que encadena modelos externos (MOSS-Image en variantes SFT, 4 pasos y 8 pasos con LoRA; Qwen-Image-2.1 Turbo con 8 pasos y sigmas manuales; SDXL/Illustrious V5.5 con DMD2 y FaceDetailer; SAM 3.1 para segmentacion) junto con encoders de texto como llama.cpp en versiones de 4B y 9B.

Las innovaciones del repositorio son de ingenieria de configuracion, no de modelado: normalizacion de rutas relativas con `/`, sustitucion de rutas de LoRA personalizadas por marcadores `moss/MyCustom/<character_lora>.safetensors` y `<trigger>`, y separacion en categorias `base`, `img2img`, `txt2img` y `utils`. Tambien incluye workflows de evaluacion sistematica de LoRA (barrido de fuerza 0.5/0.75/1.0/1.25, consistencia en cuatro escenas y comparacion FaceID).

## Capacidades

- Generacion de imagen texto-a-imagen con MOSS-Image (variantes SFT, 4 pasos y 8 pasos con LoRA) y con Qwen-Image-2.1 Turbo.
- Edicion de imagen con dos imagenes de referencia mediante Qwen-Image-2.1 Turbo.
- Control de composicion mediante cajas de delimitacion (bounding boxes) y prompts estructurados en JSON (workflows `moss-sft-bboxes-v1` y `moss-sft-json-prompt-v1`).
- Apilado de multiples LoRA con el nodo de pila de rgthree (`moss-8step-lora-v1`).
- Integracion de encoders de texto servidos por llama.cpp (4B y 9B) con una capa de traduccion experimental.
- Expansión automatica de prompts mediante el upsampler integrado de MOSS-Image.
- Evaluacion de LoRA de personaje: pruebas de estabilidad con multiples semillas, consistencia entre escenas y angulos, y barrido de intensidad.
- Segmentacion multiobjeto con SAM 3.1 y comparacion de identidad facial entre dos imagenes.
- Post-procesado facial automatico con FaceDetailer sobre SDXL/Illustrious.
- Formato de invocacion por API (`*.api.json`) para ejecucion desatendida.

## Casos de uso

- Despliegue rapido en la nube: descargar el repositorio con `hf download` en Vast.ai o Colab y disponer de 20 grafos ya normalizados, sin editar rutas locales, lo que reduce el tiempo de puesta en marcha.
- Generacion de imagen con control de composicion: usar `moss-sft-bboxes-v1` o `moss-sft-json-prompt-v1` cuando se necesita situar elementos en zonas concretas del lienzo o pasar prompts estructurados con atributos por objeto.
- Edicion iterativa con referencias: emplear `qwen21-image-edit-v1` para modificar una imagen manteniendo dos referencias visuales, util en retoque de producto o variaciones de personaje.
- Entrenamiento y validacion de LoRA de personaje: los workflows `moss-lora-eval-*` y `moss-lora-train-test-v1` permiten medir estabilidad, consistencia entre escenas e identidad facial con un protocolo repetible antes de dar por buena una LoRA.
- Automatizacion por API: los ficheros `*.api.json` (Qwen Turbo, SDXL DMD2, MOSS con llama.cpp) se pueden lanzar desde un script o pipeline CI/CD para generar lotes de imagenes sin intervencion manual.
- Segmentacion y verificacion previa: `segment-sam3-v1` y `face-identity-check-v1` sirven como pasos auxiliares para enmascarar objetos o comprobar que dos imagenes corresponden a la misma persona antes de continuar un flujo.
- Generacion rapida con pocos pasos: las variantes de 4 y 8 pasos con LoRA y DMD2 estan pensadas para reducir el coste por imagen en entornos con GPU limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Dependera del modelo subyacente que cargue cada workflow (MOSS-Image, Qwen-Image-2.1 Turbo, SDXL/Illustrious, SAM 3.1 y el encoder llama.cpp de 4B o 9B).
- GPU recomendadas: no disponibles. La model card menciona despliegue en Vast.ai y Colab, lo que sugiere GPUs de centro de datos o GPUs de consumo alquiladas, pero no especifica modelos concretos.
- Encaje en GPU de consumo: no disponible; debe comprobarse segun el modelo base y la cuantizacion elegida en cada grafo.
- Opciones de despliegue: ComfyUI como ejecutor principal; llama.cpp para los encoders de texto; invocacion por API mediante los ficheros `*.api.json`. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Elemento | dennygod/comfyui-workflows | Repositorio de workflows ComfyUI generico | Alternativa de pipeline (p. ej. scripts de difusion) |
|---|---|---|---|
| Tipo de artefacto | 20 workflows JSON normalizados | JSON sin normalizar | Codigo Python |
| Portabilidad | Rutas relativas, compatible Linux/Windows | Depende del autor | Depende del entorno |
| Modelos cubiertos | MOSS-Image, Qwen-Image-2.1 Turbo, SDXL/Illustrious, SAM 3.1 | Variable | Variable |
| Evaluacion de LoRA incluida | Si (estabilidad, escenas, fuerza, FaceID) | No disponible | No disponible |
| Licencia | No disponible | No disponible | No disponible |

No hay datos de rendimiento ni de licencia comparables en la informacion proporcionada, por lo que la comparativa se limita al tipo de artefacto y a las funciones incluidas.

## Limitaciones y advertencias

- No es un modelo: no debe evaluarse por parametros, contexto o benchmarks de lenguaje; cualquier comparacion con LLM o modelos de difusion concretos carece de sentido sin especificar el modelo base que carga cada workflow.
- Licencia no disponible: antes de usar los workflows en produccion o de redistribuirlos conviene verificar la licencia del repositorio y, sobre todo, las licencias de los modelos subyacentes (MOSS-Image, Qwen-Image, SDXL, SAM 3.1) y de las LoRA empleadas.
- Dependencia de modelos externos: los grafos referencian checkpoints, LoRA y encoders que no se incluyen en el repositorio; si faltan o cambian de nombre, los workflows fallaran.
- Marcadores sin sustituir: los workflows que usan LoRA de personaje contienen `<character_lora>` y `<trigger>` como placeholders que el usuario debe reemplazar.
- Capa de traduccion experimental: los workflows con llama.cpp 4B y capa de traduccion se etiquetan como experimentales y pueden degradar la calidad del prompt.
- Contenido potencialmente sensible: la model card menciona sincronizacion con un repositorio de GitHub cuyo nombre incluye `nsfw`; aunque el repositorio se presenta como despersonalizado, conviene revisar el contenido de los workflows y las politicas del entorno de despliegue.
- Idiomas: la documentacion esta mayoritariamente en chino tradicional; no se declaran idiomas soportados para los prompts.
- Sin garantias de rendimiento: no hay datos de latencia, throughput ni calidad objetiva publicados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dennygod/comfyui-workflows
- Repositorio de GitHub mencionado en la model card: `my-comfyui-nsfw/workflows/` (sin URL completa en la informacion disponible)
- ComfyUI (ejecutor de los workflows): no se proporciona enlace en la informacion disponible
- MOSS-Image, Qwen-Image-2.1 Turbo, SDXL/Illustrious, SAM 3.1: no se proporcionan enlaces en la informacion disponible
