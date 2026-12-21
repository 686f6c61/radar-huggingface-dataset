# expandaix/expand-extract-large

## Resumen

Expand Extract Large es un modelo especializado en extraccion estructurada de informacion a partir de documentos. Lo desarrolla expandaix sobre el modelo base google/gemma-4-12B-it, anadiendo un adaptador LoRA (rango 32 en todas las capas lineales del modelo de lenguaje) junto con unas cabezas de extraccion propias entrenadas para leer un documento y devolver un valor tipado por cada campo solicitado, o null si el documento no lo menciona.

El modelo resuelve el problema de convertir texto no estructurado (facturas, contratos, formularios) en datos tipados (text, number, date, time, datetime, duration, list) sin necesidad de ingenieria de prompts compleja. Es relevante porque forma parte de una familia de tres tamanos (small sobre Gemma 4 E2B, medium sobre Gemma 4 E4B y large sobre Gemma 4 12B) con un indice de extraccion propio (Extract Index) que alcanza 89,45 en la variante large, con 0,272 segundos por peticion en una A100.

La propuesta tecnica combina un decodificador especifico que redacta todos los campos en paralelo como continuaciones del prompt compartido, aprovechando los borradores de las cabezas para aceptar tokens cuando coinciden con la respuesta greedy del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 12B) con adaptador LoRA y cabezas de extraccion |
| Parametros totales | 12B (modelo base) + adaptador LoRA de rango 32 y cabezas de extraccion (tamano del repo: 0,7 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, heads.safetensors) + configuracion JSON |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-12B-it y anade dos componentes: un adaptador LoRA de rango 32 aplicado a todas las capas lineales del modelo de lenguaje, y unas cabezas de extraccion (heads.safetensors) que leen el documento una vez y redactan cada campo apuntando al texto que lo responde. El decodificador escribe todos los campos en paralelo, cada uno como continuacion independiente del prompt compartido, y acepta los tokens propuestos por los borradores cuando coinciden con la respuesta greedy del modelo base. El resultado son las respuestas greedy propias del modelo en unas pocas pasadas por peticion.

El entrenamiento uso las particiones de entrenamiento de seis datasets publicos (SQuAD 2.0, DROP, TAT-QA, CUAD, CORD v2 y Few-NERD) mas documentos sinteticos, excluyendo todo documento presente en el conjunto de evaluacion Extract Index para evitar fuga de datos. El adaptador y las cabezas se entrenaron conjuntamente en una primera fase; despues se reentrenaron solo las cabezas sobre las propias respuestas del modelo con el adaptador congelado. El pipeline completo esta en el repositorio de GitHub de expandai.

## Capacidades

- Extraccion estructurada de campos tipados: text, number (con unidad y decimales), date, time, datetime, duration y list.
- Devolucion de null cuando el documento no contiene el dato solicitado, evitando alucinaciones forzadas.
- Instrucciones opcionales por campo (por ejemplo, "The customer purchase order number") para desambiguar.
- Generacion de texto conversacional heredada del modelo base Gemma 4 12B-it.
- Procesamiento en paralelo de multiples campos por peticion mediante el decodificador especifico.
- Soporte de documentos en texto plano como entrada.
- Capacidades de tool calling y agentes: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles (idiomas no especificados).
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Procesamiento de facturas: el modelo recibe el texto de una factura y un esquema con campos como numero de factura, total con unidad y decimales, fecha de emision y plazo de pago en dias, devolviendo valores tipados o null si no aparecen.
- Extraccion de clausulas contractuales: sobre contratos en el dominio CUAD, se pueden definir campos de texto libre para obligaciones, partes y fechas, aprovechando que el modelo fue entrenado con ese dataset.
- Digitalizacion de recibos y tickets: con CORD v2 en el entrenamiento, el modelo puede extraer importes, fechas y lineas de producto de recibos en texto plano.
- Procesamiento de informes financieros: TAT-QA forma parte del entrenamiento, lo que permite extraer cifras y respuestas a preguntas numericas sobre tablas y texto financiero.
- Reconocimiento de entidades con esquema tipado: gracias a Few-NERD, se pueden definir campos de entidad (persona, organizacion, lugar) y obtener sus valores del documento.
- Preguntas y respuestas sobre documentos: SQuAD 2.0 y DROP en el entrenamiento habilitan la extraccion de respuestas a preguntas concretas, incluyendo la deteccion de preguntas sin respuesta mediante null.
- Enriquecimiento de pipelines de datos: el formato de peticion (documento + campos tipados) se integra en flujos que necesitan convertir texto no estructurado en registros JSON tipados para bases de datos o sistemas ERP.

