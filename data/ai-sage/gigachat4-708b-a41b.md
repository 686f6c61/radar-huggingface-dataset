# ai-sage/GigaChat4-708B-A41B

## Resumen

GigaChat 4 es el modelo insignia de la familia GigaChat, desarrollado por ai-sage (el equipo de Sber vinculado a la plataforma GigaChat). Se trata de un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con 708.000 millones de parametros totales y 41.000 millones activos por token, disenado para conversacion multilingue, tareas agenticas de multiples pasos, tool calling, salidas estructuradas, razonamiento matematico, generacion de codigo y respuesta sobre documentos largos.

Su principal innovacion arquitectonica es la combinacion de atencion hibrida: intercala capas de GatedDeltaNet (atencion lineal con estado recurrente de tamano fijo) y capas de DeepSeek Sparse Attention (DSA) sobre MLA en una proporcion 3:1. Esto le permite alcanzar una ventana de contexto de 1.048.576 tokens manteniendo un coste de atencion controlado. Ademas, unifica en un unico checkpoint los modos "instant" y "reasoning", seleccionables por peticion, a diferencia de GigaChat 3.5, que requeria checkpoints separados.

El modelo se distribuye bajo licencia MIT, lo que facilita su adopcion comercial, y esta disponible en FP8 (este repositorio), BF16, GGUF y version base. Incorpora decodificacion especulativa mediante un drafter MTP recurrente de estilo EAGLE-3 y un drafter independiente DFlash2, orientados a acelerar la generacion autoregresiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con atencion GatedDeltaNet + DeepSeek Sparse Attention (MLA) |
| Parametros totales | 710.235.315.584 (~708B) |
| Parametros activos | 41B por token |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | FP8 (este repo), BF16; GGUF disponible en repo separado |
| Idiomas soportados | Ruso (ru), ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (custom_code) |

## Arquitectura y entrenamiento

El backbone consta de 64 capas decodificadoras con tamano oculto de 7.168. De ellas, 48 son capas de atencion lineal (GatedDeltaNet) y 16 son capas de atencion dispersa (DSA), intercaladas en proporcion 3:1. Cada capa MoE combina un experto compartido con 256 expertos enrutados, de los que se activan 8 por token; las 3 primeras capas decodificadoras usan FFN densas. Las capas DSA seleccionan 2.048 tokens por consulta, lo que permite recuperar informacion de contextos muy largos sin atencion cuadratica completa. La ventana de contexto se amplio de forma progresiva de 32K a 128K y finalmente a 1M tokens; DSA se introdujo a 128K mediante entrenamiento solo del indexer, seguido de optimizacion conjunta del indexer y el backbone a 1M.

El entrenamiento incorpora varias tecnicas de estabilidad: Progressive residual warm-up (ProRes) para controlar el crecimiento de activaciones, z-loss especifico por proyeccion y softcapping de logits para limitar valores extremos, y Dynamic learning-rate rescaling (DLR) para corregir desequilibrios persistentes de carga entre expertos. Tras el ajuste supervisado, se entrenaron modelos expertos con aprendizaje por refuerzo en matematicas, codigo, uso de herramientas y flujos agenticos multiturno, que luego se consolidaron en un unico modelo mediante destilacion on-policy multi-profesor; el optimizador empleado en esta fase fue Muon. El modelo incluye una capa MTP integrada que se reutiliza de forma recurrente para decodificacion especulativa, ademas del drafter externo DFlash2 (cinco capas BF16 que predicen bloques de ocho posiciones).

## Capacidades

