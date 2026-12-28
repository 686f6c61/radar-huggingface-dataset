# alperunlu/Siyakat-OCR-4B-Tahrir

## Resumen

Siyakat-OCR-4B-Tahrir es un adaptador PEFT (LoRA) para el modelo vision-language Qwen/Qwen3-VL-4B-Instruct, desarrollado por el usuario alperunlu. Su proposito es transcribir registros otomanos en escritura *siyakat* procedentes de registros Tapu Tahrir (catastros fiscales otomanos) a alfabeto latino, combinando procesamiento de imagen y generacion de texto en un unico modelo.

El adaptador se entrena mediante QLoRA en 4 bits sobre el modelo base de 4.000 millones de parametros, que actua como columna vertebral multimodal. El alcance declarado es acotado: se ha entrenado principalmente con recortes de Mufassal Tahrir de los siglos XV y XVI, por lo que no debe interpretarse como un OCR universal para todo tipo de archivo otomano.

Su relevancia radica en cubrir un nicho documental poco servido por los OCR generalistas: la paleografia otomana administrativa y fiscal, donde los modelos multimodales convencionales rinden mal por la tipografia y las convenciones contables del *siyakat*. Al publicarse como adaptador PEFT sobre una base Apache 2.0, permite reutilizar la infraestructura de despliegue de Qwen3-VL sin reentrenar el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer multimodal (base Qwen3-VL-4B-Instruct) con adaptador LoRA entrenado mediante QLoRA de 4 bits |
| Parametros totales | 4B en el modelo base; numero de parametros del adaptador no disponible |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-VL-4B-Instruct) |
| Tipos de cuantizacion | El adaptador se entrena con QLoRA en 4 bits; cuantizaciones de despliegue no disponibles |
| Idiomas soportados | No disponibles; la tarea objetivo transcribe *siyakat* otomano a alfabeto latino |
| Licencia | Apache 2.0 |
| Formato de pesos | Adaptador PEFT/LoRA (libreria `peft`), cargado sobre el modelo base Qwen/Qwen3-VL-4B-Instruct |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA acoplado a Qwen/Qwen3-VL-4B-Instruct, un modelo vision-language de 4B parametros. La transcripcion se realiza como tarea image-text-to-text: se introduce un recorte de imagen junto con un prompt textual ("Transcribe this Ottoman siyakat record into Latin script.") y el modelo genera la transcripcion en alfabeto latino. El adaptador se entrena con QLoRA en 4 bits, lo que reduce el consumo de memoria durante el ajuste fino.

Los datos de entrenamiento declarados son recortes de registros Mufassal Tahrir de los siglos XV y XVI. La configuracion clave publicada incluye `learning_rate: 3.5e-5`, `image_min_pixels: 100352` y `image_max_pixels: 401408`, lo que indica un rango de resolucion de imagen controlado para equilibrar detalle de trazo y coste computacional. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, si hubo RLHF/DPO ni innovaciones tecnicas adicionales.

## Capacidades

- Transcripcion de texto manuscrito otomano en escritura *siyakat* a alfabeto latino a partir de recortes de imagen.
- Procesamiento multimodal imagen-texto heredado del modelo base Qwen3-VL-4B-Instruct.
- Generacion de texto condicionada a la imagen con prompt en lenguaje natural.
- Inferencia determinista recomendada en el ejemplo del autor (`do_sample=False`, `max_new_tokens=160`).
- Especializacion en registros Tapu Tahrir (Mufassal Tahrir) de los siglos XV y XVI.
- Soporte de tool calling, agentes, vision avanzada, audio o modo thinking: no disponible en la informacion proporcionada para este adaptador.

## Casos de uso

