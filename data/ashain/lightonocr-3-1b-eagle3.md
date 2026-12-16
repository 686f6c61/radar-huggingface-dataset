# Ashain/LightOnOCR-3-1B-EAGLE3

## Resumen

LightOnOCR-3-1B-EAGLE3 es un modelo borrador (draft model) de decodificacion especulativa basado en EAGLE-3, publicado por el usuario Ashain, que acelera la inferencia de lightonai/LightOnOCR-3-1B en vLLM. No es un modelo OCR autonomo: predice los siguientes tokens y el modelo principal verifica esas predicciones en un solo paso, logrando alrededor de 1,5 veces mas velocidad de escritura de texto en una GPU Tesla T4.

El modelo tiene una sola capa de decoder, 55,8 millones de parametros (56.024.704 segun los metadatos del Hub) y ocupa 112 MB. Lee los estados ocultos del modelo principal en las capas 2, 14 y 25, y dispone de su propio vocabulario de salida de 32.000 tokens. Se entreno sobre 3.449 imagenes de paginas publicas con las salidas greedy del propio LightOnOCR-3-1B como objetivo, mediante divergencia KL en 4 conjeturas encadenadas con el modelo principal congelado.

Es relevante porque la decodificacion especulativa es una de las pocas tecnicas que reduce la latencia de generacion sin tocar los pesos del modelo principal ni degradar la calidad de forma apreciable: en 86 paginas no vistas en entrenamiento, el texto generado coincide con el del modelo plano en 67-69 de 76 paginas en el conjunto held-out y en 10 de 10 en un articulo de arXiv.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EAGLE-3 draft model (1 capa de decoder, formato `LlamaForCausalLMEagle3` de vLLM) |
| Parametros totales | 55,8 M (56.024.704 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la configuracion de ejemplo de vLLM usa `--max-model-len 8192` para el modelo principal) |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en safetensors; el ejemplo de despliegue usa float16 y bfloat16) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | lightonai/LightOnOCR-3-1B |
| Tamano del repositorio | 0,1 GB |
| Vocabulario de salida | 32.000 tokens (propio del draft) |
| Capas del modelo principal leidas | 2, 14 y 25 |
| Numero de tokens especulativos recomendado | 3 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura EAGLE-3 implementada en vLLM bajo el formato `LlamaForCausalLMEagle3`: una unica capa de decoder que consume los estados ocultos del modelo principal en las capas 2, 14 y 25 y proyecta hacia un vocabulario de salida propio de 32.000 tokens. El modelo principal (LightOnOCR-3-1B) permanece congelado y no se incluye en este repositorio; el draft solo funciona emparejado con el.

El entrenamiento utilizo 3.449 imagenes de paginas publicas: 2.500 de pixparse/pdfa-eng-wds, 800 de HuggingFaceM4/DocumentVQA y 149 de nielsr/funsd-layoutlmv3. Solo se emplearon las imagenes, sin etiquetas. De ellas, 3.250 se usaron para entrenar, 141 se reservaron como held-out y 58 se descartaron por salida cortada, repetitiva o vacia. El objetivo de entrenamiento fueron las salidas greedy del propio LightOnOCR-3-1B sobre cada pagina, con 2,7 millones de tokens en total; aproximadamente 1 de cada 5 paginas usa el modo grounding del modelo principal. La perdida es divergencia KL respecto a la distribucion del siguiente token del modelo principal, aplicada a 4 conjeturas encadenadas. El proceso consistio en una primera ejecucion corta sobre unas 900 paginas y despues 2.460 pasos de 4 paginas (unas 3 pasadas, 7 horas) en dos T4, con AdamW, learning rate 3e-4 con warmup y decaimiento coseno. El checkpoint del paso 2.400 fue el mejor en 60 paginas held-out adicionales, distintas de las 76 del conjunto de evaluacion.

## Capacidades

- Prediccion de tokens para decodificacion especulativa en vLLM (metodo `eagle3`).
- Aceleracion de la generacion de texto del modelo principal LightOnOCR-3-1B: alrededor de 1,5 veces mas tokens por segundo en T4.
- Funcionamiento con 3 tokens especulativos por paso de verificacion; con 4 conjeturas el rendimiento empeora ligeramente en todos los ajustes probados.
- Compatibilidad con el modo grounding del modelo principal, presente en aproximadamente el 20 % de las paginas de entrenamiento.
- Soporte de procesamiento por lotes: se evaluo con 1, 4 y 16 paginas simultaneas.
- No dispone de capacidades propias de generacion de texto, razonamiento, codigo, tool calling, agentes ni vision: depende completamente del modelo principal para producir la salida final.
- Capacidades multilingues: solo ingles (`en`).

