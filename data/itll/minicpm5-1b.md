# ITLL/MiniCPM5-1B

## Resumen

MiniCPM5-1B es el primer modelo de la serie MiniCPM5, desarrollado por OpenBMB (el repositorio de Hugging Face aparece bajo el identificador ITLL, pero la model card y todos los enlaces apuntan al ecosistema OpenBMB/MiniCPM). Se trata de un transformer denso de 1.080.632.832 parametros totales (679.552.512 no pertenecientes a embeddings) disenado para despliegue local, en dispositivo y en entornos con recursos limitados, con un contexto nativo de 131.072 tokens.

El modelo resuelve el problema de disponer de un asistente compacto que combine razonamiento deliberado y respuesta rapida en un unico checkpoint, ademas de soporte nativo de tool calling y generacion de codigo. Emplea la arquitectura estandar `LlamaForCausalLM` con 24 capas y atencion GQA (16 cabezas para Q y 2 para KV), lo que reduce la huella de memoria en inferencia.

Su relevancia actual radica en que compite en la clase de 1B parametros con alternativas como Qwen3-0.6B, Qwen3.5-0.8B o LFM2.5-1.2B, y el autor declara SOTA open source dentro de ese conjunto de comparacion, con ventaja mas marcada en uso de herramientas, generacion de codigo y razonamiento dificil. Se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso causal, `LlamaForCausalLM` |
| Parametros totales | 1.080.632.832 |
| Parametros activos | no aplica (modelo denso) |
| Parametros no-embedding | 679.552.512 |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | BF16 (release oficial); GGUF para llama.cpp/Ollama/LM Studio; MLX 4-bit para Apple Silicon |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF y MLX en repositorios derivados |
| Capas | 24 |
| Cabezas de atencion (GQA) | 16 para Q, 2 para KV |
| Tamano del repositorio | 2.2 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal denso convencional con 24 capas y atencion con query grouping (GQA) de 16 cabezas para queries y 2 para claves/valores, lo que reduce el coste de memoria del KV cache en contextos largos. El modelo tiene 1.080 millones de parametros totales, de los cuales 679,5 millones son no-embedding, lo que indica un vocabulario de embeddings relativamente grande respecto al cuerpo del modelo.

El entrenamiento sigue la receta de gestion de datos por niveles UltraData, en tres fases: preentrenamiento base (con fase estable y fase de decay), mid-training para reforzar capacidades objetivo y adaptar la distribucion de datos, y post-entrenamiento en tres pasos. El post-entrenamiento comienza con SFT sobre 200.000 millones de tokens de razonamiento profundo y 200.000 millones de tokens de SFT hibrido, seguido de entrenamiento con RL con profesores especializados en matematicas, codigo, QA a libro cerrado y escritura, y finalmente destilacion on-policy (OPD) para consolidar esos profesores en un unico modelo de publicacion. El corpus de entrenamiento se publica junto al modelo (Ultra-FineWeb, Ultra-FineWeb-L3, UltraData-Math y UltraData-SFT-2605). Una innovacion destacable es el modo de razonamiento hibrido integrado en la plantilla de chat mediante etiquetas think, conmutables con el parametro `enable_thinking`, de modo que el mismo checkpoint sirve como asistente rapido y como razonador deliberado.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento hibrido: modo con etiquetas think (deliberado) y modo sin ellas (respuesta rapida), seleccionable por parametro.
- Razonamiento matematico y resolucion de problemas de varios pasos.
- Generacion de codigo y asistencia a agentes de programacion.
- Tool calling / function calling nativo, orientado a flujos de agentes.
- Razonamiento multi-paso y uso de herramientas en cadena.
- Soporte de contexto largo nativo de 131.072 tokens.
- Despliegue en dispositivo y entornos edge gracias a su tamano reducido.
- Capacidades multilingues limitadas a ingles y chino.
- No se mencionan capacidades de vision ni audio en la informacion disponible.

## Casos de uso

- Asistente local en escritorio: el modelo puede ejecutarse en un portatil o equipo de sobremesa para tareas de conversacion y productividad, como demuestra el proyecto MiniCPM Desk Pet, que lo usa como motor de un asistente de escritorio local.
- Agente de programacion en IDE: con tool calling nativo y modo de razonamiento, puede integrarse en editores o pipelines para generar parches, explicar codigo y encadenar llamadas a herramientas de compilacion o test.
- Automatizacion de atencion al cliente: su ventana de 131.072 tokens permite mantener conversaciones multi-turno con historial extenso y documentacion adjunta sin truncar el contexto.
- Procesamiento de documentos largos: resumen, extraccion y QA sobre contratos, informes o manuales que superen decenas de miles de tokens, aprovechando el contexto nativo.
- Razonamiento matematico asistido: resolucion de problemas paso a paso en modo think para entornos educativos o herramientas de calculo, con la posibilidad de desactivar el razonamiento para respuestas rapidas.
- Despliegue en dispositivos edge: gracias a sus 1.080 millones de parametros y a las variantes GGUF y MLX 4-bit, puede ejecutarse en moviles, Raspberry Pi o portatiles Apple Silicon en escenarios sin conectividad.
- Fine-tuning especializado: al publicarse los checkpoints Base y SFT y los datasets de entrenamiento, es viable adaptarlo a dominios concretos con recursos modestos.
- Clasificacion y extraccion de informacion en pipelines: su tamano permite desplegarlo en vLLM o TGI con alta concurrencia para tareas de etiquetado y extraccion estructurada.

