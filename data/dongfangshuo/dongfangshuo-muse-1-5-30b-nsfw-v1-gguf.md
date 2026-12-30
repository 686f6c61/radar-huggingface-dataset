# dongfangshuo/Dongfangshuo-Muse-1.5-30B-NSFW-v1-GGUF

## Resumen

Dongfangshuo-Muse-1.5-30B-NSFW-v1-GGUF es la distribucion cuantizada en formato GGUF y Basalt NVFP4 del modelo Dongfangshuo-Muse-1.5-30B-NSFW-v1, un modelo denso de 30B (27,85B parametros en los metadatos del Hub) derivado de la base Muse-Glimmer-1.5-30B y afinado especificamente para escritura creativa y roleplay en chino con contenido para adultos. Lo publica el usuario dongfangshuo en Hugging Face bajo licencia Apache 2.0.

El modelo resuelve un nicho concreto: la generacion de narrativa de ficcion en chino sin las restricciones tipicas de los modelos alineados, manteniendo ademas capacidad multimodal de entrada (pipeline image-text-to-text) gracias al proyector visual `mmproj`. Su relevancia practica reside en que permite ejecutar un modelo de 27,85B parametros en GPUs de consumo de 16 a 24 GB mediante cuantizaciones Q3_K_M a Q8_0, con un cache KV muy reducido (alrededor de 0,95 GiB para 128K en q8_0) y una longitud de contexto operativa recomendada de 64K a 128K, con un maximo declarado de 384K.

El repositorio incluye ademas una variante Basalt NVFP4 de 18,0 GiB con DFlash-2, restringida a GPUs RTX 50 (Blackwell) con CUDA 13 y sin soporte de descarga a CPU. El modelo solo esta afinado para estilo literario en chino; segun el autor, las idiomas soportados son chino y ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (image-text-to-text); arquitectura derivada de Muse-Glimmer-1.5-30B, tipo exacto no disponible |
| Parametros totales | 27.854.794.240 (27,85B) segun metadatos del Hub; etiquetado comercialmente como 30B |
| Parametros activos | No aplica (arquitectura densa, no MoE) |
| Longitud de contexto | Recomendado 64K a 128K; maximo declarado 384K |
| Tipos de cuantizacion | GGUF: Q3_K_M, IQ4_XS, Q4_K_M, Q4_K_L, Q5_K_L, Q6_K_L, Q8_0; proyector visual mmproj BF16/F16; Basalt NVFP4 (.basalt) con DFlash-2; matriz imatrix incluida |
| Idiomas soportados | chino (zh) e ingles (en); el ajuste fino solo se aplica al estilo chino |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), Basalt NVFP4; BF16 y LoRA en el repositorio principal |
| Pipeline | image-text-to-text |
| Libreria | basalt |
| Repositorio | 164,6 GB totales; modelo base dongfangshuo/Dongfangshuo-Muse-1.5-30B-NSFW-v1 |

## Arquitectura y entrenamiento

La ficha disponible no detalla la arquitectura interna del modelo base Muse-Glimmer-1.5-30B (si usa atencion estandar, atencion lineal o alguna hibridacion). Lo que si consta es que se trata de un modelo denso de 27,85B parametros con codificador visual acoplado, ya que el repositorio distribuye un proyector `mmproj` de 3,59 GiB en BF16 (y F16) necesario para el procesamiento de imagenes. El modelo base es una arquitectura de tipo "Muse-Glimmer" (etiqueta `muse-glimmer`), y la variante publicada en este repositorio es un ajuste fino ("NSFW") orientado a narrativa en chino, aparentemente con capacidad de modo de razonamiento configurable mediante `reasoning_effort` y presupuesto de cadena de pensamiento (CoT).

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se documenta un metodo de decodificacion especulativa mas alla del paquete DFlash-2 incluido en la variante Basalt. La cuantizacion GGUF se ha generado con matriz de importancia (imatrix), lo que sugiere un proceso de calibracion estandar de llama.cpp.

## Capacidades

