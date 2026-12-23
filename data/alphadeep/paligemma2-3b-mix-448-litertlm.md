# alphadeep/paligemma2-3b-mix-448-litertlm

## Resumen

`alphadeep/paligemma2-3b-mix-448-litertlm` es una exportacion cuantizada en formato LiteRT-LM (`.litertlm`) del modelo vision-lenguaje `google/paligemma2-3b-mix-448`, publicada por el usuario alphadeep. El objetivo del repo es ofrecer una version ejecutable en navegador mediante WebGPU y en el runtime `litert-lm`, con un decodificador Gemma 2 de 3B parametros y un codificador visual SigLIP que procesa imagenes a 448x448.

El artefacto principal pesa aproximadamente 3,0 GB y usa cuantizacion `dynamic_wi8_afp32` en el decodificador y `dynamic_fc_weight_only_conv_wi8_afp32` en el codificador visual. Ademas, el repo externaliza 472 tensores LoRA de inicializacion a cero (364 en el decodificador Gemma 2 y 108 en el codificador SigLIP), con rango 16 y alpha 16,0, descritos en un esquema JSON de offsets y formas.

Su relevancia es practica: permite desplegar un VLM multimodal de 3B en entornos de cliente (navegador con WebGPU) sin servidor, manteniendo la tokenizacion extendida de PaliGemma 2 (`<loc0000>`-`<loc1023>`, `<seg000>`-`<seg127>`) y una cache de 2048 tokens. Es un repo derivado, no un modelo nuevo, y no presenta resultados de evaluacion propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje: decodificador Gemma 2 (transformer) + codificador visual SigLIP a 448x448 |
| Parametros totales | 3B (heredados de `google/paligemma2-3b-mix-448`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (`cache_length=2048`, `prefill_lengths=[1024]`) |
| Tipos de cuantizacion | Decodificador `dynamic_wi8_afp32`; codificador visual `dynamic_fc_weight_only_conv_wi8_afp32` |
| Idiomas soportados | no disponibles en la informacion proporcionada |
| Licencia | Gemma Terms of Use (`license: gemma`) |
| Formato de pesos | LiteRT-LM (`.litertlm`), mas `base_lora_schema.json` con 472 tensores LoRA fp32 externalizados |
| Tamano del repo | 3,2 GB |
| Libreria | `litert-lm` (runtime `0.21.0`, `@litert-lm/core` `0.21.0` WebGPU) |

## Arquitectura y entrenamiento

La arquitectura corresponde a PaliGemma 2: un codificador de vision SigLIP que procesa la imagen a 448x448 y un decodificador de lenguaje Gemma 2 de 3B parametros que condiciona la generacion de texto sobre los tokens visuales. La exportacion LiteRT-LM mantiene intacta la tokenizacion extendida de PaliGemma 2, incluyendo los tokens de localizacion (`<loc0000>`-`<loc1023>`) y de segmentacion (`<seg000>`-`<seg127>`), necesarios para tareas de deteccion y segmentacion.

El repo anade 472 tensores LoRA externalizados en float32, inicializados a cero (`zero_adapter`), repartidos entre el decodificador (364) y el codificador SigLIP (108), con `rank=16`, `alpha=16.0` y `scale=1.0`, sumando 97,20 MB de payload fp32. El archivo `base_lora_schema.json` documenta offsets de byte, longitudes, formas y dtypes para permitir insertar adaptadores LoRA sin reescribir el archivo base en OPFS. No se proporcionan datos sobre el dataset de entrenamiento original, numero de tokens, ni si hubo RLHF o DPO en la informacion disponible.

## Capacidades

- Generacion de texto condicionada por imagen (VLM) con prompts de tarea como `caption en`, `ocr` o `detect cat`.
- Deteccion de objetos y localizacion mediante los tokens `<loc0000>`-`<loc1023>`.
- Segmentacion mediante los tokens `<seg000>`-`<seg127>`.
- Reconocimiento optico de caracteres (OCR) sobre imagenes de entrada.
- Descripcion de imagenes (captioning) en el idioma solicitado en el prompt.
- Soporte de adaptadores LoRA externos inyectables por offsets sobre el archivo base.
- Ejecucion en navegador via WebGPU con `@litert-lm/core` y en runtime nativo `litert-lm`.
- No se documenta soporte de tool calling, function calling, agentes o modo thinking en la informacion proporcionada.

## Casos de uso

- OCR en cliente: el modelo puede ejecutarse integramente en navegador con WebGPU para extraer texto de imagenes sin enviar datos a un servidor, usando el prompt `ocr` y la tokenizacion extendida de localizacion.
- Deteccion de objetos en aplicaciones web: con el prompt `detect <clase>` y los tokens `<locXXXX>`, se obtienen cajas delimitadoras para tareas de etiquetado o filtrado visual en el cliente.
- Descripcion automatica de imagenes en CMS o galerias: con el prompt `caption en` se generan descripciones para accesibilidad o metadatos, aprovechando la ventana de 2048 tokens para prompts con varias imagenes o instrucciones.
- Segmentacion asistida en herramientas de edicion: los tokens `<segXXX>` permiten generar mascaras o regiones etiquetadas directamente en el navegador, utiles en editores ligeros sin backend.
- Prototipado de VLM en dispositivos sin GPU dedicada: al ser una exportacion LiteRT-LM de ~3 GB con cuantizacion int8, se puede probar en portatiles con GPU integrada compatible con WebGPU.
- Personalizacion ligera con LoRA: el esquema `base_lora_schema.json` permite inyectar adaptadores de rango 16 sobre el decodificador o el codificador visual sin regenerar el archivo base, util para ajustar dominios concretos (por ejemplo, documentos o productos) manteniendo el artefacto base intacto.
- Evaluacion comparativa de cuantizacion: sirve como referencia para medir el impacto de `dynamic_wi8_afp32` frente a pesos originales de PaliGemma 2 en tareas de captioning y OCR.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 3 GB para el archivo `.litertlm` (~3,0 GB) mas overhead de runtime y cache de 2048 tokens; en WebGPU el modelo reside en memoria de GPU del navegador.
- GPU de escritorio recomendadas: cualquier GPU con soporte WebGPU y al menos 4 GB de VRAM dedicada o compartida; en servidor, `litert-lm` puede ejecutarse en GPU con al menos 4-6 GB.
- GPU consumer: cabe en tarjetas con 4 GB o mas (por ejemplo, GTX 1650 4 GB, RTX 3050 6 GB, RTX 4060 8 GB) siempre que el runtime WebGPU este disponible; en GPUs integradas el rendimiento dependera del ancho de banda de memoria.
- Opciones de despliegue: `litert-lm` 0.21.0 (nativo) y `@litert-lm/core` 0.21.0 con WebGPU (navegador). No se indica soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / despliegue | Licencia | Notas |
|---|---|---|---|---|---|
| `alphadeep/paligemma2-3b-mix-448-litertlm` | 3B | 2048 tokens | LiteRT-LM, WebGPU | Gemma Terms of Use | Exportacion cuantizada int8 con LoRA externalizado |
| `google/paligemma2-3b-mix-448` | 3B | no disponible en esta ficha | safetensors (modelo base) | Gemma Terms of Use | Modelo original de Google; requiere runtime de servidor o GPU |
| `google/paligemma2-3b-pt-448` | 3B | no disponible en esta ficha | safetensors | Gemma Terms of Use | Variante preentrenada de la familia PaliGemma 2 |

## Limitaciones y advertencias

- Es un repo derivado de terceros (`alphadeep`), no una publicacion oficial de Google; la calidad de la cuantizacion y del export no esta avalada por benchmarks publicados.
- La cuantizacion `dynamic_wi8_afp32` puede degradar la precision en tareas sensibles como OCR fino o localizacion de objetos pequenos frente al modelo base en fp32/bf16.
- La ventana de contexto esta limitada a 2048 tokens, con `prefill_lengths=[1024]`, lo que restringe prompts largos o multiples imagenes.
- Los 472 tensores LoRA estan inicializados a cero: sin inyectar un adaptador, el comportamiento es equivalente al modelo base; no se incluye ningun adaptador entrenado.
- La licencia Gemma Terms of Use impone restricciones de uso comercial y obligaciones de redistribucion; es necesario revisar los terminos antes de desplegar en produccion.
- No se documentan idiomas soportados ni evaluaciones multilingues en la informacion proporcionada.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por la comunidad.
- El soporte depende de versiones concretas del runtime (`litert-lm` 0.21.0 y `@litert-lm/core` 0.21.0); cambios de version pueden romper la compatibilidad del archivo.

## Enlaces

- Hugging Face: https://huggingface.co/alphadeep/paligemma2-3b-mix-448-litertlm
- Modelo base: https://huggingface.co/google/paligemma2-3b-mix-448
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
