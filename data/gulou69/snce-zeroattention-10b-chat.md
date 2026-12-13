# gulou69/SNCE-ZeroAttention-10B-Chat

## Resumen

SNCE-ZeroAttention-10B-Chat es un modelo de lenguaje para generacion de texto desarrollado por el autor independiente gulou69 (usuario gulou99 en GitHub). Pese al "10B" del nombre, la model card indica un total de 417,06 millones de parametros con 182,0 millones activos por token, entrenado sobre un objetivo de 10.000 millones de tokens. Su propuesta tecnica principal es prescindir por completo del mecanismo de atencion: el modelo es un "Pure Zero-Attention SNCE" basado en una memoria recurrente 2D Matrix-FHRR con borrado delta y un escaneo paralelo chunkwise WY, lo que le permite inferencia con estado constante y sin cache KV.

El modelo incorpora ademas un esquema de aislamiento cognitivo denominado SNCE-SchemaIso v3, con dos bancos de ocho esquemas y una compuerta Fisher invariante congelada en la capa 0, orientada al aprendizaje continuo sin olvido catastrofico. La alineacion conversacional se realiza mediante SFT aislado por esquema sobre UltraChat-200k, con la promesa de un "alignment tax" nulo.

Es relevante ahora como experimento de arquitectura: propone una alternativa de coste lineal y memoria O(1) frente a los transformers clasicos, en un momento en que el coste de la cache KV domina el despliegue de contextos largos. No obstante, el estado del repositorio es "training in progress" y no hay benchmarks publicados ni descargas, por lo que debe tratarse como un artefacto de investigacion preliminar, no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pure Zero-Attention SNCE (`SNCESchemaIsoChatModel`), memoria recurrente 2D Matrix-FHRR con borrado delta |
| Parametros totales | 417,06 M |
| Parametros activos | 182,0 M por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en el repositorio) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`) y checkpoints PyTorch `.pt` |

Otras especificaciones declaradas: 16 capas, dimension oculta d = 1024, 8 cabezas Matrix-FHRR, chunk C = 32, tokenizador GPT-2 BPE con tokens especiales de chat `<|im_start|>` y `<|im_end|>`.

## Arquitectura y entrenamiento

La arquitectura abandona la atencion por completo en favor de una memoria asociativa matricial 2D Matrix-FHRR con borrado delta, implementada mediante un escaneo paralelo chunkwise WY exacto con tamano de chunk C = 32. Esto produce inferencia recurrente con estado constante y sin cache KV (O(1)), lo que en teoria elimina el crecimiento de memoria con la longitud de secuencia propio de los transformers. El modelo tiene 16 capas con d = 1024 y 8 cabezas Matrix-FHRR, y solo 182,0 M de sus 417,06 M de parametros se activan por token.

El entrenamiento se estructura en dos etapas. La etapa 1 es un preentrenamiento sobre FineWeb-Edu con un objetivo de 10.000 millones de tokens; en el momento de redactar la model card el ultimo checkpoint publicado corresponde a 2.902 millones de tokens con loss 3,152 (perplejidad 23,38), es decir, el preentrenamiento no habia concluido. La etapa 2 es una alineacion conversacional mediante SFT aislado por esquema (Bank-2) sobre UltraChat-200k. El mecanismo SNCE-SchemaIso v3 combina dos bancos de ocho esquemas con una compuerta Fisher invariante congelada en la capa 0, disenada para preservar el conocimiento previo durante el aprendizaje continuo. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generacion de texto autoregresiva en ingles mediante el pipeline `text-generation`.
- Conversacion multi-turno con formato de chat basado en los tokens especiales `<|im_start|>` y `<|im_end|>`.
- Aprendizaje continuo con aislamiento por esquema, orientado a incorporar nuevas tareas sin degradar las anteriores.
- Inferencia recurrente con memoria constante (sin cache KV), lo que permite secuencias largas sin crecimiento del estado.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Vision, audio o modo de razonamiento explicito (etiquetas think): no disponible.

## Casos de uso

- Investigacion en arquitecturas sin atencion: el modelo sirve como banco de pruebas reproducible para comparar memorias recurrentes Matrix-FHRR frente a atencion clasica en tareas de modelado de lenguaje, dado que se publican checkpoints intermedios y telemetria de routing Fisher.
- Despliegue en entornos con memoria muy limitada: con 417 M de parametros totales y estado O(1), puede ejecutarse en dispositivos de borde o CPUs donde una cache KV creciente seria inviable, siempre que se acepte su calidad actual.
- Experimentos de aprendizaje continuo: el esquema de doble banco de ocho esquemas y la compuerta Fisher de la capa 0 permiten estudiar tecnicas de aislamiento contra el olvido catastrofico al hacer fine-tuning sobre nuevos dominios.
- Generacion de texto en ingles de bajo coste: para prototipos de completado o resumen donde el coste por token y la huella de memoria importan mas que la calidad puntera.
- Evaluacion de alignment tax: la afirmacion de SFT aislado por esquema sin degradacion permite disenar experimentos que midan la perdida de capacidades base tras la alineacion conversacional.
- Docencia y divulgacion: por su tamano reducido y su licencia MIT, es util para explicar mecanismos de memoria recurrente, escaneos paralelos y aislamiento de esquemas en cursos de deep learning.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento declarado es la perdida de preentrenamiento en el checkpoint de 2.902 millones de tokens: loss 3,152 y perplejidad 23,38 sobre FineWeb-Edu.

## Requisitos de hardware

- VRAM estimada para inferencia: con 417,06 M de parametros en FP32, los pesos ocupan aproximadamente 1,67 GB; en FP16/BF16, unos 0,83 GB. El estado recurrente es constante, por lo que no hay cache KV que sumar.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria libre para FP32, incluidas GTX 1650, RTX 3050 o superiores; para entrenamiento o fine-tuning, se recomienda RTX 4090, A100 o H100.
- Cabe holgadamente en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: el autor indica cargar los pesos safetensors con el paquete `snce` del repositorio GitHub gulou99/SNCE-ZeroAttention. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al no ser una arquitectura transformer estandar es poco probable que estos motores lo soporten sin adaptaciones.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Estado |
|---|---|---|---|---|---|
| SNCE-ZeroAttention-10B-Chat | 417,06 M totales / 182,0 M activos | no disponible | Zero-Attention recurrente Matrix-FHRR | MIT | Entrenamiento en curso, sin benchmarks |
| Qwen2.5-0.5B | 494 M | 32.768 tokens | Transformer denso | Apache 2.0 | Publicado y evaluado |
| SmolLM2-360M | 362 M | 8.192 tokens | Transformer denso | Apache 2.0 | Publicado y evaluado |
| Llama 3.2 1B | 1.240 M | 131.072 tokens | Transformer denso | Llama 3.2 Community License | Publicado y evaluado |

La comparativa es aproximada: SNCE se situa en el rango de tamano de los modelos pequenos, pero su propuesta de valor es arquitectonica (memoria O(1), aislamiento por esquema) y no de calidad medida. Los tres alternativos cuentan con evaluaciones publicas y soporte amplio en motores de inferencia, ventajas de las que SNCE carece por ahora.

## Limitaciones y advertencias

- El nombre "10B" es enganoso: hace referencia al objetivo de 10.000 millones de tokens de preentrenamiento, no al numero de parametros (417,06 M).
- El entrenamiento esta en curso: el ultimo checkpoint documentado corresponde a 2.902 de 10.000 millones de tokens, con perplejidad 23,38, un valor alto para estandares actuales.
- No hay benchmarks publicados, ni descargas, ni likes en Hugging Face; no existe evidencia externa de calidad.
- Solo soporta ingles; no se documenta capacidad multilingue.
- No se especifica la longitud de contexto soportada.
- No hay soporte documentado de tool calling, agentes ni vision.
- Al no ser una arquitectura transformer estandar, la integracion con ecosistemas habituales (vLLM, llama.cpp, Ollama, TGI, transformers) requiere codigo propio del autor; el riesgo de mantenimiento es alto.
- Riesgo de alucinacion y sesgos: no evaluado ni documentado; con un preentrenamiento parcial sobre FineWeb-Edu y un SFT sobre UltraChat-200k, es esperable un comportamiento conversacional limitado.
- Licencia MIT: permite uso comercial sin restricciones, pero el autor no ofrece garantias de ningun tipo.
- No apto para produccion en su estado actual: tratarlo como artefacto de investigacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gulou69/SNCE-ZeroAttention-10B-Chat
- Codigo y technical report: https://github.com/gulou99/SNCE-ZeroAttention
