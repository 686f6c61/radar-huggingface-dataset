# Ivonar/ivonar-mini

## Resumen

Ivonar Mini es un modelo de lenguaje conversacional de 2.000 millones de parametros desarrollado por Ivonar y entrenado desde cero en Alemania con pesos ternarios (−1, 0, +1), es decir, en formato de 1,58 bits. Resuelve el problema de desplegar un modelo de chat capaz de seguir instrucciones en hardware muy modesto: ocupa 550 MB en disco y necesita aproximadamente 1,1 GB de VRAM en GPU o 3,6 GB de RAM en CPU, frente a los cerca de 4 GB de un modelo de 2B en bf16. Es relevante porque combina entrenamiento ternario nativo (no es una compresion posterior), ventana de contexto de 64K, soporte de tool calling y seis idiomas europeos bajo licencia Apache 2.0.

El modelo se distribuye con la libreria propia `ivonar-inference` y un unico checkpoint empaquetado para inferencia (`packed_inference_checkpoint.pt`). Segun el autor, supera en seguimiento de instrucciones a BitNet b1.58 2B4T, Falcon-E y Qwen3.5-2B en IFEval prompt-strict (66,4 frente a 53,5, 61,0 y 61,2 respectivamente), aunque con resultados mas bajos en benchmarks de conocimiento como MMLU (39,8), coherente con sus 1 billon de tokens de entrenamiento frente a los 4 billones de BitNet b1.58 2B4T.

La propuesta encaja en el nicho de modelos pequenos, eficientes y desplegables en CPU o GPU de gama baja, con enfasis en el merc ado europeo y en casos de uso de agentes ligeros con herramientas integradas (calculadora y reloj).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con pesos ternarios (−1, 0, +1), entrenado desde cero en 1,58 bits; no disponible el detalle de capas ni dimensiones |
| Parametros totales | 2,0B |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 64K tokens (evaluado con RULER-lite de 4K a 64K) |
| Tipos de cuantizacion | Pesos ternarios nativos de 1,58 bits; no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles, aleman, frances, espanol, italiano, portugues |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoint empaquetado `.pt` (`packed_inference_checkpoint.pt`, 550 MB) para `ivonar-inference`; no se ofrece safetensors ni GGUF |

## Arquitectura y entrenamiento

Ivonar Mini es un transformer de 2B parametros cuyos pesos son ternarios desde el primer paso del entrenamiento: cada peso toma el valor −1, 0 o +1, sin fase de cuantizacion posterior. El modelo fue preentrenado desde cero con 1 billon de tokens en seis idiomas y despues se extendio su contexto hasta 64K tokens. El postentrenamiento consta de tres fases: ajuste supervisado (SFT), especialistas de aprendizaje por refuerzo para codigo, matematicas, uso de herramientas y seguimiento de instrucciones, y varias rondas de destilacion on-policy de esos especialistas en un unico modelo. Segun el autor, los modelos profesores solo puntuaban respuestas: todas las respuestas de entrenamiento fueron escritas por el propio Ivonar.

La innovacion tecnica principal es el entrenamiento ternario nativo combinado con una cabeza draft integrada que permite decodificacion especulativa con salida identica, elevando el rendimiento de unos 680 a 900-970 tokens/s en una H100. El modelo incluye herramientas integradas de calculadora y reloj. No se detalla en la informacion disponible la composicion exacta del dataset ni la mezcla de tokens por idioma.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles, aleman, frances, espanol, italiano y portugues.
- Seguimiento de instrucciones con formato estricto (IFEval prompt-strict 66,4; instruction-strict 76,0).
- Razonamiento matematico basico (GSM8K 48,5; MATH-500 28,4).
- Generacion de codigo (HumanEval 32,3; MBPP 33,2).
- Tool calling y function calling, con soporte evaluado en BFCL v3 (35,2 en 10 categorias de un turno).
- Herramientas integradas de calculadora y reloj.
- Contexto largo de hasta 64K tokens (RULER-lite medio de 53,1 entre 4K y 64K).
- Decodificacion especulativa mediante cabeza draft integrada, con salida identica a la decodificacion estandar.
- Capacidades multilingues limitadas a los seis idiomas declarados; no se documentan vision, audio ni modo thinking explicito.

## Casos de uso

- Asistente conversacional en CPU: con 3,6 GB de RAM y unos 60-70 tokens/s en una CPU de servidor de 16-32 nucleos, puede desplegarse en servidores sin GPU para chat interno o atencion al cliente de bajo volumen.
- Agente ligero con herramientas: el soporte de tool calling y las herramientas integradas de calculadora y reloj permiten construir agentes que resuelvan consultas aritmeticas o temporales sin infraestructura adicional.
- Procesamiento de documentos largos en idiomas europeos: la ventana de 64K permite resumir o extraer informacion de contratos, informes o correos en espanol, frances, aleman, italiano o portugues en una sola pasada.
- Despliegue en GPU de gama baja: con 1,1 GB de VRAM cabe en cualquier GPU NVIDIA de 2 GB o mas, lo que habilita prototipos en portatiles con GPU discreta o en instancias cloud pequenas.
- Generacion de codigo asistida en entornos con recursos limitados: HumanEval de 32,3 lo hace adecuado para autocompletado y snippets sencillos, no para tareas complejas de ingenieria.
- Traduccion y localizacion entre los seis idiomas soportados: util para pretraduccion o clasificacion linguistica en pipelines de localizacion, con revision humana posterior.
- Backend compatible con OpenAI: `ivonar serve` expone una API compatible con OpenAI, lo que facilita integrarlo en aplicaciones existentes sin reescribir el cliente.
- Educacion y experimentacion: al ser Apache 2.0 y caber en hardware consumer, sirve para docencia e investigacion sobre modelos ternarios y decodificacion especulativa.