- Generacion de texto en chino con estilo literario; el autor la presenta como orientada a novela y ficcion creativa en chino.
- Roleplay conversacional multi-turno, incluido "跑团" (partidas de rol de mesa) con soporte de tapices HTML en la interfaz.
- Entrada multimodal: procesamiento de imagenes mediante el proyector mmproj (pipeline image-text-to-text), util para "看图" en conversacion.
- Modo de razonamiento con niveles configurables (`reasoning_effort`: high, medium; el autor desaconseja low y xhigh); emplea etiquetas think en la salida.
- Escritura guiada por esquema: el autor documenta un flujo de trabajo por capitulos con esquema previo y reanudacion en dos rondas para textos de mas de 10.000 caracteres.
- Idiomas: chino como idioma principal de trabajo; ingles presente en la parte de razonamiento (el autor senala que el proceso de pensamiento sigue siendo mayoritariamente en ingles).
- No se documenta soporte de tool calling, function calling ni uso como agente en la informacion disponible.

## Casos de uso

- Escritura de novela por capitulos en chino: el modelo produce prosa literaria con coherencia de estilo; se le indica un esquema de capitulo y se genera en rondas de 4.000 a 6.000 caracteres para mantener la calidad.
- Partidas de rol (跑团) con estados persistentes: con `max_tokens` de 8.192 y plugins de plegado regex de "pisos" antiguos, el modelo gestiona las narraciones y responde a acciones del jugador con memoria de turnos recientes.
- Continuacion y reescritura de ficcion: con 64K a 128K de contexto (y KV en q8_0 de 0,95 GiB) el modelo mantiene arcos argumentales largos y personajes consistentes.
- Asistencia de escritura con entrada de imagen: el proyector mmproj permite comentar o describir imagenes como punto de partida de una escena narrativa.
- Generacion de contenido creativo privado en local: la cuantizacion Q4_K_M cabe en 24 GB de VRAM en una RTX 3090 o 4090, lo que permite ejecutar el modelo en un equipo personal sin enviar prompts a servicios en la nube.
- Evaluacion de modelos no alineados por parte de investigadores: el repositorio ofrece cuantizaciones completas de 3 a 8 bits para estudiar comportamiento, seguridad y sesgos de un modelo afinado fuera de los circuitos de alineacion estandar.
- Prototipado rapido con llama.cpp en GPUs de 16 GB: Q3_K_M (12,7 GiB) o IQ4_XS (14,2 GiB) permiten cargar 128K de contexto en una GPU consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor incluye solo una afirmacion cualitativa ("el mejor modelo de novela NSFW en chino actualmente, mejor que 27b, flash next y 35b"), sin cifras ni metodologia.

Datos de rendimiento de inferencia reportados por el autor (no son benchmarks academicos):

| Escenario | Cuantizacion | Hardware | Tokens por segundo |
|---|---|---|---|
| Descarga parcial en RAM | Q4_K_M | 8 GB VRAM + 32 GB RAM | 3 a 6 tok/s |
| GPU 16 GB | Q3_K_M | 16 GB VRAM | 24 a 28 tok/s |
| GPU 16 GB | IQ4_XS | 16 GB VRAM | 21 a 25 tok/s |
| Basalt NVFP4 | .basalt | RTX 5090 32 GB | 150 a 274 tok/s |

## Requisitos de hardware

- VRAM estimada para inferencia: 12,7 GiB (Q3_K_M), 14,2 GiB (IQ4_XS), 15,8 GiB (Q4_K_M), 16,7 GiB (Q4_K_L), 19,2 GiB (Q5_K_L), 21,9 GiB (Q6_K_L), 27,6 GiB (Q8_0). El proyector mmproj ocupa 3,59 GiB adicionales (BF16).
- Cache KV: muy reducido segun el autor, aproximadamente 0,95 GiB para 128K con KV en q8_0.
- GPU recomendadas: 24 GB (RTX 3090, RTX 4090) con Q4_K_M o Q4_K_L; 32 GB (RTX 5090) con Q5_K_L, Q6_K_L o Basalt NVFP4.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB con Q3_K_M o IQ4_XS, y en tarjetas de 24 GB con cuantizaciones de 4 bits con margen.
- Opciones de despliegue: llama.cpp (recomendado, con `llama-server`, `-ngl 99 -c 131072 -fa on -ctk q8_0 -ctv q8_0 --jinja`); Basalt/DFlash-2 para RTX 50 con CUDA 13 y sin descarga en CPU; el repositorio principal BF16 admite Transformers y vLLM, aunque no se documenta aqui.
- Latencia y throughput estimados: 21 a 28 tok/s en GPU de 16 GB con cuantizacion de 3 a 4 bits; 3 a 6 tok/s con descarga a RAM en GPU de 8 GB; 150 a 274 tok/s con Basalt en RTX 5090.
- Nota sobre el proyector visual: en tarjetas de 24 GB el autor recomienda anadir `--no-mmproj-offload` al usar mmproj y no dejar el proyector en VRAM.