## Benchmarks y rendimiento

El autor declara SOTA open source en la clase de 1B parametros frente a LFM2.5-1.2B-Thinking, Qwen3-0.6B (modo think) y Qwen3.5-0.8B (modo think), con ventaja mas visible en uso de herramientas, generacion de codigo y razonamiento dificil. Sin embargo, los resultados numericos concretos se presentan unicamente en imagenes (graficas de leaderboard y radar) en la model card, no como tabla de valores en la informacion disponible.

No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 2,2 GB para los pesos (1.080 millones de parametros a 2 bytes), mas el KV cache del contexto utilizado.
- VRAM estimada en cuantizacion 4-bit (GGUF/MLX): en torno a 0,6-0,8 GB para los pesos, apto para dispositivos con memoria muy limitada.
- El KV cache crece con el contexto: con GQA de 2 cabezas KV y 24 capas, el coste por token es reducido, pero a 131.072 tokens el cache puede superar varios GB en BF16.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente en BF16; en entornos de servidor, A100, H100 o L40S permiten alta concurrencia.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer con al menos 4 GB de VRAM en BF16 y en menos de 2 GB en cuantizacion 4-bit.
- Opciones de despliegue: transformers, vLLM, TGI, llama.cpp, Ollama, LM Studio y MLX (Apple Silicon).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MiniCPM5-1B | 1,08B | 131.072 | Apache 2.0 | HF, ModelScope, GGUF, MLX | Razonamiento hibrido, tool calling, SOTA declarado en su clase |
| Qwen3-0.6B | 0,6B | no disponible en la informacion | no disponible en la informacion | HF | Baseline citado por el autor en modo think |
| Qwen3.5-0.8B | 0,8B | no disponible en la informacion | no disponible en la informacion | HF | Baseline citado por el autor en modo think |
| LFM2.5-1.2B-Thinking | 1,2B | no disponible en la informacion | no disponible en la informacion | HF | Baseline citado por el autor; orientado a razonamiento |

Los datos de rendimiento comparado no se proporcionan de forma numerica en la informacion disponible; el autor solo afirma superioridad cualitativa en su conjunto de comparacion.

## Limitaciones y advertencias

- Idiomas: solo se declaran ingles y chino; el rendimiento en castellano no esta garantizado ni evaluado.
- Riesgo de alucinacion: inherente a modelos de 1B parametros, especialmente en QA a libro cerrado y tareas de conocimiento factual.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible; al entrenarse sobre corpus web (Ultra-FineWeb) es probable que herede sesgos de esas fuentes.
- Contexto largo: aunque soporta 131.072 tokens, el rendimiento efectivo en contextos muy largos no se cuantifica en la informacion disponible y el coste de KV cache crece con el contexto.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las licencias de los datasets derivados si se redistribuye el modelo o se reentrena.
- El repositorio ITLL/MiniCPM5-1B aparece con 0 descargas y 0 likes y fue creado en diciembre de 2026; el repositorio oficial de referencia es openbmb/MiniCPM5-1B, por lo que conviene verificar la procedencia de esta copia antes de usarla en produccion.
- Modelo denso de 1B: no debe esperarse paridad con modelos de 7B o superiores en tareas de conocimiento amplio o razonamiento muy complejo.

## Enlaces

- Hugging Face (copia ITLL): https://huggingface.co/ITLL/MiniCPM5-1B
- Hugging Face (oficial): https://huggingface.co/openbmb/MiniCPM5-1B
- ModelScope: https://www.modelscope.cn/models/OpenBMB/MiniCPM5-1B
- Checkpoint SFT: https://huggingface.co/openbmb/MiniCPM5-1B-SFT
- Checkpoint Base: https://huggingface.co/openbmb/MiniCPM5-1B-Base
- GGUF: https://huggingface.co/openbmb/MiniCPM5-1B-GGUF
- MLX 4-bit: https://huggingface.co/openbmb/MiniCPM5-1B-MLX
- GitHub: https://github.com/OpenBMB/MiniCPM
- MiniCPM Desk Pet: https://github.com/OpenBMB/MiniCPM-Desk-Pet
- Demo online: https://huggingface.co/spaces/openbmb/MiniCPM5-1B-Demo
- Documentacion (chino): https://openbmb.cn/docs/
- UltraData: https://ultradata.openbmb.cn/
- Dataset Ultra-FineWeb: https://huggingface.co/datasets/openbmb/Ultra-FineWeb
- Dataset Ultra-FineWeb-L3: https://huggingface.co/datasets/openbmb/Ultra-FineWeb-L3
- Dataset UltraData-Math: https://huggingface.co/datasets/openbmb/UltraData-Math
- Dataset UltraData-SFT-2605: https://huggingface.co/datasets/openbmb/UltraData-SFT-2605
- MiniCPM Tech Report: https://arxiv.org/pdf/2506.07900
- UltraData Tiered Data Management: https://arxiv.org/pdf/2602.09003
