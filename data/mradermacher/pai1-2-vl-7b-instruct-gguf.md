# mradermacher/Pai1.2-VL-7B-Instruct-GGUF

## Resumen

Pai1.2-VL-7B-Instruct-GGUF es la version cuantizada en formato GGUF del modelo multimodal Pai1.2-VL-7B-Instruct, desarrollado originalmente por el usuario duandeyun y convertido a GGUF por mradermacher. Se trata de un modelo vision-lenguaje de aproximadamente 7.600 millones de parametros que combina un codificador visual con un modelo de lenguaje para procesar imagenes y texto de forma conjunta, orientado a tareas conversacionales e instrucciones multimodales.

La relevancia de esta publicacion radica en que facilita el despliegue local del modelo original mediante llama.cpp y herramientas compatibles con GGUF, con un abanico amplio de cuantizaciones desde Q2_K (3,1 GB) hasta f16 (15,3 GB). Incluye ademas ficheros mmproj (proyector multimodal) en Q8_0 y f16, necesarios para habilitar la entrada de imagenes en los runners GGUF.

El modelo base esta etiquetado unicamente en ingles y no declara licencia explicita en la informacion disponible. La ficha tecnica del modelo original (arquitectura exacta, datos de entrenamiento, contexto y benchmarks) no se detalla en la model card del repositorio GGUF, por lo que varios apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje); detalles del codificador visual y del LLM base no disponibles |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; proyector multimodal mmproj en Q8_0 y f16 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

## Arquitectura y entrenamiento

El modelo base Pai1.2-VL-7B-Instruct es un modelo multimodal que sigue el patron habitual de los modelos vision-lenguaje: un codificador de imagenes que proyecta las representaciones visuales al espacio del modelo de lenguaje mediante un modulo de proyeccion (mmproj en la version GGUF), y un LLM de aproximadamente 7.600 millones de parametros que recibe las embeddings visuales concatenadas con las del texto. La model card del repositorio GGUF no especifica la familia del LLM subyacente, el tamano del codificador visual ni la resolucion de imagen soportada.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, etc.). La model card del repositorio cuantizado se limita a documentar el proceso de conversion a GGUF (quantize_version 2, output_tensor_quantised 1, convert_type hf) y el listado de ficheros generados. Tampoco se han publicado cuantizaciones con imatrix o weighted por parte de mradermacher en el momento de la publicacion.

## Capacidades

- Generacion de texto conversacional a partir de instrucciones (modelo etiquetado como instruct).
- Comprension de imagenes: el modelo acepta entradas visuales gracias a los ficheros mmproj incluidos en el repositorio GGUF.
- Respuesta a preguntas sobre imagenes (VQA) y descripcion de contenido visual, segun la naturaleza del modelo base.
- Conversacion multi-turno en ingles.
- Ejecucion local mediante llama.cpp y runners compatibles con GGUF (incluido el soporte multimodal de llama.cpp).
- Compatibilidad declarada con endpoints (tag endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Modo thinking, audio u otras capacidades especiales: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de descripcion de imagenes en local: el modelo puede recibir una imagen y generar una descripcion en lenguaje natural, adecuado para prototipos de etiquetado automatico o accesibilidad sin depender de APIs en la nube.
- Extraccion de informacion de documentos escaneados: combinando el codificador visual con el LLM, se pueden formular preguntas sobre capturas o fotografias de documentos para obtener respuestas textuales, util en pipelines de digitalizacion.
- Chat multimodal en estaciones de trabajo: con la cuantizacion Q4_K_M (4,8 GB) y el mmproj Q8_0 (1,0 GB), el modelo cabe en GPUs de consumo y permite conversaciones con imagenes en local.
- Prototipado rapido de aplicaciones vision-lenguaje: al estar en GGUF, se integra facilmente en entornos de desarrollo con llama.cpp u Ollama para validar ideas antes de migrar a un modelo mayor.
- Analisis de capturas de pantalla en herramientas de soporte: el modelo puede interpretar imagenes de interfaces y responder preguntas sobre su contenido en ingles, util para asistentes internos de soporte tecnico.
- Filtrado y moderacion asistida por imagen: clasificacion y descripcion preliminar de contenido visual en entornos con requisitos de privacidad que impiden enviar imagenes a servicios externos.
- Evaluacion comparativa de modelos VL pequenos: sirve como baseline local de 7B para comparar calidad frente a alternativas mayores en tareas de VQA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos + proyector + overhead de contexto):
  - Q2_K: ~3,1 GB de pesos; ~4-5 GB de VRAM total con contexto moderado.
  - Q4_K_M: ~4,8 GB de pesos; ~6-7 GB de VRAM total, recomendado para GPUs de consumo.
  - Q5_K_M: ~5,5 GB de pesos; ~7-8 GB de VRAM total.
  - Q6_K: ~6,4 GB de pesos; ~8-9 GB de VRAM total.
  - Q8_0: ~8,2 GB de pesos; ~10-11 GB de VRAM total.
  - f16: ~15,3 GB de pesos; requiere GPU de 24 GB o mas para contexto amplio.
  - Sumar ~1,0 GB (mmproj Q8_0) o ~1,5 GB (mmproj f16) si se procesan imagenes.
