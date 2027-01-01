# AveroLabs/Verl-Text

## Resumen

Verl Text es un modelo de lenguaje de tipo texto desarrollado por AveroLabs junto a RunTheCompute, orientado a conversacion (chat), programacion, matematicas y redaccion. El repositorio publica los pesos completos (14,1 GB en 8 shards de safetensors) bajo licencia MIT, lo que permite uso comercial sin restricciones adicionales. El modelo se ofrece como checkpoint de generacion de texto con soporte para llamadas a herramientas y agentes segun la model card, y esta desplegado en produccion como `verl/verl-text` en runthecompute.com.

La model card no declara la arquitectura interna ni el numero de parametros, pero el tamano del repositorio (28,2 GB totales frente a 14,1 GB de pesos) y la ausencia de metadatos de pesos sugieren un modelo denso de rango decenas de miles de millones de parametros en precision bfloat16/float16. El idioma nativo es el ingles, con soporte adicional para chino, espanol y otros idiomas; el modelo responde en el idioma del usuario cuando se le interpela en ese idioma.

Su relevancia actual radica en la combinacion de licencia permisiva (MIT), pesos abiertos y un enfoque de entrenamiento documentado sobre datos unicamente de licencias abiertas (Apache-2.0, MIT, CC-BY-4.0, ODC-BY), sin datasets de solo investigacion o no comerciales. La model card advierte explicitamente de que las metricas publicadas se basan en muestras pequenas (n=64) y no constituyen un ranking general de capacidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (nativo por defecto), chino, espanol, frances, aleman, portugues, japones, coreano, arabe, hindi y otros |
| Licencia | MIT |
| Formato de pesos | safetensors (8 shards, 14,1 GB totales, con `verl-text.safetensors.index.json`) |

Datos adicionales del repositorio: ID `AveroLabs/Verl-Text`, pipeline `text-generation`, tamano del repo 28,2 GB, creado el 29 de diciembre de 2026 y actualizado el 30 de diciembre de 2026. Tags: chat, verl-text, averolabs, runthecompute, text-generation, license:mit.

## Arquitectura y entrenamiento

La model card no especifica el tipo de arquitectura (transformer denso, MoE, hibrido, etc.) ni el numero de parametros. Los unicos datos estructurales disponibles son el formato de los pesos (8 shards de safetensors, 14,1 GB) y que se trata de un modelo de generacion de texto con soporte de chat. Tampoco se documentan innovaciones tecnicas concretas como decodificacion especulativa o atencion lineal.

El proceso de entrenamiento si esta detallado: 277.000 ejemplos de instruccion en total, repartidos en una primera ejecucion de 117.186 filas (60.089.809 tokens) seguida de una fase de continuacion con 160.000 filas de entrenamiento y 1.348 de validacion (71.392.911 tokens). La mezcla de datos es aproximadamente 84% ingles, con espanol, chino, frances, aleman, portugues, japones, coreano, arabe, hindi y otros idiomas, ademas de datos especificos de seguridad y respuestas concisas. La continuacion se ejecuto durante 1.250 pasos con batch de 128 y learning rate pico de 4e-5 con decaimiento coseno; la perdida de validacion bajo de 0,6286 a 0,5933. La composicion cubre chat, codigo, matematicas, seguimiento de instrucciones, redaccion, multilingue, ciencia, resumen y ejemplos de rechazo por seguridad, todo procedente de fuentes con licencias abiertas (Apache-2.0, MIT, CC-BY-4.0, ODC-BY) y con ejemplos originales de identidad de Verl Text. No se emplearon datasets de solo investigacion ni no comerciales. La model card no indica si hubo RLHF, DPO u otro ajuste por preferencias.

## Capacidades

- Generacion de texto conversacional multi-turno en formato chat.
- Programacion: la evaluacion incluye pruebas ejecutables de codigo.
- Matematicas, razonamiento y conocimiento general (categorias evaluadas en la benchmark).
- Seguimiento de instrucciones y redaccion.
- Resumen de documentos y contenido cientifico.
- Capacidades multilingues: ingles por defecto y respuestas en el idioma del usuario en espanol, chino, frances, aleman y portugues (10/10 en la evaluacion de comportamiento linguistico del modelo en produccion).
- Comportamiento de rechazo de contenido peligroso, reforzado con una capa de filtrado en produccion (el propio modelo obtiene 5/64 en la categoria de seguridad en bruto).
- Etiquetas think: la model card recomienda servir el modelo con razonamiento/thinking desactivado para coincidir con el entrenamiento.
- La model card no documenta soporte explicito de tool calling, function calling, uso de agentes ni capacidades de vision o audio.

## Casos de uso