- Generacion de texto conversacional multilingue (ruso e ingles).
- Razonamiento en modo "reasoning" y respuestas rapidas en modo "instant", seleccionables por peticion sobre el mismo checkpoint.
- Razonamiento matematico y resolucion de problemas de multiples pasos.
- Generacion y comprension de codigo.
- Tool calling y function calling.
- Salidas estructuradas (structured output).
- Flujos agenticos multiturno y razonamiento multi-paso.
- Respuesta sobre documentos largos gracias a la ventana de 1M tokens.
- Decodificacion especulativa integrada (MTP recurrente y DFlash2) para acelerar la inferencia.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multiturno con contexto muy largo (hasta 1M tokens) para conservar historial de cliente, politicas y documentacion en una sola ventana, alternando modo instant para respuestas rapidas y modo reasoning para casos complejos.
- Agentes autonomos con uso de herramientas: soporta tool calling y function calling, por lo que puede integrarse en orquestadores de agentes que encadenen busquedas, llamadas a APIs y ejecucion de acciones en multiples pasos.
- Generacion de codigo en produccion: admite salidas estructuradas y tool use, lo que permite integrarlo en pipelines de CI/CD para generacion de parches, revision de codigo o creacion de tests con formato de salida controlado.
- Analisis de documentos extensos: con 1M tokens de contexto y atencion dispersa DSA, es adecuado para resumir, extraer datos o responder preguntas sobre contratos, informes o bases de conocimiento completas sin trocear el contenido.
- Razonamiento matematico y analisis tecnico: el modo reasoning, entrenado con RL en matematicas, sirve para resolver problemas de varios pasos y verificar calculos en herramientas de analisis.
- Asistentes internos bilingues ruso-ingles: para organizaciones que operan en ambos idiomas, el modelo cubre conversacion, resumen y extraccion de informacion en las dos lenguas soportadas.
- Extraccion de datos estructurados: gracias a las salidas estructuradas, puede convertir texto libre en JSON u otros esquemas para alimentar bases de datos o sistemas ETL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks completos en la informacion disponible; la model card referencia tablas de evaluacion que no se incluyen en el extracto proporcionado.

## Requisitos de hardware

- El repositorio FP8 ocupa 726,2 GB, por lo que la inferencia en FP8 requiere del orden de 700 GB o mas de memoria agregada; no cabe en una sola GPU comercial.
- El checkpoint BF16 (repo base) duplica aproximadamente ese tamano, lo que exige multiples aceleradores de alta gama.
- Despliegue recomendado en nodos multi-GPU con GPUs de centro de datos (H100, H200, A100 de 80 GB) usando paralelismo tensorial y/o de expertos.
- La variante GGUF permite cuantizaciones mas agresivas para reducir requisitos, aunque un modelo de 708B sigue siendo inviable en GPUs de consumo individuales; el uso en consumer requiere offloading a RAM/CPU y es poco practico.
- Opciones de despliegue: SGLang (hay cookbook oficial para GigaChat 4), vLLM y llama.cpp/Ollama para las variantes GGUF.
- La decodificacion especulativa (MTP recurrente o DFlash2) mejora el throughput reduciendo pasos de generacion; no se dispone de cifras concretas de latencia o tokens por segundo en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GigaChat4-708B-A41B | 708B / 41B | 1M | MIT | HF (FP8, BF16, GGUF, base) |
| Modelos MoE de la misma escala (p. ej. familia DeepSeek) | no disponible en la informacion | no disponible | no disponible | no disponible |
| Modelos densos de ~70B | ~70B | variable | variable | no disponible |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Idiomas soportados limitados a ruso e ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en modo instant y en tareas de recuperacion sobre contextos muy largos.
- Sesgos potenciales derivados de los datos de entrenamiento, no documentados en el extracto disponible.
- El enorme tamano (708B) implica costes de despliegue elevados y requisitos de memoria muy altos; no es adecuado para entornos con recursos limitados.
- Aunque la licencia es MIT, conviene revisar el archivo LICENSE.txt del repositorio para confirmar terminos exactos de uso comercial.
- El uso de custom_code requiere confiar en el codigo de modelado publicado; auditar antes de desplegar en produccion.
- La ventana de 1M tokens no garantiza recuperacion perfecta de informacion en todo el contexto; DSA selecciona 2.048 tokens por consulta, lo que puede omitir detalles relevantes en documentos extremadamente largos.

## Enlaces

- Hugging Face (FP8): https://huggingface.co/ai-sage/GigaChat4-708B-A41B
- Variante GGUF: https://huggingface.co/ai-sage/GigaChat4-708B-A41B-GGUF
- Variante BF16: https://huggingface.co/ai-sage/GigaChat4-708B-A41B-bf16
- Variante base: https://huggingface.co/ai-sage/GigaChat4-708B-A41B-base
- Checkpoints intermedios: https://huggingface.co/ai-sage/GigaChat4-708B-A41B-checkpoints
- Coleccion de modelos: https://huggingface.co/collections/ai-sage/gigachat-4
- Informe tecnico: https://github.com/salute-developers/gigachat4/blob/main/GigaChat_4.pdf
- Blog: https://giga.chat/blog/en
- GitHub: https://github.com/salute-developers/gigachat4
- SGLang Cookbook: https://docs.sglang.io/cookbook/autoregressive/GigaChat/GigaChat4