- GPU recomendadas:
  - Consumer: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080, RTX 4090 24 GB (Q4 a Q8 con comodidad).
  - Profesional/datacenter: A100 40/80 GB, H100, L40S para f16 o Q8 con contextos largos y concurrencia.
- Cabe en GPU de consumo: si, desde Q2_K en GPUs de 6 GB (solo texto) hasta Q8_0 en GPUs de 12-16 GB; con vision conviene partir de 8 GB.
- Opciones de despliegue: llama.cpp (con soporte multimodal y mmproj), Ollama (si acepta el mmproj), servidores compatibles con GGUF; vLLM y TGI no son la via natural para este repositorio, que esta pensado para el ecosistema GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Pai1.2-VL-7B-Instruct (GGUF) | 7,6B | no disponible | no disponible | Hugging Face (mradermacher) | Vision-lenguaje, solo ingles, cuantizaciones Q2 a f16 |
| Qwen2.5-VL-7B-Instruct | ~7-8B | 128K (segun model card publica) | Apache 2.0 (segun model card publica) | Hugging Face, amplio ecosistema GGUF | Vision-lenguaje multilingue, benchmarks publicos; datos no verificados en esta ficha |
| Llama 3.2 11B Vision Instruct | ~11B | 128K (segun model card publica) | Llama 3.2 Community License | Hugging Face, amplio ecosistema GGUF | Vision-lenguaje, licencia con restricciones de uso; datos no verificados en esta ficha |

Nota: los datos de los modelos comparables provienen de conocimiento general y no de la informacion proporcionada en esta busqueda; deben verificarse en sus respectivas model cards antes de usarlos en produccion.

## Limitaciones y advertencias

- Idioma: el modelo esta etiquetado unicamente en ingles; el rendimiento en castellano no esta garantizado y probablemente sea inferior.
- Licencia no disponible: no se puede confirmar el uso comercial; es imprescindible revisar la model card del modelo base (duandeyun/Pai1.2-VL-7B-Instruct) antes de desplegarlo en produccion.
- Ausencia de benchmarks: no hay datos publicados de MMLU, VQA u otras metricas, por lo que la calidad real es desconocida.
- Riesgo de alucinacion: como todo LLM, puede generar descripciones o respuestas inexactas sobre el contenido de las imagenes, especialmente en escenas complejas o texto pequeno.
- Cuantizaciones agresivas (Q2_K, Q3_K_S) degradan notablemente la calidad; se recomienda Q4_K_M o superior para uso real.
- No hay cuantizaciones imatrix/weighted disponibles en este repositorio, lo que limita la calidad en tamanos bajos frente a alternativas con imatrix.
- El modelo base es poco conocido (18 descargas en el repositorio GGUF), sin validacion comunitaria amplia; conviene evaluarlo en el dominio concreto antes de adoptarlo.
- La model card del repositorio GGUF no documenta la arquitectura interna ni el contexto maximo; hay que consultar el modelo base para esos datos.
- El tamano del repo (70,4 GB) incluye todas las cuantizaciones; descargar solo los ficheros necesarios.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Pai1.2-VL-7B-Instruct-GGUF
- Modelo base: https://huggingface.co/duandeyun/Pai1.2-VL-7B-Instruct
- Pagina de descargas del autor: https://hf.tst.eu/model#Pai1.2-VL-7B-Instruct-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