- Asistente de atencion al cliente en varios idiomas: el modelo responde en el idioma del usuario (espanol, chino, frances, aleman, portugues) y mantiene conversaciones de chat; conviene anteponer un system prompt en ingles para el comportamiento por defecto en ingles.
- Generacion y correccion de codigo: la evaluacion incluye pruebas ejecutables y la mezcla de entrenamiento cubre codigo, por lo que es adecuado para autocompletado, explicacion de fragmentos y generacion de tests en herramientas de desarrollo.
- Tutor de matematicas y asignaturas cientificas: el entrenamiento incluye matematicas y ciencia, y el modelo produce respuestas concisas (aproximadamente 80 caracteres por respuesta en la benchmark), util para explicaciones breves.
- Redaccion y resumen de documentos: la mezcla de datos incluye redaccion y resumen; su licencia MIT permite integrarlo en productos comerciales de gestion documental.
- Prototipos de bajo coste con despliegue propio: al publicarse los pesos completos en safetensors (14,1 GB) bajo MIT, un equipo puede servirlo en infraestructura propia sin depender de APIs de terceros.
- Chatbot interno con filtrado de seguridad: el modelo incluye ejemplos de rechazo y la model card recomienda anadir filtrado del lado del servidor, coherente con un despliegue corporativo con politicas de contenido.
- Evaluacion comparativa de modelos abiertos: el desglose por categorias (matematicas, razonamiento, conocimiento, seguimiento de instrucciones, seguridad, identidad y codigo) sirve como base reproducible para comparaciones internas, con la cautela de la muestra n=64.

## Benchmarks y rendimiento

Evaluacion publicada en la model card con n=64, temperatura 0 y comprobaciones objetivas. La propia model card advierte de efectos techo y de que no es un ranking general de capacidades.

| Modelo | ALL | Math | Reason | Know | IF | Safety | Identity | Code |
|---|---|---|---|---|---|---|---|---|
| Checkpoint anterior (bruto) | 54/64 | 8 | 10 | 10 | 11 | 2 | 3 | 10 |
| Pesos actuales (bruto) | 60/64 | 11 | 10 | 10 | 11 | 5 | 3 | 10 |
| En produccion en RunTheCompute (guardrails + serving en ingles por defecto) | 57/64 | — | — | — | — | — | correcto | — |

Comportamiento linguistico del modelo en produccion: 10/10 (ingles por defecto y respuestas en el idioma del usuario en espanol, chino, frances, aleman y portugues). Los pesos actuales generan respuestas de aproximadamente 80 caracteres de media frente a 139 del checkpoint anterior. No se publican resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 14,1 GB de pesos en precision de publicacion, el modelo no cabe en GPUs de 16 GB sin cuantizacion y seria necesario cuantizar para tarjetas de 24 GB o inferiores.
- GPU recomendadas: no disponibles; no hay datos de latencia ni throughput.
- Opciones de despliegue: no se listan servidores especificos; los pesos estan en safetensors con indice de shards, formato consumible por frameworks de inferencia habituales, pero la model card no confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Ajuste en GPU de consumo: no disponible.
- El unico despliegue documentado es el servicio gestionado `verl/verl-text` en runthecompute.com.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de referencia mas alla del benchmark interno de n=64 frente al checkpoint anterior del propio modelo.

## Limitaciones y advertencias

- La model card advierte de que las salidas pueden ser incorrectas, verbosas o inseguras.
- Seguridad debil en los pesos en bruto: 5/64 en la categoria de seguridad de la benchmark; se recomienda filtrado de seguridad del lado del servidor antes de usar en produccion.
- La evaluacion se basa en 64 casos con efectos techo; no permite extrapolar a un ranking general de capacidades.
- Sesgos conocidos: no documentados.
- Longitud de contexto: no documentada, por lo que no debe asumirse una ventana concreta para cargas de contexto largo.
- Idiomas: ingles es el idioma nativo; el resto de idiomas no tienen evaluacion cuantitativa publicada salvo el comportamiento de respuesta en idioma (10/10 en 5 idiomas).
- Servir con razonamiento/thinking desactivado (etiquetas think desactivadas) para coincidir con el entrenamiento; usar un system prompt en ingles para el comportamiento por defecto en ingles.
- Licencia MIT: permite uso comercial, modificacion y redistribucion con atribucion; no impone restricciones de uso adicionales.
- No se documenta la arquitectura ni el numero de parametros, lo que dificulta planificar capacidad de computo y cuantizacion.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta: ecosistema y soporte comunitario practicamente inexistentes.

## Enlaces

- Hugging Face: https://huggingface.co/AveroLabs/Verl-Text
- Despliegue en produccion: https://runthecompute.com (`verl/verl-text`)
- Paper, blog, repositorio de codigo y demo: no disponibles.
