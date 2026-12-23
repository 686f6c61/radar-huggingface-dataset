# keneth-arias/DeepSeek-V4.1-Flash-1214-Unbound-IQ1-GGUF-Basalt

## Resumen

DeepSeek-V4.1-Flash-1214-Unbound-IQ1-GGUF-Basalt es un empaquetado comunitario en formato Basalt (SSD-backed, multiparte) de una cuantizacion IQ1 extremadamente agresiva del modelo DeepSeek-V4.1-Flash-1214 en su variante "Unbound", un overlay comunitario que modifica el comportamiento de rechazo del modelo base. Lo publica el usuario keneth-arias, aunque la model card atribuye el empaquetado a yoshua994 y el overlay a nokeep.ai; el modelo base es deepseek-ai/DeepSeek-V4.1-Flash-1214 y la cuantizacion deriva de la release GGUF de Unsloth (UD-IQ1_S).

El pack ocupa 226,64 GiB en dos partes e incluye proyector de vision BF16 y un drafter DSpark Q8_0 para decodificacion especulativa. La arquitectura es un transformer Mixture-of-Experts con 40 capas, 384 expertos por capa y 6 expertos seleccionados por token, mas una tabla Engram en IQ4_NL de unos 103 GiB. El peso total declarado en metadatos del Hub es de 14.225.362.146 parametros. Su relevancia es practica: permite ejecutar un modelo MoE de gran tamano en dos GPU consumer de 16 GB con apoyo de SSD NVMe, a costa de una perdida de precision muy significativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (40 capas, 384 expertos por capa, 6 activos por token) con modulo de vision y tabla Engram |
| Parametros totales | 14.225.362.146 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 8.192 tokens en la configuracion de ejemplo de la model card (max-context 8192) |
| Tipos de cuantizacion | IQ1_S (base Unsloth UD-IQ1_S) con 94 tensores UD-IQ1_M; tabla Engram en IQ4_NL; proyector de vision BF16; drafter DSpark en Q8_0 con expertos MXFP4; algunas proyecciones en Q8_0 y sesgos en F32 |
| Idiomas soportados | no disponible |
| Licencia | mit-and-apache-2-0 (campo license: other en el Hub) |
| Formato de pesos | Basalt multiparte (.basalt) y GGUF standalone (mmproj y drafter) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture-of-Experts con 40 capas, 384 expertos enrutados por capa y 6 expertos seleccionados por token. El pool de expertos ocupa 107,31 GiB, y la tabla Engram en IQ4_NL anade aproximadamente 103 GiB. El pack incorpora un proyector de vision BF16 de 298 tensores y un drafter DSpark de tres etapas con 78 tensores (matrices Q8_0, expertos MXFP4, tensores BF16 y F32) para decodificacion especulativa.

La cuantizacion parte de la release UD-IQ1_S de Unsloth y sustituye 94 tensores por UD-IQ1_M (embedding de tokens, proyecciones de atencion seleccionadas y expertos compartidos), lo que anade unos 412 MiB. Sobre esa base se aplico el overlay "Unbound" en CUDA sobre los tensores originales de DeepSeek: cambiaron los 1.941 tensores objetivo y las 1.912 escalas acompanantes permanecieron identicas byte a byte. El GGUF codifica 27 salidas de atencion editadas y 29 proyecciones down compartidas como Q8_0, mantiene 29 sesgos de enrutamiento de texto en F32 y reemplaza 64 slices de expertos down en cada capa de la 10 a la 38. No se ha publicado informacion sobre el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional y razonamiento, con modo de pensamiento activable (etiquetas think) y nivel de esfuerzo de razonamiento configurable.
- Procesamiento de imagen y texto (pipeline image-text-to-text): reconocimiento de texto en imagenes verificado en las pruebas del autor.
- Generacion de codigo y aritmetica basica, con resultados mixtos en las pruebas locales (fallo en conteo de claves y aritmetica Python con thinking desactivado; acierto al reactivar razonamiento bajo).
- Decodificacion especulativa integrada mediante el drafter DSpark (54 de 60 tokens propuestos aceptados en la prueba de hardware).
- Soporte de tool calling y agentes: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Inferencia local de un MoE grande en hardware consumer: el pack permite servir un modelo de 14.000 millones de parametros declarados en dos RTX 5070 Ti de 16 GB con colocacion de expertos en SSD NVMe, util para experimentacion en estaciones de trabajo sin GPU de centro de datos.
- Evaluacion de cuantizaciones extremas (IQ1): sirve como banco de pruebas para medir el impacto de la cuantizacion a 1 bit sobre calidad, alucinacion y latencia en modelos MoE.
- Analisis de imagen con reconocimiento de texto: el proyector BF16 permite tareas de OCR y descripcion de imagenes en local, aunque la calidad depende de la perdida de precision del backbone.
- Investigacion sobre modificaciones de comportamiento (overlays): el pack aplica un overlay que altera el comportamiento de rechazo, por lo que es util para estudiar tecnicas de ajuste de politicas de seguridad en modelos abiertos, siempre en entornos controlados.
- Prototipado de pipelines conversacionales con contexto de 8.192 tokens: adecuado para pruebas de concepto de atencion al cliente o asistentes internos, no para produccion sin evaluacion previa.
- Benchmarking de decodificacion especulativa con DSpark: permite comparar throughput con y sin drafter en configuraciones de memoria limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo reporta pruebas funcionales locales:

