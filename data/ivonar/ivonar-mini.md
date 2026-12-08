# Ivonar/ivonar-mini

## Resumen

Ivonar Mini es un modelo de lenguaje conversacional de 2.000 millones de parámetros desarrollado por Ivonar y entrenado desde cero con pesos ternarios (-1, 0, +1), es decir, en formato de 1,58 bits. El modelo se ha diseñado y entrenado en Alemania con un enfoque explícito en lenguas europeas (inglés, alemán, francés, español, italiano y portugués) y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

El problema que aborda es el coste de despliegue de modelos conversacionales pequeños: frente a los aproximadamente 4 GB que ocupa un modelo de 2B en bf16, Ivonar Mini ocupa 550 MB en disco y requiere alrededor de 0,6 GB de memoria de GPU para los pesos (1,5 GB con sesión activa) o 1,5 GB de RAM en CPU. Esto permite ejecutarlo en hardware muy modesto, incluidas GPU de consumo con 2 GB o servidores sin acelerador.

La relevancia actual del modelo reside en su combinación de cuantización ternaria nativa (no aplicada a posteriori), ventana de contexto de 64K tokens, soporte de tool calling con herramientas integradas de calculadora y reloj, y un rendimiento en seguimiento de instrucciones (IFEval 66,4 prompt-strict) superior al de alternativas como BitNet b1.58 2B4T (53,5), Falcon-E (61,0) y Qwen3.5-2B sin modo thinking (61,2), según las cifras publicadas por el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con pesos ternarios (-1, 0, +1), 1,58 bits; incluye cabeza draft para decodificacion especulativa |
| Parametros totales | 2,0B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64K tokens |
| Tipos de cuantizacion | Ternaria nativa (1,58 bits) desde el entrenamiento; no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles, aleman, frances, espanol, italiano, portugues |
| Licencia | Apache 2.0 |
| Formato de pesos | `packed_inference_checkpoint.pt` (checkpoint empaquetado para inferencia, 550 MB) |

## Arquitectura y entrenamiento

Ivonar Mini es un transformer de 2.000 millones de parametros cuyos pesos son ternarios desde el primer paso del entrenamiento: cada peso toma el valor -1, 0 o +1. No se trata de un modelo entrenado en precision completa y comprimido despues, sino de un modelo disenado y entrenado en 1,58 bits de forma nativa. El modelo incorpora una cabeza draft interna que habilita decodificacion especulativa con salida identica, elevando el throughput de aproximadamente 670 a aproximadamente 900 tokens por segundo en una H100.

El preentrenamiento se realizo desde cero sobre 1 billon (1T) de tokens en seis idiomas, una cuarta parte de los 4T tokens empleados en BitNet b1.58 2B4T. Posteriormente el contexto se extendio hasta 64K tokens y el modelo se sometio a un post-entrenamiento en tres fases: ajuste fino supervisado, especialistas de aprendizaje por refuerzo para codigo, matematicas, uso de herramientas y seguimiento de instrucciones, y varias rondas de destilacion on-policy de esos especialistas en un unico modelo. Los modelos profesor solo puntuaron respuestas: cada respuesta de entrenamiento fue escrita por el propio Ivonar. El modelo se entreno unicamente con datos cuyas licencias permiten uso comercial.

## Capacidades

- Generacion de texto y conversacion multi-turno en seis idiomas europeos.
- Seguimiento de instrucciones con formato estricto (IFEval prompt-strict 66,4; instruction-strict 76,0).
- Razonamiento matematico basico y de nivel medio (GSM8K 48,5; MATH-500 28,4).
- Generacion de codigo (HumanEval 32,3; MBPP 33,2).
- Tool calling y function calling (BFCL v3 35,2 en 10 categorias de un solo turno), con herramientas integradas de calculadora y reloj.
- Razonamiento multi-paso y uso en agentes, apoyado por la ventana de 64K tokens.
- Capacidades multilingues en ingles, aleman, frances, espanol, italiano y portugues.
- Decodificacion especulativa integrada mediante cabeza draft, con salida identica a la decodificacion estandar.
- No dispone de vision, audio ni modo thinking explicito segun la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a sus 64K tokens de ventana y responder en el idioma del usuario entre los seis soportados, con un coste de memoria de 1,5 GB en CPU o 0,6 GB de GPU.
- Despliegue en entornos sin GPU: con 1,5 GB de RAM y unos 100 tokens/s en una CPU de servidor de 32 nucleos, es viable para servicios de generacion de texto en infraestructura convencional o en el borde.
- Asistentes integrados en aplicaciones de escritorio o moviles: el checkpoint de 550 MB cabe en instaladores ligeros y permite inferencia local sin conexion.
- Automatizacion de tareas con herramientas: el soporte de tool calling y las herramientas integradas de calculadora y reloj permiten construir flujos que consulten la hora o realicen calculos sin depender de servicios externos.
- Generacion de codigo en pipelines de desarrollo: con HumanEval 32,3 y MBPP 33,2 puede emplearse para autocompletado, generacion de tests unitarios o tareas de refactorizacion sencillas en integracion continua, siempre con revision humana.
- Procesamiento de documentos largos en lenguas europeas: la ventana de 64K tokens y el entrenamiento multilingue permiten resumir o extraer informacion de contratos, informes o correspondencia en espanol, frances, aleman, italiano o portugues.
- Prototipado rapido y evaluacion de agentes: su licencia Apache 2.0 y su bajo requisito de hardware lo hacen adecuado para experimentar con arquitecturas de agentes y function calling antes de escalar a modelos mayores.
- Servicio de API compatible con OpenAI: la herramienta `ivonar serve` expone una API compatible con OpenAI, lo que facilita sustituir el backend en aplicaciones existentes sin cambiar el codigo cliente.

