# FastFlowLM/LFM3-1.7B-NPU2

## Resumen

LFM3-1.7B-NPU2 es un paquete del modelo LiquidAI/LFM3-1.7B preparado por FastFlowLM para ejecutarse exclusivamente en la NPU AMD Ryzen AI (arquitectura XDNA2). Se trata de un transformer hibrido de 1.700 millones de parametros con 24 capas que combina convolucion corta con compuerta, atencion de ventana deslizante y atencion completa, empaquetado en formato propietario `model.q4nx` junto con el tokenizer y la plantilla de chat.

El motivo de su relevancia es que permite inferencia de un modelo conversacional con razonamiento y tool calling sobre el acelerador neuronal integrado en los procesadores Ryzen AI, sin depender de una GPU dedicada. Segun las mediciones del autor, alcanza 41 tokens/s en decodificacion a 1k de contexto y hasta 24 tokens/s a 32k, con un prefill de 5.558 a 7.207 tokens/s segun la ventana.

El modelo hereda las capacidades del LFM3-1.7B de LiquidAI, incluido un modo de razonamiento activado por defecto mediante etiquetas think y tool calling en formato XML estilo Qwen. Su uso esta restringido a FastFlowLM 1.0.11 o superior y su licencia exige revisar el umbral de ingresos antes de un despliegue comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 13 capas de convolucion corta con compuerta (ancho 7), 5 capas de atencion de ventana deslizante (ventana 256) y 6 capas de atencion completa |
| Parametros totales | 1.700 millones (1,7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32k tokens en FastFlowLM; el modelo soporta hasta 256k |
| Tipos de cuantizacion | Q4_0 en pesos principales (QAD-Q4_0) y Q4_1 en el embedding / LM head ligado |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (etiquetada como `other`) |
| Formato de pesos | `model.q4nx` (formato propietario de FastFlowLM); cuantizacion derivada de LFM3-1.7B-GGUF |
| Capas y dimensiones | 24 capas, hidden 2048, FFN 7680, 16 cabezas de consulta, 4 cabezas KV, head dim 128, vocabulario 128.000 |
| Normas y atencion | RMSNorms tipo sandwich y compuerta sigmoide de atencion por cabeza |
| Runtime requerido | FastFlowLM 1.0.11 o superior |
| Formato de prompt | ChatML; tool calls en XML estilo Qwen |
| Muestreo recomendado | temperature 0.1, top_k 50, repetition penalty 1.1 |

## Arquitectura y entrenamiento

El modelo es una adaptacion de LiquidAI/LFM3-1.7B, un transformer hibrido disenado para reducir el coste de atencion en secuencias largas. De sus 24 capas, 13 emplean convolucion corta con compuerta de ancho 7, 5 usan atencion de ventana deslizante de 256 tokens y solo 6 mantienen atencion completa. Esta mezcla limita el crecimiento cuadratico del coste atencional y explica que el modelo pueda soportar hasta 256k tokens de contexto en la arquitectura original, aunque el runtime de FastFlowLM lo limita a 32k.

El paquete no se ha entrenado desde cero: los pesos proceden de la compilacion Q4_0 destilada con cuantizacion consciente (QAD-Q4_0) publicada por LiquidAI, con el embedding y la cabeza LM almacenados en Q4_1. Se desconoce la composicion del dataset de entrenamiento y si hubo fases de RLHF o DPO, ya que la model card no ofrece esos datos. La innovacion tecnica principal de este paquete es la ejecucion en bf16 sobre la NPU XDNA2 mediante FastFlowLM, junto con la posibilidad de mover las capas de atencion a la CPU con la variable `LFM3_DECODE=conv`, lo que mejora la precision a costa de velocidad de decodificacion.

## Capacidades

- Generacion de texto conversacional en formato ChatML.
- Razonamiento en modo opcional mediante etiquetas think, activado por defecto y desactivable.
- Tool calling / function calling en formato XML estilo Qwen.
- Razonamiento matematico y de multiples pasos: 81,3% en las primeras 150 preguntas de GSM8K en modo greedy sin razonamiento, y 84,0% con atencion en CPU.
- Ejecucion en la NPU AMD Ryzen AI (XDNA2) sin GPU dedicada.
- Servidor compatible con la API de OpenAI mediante `flm serve lfm3:1.7b`.
- Capacidades multilingues: no disponible (no se detallan idiomas).

## Casos de uso

- Asistente conversacional local en portatiles con Ryzen AI: el modelo se ejecuta integramente en la NPU con 41 tokens/s a 1k de contexto, lo que permite chat interactivo sin consumo de GPU y con bajo consumo energetico.
- Razonamiento matematico en el dispositivo: con un 81,3% en GSM8K sin modo think, es adecuado para resolver problemas aritmeticos de varios pasos en aplicaciones de productividad local, por ejemplo calculo de presupuestos o analisis de facturas.
- Agentes con tool calling en entornos de escritorio: el soporte de function calling en XML estilo Qwen permite conectar el modelo a herramientas locales (calendario, sistema de archivos, APIs internas) mediante el servidor OpenAI-compatible.
- Procesamiento de documentos largos: los 32k tokens de contexto disponibles en FastFlowLM permiten resumir y consultar informes extensos, con un prefill de entre 5.558 y 7.207 tokens/s que acorta el tiempo de carga del contexto.
- Automatizacion de soporte tecnico en el borde: para equipos con Ryzen AI 9 HX 370 o MAX+ PRO 395, el modelo puede gestionar conversaciones multi-turno de clasificacion y respuesta sin enviar datos a la nube.
- Prototipado de pipelines de IA sin GPU: permite desarrollar y validar aplicaciones con la libreria FastFlowLM antes de migrarlas a otros runtimes o modelos mayores, aprovechando la misma interfaz OpenAI.
- Evaluacion de cuantizacion y despliegue hibrido CPU/NPU: la variable `LFM3_DECODE=conv` permite comparar calidad frente a rendimiento, algo util para ingenieros que miden el trade-off de precision en inferencia de borde.

## Benchmarks y rendimiento

Rendimiento de FastFlowLM v1.0.18 en NPU exclusivamente. Decodificacion medida en AMD Ryzen AI MAX+ PRO 395; prefill medido con `flm bench` en AMD Ryzen AI 9 HX 370 (Linux XRT).

| Contexto | 1k | 2k | 4k | 8k | 16k | 32k |
|---|---:|---:|---:|---:|---:|---:|
| Decode, tokens/s | 41 | 40 | 39 | 36 | 31 | 24 |
| Prefill, tokens/s | 7207 | 9277 | 9054 | 8033 | 6895 | 5558 |

Precision:

| Test | Referencia PyTorch | FastFlowLM en NPU |
|---|---:|---:|
| Perplejidad WikiText-2 (6,1k tokens) | 19,23 | 20,16 |
| GSM8K, primeras 150 preguntas (greedy, sin razonamiento) | no disponible | 81,3% |

Con las capas de atencion en CPU (`LFM3_DECODE=conv`), GSM8K sube a 84,0% a menor velocidad de decodificacion. La salida greedy sobre los prompts dorados del proyecto es identica a la referencia.

## Requisitos de hardware

- Requiere una NPU AMD Ryzen AI basada en XDNA2; no funciona sin el runtime FastFlowLM 1.0.11 o superior.
- Tamano del repositorio: 1,6 GB, correspondiente a los pesos Q4_0 / Q4_1 convertidos a `model.q4nx`.
- Procesadores de referencia en las mediciones: AMD Ryzen AI MAX+ PRO 395 y Ryzen AI 9 HX 370.
- No se ha medido en GPU dedicadas: el paquete no incluye pesos en safetensors ni GGUF listos para ejecutar en CUDA, aunque el modelo base LFM3-1.7B se distribuye por separado en GGUF.
- Modo de despliegue hibrido: `LFM3_DECODE=conv` ejecuta la atencion en CPU para mejorar la precision.
- Despliegue: CLI (`flm run lfm3:1.7b`) y servidor compatible con OpenAI (`flm serve lfm3:1.7b`).
- Latencia y throughput: los recogidos en la tabla de benchmarks (41 a 24 tokens/s de decodificacion y 5.558 a 9.277 tokens/s de prefill segun contexto).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Ejecucion | Licencia |
|---|---|---|---|---|
| FastFlowLM/LFM3-1.7B-NPU2 | 1,7B | 32k en FastFlowLM (256k en arquitectura) | NPU AMD XDNA2 | LFM Open License v1.0 |
| LiquidAI/LFM3-1.7B | 1,7B | no disponible | GPU/CPU con runtimes estandar | LFM Open License v1.0 |
| LFM3-1.7B-GGUF (QAD-Q4_0) | 1,7B | no disponible | CPU/GPU via GGUF | LFM Open License v1.0 |

No se dispone de datos comparativos de rendimiento frente a otros modelos de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Exclusividad de hardware: solo se ejecuta en la NPU AMD Ryzen AI (XDNA2) con FastFlowLM 1.0.11 o superior; no es portable a otras plataformas.
- La cuantizacion Q4_0 / Q4_1 introduce divergencias de logits frente a la referencia PyTorch, con perplejidad 20,16 frente a 19,23 en WikiText-2.
- La atencion en NPU se ejecuta en bf16, lo que explica parte de esa divergencia; si se requiere maxima precision hay que aceptar la penalizacion de velocidad de `LFM3_DECODE=conv`.
- Modo de razonamiento activado por defecto: debe desactivarse explicitamente cuando se busque la latencia mas baja o se evalue con greedy puro.
- Licencia: LFM Open License v1.0 es gratuita para investigacion y para uso comercial por organizaciones por debajo del umbral de ingresos indicado en la propia licencia; es obligatorio leerla antes de un despliegue comercial. El runtime de FastFlowLM se licencia por separado.
- Idiomas soportados sin documentar, con el riesgo de peor rendimiento fuera del ingles.
- Riesgo de alucinacion inherente a un modelo de 1,7B cuantizado; los resultados de razonamiento y tool calling deben verificarse en produccion.
- Poca traccion en la comunidad: 1.128 descargas y 4 likes en el momento de la consulta, lo que implica soporte limitado ante problemas.
- Referencia a 32k tokens de contexto: el modelo subyacente admite 256k, pero el runtime de FastFlowLM impone el limite practico.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/FastFlowLM/LFM3-1.7B-NPU2
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
- Runtime FastFlowLM: https://github.com/FastFlowLM/FastFlowLM
