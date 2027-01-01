# litert-community/Qwen3-0.6B-Tensor-NPU

## Resumen

Qwen3-0.6B-Tensor-NPU es una version cuantizada a 4 bits del modelo Qwen3-0.6B de la familia Qwen, compilada especificamente para ejecutarse en la NPU (TPU de Google) presente en los chips Tensor G3, G4, G5 y G6 de los telefonos Pixel 8, 9, 10 y 11. Lo publica la comunidad litert-community en el ecosistema LiteRT-LM, y resuelve un problema muy concreto: desplegar un modelo de chat completamente en local en un movil Android sin root y aprovechando la aceleracion NPU en lugar de la CPU.

El modelo emplea la arquitectura transformer de Qwen3-0.6B, cuantizada a 4 bits con rotacion Walsh-Hadamard en el grafo seguida de GPTQ sobre escalas OCTAV. Soporta una ventana de contexto de 4.096 tokens y se ofrece en cuatro variantes compiladas, una por generacion de chip (ficheros de 565 a 727 MB). Es relevante porque demuestra que es posible llevar un LLM conversacional con modo de razonamiento a la NPU de un telefono comercial con un coste de calidad medible: la perplejidad pasa de 31,1 a 33,8 al aplicar la cuantizacion de 4 bits sobre un corpus de 2.048 tokens de Wikipedia en chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-0.6B), cuantizado a 4 bits con rotacion Walsh-Hadamard + GPTQ sobre escalas OCTAV |
| Parametros totales | 0,6 mil millones (modelo base Qwen3-0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | Peso int4 (GPTQ-OCTAV + Walsh-Hadamard); memoria KV/chat en 8 bits con una escala por canal |
| Idiomas soportados | Ingles y chino (en, zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM), cuatro variantes por chip: Tensor G3, G4, G5 y G6 |

## Arquitectura y entrenamiento

El modelo base es Qwen3-0.6B, un transformer denso de aproximadamente 0,6 mil millones de parametros. La version publicada no se reentrena: segun el autor, los cambios respecto al original son rotacion y redondeo a 4 bits, "sin entrenamiento". La cuantizacion combina una rotacion Walsh-Hadamard aplicada dentro del grafo con GPTQ sobre escalas OCTAV; el autor indica que OCTAV por si sola duplicaba la perplejidad (de 31 a 64) y que la rotacion es necesaria para mantenerla en 33,8 sobre 2.048 tokens de Wikipedia en chino.

El despliegue en NPU incorpora varias decisiones tecnicas especificas de la plataforma: la memoria de chat en 8 bits requiere una escala por canal (con una escala por capa la perplejidad se duplica sin aviso) y las escalas se colocan en la query y en la salida de atencion, no en la memoria, lo que acelera la escritura 8 veces frente a escalear la memoria. La matriz de salida se compila como un segundo programa independiente para evitar fallos o lentitud del compilador (menos de 2 ms). Para leer 128 tokens de una vez, la atencion se divide en bloques de 16 filas en G6 y de 64 en el resto. Las normas de Qwen3 tienen valores individuales en torno a 7.000 cuyas cuadradados no caben en fp16, por lo que los ficheros G3, G4 y G5 dividen previamente por el valor maximo. No se menciona uso de RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en ingles y chino, con ventana de 4.096 tokens.
- Modo de razonamiento (thinking mode) funcional en NPU, a 22 tokens por segundo en Pixel 11 Pro XL.
- Recuerdo de informacion dentro de una conversacion multi-turno: el modelo recordo el nombre y el nombre del perro de una pregunta situada al inicio de un chat de 8 preguntas.
- Localizacion de informacion en textos largos: con un texto de 2.641 tokens, encontro un numero oculto en el.
- Muestreo no voraz con los ajustes propios de Qwen: temperatura 0,6, top-p 0,95, top-k 20, activados mediante `enable_npu_non_greedy_sampling` desde LiteRT-LM 0.20.
- Ejecucion sobre la NPU del chip Tensor de los Pixel 8, 9, 10 y 11 sin root.
- No se aportan datos sobre tool calling, function calling, agentes ni vision en esta ficha.

## Casos de uso

- Chat y asistente personal offline en un Pixel: el modelo se ejecuta en la NPU del telefono sin conexion a red y sin root, con 4.096 tokens de contexto suficientes para conversaciones de varias preguntas encadenadas.
- Redaccion corta en el dispositivo: generando a 21-23 tokens por segundo en Pixel 11 Pro XL (25,7 tokens por segundo en Edge Gallery con un relato en ingles de 188 tokens y primer token a 0,4 s), resulta util para correos, mensajes o notas breves.
- Lectura y resumen de documentos largos: la fase de lectura alcanza 420 tokens por segundo, lo que permite procesar textos de miles de tokens (por ejemplo, articulos o páginas de Wikipedia) y responder preguntas sobre ellos en local.
- Busqueda de datos concretos dentro de textos: el caso ya validado es localizar un numero oculto en un texto de 2.641 tokens; es aplicable a extraccion de campos en formularios, tickets o informes.
- Prototipado y pruebas de despliegue en Android: sirve como referencia para evaluar LiteRT-LM 0.20 o superior con backend NPU y para validar el rendimiento de la NPU del chip Tensor en un modelo real.
- Entrada de teclado o asistencia de escritura en chino: el autor indica que este trabajo nacio de la integracion con VoidInput, un teclado chino, por lo que encaja en prediccion o sugerencia de texto en chino dentro del teclado.
- Base para cuantizar y compilar otros modelos: la carpeta `uncompiled/` y `recipe/` permiten reutilizar el pipeline de cuantizacion y compilacion con otros modelos de alcanze similar.

## Benchmarks y rendimiento

Resultados medidos en un Pixel 11 Pro XL el 31 de diciembre de 2026, con LiteRT-LM 0.20.1, sin root y con thinking desactivado salvo indicacion:

| Medida | Resultado |
|---|---|
| Escritura en LiteRT-LM | 21-23 tokens por segundo |
| Escritura en Edge Gallery 1.0.25 (relato en ingles, 188 tokens, una ejecucion) | 25,7 tokens por segundo, primer token a 0,4 s |
| Lectura de texto largo (2.641 tokens) | 420 tokens por segundo |
| Numero oculto en el texto | encontrado |
| Recuerdo en chat de 8 preguntas | recordado |
| Modo de razonamiento | funcional, 22 tokens por segundo |
| Perplejidad, 4 bits vs. base (2.048 tokens Wikipedia zh) | 33,8 frente a 31,1 |
| Memoria de chat en 8 bits, impacto adicional | menos del 1 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Chips compatibles: Tensor G6 (Pixel 11), Tensor G5 (Pixel 10), Tensor G4 (Pixel 9) y Tensor G3 (Pixel 8); cada uno con su fichero especifico.
- Tamano de fichero por variante: G6 727 MB, G5 706 MB, G3 y G4 565 MB cada uno.
- No se dispone de VRAM porque el despliegue es en NPU de movil, no en GPU de escritorio; no procede el calculo de VRAM para inferencia en GPU.
- Prueba real: solo el fichero G6 se ha probado en un Pixel 11 Pro XL; G3, G4 y G5 no se han probado aun en telefono fisico. El autor indica que comparo los grafos G5, G4 y G3 con el probado en ordenador (mismas cinco palabras siguientes mas probables) y que el modulo de escritura de G5 compilado para G6 dio las mismas respuestas, pero sin sustituir la prueba en el dispositivo.
- Software: LiteRT-LM 0.20 o superior con backend NPU (probado con 0.20.1) y Edge Gallery para telefono Tensor (`ai_edge_gallery_app_tensor_g6.apk` o `..._g5.apk`), con Accelerator: NPU y Max tokens: 4096.
- Compilacion: Google Tensor SDK 2.3 beta (acceso propio requerido) y `litert-lm-builder`; con la version 0.21 hay que usar `--weights-in-model-graph=true`, porque LiteRT-LM 0.20.1 no carga en NPU los pesos en seccion separada.
- Latencia y throughput: primer token a 0,4 s en Edge Gallery; escritura a 21-25,7 tokens por segundo; lectura a 420 tokens por segundo; matriz de salida por debajo de 2 ms.
- No se ofrecen opciones de despliegue en vLLM, llama.cpp, Ollama ni TGI, al ser un formato LiteRT-LM para NPU de movil.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / despliegue | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-0.6B-Tensor-NPU (esta ficha) | 0,6 B, int4 | 4.096 tokens | `.litertlm`, NPU Tensor G3-G6 | Apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen3-0.6B original | 0,6 B, fp/bf16 | no disponible en esta ficha | safetensors, GPU/CPU | Apache-2.0 | Hugging Face (modelo base) |
| Otras variantes cuantizadas de Qwen3-0.6B | 0,6 B | no disponible | no disponible | Apache-2.0 | no disponible |
| LFM3 de Liquid AI (mencionado por el autor) | no disponible | no disponible | no disponible | no disponible | no disponible |

El unico comparable directo con datos en esta informacion es el propio Qwen3-0.6B original, del que este modelo se diferencia por la cuantizacion a 4 bits, la compilacion para NPU y el formato `.litertlm`. No se dispone de cifras de otros modelos del mismo tamano en esta ficha.

## Limitaciones y advertencias

- Es un modelo muy pequeno: el propio autor advierte que llama al Atlantico el oceano mas grande y que puede equivocarse en calculos; son limitaciones de Qwen3-0.6B, no de la compilacion en TPU.
- Riesgo de repeticion infinita con decodificacion voraz (greedy): hay que usar temperatura 0,6, top-p 0,95 y top-k 20, lo que exige LiteRT-LM 0.20 o superior con `enable_npu_non_greedy_sampling`.
- LiteRT-LM arranca siempre con la misma semilla aleatoria, por lo que la misma primera pregunta tras reiniciar puede producir la misma respuesta.
- Idiomas limitados a ingles y chino; no hay soporte declarado para castellano.
- Contexto reducido a 4.096 tokens, insuficiente para documentos extensos o conversaciones largas.
- Coste de cuantizacion medido: perplejidad de 31,1 a 33,8 en Wikipedia en chino con 4 bits, y en torno a un 1 % adicional por la memoria de chat en 8 bits.
- Solo la variante G6 esta probada en dispositivo real; G3, G4 y G5 son pruebas indirectas en ordenador y pueden fallar en telefono.
- Requiere versiones concretas: LiteRT-LM 0.20 o posterior (probado 0.20.1) y, si se recompila con `litert-lm-builder` 0.21, la opcion `--weights-in-model-graph=true` para evitar fallos de carga en NPU.
- Licencia Apache-2.0, sin restricciones adicionales declaradas para uso comercial, aunque el modelo base y el SDK de Tensor de Google tienen sus propios terminos de acceso.
- Cambios respecto al original: rotacion y redondeo a 4 bits sin entrenamiento, por lo que no hay ajuste fino que compense la perdida de precision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/Qwen3-0.6B-Tensor-NPU
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Releases de Edge Gallery para telefono Tensor: https://github.com/google-ai-edge/gallery/releases
- Integracion con el teclado chino VoidInput: https://github.com/tgeng/VoidInput
