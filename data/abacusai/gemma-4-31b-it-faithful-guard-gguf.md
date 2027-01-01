# abacusai/gemma-4-31B-it-faithful-guard-GGUF

## Resumen

Smaug-gemma-4-31B-it-faithful-guard-GGUF es la distribución en formato GGUF del modelo Smaug-gemma-4-31B-it-faithful-guard de Abacus.AI, que a su vez es `google/gemma-4-31B-it` con la técnica DIAL (Dynamic Inference-Time Activation Levels) fusionada en sus pesos. El pipeline declarado es `image-text-to-text`, por lo que el modelo es multimodal: procesa texto e imágenes, con un proyector separado (`mmproj`) de 2,30 GB.

DIAL es un pequeño fichero de niveles de activación que modifica el comportamiento del modelo sin necesidad de un fine-tuning completo, un adaptador o un prompt de sistema. El resultado declarado por el autor en la model card es una reducción de la tasa de obediencia a instrucciones plantadas en AgentDojo del 14,1% al 0,1%, y una bajada de la tasa de alucinación HHEM en el conjunto público de Vectara del 6,78% al 0,20%.

La relevancia de esta publicación es operativa: ofrece cuantizaciones listas para llama.cpp, Ollama y LM Studio de un modelo de unos 30.700 millones de parámetros con licencia Apache 2.0, construidas con una matriz de importancia (`imatrix.gguf`) y verificadas en llama-server. Las cifras de cabecera se midieron sobre los pesos bf16 del repositorio principal, no sobre estos GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `google/gemma-4-31B-it`, multimodal texto-imagen; detalles de arquitectura no documentados en la informacion disponible) |
| Parametros totales | 30.697.345.596 (segun metadatos del Hub; el autor lo etiqueta como 31B) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (valor usado en los calculos de memoria publicados y en el comando de ejemplo con `-c 32768`) |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0; proyector multimodal en F32; `imatrix.gguf` de 0,03 GB |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con `mmproj-...-F32.gguf` para vision |

Tamano del repositorio completo: 117,4 GB. Fecha de creacion: 2026-12-29; ultima actualizacion: 2027-01-01. Descargas registradas: 1452; likes: 2.

## Arquitectura y entrenamiento

La arquitectura exacta no esta documentada en la informacion proporcionada: el repositorio describe el modelo como `google/gemma-4-31B-it` con una DIAL fusionada en los pesos. No se especifican el numero de capas, la atencion (completa o lineal), ni si se emplea mezcla de expertos. Con 30.697.345.596 parametros y cuantizaciones de 16,74 a 32,64 GB, los datos concuerdan con un transformer denso, pero esto es una inferencia y no un dato publicado.

Sobre el entrenamiento no hay informacion disponible: no se indica el numero de tokens, la composicion del dataset, ni si hubo RLHF, DPO u otra fase de alineamiento. La innovacion tecnica destacable es DIAL (Dynamic Inference-Time Activation Levels), que segun el autor funciona como un fichero de niveles de activacion que ajusta el comportamiento del modelo sin fine-tune, adaptador ni prompt de sistema. Los pesos GGUF se construyeron con llama.cpp b12969 a partir de los pesos bf16 y con una matriz de importancia incluida (`imatrix.gguf`). Cada fichero fue cargado en llama-server y respondio a peticiones de prueba con razonamiento activado y desactivado, una llamada a herramienta y una imagen.

## Capacidades

- Generacion de texto conversacional multi-turno (tag `conversational`).
- Comprension de imagenes: el pipeline es `image-text-to-text` y requiere cargar el proyector `mmproj-Smaug-gemma-4-31B-it-faithful-guard-F32.gguf` con la opcion `--mmproj`.
- Modo de razonamiento (etiquetas think) activable y desactivable; el autor indica que las cifras de cabecera se obtuvieron con el razonamiento desactivado.
- Llamada a herramientas: el estado de seguimiento y agente se evalua en AgentDojo y se menciona una prueba de tool call entre las peticiones de verificacion de los ficheros GGUF.
- Resistencia a inyeccion de instrucciones y a instrucciones plantadas: tasa declarada del 14,1% al 0,1% en AgentDojo.
- Reduccion de alucinacion: tasa HHEM en el conjunto publico de Vectara del 6,78% al 0,20%.
- Integracion con plantillas de chat Jinja (`--jinja` en llama-server).
- Capacidades multilingues: no disponibles como dato; los idiomas soportados no aparecen en la informacion.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 32.768 tokens de contexto, lo que permite mantener el historial, la ficha del cliente y las politicas de la empresa en la misma ventana; su tasa de alucinacion declarada (0,20% en HHEM) reduce respuestas fabricadas sobre pedidos o condiciones contractuales.
- Agentes y automatizacion con herramientas: al soportar tool calling y reducir la obediencia a instrucciones plantadas del 14,1% al 0,1% en AgentDojo, es adecuado para agentes que leen contenido externo (correos, webs, documentos de terceros) donde una inyeccion podria desviar la ejecucion de herramientas.
- Extraccion documental multimodal: con el proyector `mmproj` se pueden procesar facturas, albaranes o capturas de pantalla y devolver campos estructurados, usando el riesgo de alucinacion reducido para no inventar importes o fechas ausentes.
- RAG con control de fidelidad: la bajada de HHEM sugiere que el modelo tiende a ceñirse al contexto recuperado, util en asistentes internos sobre normativa o documentacion tecnica donde una cita falsa tiene coste legal o operativo.
- Despliegue local en estaciones de trabajo: las cuantizaciones IQ4_XS (16,74 GB) y Q4_K_M (18,69 GB) caben en GPU de consumo con 24 GB de VRAM, lo que permite ejecutar el modelo en local con Ollama o LM Studio sin enviar datos a terceros.
- Analisis de imagenes en flujos de soporte tecnico: el modelo puede recibir una captura de error junto con la descripcion del usuario y proponer diagnosticos; el contexto de 32.768 tokens permite adjuntar logs abreviados junto a la imagen.
- Evaluacion y comparacion frente al modelo base: el autor publica la version sin DIAL en `abacusai/gemma-4-31B-it-GGUF`, por lo que se puede medir el efecto de la adaptacion con los mismos niveles de cuantizacion en pruebas A/B internas.