## Comparativa con modelos similares

No se dispone de datos detallados de los modelos que el autor menciona como competidores (27B, "flash next" y 35B), por lo que la comparativa solo incluye lo que consta en la informacion suministrada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Dongfangshuo-Muse-1.5-30B-NSFW-v1-GGUF | 27,85B (denso) | 64K a 128K recomendado, 384K maximo declarado | Apache 2.0 | Repo publico en Hugging Face | GGUF de 3 a 8 bits, mmproj BF16 y Basalt NVFP4 |
| Dongfangshuo-Muse-1.5-30B-NSFW-v1 (base) | 27,85B | No disponible | Apache 2.0 | Repo publico en Hugging Face | BF16 (55,5 GiB) y LoRA; Transformers/vLLM |
| Modelos 27B / flash next / 35B mencionados por el autor | No disponible | No disponible | No disponible | No disponible | Solo se cita que el modelo actual produce mejor prosa; sin datos verificables |

## Limitaciones y advertencias

- Contenido para adultos: el modelo esta etiquetado como `not-for-all-audiences` y afinado para NSFW; no es apto para productos o entornos generalistas sin filtrado adicional.
- Ajuste fino limitado al chino: aunque los metadatos declaran zh y en, el autor advierte que solo el estilo de escritura chino ha sido ajustado, y recomienda anadir una instruccion explicita para forzar chino simplificado y evitar caracteres tradicionales puntuales.
- Sensibilidad a los parametros: con temperatura <= 0,80 reaparece la repeticion segun el autor; `min_p` debe quedar en 0 y no se debe usar `repetition_penalty` de 1,00. Con `max_tokens` <= 2048 o niveles `reasoning_effort` de low/xhigh el autor reporta "bucles infinitos, frases fragmentadas y perdida de calidad".
- Riesgo de alucinacion: no se documentan metricas de factibilidad ni de fiabilidad; el modo de escritura libre de un modelo no alineado aumenta la probabilidad de afirmaciones sin respaldo.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion, pero la licencia no exime del cumplimiento de normativa sobre contenido y pornografia en el pais de despliegue; revisese el marco legal aplicable.
- Rendimiento en descarga a RAM poco util: por debajo de 6 tok/s en 8 GB + 32 GB, no adecuado para produccion interactiva.
- Basalt NVFP4 no es portable: solo funciona en RTX 50 (Blackwell) con CUDA 13 y no admite CPU offload; en 3090, 4090 o 5080 de 16 GB hay que usar GGUF.
- En tarjetas de 16 GB el proyector visual compite por VRAM: con mmproj la combinacion Q4_K_M deja margen muy estrecho, por lo que hay que bajar a IQ4_XS o Q3_K_M.
- No se documenta soporte de function calling ni de integracion como agente, lo que limita su uso fuera de la generacion de texto y el chat multimodal.
- Proceso de pensamiento en ingles: el autor senala que la cadena de razonamiento sigue apareciendo en ingles aunque el texto final sea en chino.

## Enlaces

- Pagina del modelo en Hugging Face: https://huggingface.co/dongfangshuo/Dongfangshuo-Muse-1.5-30B-NSFW-v1-GGUF
- Repositorio principal (BF16 y LoRA): https://huggingface.co/dongfangshuo/Dongfangshuo-Muse-1.5-30B-NSFW-v1
- Carpeta de cuantizaciones Basalt NVFP4: https://huggingface.co/dongfangshuo/Dongfangshuo-Muse-1.5-30B-NSFW-v1-GGUF/tree/main/basalt
- Archivo Q4_K_M recomendado: https://huggingface.co/dongfangshuo/Dongfangshuo-Muse-1.5-30B-NSFW-v1-GGUF/blob/main/Dongfangshuo-Muse-1.5-30B-NSFW-v1-Q4_K_M.gguf
- Proyector visual mmproj BF16: https://huggingface.co/dongfangshuo/Dongfangshuo-Muse-1.5-30B-NSFW-v1-GGUF/blob/main/mmproj-Dongfangshuo-Muse-1.5-30B-NSFW-v1-BF16.gguf
- Matriz imatrix: https://huggingface.co/dongfangshuo/Dongfangshuo-Muse-1.5-30B-NSFW-v1-GGUF/blob/main/Dongfangshuo-Muse-1.5-30B-NSFW-v1-imatrix.gguf
- Papers, blogs, repositorios independientes o demos: no disponible en la informacion proporcionada.