## Benchmarks y rendimiento

| Benchmark | Ivonar Mini |
|---|---|
| IFEval prompt / instruction strict | 66,4 / 76,0 |
| GSM8K | 48,5 |
| MATH-500 | 28,4 |
| HumanEval / MBPP | 32,3 / 33,2 |
| BFCL v3 (10 categorias de un solo turno) | 35,2 |
| ARC-Challenge | 42,6 |
| MMLU (5-shot) | 39,8 |
| MMLU-Pro (CoT) | 19,4 |
| GPQA Diamond | 27,8 |
| RULER-lite, media 4K-64K | 53,1 |

Comparativa de seguimiento de instrucciones publicada por el autor:

| Modelo | Pesos | Parametros | IFEval |
|---|---|---|---|
| Ivonar Mini | ternario | 2,0B | 66,4 |
| Qwen3.5-2B (sin thinking) | bf16 | 2B | 61,2 |
| Falcon-E | ternario | 3B | 61,0 |
| BitNet b1.58 2B4T | ternario | 2B | 53,5 |

Nota del autor: la puntuacion de Ivonar Mini se midio con su propia evaluacion (IFEval prompt-level strict), mientras que las de los demas modelos son las publicadas por sus autores, por lo que los ajustes de evaluacion pueden diferir.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB de memoria de GPU para los pesos y 1,5 GB con sesion activa.
- RAM en CPU: 1,5 GB durante la conversacion; se recomiendan 4 GB de RAM en el sistema.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA y 2 GB o mas de memoria; el autor reporta unos 670 tokens/s en una H100 (unos 900 con decodificacion especulativa) y 0,01 s hasta el primer token.
- CPU: unos 100 tokens/s en una CPU de servidor de 32 nucleos y 0,1 s hasta el primer token.
- GPU de consumo: cabe en cualquier GPU de consumo con 2 GB o mas de VRAM; las GPU de portatil y CPU de consumo son mas lentas que las piezas de servidor citadas, pero los requisitos de memoria son los mismos.
- Opciones de despliegue: la libreria propia `ivonar-inference` (comandos `ivonar chat` e `ivonar serve`, este ultimo con API compatible con OpenAI) para macOS, Linux y Windows. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 0,01 s hasta el primer token en GPU y 0,1 s en CPU; 670 tokens/s en H100 (900 con decodificacion especulativa) y 100 tokens/s en CPU de 32 nucleos, medidos con `ivonar-inference` en prompts de chat cortos.

## Comparativa con modelos similares

| Modelo | Parametros | Pesos | Contexto | IFEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ivonar Mini | 2,0B | ternario (1,58 bits) | 64K | 66,4 | Apache 2.0 | Hugging Face, libreria propia |
| BitNet b1.58 2B4T | 2B | ternario | no disponible en la informacion | 53,5 | no disponible en la informacion | Hugging Face |
| Falcon-E | 3B | ternario | no disponible en la informacion | 61,0 | no disponible en la informacion | Hugging Face |
| Qwen3.5-2B (sin thinking) | 2B | bf16 | no disponible en la informacion | 61,2 | no disponible en la informacion | Hugging Face |

Ivonar Mini se posiciona como la alternativa con mayor IFEval del grupo segun los datos del autor, con la ventaja adicional de un contexto de 64K tokens y un tamano en disco de 550 MB. La comparacion de rendimiento entre modelos procede de evaluaciones heterogeneas (la del propio autor frente a las publicadas por cada desarrollador), por lo que debe interpretarse con cautela.

## Limitaciones y advertencias

- Un modelo de 2B comete errores factuales, especialmente sobre temas de nicho y acontecimientos recientes; el autor recomienda verificar las respuestas importantes.
- El conocimiento procede unicamente de los datos de entrenamiento y el modelo no tiene acceso a la web.
- El preentrenamiento uso 1T tokens frente a los 4T de BitNet b1.58 2B4T, lo que se refleja en puntuaciones mas bajas en benchmarks de conocimiento como MMLU (39,8) y MMLU-Pro (19,4).
- Las capacidades de codigo y matematicas son limitadas (HumanEval 32,3; GSM8K 48,5; MATH-500 28,4), adecuadas para tareas sencillas pero no para produccion critica sin supervision.
- El rendimiento en tool calling es moderado (BFCL v3 35,2), por lo que los flujos de agentes requieren validacion y manejo de errores.
- El soporte de idiomas se limita a seis lenguas europeas; no se documenta cobertura de otras.
- La licencia Apache 2.0 permite uso comercial, pero el autor solo garantiza que los datos de entrenamiento tienen licencias compatibles con uso comercial; no se detalla la composicion del dataset.
- No se documentan sesgos conocidos en la informacion disponible.
- El ecosistema de despliegue se limita a la libreria propia `ivonar-inference`; no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Las cifras de rendimiento del autor proceden de su propia evaluacion y de prompts de chat cortos; el rendimiento en produccion con prompts largos o hardware de consumo puede diferir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ivonar/ivonar-mini
- Repositorio de la libreria de inferencia: https://github.com/LuisOezdem/ivonar-inference
- Script de instalacion (macOS/Linux): https://raw.githubusercontent.com/LuisOezdem/ivonar-inference/main/install.sh
- Script de instalacion (Windows): https://raw.githubusercontent.com/LuisOezdem/ivonar-inference/main/install.ps1