## Benchmarks y rendimiento

| Modelo | Base | Extract Index | Segundos por peticion |
|---|---|---|---|
| small | Gemma 4 E2B | 83,25 | 0,109 |
| medium | Gemma 4 E4B | 86,38 | 0,150 |
| large (este modelo) | Gemma 4 12B | 89,45 | 0,272 |

El Extract Index se midio con las preguntas de SQuAD 2.0 barajadas, sobre 1.997 peticiones, en una unica A100 y con una peticion a la vez. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 26 GB para este modelo en inferencia, segun la model card.
- GPU recomendadas: NVIDIA A100 (referencia de las mediciones de latencia); cualquier GPU con al menos 26 GB de VRAM disponible.
- Cabe en GPU consumer: no disponible de forma explicita; 26 GB supera la VRAM de una RTX 4090 (24 GB), por lo que no cabe en una unica GPU consumer de gama alta sin cuantizacion adicional.
- Opciones de despliegue: el paquete expand-extruct (Linux, una GPU NVIDIA, gestionado con uv); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,272 segundos por peticion en una A100 con una peticion a la vez (modelo large).
- Requisito adicional: el modelo base Gemma 4 12B esta restringido (gated), por lo que hay que aceptar los terminos en su pagina y ejecutar `hf auth login`.
- La carga del modelo compila todas las formas de pasada, lo que tarda varios minutos.

## Comparativa con modelos similares

| Modelo | Base | Extract Index | Segundos por peticion | Licencia |
|---|---|---|---|---|
| expand-extruct-small | Gemma 4 E2B | 83,25 | 0,109 | Apache-2.0 |
| expand-extruct-medium | Gemma 4 E4B | 86,38 | 0,150 | Apache-2.0 |
| expand-extruct-large (este modelo) | Gemma 4 12B | 89,45 | 0,272 | Apache-2.0 |

No se dispone de datos de comparacion con modelos de extraccion estructurada de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo requiere un decodificador especifico (paquete expand-extruct) para funcionar como se midio; no es un modelo de chat generico que se pueda usar directamente con cualquier runtime.
- La model card advierte de que el tokenizer incluido en el repositorio difiere ligeramente del tokenizer actual de Gemma 4 12B en Hugging Face; debe usarse el del repositorio.
- El modelo base esta restringido (gated): es necesario aceptar los terminos de Gemma en su pagina y autenticarse con `hf auth login`.
- La carga inicial compila todas las formas de pasada del decodificador, lo que tarda varios minutos.
- Riesgo de alucinacion: no se documenta explicitamente, aunque el diseno devuelve null cuando el documento no contiene el dato, lo que mitiga la invencion de valores.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto o idioma: no disponibles (idiomas no especificados, longitud de contexto no disponible).
- Restricciones de licencia: Apache-2.0 para el modelo y el adaptador; los datasets de entrenamiento tienen licencias propias (SQuAD 2.0 y DROP CC BY-SA 4.0; TAT-QA, CUAD y CORD v2 CC BY 4.0; Few-NERD CC BY-SA 4.0), lo que puede afectar a la redistribucion de datos derivados.
- Las cabezas de extraccion y el diseno del prompt provienen de Turion Extract alpha (Turion AI, Apache-2.0).
- El modelo tiene un uso muy bajo en Hugging Face (34 descargas, 0 likes) y fue creado en diciembre de 2026, por lo que la validacion comunitaria es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/expandaix/expand-extract-large
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Variante small: https://huggingface.co/expandaix/expand-extruct-small
- Variante medium: https://huggingface.co/expandaix/expand-extruct-medium
- Repositorio GitHub: https://github.com/expandai/expand-extruct
- Blog post: https://expand.ai/blog/fast-accurate-structured-data-from-documents
- Datasets de entrenamiento: https://huggingface.co/datasets/rajpurkar/squad_v2, https://huggingface.co/datasets/ucinlp/drop, https://huggingface.co/datasets/next-tat/TAT-QA, https://huggingface.co/datasets/theatticusproject/cuad-qa, https://huggingface.co/datasets/naver-clova-ix/cord-v2, https://huggingface.co/datasets/DFKI-SLT/few-nerd