- Digitalizacion de archivos Tapu Tahrir: transcribir recortes de registros fiscales otomanos de los siglos XV-XVI a alfabeto latino para su incorporacion a bases de datos historicas.
- Proyectos de paleografia asistida: acelerar la lectura de documentos *siyakat* con transcripciones preliminares que el paleografo revisa y corrige.
- Investigacion historica economica: extraer datos de registros catastrales (propiedades, contribuyentes, cuotas) para analisis cuantitativo, gracias a la transcripcion automatica de recortes.
- Catalogacion de fondos documentales: procesar lotes de imagenes de archivo para generar metadatos textuales indexables y facilitar la busqueda.
- Construccion de corpus de entrenamiento: generar transcripciones iniciales de gran volumen que sirvan como semilla para anotar datasets mayores de paleografia otomana.
- Integracion en pipelines de digitalizacion: el adaptador PEFT se carga sobre Qwen3-VL-4B-Instruct con `transformers` y `peft`, permitiendo incorporar la transcripcion a flujos de procesamiento por lotes con resolucion de imagen controlada (`image_min_pixels`/`image_max_pixels`).
- Verificacion de lecturas: usar la transcripcion generada como segunda opinion sobre lecturas dudosas de *siyakat* en documentos del periodo entrenado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye un apartado "Evaluation Summary" que solo recoge hiperparametros de entrenamiento (`learning_rate: 3.5e-5`, `image_min_pixels: 100352`, `image_max_pixels: 401408`), sin metricas cuantitativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; al cargar el modelo base Qwen3-VL-4B-Instruct en `bfloat16` se requiere aproximadamente el peso completo de 4B parametros mas el overhead del adaptador y las activaciones.
- GPU recomendadas: no disponible en la informacion proporcionada; el ejemplo del autor usa `device_map="auto"` con `dtype=torch.bfloat16`.
- Encaje en GPU de consumo: no confirmado en la informacion disponible; 4B en bfloat16 excede la VRAM de GPU de consumo de gama media, por lo que seria necesario cuantizar o usar GPU de mayor capacidad.
- Opciones de despliegue: carga directa con `transformers` (`AutoModelForImageTextToText`, `AutoProcessor`) y `peft` (`PeftModel.from_pretrained`). Otros motores (vLLM, llama.cpp, Ollama, TGI) no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. En la informacion proporcionada no se citan modelos comparables de OCR especializado en *siyakat* otomano ni adaptadores alternativos sobre Qwen3-VL-4B-Instruct. Como referencia estructural, el propio modelo base Qwen/Qwen3-VL-4B-Instruct (4B parametros, licencia y contexto no detallados en la informacion) es la alternativa generica frente a este adaptador especializado.

## Limitaciones y advertencias

- Alcance restringido: el autor declara explicitamente que el modelo no es un OCR universal para todos los archivos otomanos.
- Cobertura temporal y documental limitada: entrenado principalmente con recortes de Mufassal Tahrir de los siglos XV y XVI; su rendimiento fuera de ese periodo o tipo documental no esta evaluado.
- Riesgo de alucinacion: al ser un modelo generativo, puede producir transcripciones plausibles pero incorrectas en trazos ambiguos; se recomienda revision humana en contextos criticos.
- Sesgos y errores no cuantificados: no se publican metricas de error ni evaluaciones por tipo de registro.
- Idiomas: no se especifican idiomas soportados; la tarea objetivo combina *siyakat* otomano y salida en alfabeto latino.
- Licencia: Apache 2.0 heredada del modelo base; no se indican restricciones adicionales para uso comercial, pero debe verificarse la licencia del modelo base Qwen3-VL-4B-Instruct en su propia model card.
- Adopcion temprana: el repositorio muestra 0 descargas y 0 likes en la informacion disponible, sin senales de validacion comunitaria.
- Prompt y parametros de generacion recomendados por el autor: `do_sample=False` y `max_new_tokens=160`; salidas mas largas pueden degradar la calidad.

## Enlaces

- Hugging Face: https://huggingface.co/alperunlu/Siyakat-OCR-4B-Tahrir
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
