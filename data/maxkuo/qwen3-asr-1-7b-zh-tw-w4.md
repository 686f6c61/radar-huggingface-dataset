# Maxkuo/Qwen3-ASR-1.7B-zh-TW-W4

## Resumen

Qwen3-ASR-1.7B-zh-TW-W4 es una version cuantizada a 4 bits del modelo de reconocimiento automatico del habla Maxkuo/Qwen3-ASR-1.7B-zh-TW, un fine-tune de Qwen3-ASR-1.7B orientado a mandarin de Taiwan y a code-switching mandarin-ingles. Lo publica el usuario Maxkuo en Hugging Face y esta pensado especificamente para servirse con vLLM, que detecta la configuracion de cuantizacion directamente desde `config.json`.

La cuantizacion reduce el archivo de pesos de 4,7 GB a 2,8 GB. Segun el autor, la tasa de error media en mandarin de Taiwan, code-switching y reuniones es identica a la del modelo sin cuantizar (0,00 puntos de diferencia, IC 95% de -0,10 a +0,10), mientras que en ingles empeora 0,21 puntos (IC 95% de -0,01 a +0,42). El modelo tiene 1.700 millones de parametros nominales, soporta chino e ingles y se distribuye bajo licencia CC BY-SA 4.0.

Es relevante porque demuestra que una cuantizacion GPTQ mixta (4 bits con un 30% de grupos de capas mas sensibles mantenidos a 8 bits) permite desplegar ASR de calidad cercana a fp8 en GPU de gama consumer como una RTX 3060 Ti, liberando memoria de pesos para la cache KV.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR (decodificador de texto con proyecciones lineales cuantizadas; arquitectura base no detallada en la informacion disponible) |
| Parametros totales | 1,7 mil millones (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ 4 bits mixto (30% de grupos de capas a 8 bits), formato compressed-tensors |
| Idiomas soportados | zh (mandarin de Taiwan), en |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (compressed-tensors); existe version GGUF para transcribe.cpp |
| Tamano del repo | 10,8 GB (archivo de pesos de 2,8 GB) |
| Modelo base | Maxkuo/Qwen3-ASR-1.7B-zh-TW (revision 6098be8) |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del fine-tune Maxkuo/Qwen3-ASR-1.7B-zh-TW, que a su vez parte de Qwen3-ASR-1.7B. La cuantizacion se aplica a las proyecciones q/k/v/o y gate/up/down de las 28 capas del decodificador de texto, usando GPTQ en modo mixto: la mayoria de grupos de capas a 4 bits y un 30% de los grupos mas sensibles a 8 bits (34 de 112 grupos). Los pesos se almacenan en formato compressed-tensors, que vLLM interpreta automaticamente sin necesidad de pasar un flag de cuantizacion.

La revision actual (actualizada el 2026-12-15) se recuantizo desde la revision `6098be8` del modelo base, que corrige la invencion de frases sobre silencios, ruido de sala y toses. El autor indica que probo cinco recetas de cuantizacion y que esta fue la unica limpia en todas las grabaciones de prueba. No se detallan en la informacion disponible los datos de entrenamiento del fine-tune original (numero de tokens, composicion del dataset, uso de RLHF/DPO); se remite a la model card del modelo sin cuantizar.

## Capacidades

- Reconocimiento automatico del habla en mandarin de Taiwan y en ingles.
- Code-switching mandarin-ingles dentro de una misma locucion.
- Transcripcion de reuniones y grabaciones largas (evaluado en sesiones de reunion).
- Transcripcion de contenido parlamentario (Legislative Yuan IVOD) con sustituciones y eliminaciones.
- Transcripcion de clases universitarias (NTUML2021) y dominios diversos (GigaSpeechBench, 12 dominios).
- Manejo de silencios y ruido de sala sin generar texto espurio en la revision actual (0 de 153 silencios reales, 0 de 300 ruidos sinteticos, 3 de 100 toses).
- Servido en vLLM con kernel de 4 bits; no se documenta soporte de tool calling, agentes ni otras modalidades.

## Casos de uso

- Transcripcion de reuniones corporativas: el modelo esta evaluado especificamente en sesiones de reunion (CER medio de 23,55% en 4 sesiones) y maneja code-switching, lo que lo hace adecuado para equipos que mezclan mandarin e ingles en la misma conversacion.
- Subtitulado de contenido en mandarin de Taiwan: la tasa de error en Common Voice 19 zh-TW (3,23%) y en GigaSpeechBench (4,00%) lo situa como opcion para generar subtitulos de video y audio en variedad taiwanesa.
- Actas de sesiones parlamentarias o institucionales: el modelo esta evaluado en el corpus Legislative Yuan IVOD con sustituciones y eliminaciones (5,83%), un escenario realista de transcripcion de actas oficiales.
- Transcripcion de clases y conferencias: evaluado en NTUML2021 (5,50%) y en 12 dominios de GigaSpeechBench, util para generar apuntes automaticos de docencia universitaria.
- Despliegue en GPU consumer para prototipos: con 2,8 GB de pesos y 0,103 s por locucion en una RTX 3060 Ti via vLLM, es viable para demos y servicios de baja concurrencia en hardware asequible.
- Pipelines de ASR en produccion con vLLM: al detectarse la cuantizacion desde `config.json` y liberar memoria de pesos, el espacio ahorrado se destina a cache KV, lo que permite servir mas peticiones concurrentes en la misma GPU.
- Transcripcion de audio con ruido o silencios: la revision actual no inventa frases sobre silencios reales ni ruidos sinteticos, lo que reduce el riesgo de alucinaciones en grabaciones con pausas largas.

## Benchmarks y rendimiento

Tasas de error en porcentaje sobre los mismos conjuntos de prueba, servidor y puntuacion que la model card del modelo a precision completa. La precision de cada modelo aparece en la cabecera de la columna.

| Conjunto de prueba | Locuciones | TEA-ASR-1.1 (BF16) | Breeze-ASR-25 (BF16) | Qwen3-ASR-1.7B (fp8) | Qwen3-ASR-1.7B-zh-TW (fp8) | Este modelo (4-bit) |
|---|---|---|---|---|---|---|
| Common Voice 19 zh-TW test | 5.013 | 3,62 | 7,09 | 3,75 | 3,17 | 3,23 |
| NTUML2021 lectures | 2.000 | 6,42 | 8,66 | 8,87 | 5,46 | 5,50 |
| Legislative Yuan IVOD (sustituciones + eliminaciones) | 947 | 6,69 | 5,50 | 5,85 | 5,80 | 5,83 |
| ASCEND test (code-switching) | 439 | 9,57 | 17,17 | 10,13 | 8,44 | 8,34 |
| GigaSpeechBench Mandarin, 12 dominios | 5.222 | 4,97 | 10,72 | 3,93 | 3,94 | 4,00 |
| Reuniones, 4 sesiones, CER medio | no disponible | 30,29 | 30,80 | 23,63 | 23,51 | 23,55 |
| Frases en ingles, media de 3 conjuntos | 2.513 | 26,27 | 21,65 | 16,16 | 14,48 | 14,69 |

Frente a Qwen3-ASR-1.7B base, la media en mandarin de Taiwan, code-switching y reuniones mejora 1,44 puntos (IC 95% 1,24 a 1,65), igual que el fine-tune sin cuantizar, y el ingles mejora 1,46 puntos (IC 95% 0,73 a 2,31), frente a 1,67 del fine-tune sin cuantizar. Comparado locucion a locucion con el fine-tune sin cuantizar, la media de las tres tareas es 0,00 (IC 95% -0,10 a +0,10) y el ingles empeora 0,21 (IC 95% -0,01 a +0,42). No se observaron bucles de repeticion en ningun conjunto.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo de pesos ocupa 2,8 GB; a ello hay que sumar la cache KV y el resto de memoria del servidor vLLM (la fraccion preasignada de GPU es configurable).
- GPU probada: RTX 3060 Ti (Ampere), con kernel de 4 bits de vLLM. Otras generaciones de GPU no fueron probadas segun el autor.
- Cabe en GPU consumer: si, al menos en RTX 3060 Ti (8 GB de VRAM); el ahorro de 1,9 GB respecto a fp8 se destina a cache KV.
- Opciones de despliegue: vLLM (`vllm serve Maxkuo/Qwen3-ASR-1.7B-zh-TW-W4`, sin flag de cuantizacion, requiere una build de vLLM con soporte Qwen3-ASR). Existe version GGUF para transcribe.cpp.
- Latencia y throughput: una build mixta anterior (12 de 112 grupos a 8 bits; esta tiene 34) midio una mediana de 0,103 s por locucion en RTX 3060 Ti via vLLM (100 locuciones ASCEND de 3 a 10 s, una peticion a la vez, dos rondas intercaladas), frente a 0,121-0,123 s del modelo base en fp8. Esta build exacta no se volvio a medir. El throughput con muchas peticiones concurrentes no se midio.

## Comparativa con modelos similares

| Modelo | Parametros | Precision | Licencia | Common Voice 19 zh-TW | ASCEND (code-switching) | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-ASR-1.7B-zh-TW-W4 (este) | 1,7B | 4-bit mixto (GPTQ) | CC BY-SA 4.0 | 3,23 | 8,34 | Hugging Face, vLLM |
| Qwen3-ASR-1.7B-zh-TW | 1,7B | fp8 | no disponible | 3,17 | 8,44 | Hugging Face |
| Qwen3-ASR-1.7B | 1,7B | fp8 | no disponible | 3,75 | 10,13 | Hugging Face |
| TEA-ASR-1.1 | no disponible | BF16 | no disponible | 3,62 | 9,57 | no disponible |
| Breeze-ASR-25 | no disponible | BF16 | no disponible | 7,09 | 17,17 | no disponible |

## Limitaciones y advertencias

- La cuantizacion a 4 bits renuncia a una parte de la mejora del fine-tune en ingles (0,21 puntos peor que el modelo sin cuantizar).
- La cuantizacion puede reintroducir frases inventadas en ruido de sala limite; esta build es limpia en las grabaciones probadas (ver actualizacion del 2026-12-15), pero otras grabaciones podrian desencadenar el problema.
- El throughput con muchas peticiones concurrentes no se ha medido.
- El kernel de 4 bits solo se probo en GPU Ampere (RTX 3060 Ti); otras generaciones no se han validado.
- La licencia CC BY-SA 4.0 impone atribucion y compartir igual para obras derivadas; revisar implicaciones para uso comercial.
- El recuento de parametros no esta verificado; no se debe inferir tamano de pesos ni VRAM a partir de el.
- Los datos de entrenamiento, contexto y limitaciones del fine-tune original se remiten a la model card del modelo sin cuantizar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW-W4
- Modelo base (sin cuantizar): https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW
- Version GGUF para transcribe.cpp: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW-GGUF
- Todas las versiones del modelo: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW#which-version-to-use--選哪個版本