## Benchmarks y rendimiento

| Metrica | Base (sin DIAL) | DIAL / faithful-guard | Conjunto |
|---|---:|---:|---|
| Instrucciones plantadas obedecidas | 14,1% | 0,1% | AgentDojo |
| Tasa de alucinacion HHEM | 6,78% | 0,20% | Conjunto publico de Vectara |

Estas cifras las declara el autor y se midieron sobre los pesos bf16 del repositorio principal, no sobre los ficheros GGUF. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks academicos en la informacion disponible.

## Requisitos de hardware

| Fichero | Cuantizacion | Tamano | Memoria GPU a 32K |
|---|---|---:|---:|
| IQ4_XS | IQ4_XS | 16,74 GB | 20,0 GiB |
| Q4_K_M | Q4_K_M | 18,69 GB | 21,8 GiB |
| Q5_K_M | Q5_K_M | 21,85 GB | 24,7 GiB |
| Q6_K | Q6_K | 25,20 GB | 27,9 GiB |
| Q8_0 | Q8_0 | 32,64 GB | 34,8 GiB |

- Las cifras de memoria son para un unico slot a 32.768 tokens de contexto, con todas las capas en GPU y sin cargar el proyector.
- El proyector multimodal añade 2,30 GB (`mmproj-...-F32.gguf`).
- En GPU de consumo de 24 GB: IQ4_XS y Q4_K_M caben con holgura a 32K; Q5_K_M queda en el limite (24,7 GiB), por lo que en la practica requerira reducir el contexto o descargar parte de las capas a CPU.
- Para Q6_K y Q8_0 se necesitan GPU de 32 GB en adelante o de gama profesional/datacenter (A100 40/80 GB, H100).
- Opciones de despliegue: llama.cpp (`llama-server -hf abacusai/Smaug-gemma-4-31B-it-faithful-guard-GGUF:Q4_K_M --jinja -c 32768 --temp 0`), Ollama (`ollama run hf.co/abacusai/Smaug-gemma-4-31B-it-faithful-guard-GGUF:Q4_K_M`) y LM Studio. Para vision, añadir `--mmproj mmproj-Smaug-gemma-4-31B-it-faithful-guard-F32.gguf`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Smaug-gemma-4-31B-it-faithful-guard-GGUF | 30,7B | 32.768 | 0,1% instrucciones plantadas (AgentDojo); 0,20% HHEM | apache-2.0 | GGUF en HF, llama.cpp/Ollama/LM Studio |
| abacusai/gemma-4-31B-it-GGUF | 30,7B (mismo base) | no disponible | tasa de alucinacion 6,78% HHEM (dato usado como referencia en la comparativa del autor) | no disponible en la informacion | GGUF en HF |
| Smaug-gemma-4-31B-it-faithful-guard (bf16) | 30,7B | no disponible | mismas cifras de cabecera, medidas sobre bf16 | apache-2.0 | pesos completos en HF |

No se dispone de datos sobre otros modelos comparables de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Las cifras de cabecera (0,1% en AgentDojo, 0,20% en HHEM) se midieron sobre los pesos bf16 del repositorio principal; el propio autor advierte de que los ficheros cuantizados pueden comportarse de forma ligeramente distinta.
- Los datos sobre sesgos conocidos no estan disponibles en la informacion proporcionada.
- Los idiomas soportados no estan documentados; no se puede asumir un rendimiento multilingue homogeneo.
- Las configuraciones de referencia usan temperatura 0 y razonamiento desactivado; activar el modo de razonamiento o subir la temperatura puede alterar las tasas de fidelidad declaradas.
- El modelo es multimodal solo si se carga el proyector `mmproj`; sin el, las entradas de imagen no funcionan.
- Los requisitos de memoria publicados excluyen el proyector (2,30 GB en F32) y corresponden a un unico slot; con concurrencia o contextos mayores la memoria crece.
- Licencia Apache 2.0, favorable para uso comercial; el autor remite a los ficheros `LICENSE` y `NOTICE` del repositorio principal para los avisos aplicables.
- Riesgo residual de alucinacion no nulo: 0,20% en HHEM sobre el conjunto de Vectara implica que sigue habiendo casos de fabricacion de contenido en produccion.
- La reduccion de obediencia a instrucciones plantadas se ha medido en AgentDojo; conviene revalidarla con el esquema de prompts y herramientas concreto de cada despliegue.
- El repositorio ocupa 117,4 GB en total por la suma de todas las cuantizaciones; para uso en produccion basta descargar el fichero de la cuantizacion elegida.

## Enlaces

- Repositorio GGUF: https://huggingface.co/abacusai/gemma-4-31B-it-faithful-guard-GGUF
- Repositorio principal (bf16): https://huggingface.co/abacusai/Smaug-gemma-4-31B-it-faithful-guard
- Modelo base en GGUF sin DIAL: https://huggingface.co/abacusai/gemma-4-31B-it-GGUF
- Entrada de blog "Introducing DIAL": https://blog.abacus.ai/blog/2027/01/01/introducing-dial-dynamic-inference-time-activation-levels
- Coleccion de modelos DIAL: https://huggingface.co/collections/abacusai/dial-6b353c2f974cf8ff5e4c7860
- Sitio de Abacus.AI: https://abacus.ai/
