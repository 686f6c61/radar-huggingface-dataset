# mlboydaisuke/MathSupra-85M-SFT-LiteRT-LM

## Resumen

MathSupra-85M-SFT-LiteRT-LM es una conversion a formato LiteRT-LM del modelo SupraLabs/MathSupra-85M-SFT, un transformer de 85 millones de parametros especializado en aritmetica basica y razonamiento matematico elemental. Lo publica el usuario mlboydaisuke, no SupraLabs, y su proposito es ofrecer una version ejecutable en dispositivos con LiteRT-LM, la libreria de inferencia on-device de Google, con pesos en precision de 32 bits.

El modelo resuelve problemas aritmeticos sencillos (sumas, restas, multiplicaciones y divisiones) mediante un modo de razonamiento que muestra el desarrollo antes de la respuesta final, delimitado por etiquetas think. Su relevancia radica en que demuestra el flujo de conversion de un modelo Hugging Face a un unico archivo `.litertlm` ejecutable en CPU de escritorio y en Android, con verificacion de paridad frente al original en 8 preguntas aritmeticas.

La ficha corresponde a una conversion no oficial: el autor advierte explicitamente de que no es un lanzamiento de SupraLabs y de que la velocidad de inferencia aun se esta ajustando.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura concreta del modelo base no disponible) |
| Parametros totales | 85 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (plantilla de chat, pregunta y respuesta incluidos) |
| Tipos de cuantizacion | Solo float32 (32 bits). Se probo una variante de 8 bits y una mixta, ambas descartadas por perdida de fidelidad |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`), archivo unico de 342.978.368 bytes (343 MB) |
| Modelo base | SupraLabs/MathSupra-85M-SFT (revision 6b8ff97c73526fbfbc5eaeaafa6a10c97f2b7088) |
| Grafo de inferencia | Prefill de 128 tokens y grafo de decodificacion, con cache de 2.048 tokens |
| Libreria | litert-lm 0.21.0 |
| SHA-256 del archivo | 31219a09e31d05e06e42912ee71175cea5ab897d24613658e9428ee202fe5c59 |

## Arquitectura y entrenamiento

La arquitectura del modelo base no se detalla en la informacion disponible; se trata de un transformer de 85 millones de parametros orientado a generacion de texto. El modelo original fue entrenado por SupraLabs sobre el dataset OpenMathInstruct-2 de NVIDIA, segun indica la model card del modelo base. No se especifican el numero de tokens de entrenamiento, la composicion completa del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion de esta publicacion no esta en el entrenamiento sino en el proceso de conversion: se adapto el conversor hf-to-litertlm (commit ae1cf2e7) para generar un archivo `.litertlm` con un grafo de prefill de 128 tokens, un grafo de decodificacion y una cache de 2.048 tokens. El modelo emplea un modo de razonamiento que emite el desarrollo aritmetico y despues las etiquetas think antes de la respuesta final. La conversion se valido comparando token a token con el original en float32 usando decodificacion greedy y hasta 768 tokens nuevos por pregunta.

## Capacidades

- Generacion de texto en ingles con foco en aritmetica elemental.
- Razonamiento paso a paso: muestra el desarrollo del calculo antes de la respuesta final, delimitado por etiquetas think.
- Resolucion de problemas verbales aritmeticos sencillos (por ejemplo, "Tom tiene 7 manzanas y compra 5 mas").
- Formato de respuesta con notacion LaTeX (`$\boxed{...}$`) en el desarrollo.
- Ejecucion on-device en CPU de Linux x86-64 y en CPU de Android (probado en Galaxy S26).
- No dispone de soporte documentado de tool calling, function calling, agentes, vision, audio ni capacidades multilingues.

## Casos de uso

- Tutoria aritmetica on-device: el modelo puede resolver sumas, restas, multiplicaciones y divisiones mostrando el desarrollo paso a paso, lo que permite integrarlo en aplicaciones educativas sin conexion a red ni coste de API.
- Asistente de calculo en aplicaciones moviles Android: al ejecutarse con LiteRT-LM en la CPU del telefono (validado en Galaxy S26), sirve para calculos rapidos dentro de una app sin enviar datos a la nube.
- Verificacion de operaciones simples en herramientas de productividad: con un contexto de 2.048 tokens y respuestas cortas, encaja en asistentes de notas o formularios que resuelven operaciones basicas introducidas por el usuario.
- Prototipado de pipelines LiteRT-LM: sirve como ejemplo de referencia para convertir modelos Hugging Face a `.litertlm` y validar la paridad de salidas frente al original.
- Filtro o preprocesador aritmetico en pipelines de datos: puede resolver expresiones numericas sencillas en entornos con recursos muy limitados (85M de parametros, 343 MB en disco).
- Demostracion de razonamiento con etiquetas think: util para investigar como modelos pequenos estructuran el desarrollo antes de la respuesta final en tareas de matematicas basicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La unica evaluacion publicada es una prueba de paridad frente al modelo original en 8 preguntas aritmeticas con decodificacion greedy y hasta 768 tokens nuevos:

| Pregunta | Respuesta final del original | Este archivo, CPU Linux | Este archivo, CPU Galaxy S26 |
|---|---|---|---|
| What is 23 + 58? | 81 | 81 | 81 |
| What is 144 - 37? | 107 | 107 | 107 |
| What is 12 * 13? | 179 | 179 | 179 |
| What is 96 / 8? | 12/1 | 12/1 | 12/1 |
| Compute 375 + 1249. | 1624 | 1624 | 1624 |
| What is 15 times 16? | 240 | 240 | 240 |
| Tom has 7 apples and buys 5 more. How many apples does he have now? | 12 | 12 | 12 |
| What is 1000 + 1? | 1001 | 1001 | 1001 |

De las 8 respuestas, 7 son aritmeticamente correctas; la multiplicacion 12 * 13 devuelve 179 en lugar de 156, error que el archivo reproduce fielmente del original. En Linux, los tokens de prompt y todos los tokens generados coincidieron con el original en las 8 preguntas; en el Galaxy S26 coincidieron las respuestas finales y la longitud de las respuestas.

## Requisitos de hardware

- VRAM estimada: no disponible para GPU; el archivo pesa 343 MB en float32 y la ejecucion validada es en CPU.
- GPU recomendadas: no disponibles; el autor indica que no se han probado GPU ni NPU.
- Cabe en cualquier equipo con CPU x86-64 (glibc 2.27 o superior) con Python 3.11 o superior; en movil se ha probado en la CPU de un Galaxy S26.
- Opciones de despliegue: LiteRT-LM 0.21.0 (comando `litert-lm run` con backend CPU) y libreria Android de LiteRT-LM 0.21.0. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor senala que la velocidad aun se esta ajustando.
- No probado en: GPU, NPU, Windows, Mac, Linux en Arm, iPhone ni telefonos distintos del Galaxy S26.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| MathSupra-85M-SFT-LiteRT-LM (esta ficha) | 85M | 2.048 tokens | LiteRT-LM (`.litertlm`) | Apache 2.0 | Conversion no oficial, validada en CPU Linux y Galaxy S26 |
| SupraLabs/MathSupra-85M-SFT | 85M | no disponible | Hugging Face (float32) | Apache 2.0 | Modelo original; mismo comportamiento aritmetico, incluidos sus errores |
| Otros modelos matematicos pequenos on-device | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Riesgo de alucinacion aritmetica: el modelo comete errores de calculo, como responder 179 a 12 * 13 (lo correcto es 156). El autor del modelo base recomienda limitarse a sumas por debajo de 2000, multiplicaciones dentro de aproximadamente 16 x 16 y divisiones simples.
- Contexto limitado a 2.048 tokens en total (plantilla de chat, pregunta y respuesta). Un prompt de 3.213 tokens fue rechazado con `RESOURCE_EXHAUSTED: Input token ids are too long`, aunque el proceso termino con codigo 0.
- Solo se distribuyen pesos en 32 bits: una variante de 8 bits no reprodujo la respuesta final en 2 de las 8 preguntas en Linux, y una variante mixta fallo en el Galaxy S26 (repeticion hasta el limite de 768 tokens en 2 preguntas y respuestas distintas en otras 2).
- Solo ingles; no hay soporte documentado de otros idiomas.
- Conversion no oficial: no es un lanzamiento de SupraLabs; la licencia Apache 2.0 se hereda del modelo original.
- Cobertura de plataformas muy limitada: solo se ha validado en CPU de Linux x86-64 y en la CPU de un Galaxy S26; GPU, NPU, Windows, Mac, Linux en Arm e iPhone no se han probado.
- Velocidad de inferencia sin optimizar segun el propio autor.

## Enlaces

- Hugging Face (esta conversion): https://huggingface.co/mlboydaisuke/MathSupra-85M-SFT-LiteRT-LM
- Archivo de pesos: https://huggingface.co/mlboydaisuke/MathSupra-85M-SFT-LiteRT-LM/blob/main/MathSupra-85M-SFT_fp32.litertlm
- Modelo base: https://huggingface.co/SupraLabs/MathSupra-85M-SFT
- Revision del modelo base: https://huggingface.co/SupraLabs/MathSupra-85M-SFT/tree/6b8ff97c73526fbfbc5eaeaafa6a10c97f2b7088
- Dataset de entrenamiento (OpenMathInstruct-2): https://huggingface.co/datasets/nvidia/OpenMathInstruct-2
- Conversor hf-to-litertlm: https://github.com/john-rocky/hf-to-litertlm/tree/ae1cf2e76c24403fb165b0d6f30a3ca98a102782