| Prueba | Resultado |
|---|---|
| Comprobaciones funcionales locales (greedy, thinking off) | 9 de 11 correctas, incluido reconocimiento de texto en imagen |
| Reintento con razonamiento bajo de los 2 fallos | 2 de 2 correctas |
| Seis preguntas adicionales (thinking off) | 5 de 6 correctas (fallo en slice de string en Python) |
| Aceptacion de tokens del drafter DSpark | 54 de 60 propuestos |
| Error relativo L2 mediano de reconstruccion (94 tensores donantes) | 3,65 % para S y 1,73 % para M; M mejor en 94 de 94 posiciones |
| Proyeccion mediana del cambio desplegado sobre el nativo (1.856 ediciones enrutadas) | 0,937 |
| Coseno mediano | 0,120 |
| Residual relativo mediano | 8,11 |

No se midieron KLD, acuerdo top-1 ni ratio de perplejidad por falta de referencia BF16 emparejada, y no se realizo comparativa de velocidad controlada.

## Requisitos de hardware

- VRAM: el pack completo ocupa 226,64 GiB; la configuracion probada usa dos RTX 5070 Ti de 16 GB (32 GB de VRAM nominal combinada) con 59,37 GiB de RAM Linux y lectura directa desde NVMe. Con esa memoria, Basalt coloco 7.320 expertos (51,1 GiB) en SSD.
- GPU recomendadas: el autor probo RTX 5070 Ti a 300 W; no hay datos para A100, H100 ni RTX 4090.
- Cabe en GPU consumer solo con apoyo de SSD NVMe y RAM del sistema; se espera acceso continuo a SSD con 32 GB de VRAM y 64 GB de RAM.
- Opciones de despliegue: servidor Basalt (build especifico del commit 7b464b72 del repositorio jesdga95/basalt) con las dos partes .basalt en la misma carpeta; los GGUF standalone del raiz del repo son para uso separado y no son necesarios para servir el pack.
- Latencia y throughput: no disponibles; no se realizo comparativa de velocidad controlada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este pack (Unbound IQ1 Basalt) | 14.225.362.146 declarados | 8.192 en config de ejemplo | IQ1_S/IQ1_M + Engram IQ4_NL | mit-and-apache-2-0 | Hub, 732 descargas |
| Unsloth DeepSeek-V4.1-Flash-1214-GGUF | no disponible | no disponible | UD-IQ1_S y otras | no disponible | Hub (modelo base de esta cuantizacion) |
| nokeepai DeepSeek-V4.1-Flash-1214-Unbound | no disponible | no disponible | no disponible | no disponible | Hub (origen del overlay) |
| deepseek-ai DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | BF16 original | no disponible | Hub (modelo base oficial) |

## Limitaciones y advertencias

- La cuantizacion IQ1 introduce ruido considerable: coseno mediano de 0,120 y residual relativo mediano de 8,11 frente al cambio nativo en las ediciones enrutadas; el comportamiento puede diferir sustancialmente del overlay original.
- El overlay modifica el comportamiento de rechazo del modelo; el autor recomienda evaluarlo antes de exponerlo a usuarios.
- No existe referencia BF16 emparejada de 1214 Unbound, por lo que KLD, acuerdo top-1 y perplejidad no estan medidos.
- Las pruebas funcionales son de muestra muy pequena (11 + 6 preguntas) y no establecen calidad general; se observaron fallos en conteo de claves, aritmetica Python y slice de strings.
- Contexto limitado a 8.192 tokens en la configuracion probada.
- Idiomas soportados no disponibles.
- Licencia declarada como "other" con nombre mit-and-apache-2-0; conviene revisar el archivo LICENSE antes de uso comercial.
- Requiere acceso continuo a SSD NVMe y un build especifico de Basalt; el rendimiento depende del prompt y del hardware.
- No se ha verificado soporte de tool calling ni de agentes multi-paso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/keneth-arias/DeepSeek-V4.1-Flash-1214-Unbound-IQ1-GGUF-Basalt
- Repositorio del pack original (yoshua994): https://huggingface.co/yoshua994/DeepSeek-V4.1-Flash-1214-Unbound-IQ1-GGUF-Basalt
- Release GGUF de origen: https://huggingface.co/yoshua994/DeepSeek-V4.1-Flash-1214-Unbound-IQ1-GGUF
- Proyector de vision BF16: https://huggingface.co/yoshua994/DeepSeek-V4.1-Flash-1214-Unbound-IQ1-GGUF-Basalt/blob/main/mmproj-BF16.gguf
- Drafter DSpark Q8_0: https://huggingface.co/yoshua994/DeepSeek-V4.1-Flash-1214-Unbound-IQ1-GGUF-Basalt/blob/main/dspark-DeepSeek-V4.1-Flash-1214-Q8_0.gguf
- Politica de tensores: https://huggingface.co/yoshua994/DeepSeek-V4.1-Flash-1214-Unbound-IQ1-GGUF-Basalt/blob/main/tensor-policy.csv
- Registro de build: https://huggingface.co/yoshua994/DeepSeek-V4.1-Flash-1214-Unbound-IQ1-GGUF-Basalt/blob/main/build.json
- Informe de validacion: https://huggingface.co/yoshua994/DeepSeek-V4.1-Flash-1214-Unbound-IQ1-GGUF-Basalt/blob/main/validation.json
- Build de Basalt: https://github.com/jesdga95/basalt/tree/7b464b7274e017b09860ffa774bef4b0ef018c71
- nokeep: https://nokeep.ai
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Variante Unbound de nokeepai: https://huggingface.co/nokeepai/DeepSeek-V4.1-Flash-1214-Unbound
- GGUF de Unsloth: https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1214-GGUF