## Casos de uso

- Digitalizacion masiva de archivos PDF en produccion: servir LightOnOCR-3-1B con el draft en vLLM permite procesar paginas a 10,5 paginas por minuto con lotes de 16 en una T4, frente a 7,1 sin draft, lo que reduce el coste por pagina en pipelines de ingestion documental.
- Extraccion de texto de documentos escaneados en entornos con GPU de gama baja: el draft esta pensado para GPUs sin bfloat16 como la T4, donde el ahorro de tiempo es mas valioso por la menor capacidad de computo disponible.
- Procesamiento de articulos cientificos y papers: en un articulo de arXiv de 10 paginas no visto en entrenamiento, el sistema paso de 93,8 a 138,1 tokens por segundo con lotes de 10, manteniendo el texto identico en las 10 paginas.
- Servicio de OCR interactivo de baja latencia: con una pagina por peticion, el sistema alcanza 85,2 tokens por segundo frente a 54,3 sin draft, lo que mejora el tiempo de respuesta percibido en aplicaciones de consulta puntual de documentos.
- Formularios y documentos estructurados: el modelo principal en modo grounding produce coordenadas de cajas; el draft acelera esa generacion y en las pruebas solo se detectaron diferencias de 1 o 2 unidades en coordenadas de caja en 5 de 76 paginas.
- Despliegue en infraestructura existente de vLLM: la integracion se realiza mediante `--speculative-config` sin modificar los pesos del modelo principal, por lo que se puede activar o desactivar por configuracion segun la carga del servicio.
- Evaluacion comparativa de pipelines OCR: permite medir el impacto de la decodificacion especulativa sobre un modelo concreto con un coste de integracion minimo y sin reentrenar el modelo base.

## Benchmarks y rendimiento

Mediciones realizadas en una Tesla T4 (16 GB) con vLLM 0.34.0, float16 y decodificacion greedy, con las caches de prefijo e imagen desactivadas. Los tiempos incluyen la lectura de la imagen de la pagina.

Conjunto held-out de 76 paginas (58 paginas de PDF, 16 documentos escaneados, 2 formularios):

| Paginas simultaneas | Sin draft (tokens/s) | Con draft (tokens/s) | Aceleracion | Paginas/min | Mismo texto que sin draft |
|---:|---:|---:|---:|---:|---:|
| 1 | 54,3 | 85,2 | 1,57x | 4,3 -> 6,8 | 69 / 76 |
| 4 | 79,7 | 119,4 | 1,50x | 6,3 -> 9,5 | 67 / 76 |
| 16 | 89,6 | 132,1 | 1,47x | 7,1 -> 10,5 | 69 / 76 |

Articulo de arXiv de 10 paginas (2612.11687), fuera de los conjuntos de entrenamiento:

| Paginas simultaneas | Sin draft (tokens/s) | Con draft (tokens/s) | Aceleracion | Paginas/min | Mismo texto que sin draft |
|---:|---:|---:|---:|---:|---:|
| 1 | 58,7 | 87,8 | 1,49x | 3,2 -> 4,7 | 10 / 10 |
| 4 | 88,5 | 127,5 | 1,44x | 4,8 -> 6,9 | 10 / 10 |
| 10 | 93,8 | 138,1 | 1,47x | 5,1 -> 7,5 | 10 / 10 |

Otros datos de rendimiento:

- Con 3 conjeturas, cada verificacion produce 2,07 tokens en las paginas held-out y 1,88 en el articulo de arXiv.
- Procesando una pagina cada vez, el draft fue mas rapido en las 86 paginas evaluadas. El rango probable por remuestreo es de 1,47x a 1,67x en held-out y de 1,37x a 1,65x en arXiv.
- Con 4 conjeturas el rendimiento fue ligeramente peor que con 3 en todos los ajustes.
- Similitud media de palabras entre la salida con draft y sin draft: 0,997 a 0,998; la pagina con menor similitud procesada de una en una alcanza 0,958.
- En las 7 paginas con diferencias procesadas de una en una, la primera discrepancia fue una coordenada de caja desviada en 1 o 2 unidades (5 paginas), la redaccion de una nota lateral anadida por el modelo (1 pagina) y un digito de un numero de apartado postal (1 pagina).

## Requisitos de hardware

