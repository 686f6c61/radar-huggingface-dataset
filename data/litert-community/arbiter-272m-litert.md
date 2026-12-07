# litert-community/arbiter-272m-litert

## Resumen

ARBITER-272M (Attentive Relational Bidirectional Impartial Typed Encoder for Reasoning) es un encoder relacional compacto de 272 millones de parámetros desarrollado por Spectral AI Lab. A diferencia de los modelos generativos habituales, no emplea decodificación autorregresiva: realiza una única pasada hacia delante para resolver tareas de decisión estructurada sobre un conjunto cerrado de opciones (selección tipo `choice`, verificación booleana `noul` y gradación ordinal `score`). Su backbone deriva de EmbeddingGemma-2 y añade una cabeza de decisión basada en Set-Attention y Dynamic HyperFiLM.

La versión aquí descrita es la conversión oficial a LiteRT (`.tflite`) publicada por la comunidad `litert-community`, empaquetada para despliegue on-device en CPU mediante XNNPACK. Se ofrecen dos artefactos cuantizados: INT8 dinámico (298,6 MiB) e INT4 dinámico blockwise-32 (169,2 MiB), ambos con firmas multi-secuencia (`seq256`, `seq512`, `seq1024`) y hasta 16 opciones candidatas por consulta.

Su relevancia radica en el nicho: permite clasificación, enrutamiento y verificación deterministas en dispositivos sin GPU, sin dependencia de PyTorch ni de la librería Transformers, con latencias del orden de 177-229 ms por consulta en CPU. Es una alternativa práctica a los LLM generativos cuando el problema se reduce a elegir entre alternativas predefinidas con una probabilidad calibrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder bidireccional tipo transformer (backbone EmbeddingGemma-2) con cabeza Set-Attention y Dynamic HyperFiLM |
| Parametros totales | 272 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256, 512 o 1024 tokens segun firma (`seq256`, `seq512`, `seq1024`) |
| Tipos de cuantizacion | INT8 dinamico channelwise; INT4 dinamico blockwise-32 |
| Idiomas soportados | no disponible |
| Licencia | Pesos: Gemma Terms of Use; codigo y arquitectura: Apache 2.0 |
| Formato de pesos | `.tflite` (LiteRT flatbuffer multi-firma); original en safetensors BF16 |
| Tamano de artefactos | INT8: 298,6 MiB; INT4: 169,2 MiB; tokenizer: 31 MiB |
| Opciones maximas por consulta | 16 (`K_max = 16`) |
| Tipos de tarea | `choice` (0), `noul` (1), `score` (2) |
| Batch estatico | 1 |
| Libreria | `ai-edge-litert` |

## Arquitectura y entrenamiento

El modelo es un encoder bidireccional construido sobre el backbone de EmbeddingGemma-2, al que se le añade una cabeza de decisión específica: Set-Attention para procesar de forma permutacionalmente invariante el conjunto de opciones candidatas, y Dynamic HyperFiLM para modular las representaciones en función del tipo de tarea (`choice`, `noul`, `score`). La salida es una distribución softmax enmascarada sobre las 16 posiciones de opción, junto con los logits enmascarados (con `-1e4` en las posiciones de relleno). No hay generación de tokens: el modelo produce directamente una probabilidad por opción en una sola pasada.

El ajuste fino se realizó sobre conjuntos de datos estructurados de decisión, públicos y sintéticos, derivados de benchmarks NLP y de escenarios sintéticos de enrutamiento y verificación empresarial. Según la model card, los datos fueron revisados y depurados para eliminar información personal identificable. No se detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO. La conversión a LiteRT se realizó con `litert-torch==0.10.0` y `ai-edge-quantizer==0.10.1`, exportando firmas para 256, 512 y 1024 tokens y cuantización dinámica.

## Capacidades

- Selección estructurada entre opciones (`choice`): devuelve la opción elegida, la confianza y el vector completo de probabilidades.
- Verificación booleana (`noul`): evalúa si una condición se cumple sobre el contexto dado.
- Gradación ordinal (`score`): asigna una puntuación ordenada entre opciones predefinidas.
- Procesamiento de hasta 16 opciones candidatas por consulta con enmascaramiento de relleno.
- Inferencia en una sola pasada sin decodificación autorregresiva.
- Ejecución on-device en CPU mediante XNNPACK, sin PyTorch ni Transformers.
- Soporte de contexto hasta 1024 tokens según la firma seleccionada.
- No soporta tool calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido (no disponible en la información).

## Casos de uso