## Benchmarks y rendimiento

| Benchmark | Ivonar Mini |
|---|---|
| IFEval prompt / instruction strict | 66,4 / 76,0 |
| GSM8K | 48,5 |
| MATH-500 | 28,4 |
| HumanEval / MBPP | 32,3 / 33,2 |
| BFCL v3 (10 categorias de un turno) | 35,2 |
| ARC-Challenge | 42,6 |
| MMLU (5-shot) | 39,8 |
| MMLU-Pro (CoT) | 19,4 |
| GPQA Diamond | 27,8 |
| RULER-lite, media 4K-64K | 53,1 |

Comparativa de IFEval prompt-strict segun el autor:

| Modelo | Pesos | Parametros | IFEval |
|---|---|---|---|
| Ivonar Mini | ternario | 2,0B | 66,4 |
| Qwen3.5-2B (sin thinking) | bf16 | 2B | 61,2 |
| Falcon-E | ternario | 3B | 61,0 |
| BitNet b1.58 2B4T | ternario | 2B | 53,5 |

Nota: los resultados de Ivonar Mini son de evaluacion propia del autor; los de los demas modelos son los publicados por sus autores, con posibles diferencias de configuracion.

## Requisitos de hardware

- VRAM en GPU: aproximadamente 1,1 GB de memoria GPU mas 1,4 GB de RAM del sistema durante el chat.
- RAM en CPU: 3,6 GB durante el chat; la carga inicial necesita unos 11 GB de RAM.
- GPU recomendadas: cualquier NVIDIA con CUDA y 2 GB o mas de memoria; en H100 alcanza unos 580-680 tokens/s en batch 1 (900-970 con la cabeza draft).
- CPU: unos 60-70 tokens/s en una CPU de servidor de 16-32 nucleos; se recomienda un equipo con 16 GB de RAM.
- Cabe en GPU consumer: si, en cualquier GPU NVIDIA con 2 GB o mas (por ejemplo, GTX 1650, RTX 3050 o superiores); las cifras de rendimiento del autor corresponden a hardware de servidor, por lo que en consumer seran menores.
- Opciones de despliegue: `ivonar-inference` (chat en terminal y servidor con API compatible con OpenAI). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: primer token de aproximadamente 0,01 s en GPU y 0,1 s en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Pesos | Contexto | IFEval (prompt-strict) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ivonar Mini | 2,0B | ternario 1,58 bits | 64K | 66,4 | Apache 2.0 | Hugging Face, libreria propia |
| BitNet b1.58 2B4T | 2B | ternario 1,58 bits | no disponible en la informacion | 53,5 | no disponible en la informacion | Hugging Face |
| Falcon-E | 3B | ternario | no disponible en la informacion | 61,0 | no disponible en la informacion | Hugging Face |
| Qwen3.5-2B | 2B | bf16 | no disponible en la informacion | 61,2 | no disponible en la informacion | Hugging Face |

Ivonar Mini destaca en seguimiento de instrucciones y en eficiencia de memoria (550 MB frente a los aproximadamente 4 GB de un 2B en bf16), pero queda por detras en conocimiento general (MMLU 39,8) frente a modelos entrenados con mas tokens. La comparacion de IFEval procede de fuentes distintas (evaluacion propia frente a cifras publicadas por cada autor), por lo que debe interpretarse con cautela.

## Limitaciones y advertencias

- Un modelo de 2B comete errores factuales, especialmente en temas de nicho y eventos recientes; el autor recomienda verificar respuestas importantes.
- Sin acceso a la web: el conocimiento proviene unicamente de los datos de entrenamiento.
- Entrenado con 1 billon de tokens, un cuarto de los 4 billones de BitNet b1.58 2B4T, lo que se refleja en resultados mas bajos en benchmarks de conocimiento (MMLU 39,8; MMLU-Pro 19,4).
- Cobertura linguistica limitada a seis idiomas; no se documenta rendimiento fuera de ellos.
- No se detallan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.
- Dependencia de la libreria propietaria `ivonar-inference` y del formato `.pt` empaquetado; no hay pesos en safetensors ni GGUF, lo que limita la integracion con ecosistemas estandar como llama.cpp u Ollama.
- Las cifras de rendimiento y de IFEval son mediciones del autor con su propia configuracion de evaluacion; la comparacion con otros modelos puede no ser homogenea.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los terminos de la libreria de inferencia y de las herramientas integradas antes de desplegar en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; se trata de un lanzamiento muy reciente sin validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ivonar/ivonar-mini
- Repositorio de la libreria de inferencia: https://github.com/LuisOezdem/ivonar-inference
- Script de instalacion (macOS/Linux): https://raw.githubusercontent.com/LuisOezdem/ivonar-inference/main/install.sh
- Script de instalacion (Windows): https://raw.githubusercontent.com/LuisOezdem/ivonar-inference/main/install.ps1
