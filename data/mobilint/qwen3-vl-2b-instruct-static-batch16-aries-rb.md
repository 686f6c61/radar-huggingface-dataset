# mobilint/Qwen3-VL-2B-Instruct-static-Batch16-aries-rb

## Resumen

Qwen3-VL-2B-Instruct-static-Batch16-aries-rb es un paquete de despliegue derivado de Qwen/Qwen3-VL-2B-Instruct, publicado por mobilint para sus aceleradores NPU ARIES-RB. No es un modelo entrenado desde cero, sino una recompilacion del modelo base con un codificador de vision de tamano fijo (256x256) y un decodificador de texto estatico dividido, compilado para un lote fijo de 16 peticiones.

El modelo resuelve el problema de ejecutar un modelo vision-lenguaje de 2B de parametros sobre hardware NPU con grafos compilados y formas estaticas, donde no se admite variabilidad en la longitud de la secuencia de imagen ni en el tamano de lote. La relevancia actual radica en que permite servir cargas de trabajo de image-text-to-text de forma determinista en NPU, con soporte tanto via `transformers-mblt` como via `vllm-mblt` (API offline y servidor HTTP compatible con OpenAI).

El repositorio ocupa 3,5 GB y los metadatos del Hub reportan 311.164.928 parametros en los pesos. La licencia es Apache 2.0 y el unico idioma declarado es ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje) derivado de Qwen3-VL; decodificador de texto estatico dividido y codificador de vision de tamano fijo |
| Parametros totales | 311.164.928 (segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el decodificador es estatico y compilado; no se declara ventana de contexto) |
| Tipos de cuantizacion | MXQ (formato propietario de mobilint); decodificador de texto en layout split DeepStack y modo de nucleo automatico; vision MXQ con modos de nucleo multiples (por defecto `multi`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`, `custom_code`) |

## Arquitectura y entrenamiento

El modelo es una recompilacion cuantizada del Qwen3-VL-2B-Instruct original. La parte de vision es un codificador de tamano fijo que acepta exactamente una imagen de 256x256 por prompt; no admite video ni multiples imagenes en un mismo prompt. El decodificador de texto es estatico y esta compilado para un lote de 16, con el layout M-RoPE de imagen fijado en el grafo compilado: el marcador de imagen ocupa 64 tokens a partir del offset 4 del prompt procesado. Estos valores aparecen en `config.json` como `static_image_token_offset` y `static_image_token_length`.

El texto se almacena en MXQ con layout split DeepStack y modo de nucleo automatico, mientras que la vision MXQ admite varios modos de nucleo y por defecto usa `multi` para priorizar throughput. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO: esos datos corresponden al modelo base Qwen3-VL-2B-Instruct y no se detallan en esta ficha. La innovacion tecnica destacable es la compilacion estatica con posiciones de imagen fijas y lote fijo, que permite ejecucion determinista en NPU a costa de perder flexibilidad en el layout del prompt.

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text) con una unica imagen de 256x256 por prompt.
- Procesamiento por lotes de hasta 16 prompts de una sola imagen cada uno.
- Generacion greedy determinista (el ejemplo de la model card usa `do_sample=False`).
- Conversacion de un solo turno con plantilla de chat estandar: mensaje de usuario con la imagen primero y texto despues.
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni razonamiento multi-paso.
- No se declara modo de pensamiento (thinking mode), audio ni video.
- Capacidad multilingue limitada al ingles segun el campo `language`.

## Casos de uso

- Clasificacion y etiquetado de imagenes a escala: el lote fijo de 16 permite procesar imagenes de 256x256 en tandas deterministas sobre NPU, adecuado para pipelines de moderacion de contenido o catalogacion donde la resolucion reducida es suficiente.
- Descripcion automatica de imagenes en entornos con restricciones de hardware: el modelo puede generar descripciones breves de productos o documentos escaneados en 256x256, ejecutandose en ARIES-RB sin GPU.
- Verificacion visual en linea de produccion: con `vllm-mblt` y el servidor HTTP compatible con OpenAI, se puede integrar como endpoint de image-text-to-text para comprobaciones simples (presencia de objetos, lectura de etiquetas grandes) siempre que el prompt respete el layout fijo.
- Asistencia a usuarios con discapacidad visual en dispositivos edge: al ejecutarse en NPU de bajo consumo, puede generar respuestas habladas o textuales sobre una imagen capturada, con la limitacion de resolucion 256x256.
- Procesamiento por lotes offline de imagenes: la API offline de `vllm-mblt` permite ejecutar tandas de 16 imagenes con prompts identicos o distintos, util para anotacion masiva de datasets.
- Validacion de pipelines de inferencia en NPU: el artefacto sirve como referencia para comprobar que un despliegue `transformers-mblt` o `vllm-mblt` produce salidas token a token equivalentes entre generacion individual y por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo declara una validacion funcional: 16 generaciones greedy por lotes coincidieron token a token con generaciones individuales sobre cuatro pares imagen/prompt repetidos a lo largo del lote, tanto en `transformers-mblt` 0.7.1 como en `vllm-mblt`. No se reportan metricas de precision, latencia ni throughput.

## Requisitos de hardware

- Hardware obligatorio: NPU Mobilint ARIES-RB con runtime compatible de Mobilint. No se declara soporte para GPU convencionales.
- VRAM estimada: no disponible; el modelo esta compilado para NPU, no para GPU.
- GPU recomendadas: no aplica; el artefacto no esta pensado para A100, H100 ni RTX 4090.
- Cabe en consumer GPU: no disponible; el formato MXQ y los grafos compilados son especificos de ARIES-RB.
- Opciones de despliegue: `transformers-mblt>=0.7.1` con `transformers>=4.57.0` para inferencia via Transformers; `vllm-mblt` con el PR #62 para la API offline y el servidor HTTP compatible con OpenAI.
- Latencia y throughput estimados: no disponibles. La model card indica que el modo de nucleo `multi` prioriza throughput y que la latencia de imagen unica puede favorecer otros modos de nucleo, pero no aporta cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| mobilint/Qwen3-VL-2B-Instruct-static-Batch16-aries-rb | 311.164.928 | No disponible | Apache 2.0 | Hugging Face, requiere NPU ARIES-RB | Recompilacion estatica, imagen 256x256, lote 16 |
| Qwen/Qwen3-VL-2B-Instruct | No disponible en esta ficha | No disponible en esta ficha | Apache 2.0 | Hugging Face | Modelo base original, sin restricciones de layout estatico |
| Otros derivados cuantizados de Qwen3-VL-2B | No disponible | No disponible | Apache 2.0 (heredada) | Hugging Face | No se dispone de datos concretos en la informacion proporcionada |

## Limitaciones y advertencias

- El layout del prompt es rigido: el marcador de imagen debe ocupar 64 tokens a partir del offset 4. Anadir un mensaje de sistema o texto antes de la imagen desplaza la posicion y produce resultados incorrectos.
- Solo se admite una imagen de 256x256 por prompt; no hay soporte de video ni de multiples imagenes en un mismo prompt.
- El decodificador esta compilado para lote 16; no se garantiza funcionamiento con otros tamanos de lote.
- El idioma declarado es unicamente ingles; el rendimiento en castellano no esta validado.
- El formato MXQ y los grafos compilados son propietarios de Mobilint y solo funcionan en NPU ARIES-RB con el runtime adecuado.
- La ruta `transformers-mblt` no valida automaticamente la posicion compilada de la imagen; el llamante debe asegurar que el layout coincide.
- Se requiere `vllm-mblt` con el PR #62; versiones anteriores no soportan el layout MXQ de texto.
- La validacion publicada no establece precision en benchmarks ni valida layouts de prompt arbitrarios, ubicaciones de imagen distintas u otros objetivos de hardware.
- Riesgo de alucinacion y sesgos: no se documentan en la model card; al ser un derivado de Qwen3-VL-2B-Instruct, hereda los del modelo base, que no se detallan aqui.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del runtime y del formato MXQ de Mobilint, que no se detallan en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mobilint/Qwen3-VL-2B-Instruct-static-Batch16-aries-rb
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- PR de vllm-mblt requerido: https://github.com/mobilint/vllm-mblt/pull/62