- Enrutamiento de tickets de soporte: clasificar una reclamación entrante entre equipos predefinidos (logística, facturación, técnico) usando `choice` con las descripciones de cada equipo como opciones; el vector de probabilidades permite derivar a revisión humana si la confianza es baja.
- Verificación de afirmaciones en formularios: comprobar con `noul` si una declaración del usuario es consistente con el contexto aportado antes de aceptar un trámite.
- Moderación de contenido con criterios ordinales: usar `score` para asignar un nivel de severidad (permitido, revisar, bloquear) a un texto corto, con umbrales ajustables sobre la probabilidad.
- Clasificación de intenciones en asistentes de voz embebidos: con 169,2 MiB en INT4 cabe en smartphones y wearables, resolviendo la intención entre un conjunto fijo de comandos sin conexión a la nube.
- Triaje clínico o administrativo offline: seleccionar la categoría de derivación de un caso a partir de una descripción breve, en entornos sin conectividad y con requisitos de privacidad estrictos.
- Etiquetado automático de datasets: preasignar categorías entre opciones fijas a grandes volúmenes de textos cortos, con el modelo INT8 en CPU de servidor, usando la confianza para filtrar los casos dudosos.
- Control de calidad en pipelines de datos: verificar con `noul` que un registro cumple una condición declarada (por ejemplo, que el campo de dirección es coherente con el país) antes de ingerirlo.

## Benchmarks y rendimiento

Evaluación sobre 60 preguntas estratificadas (20 `choice`, 20 `noul`, 20 `score`) del conjunto ARBITER, comparando PyTorch FP32 con las conversiones LiteRT en CPU:

| Modelo | Tamano (MiB) | Precision gold | Acuerdo vs PyTorch | MAE de probabilidad | Latencia mediana (CPU) | Latencia P95 (CPU) |
|---|---|---|---|---|---|---|
| PyTorch FP32 (BF16 en disco) | 518,9 | 68,3% | 100,0% | 0,00000 | 80,8 ms | 86,9 ms |
| LiteRT dynamic INT8 | 298,6 | 66,7% | 95,0% | 0,00871 | 177,0 ms | 177,6 ms |
| LiteRT dynamic INT4 | 169,2 | 66,7% | 86,7% | 0,04395 | 229,1 ms | 233,5 ms |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Inferencia exclusivamente en CPU en esta conversión; no se documenta soporte GPU o NPU.
- VRAM: no aplica; el modelo INT8 ocupa 298,6 MiB en disco y el INT4 169,2 MiB, con requisitos de RAM del mismo orden más el tokenizer (31 MiB).
- Cabe en cualquier smartphone o dispositivo embebido moderno; el INT4 está pensado para equipos con restricciones de almacenamiento y memoria.
- Latencia medida en CPU: 177 ms (INT8) y 229 ms (INT4) de mediana por consulta con `seq` correspondiente al benchmark.
- Despliegue mediante `ai-edge-litert` (runtime LiteRT) y el paquete `spectral-arbiter[litert]`; no requiere vLLM, llama.cpp, Ollama ni TGI.
- El modelo original en safetensors puede ejecutarse con PyTorch (80,8 ms de mediana en el mismo benchmark), pero la ruta LiteRT elimina esa dependencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Despliegue |
|---|---|---|---|---|---|
| ARBITER-272M (LiteRT) | 272 M | 256/512/1024 | Decision estructurada sobre opciones | Gemma Terms (pesos) / Apache 2.0 (codigo) | On-device CPU, `.tflite` |
| EmbeddingGemma-2 (backbone base) | no disponible | no disponible | Embeddings de texto | Gemma Terms | PyTorch, LiteRT, etc. |
| Clasificadores BERT-base fine-tuned | ~110 M | 512 | Clasificacion cerrada | Apache 2.0 (tipico) | PyTorch, ONNX, LiteRT |
| LLM generativos pequenos (p. ej. Gemma 2B) | ~2 B | varios miles | Generacion y razonamiento | Gemma Terms | GPU/CPU, multiples runtimes |

No se dispone de datos comparativos de rendimiento frente a estas alternativas en la información proporcionada; la comparación se limita a parámetros, contexto, licencia y vía de despliegue.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre, solo distribuciones sobre opciones predefinidas; no sirve para chat, resumen ni generación de código.
- El conjunto de opciones está limitado a 16 por consulta y el contexto a 1024 tokens como máximo.
- Idiomas soportados no documentados; el rendimiento fuera del inglés es incierto.
- La cuantización INT4 reduce el acuerdo con PyTorch al 86,7% y eleva el MAE de probabilidad a 0,04395, lo que puede afectar a umbrales de confianza finos; se recomienda INT8 si la calibración es crítica.
- Sesgos conocidos no documentados; al entrenarse con datos sintéticos de enrutamiento empresarial, puede no generalizar a dominios muy distintos.
- Riesgo de alucinación estructural: el modelo siempre devuelve una opción, aunque ninguna sea adecuada; conviene usar la confianza y un umbral de rechazo.
- Licencia de pesos sujeta a los Gemma Terms of Use, con posibles restricciones para uso comercial; verificar antes de producción.
- El repositorio muestra 0 descargas y 1 like en el momento de la consulta; es una publicación reciente y poco validada por la comunidad.
- No se documentan garantías de calibración fuera del conjunto de benchmark del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/arbiter-272m-litert
- Modelo base: https://huggingface.co/spectral-ai-lab/arbiter-272m
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Repositorio de codigo (licencia Apache 2.0): https://github.com/spectral-ai-lab/arbiter/blob/main/LICENSE