- VRAM del draft: 112 MB en float16, segun el propio autor. Hay que sumar la VRAM del modelo principal LightOnOCR-3-1B, que no se detalla en la informacion disponible.
- GPU recomendadas: el autor midio en una Tesla T4 (16 GB) con float16. Para GPUs con bfloat16 (RTX 30 series, A10, L4 y posteriores) se indica la configuracion estandar de vLLM, aunque el checkpoint no se ha evaluado en bfloat16.
- En GPUs sin bfloat16 (T4) es necesario generar una copia float16-safe del modelo principal con el script `scripts/fp16_safe.py`, porque el encoder de vision de LightOnOCR-3-1B desborda en float16 puro y produce salida invalida. El script escala por 1/8 lo que el encoder de vision suma a su acumulador; como cada bloque normaliza su entrada, el resultado no cambia.
- Opciones de despliegue: vLLM 0.34.0 con `--speculative-config '{"method": "eagle3", "model": "Ashain/LightOnOCR-3-1B-EAGLE3", "num_speculative_tokens": 3}'`. No se mencionan otros motores de inferencia (llama.cpp, Ollama, TGI) en la informacion disponible.
- Latencia y throughput: 85,2 tokens/s con una pagina por peticion en T4 con draft, frente a 54,3 sin draft; 132,1 tokens/s con lotes de 16, frente a 89,6 sin draft.
- Ajustes de despliegue recomendados por el autor: `--max-model-len 8192`, `--default-chat-template-kwargs '{"enable_thinking": false}'`, `--limit-mm-per-prompt '{"image": 1, "video": 0}'`, peticiones con la imagen de la pagina sin system prompt y `temperature` 0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ashain/LightOnOCR-3-1B-EAGLE3 | 55,8 M | no disponible | Draft EAGLE-3 para LightOnOCR-3-1B | apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| lightonai/LightOnOCR-3-1B | no disponible en la informacion | no disponible | Modelo OCR principal (verificador) | no disponible en la informacion | Hugging Face (modelo base) |
| Otros draft models EAGLE-3 para modelos Llama | no disponible | no disponible | Decodificacion especulativa generica | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos alternativos en la informacion proporcionada, por lo que no se puede establecer una comparativa cuantitativa de rendimiento con otros drafts.

## Limitaciones y advertencias

- No es un modelo OCR autonomo: solo funciona emparejado con lightonai/LightOnOCR-3-1B, cuyos pesos no se incluyen en este repositorio.
- La velocidad solo se ha medido en una Tesla T4. Otras GPU daran velocidades y ganancias distintas; este checkpoint no se ha evaluado en bfloat16 (un checkpoint anterior del mismo formato si se ejecuto en bfloat16 en vLLM 0.34.0).
- Solo se acelera la escritura: la lectura de la imagen de la pagina cuesta lo mismo, por lo que las paginas con poco texto obtienen menos ganancia.
- Evaluacion pequena: 86 paginas, mayoritariamente documentos impresos en ingles. No se probaron escritura manual ni otros idiomas.
- El modelo principal tambien cambia su texto en 6 a 8 de las 76 paginas cuando solo varia el numero de paginas simultaneas, por diferencias de redondeo que alteran tokens casi equiprobables; las diferencias del draft son del mismo orden.
- En GPUs sin bfloat16 (T4) es obligatorio usar la copia float16-safe del modelo principal; sin ella la salida es invalida con o sin draft.
- La licencia apache-2.0 cubre este draft, pero la licencia y las condiciones del modelo base LightOnOCR-3-1B no se detallan en la informacion disponible y deben verificarse antes de uso comercial.
- El autor indica explicitamente que no esta afiliado ni respaldado por LightOn.
- Riesgo de alucinacion y sesgos: no hay datos publicados en la informacion disponible; al ser un draft que imita la distribucion del modelo principal, su calidad final depende de la del verificador.
- El repositorio no registra descargas ni likes en el momento de la consulta, lo que indica un uso muy limitado y poca validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ashain/LightOnOCR-3-1B-EAGLE3
- Modelo base: https://huggingface.co/lightonai/LightOnOCR-3-1B
- Articulo de arXiv citado en la evaluacion: https://arxiv.org/abs/2612.11687
- Articulos de arXiv referenciados en las etiquetas: arxiv:2503.01840, arxiv:2601.14251
- Dataset pixparse/pdfa-eng-wds: https://huggingface.co/datasets/pixparse/pdfa-eng-wds
- Dataset HuggingFaceM4/DocumentVQA: https://huggingface.co/datasets/HuggingFaceM4/DocumentVQA
- Dataset nielsr/funsd-layoutlmv3: https://huggingface.co/datasets/nielsr/funsd-layoutlmv3
- Scripts y registro de entrenamiento: carpeta `scripts/` y archivo `train_log.json` dentro del repositorio del modelo
