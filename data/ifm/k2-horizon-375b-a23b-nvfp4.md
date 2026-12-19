# IFM/K2-Horizon-375B-A23B-NVFP4

## Resumen

K2-Horizon-375B-A23B-NVFP4 es la version cuantizada en NVFP4 del modelo IFM/K2-Horizon-375B-A23B, un Mixture-of-Experts disperso desarrollado por IFM. El modelo base almacena 376,1B parametros (379,2B incluyendo embeddings de entrada y LM head) y activa 23B por token, con una ventana de contexto nativa de 512K tokens (524.288). Esta variante cuantiza unicamente las capas lineales de los expertos enrutados a NVFP4 (pesos y activaciones), manteniendo en BF16 la atencion, los expertos compartidos, los routers, las tres primeras capas densas y el lm_head.

El modelo esta disenado para cargas de trabajo agenticas de largo horizonte: uso de herramientas, terminal y flujos multi-paso. Segun la model card, iguala o supera a modelos MoE open-weight de hasta 2,6 veces su tamano en benchmarks agenticos y es competitivo con modelos frontera cerrados. Su relevancia actual radica en que combina pesos abiertos (licencia Apache 2.0), datos y codigo de entrenamiento publicos, y una cuantizacion de 4 bits que reduce la huella de memoria y acelera la inferencia en hardware con soporte nativo NVFP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) disperso, transformer; cuantizacion NVFP4 en capas de expertos enrutados |
| Parametros totales | 376,1B (sin embeddings de entrada ni LM head); 379,2B con ellos |
| Parametros activos | 23B por token |
| Longitud de contexto | 524.288 tokens (512K) |
| Tipos de cuantizacion | NVFP4 (pesos y activaciones) en expertos enrutados; BF16 en atencion, expertos compartidos, routers, 3 primeras capas densas y lm_head |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors, 8-bit en el repo) |

## Arquitectura y entrenamiento

El modelo es un Mixture-of-Experts disperso con 376,1B parametros totales y 23B activos por token. La cuantizacion NVFP4 se aplica exclusivamente a las capas lineales de los expertos enrutados, tanto en pesos como en activaciones; el resto de componentes (atencion, expertos compartidos, routers, las tres primeras capas densas y el lm_head) permanecen en BF16. Esta decision de diseno busca concentrar el ahorro de memoria y el aumento de throughput en las capas de mayor coste computacional sin degradar las partes sensibles a la precision.

El entrenamiento del modelo base emplea los datasets IFM/TxT360-v2, IFM/Code-Reasoning, IFM/Math-Reasoning y IFM/Pretrain-Behaviors. La model card indica que el contexto se extendio a 512K durante la fase de midtraining y que todos los checkpoints posteriores a esa fase lo soportan. El codigo de entrenamiento (xllm), el codigo de evaluacion (Eval360) y el acceso a los datos (DATA_NAVIGATOR) son publicos. No se dispone de informacion detallada sobre el numero exacto de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. La model card menciona la futura publicacion de checkpoints intermedios para estudiar la evolucion de capacidades durante el entrenamiento.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento multi-paso y flujos agenticos de largo horizonte.
- Uso de herramientas (tool calling / function calling) y operacion en terminal.
- Razonamiento sobre codigo y matematicas (datasets especificos de Code-Reasoning y Math-Reasoning en el entrenamiento).
- Ventana de contexto de 512K tokens, adecuada para tareas que requieren mantener estado a lo largo de conversaciones o documentos extensos.
- Capacidades multilingues: solo ingles segun la model card.
- No se mencionan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Agentes autonomos de terminal y automatizacion de DevOps: el modelo puede ejecutar secuencias multi-paso de comandos y razonar sobre la salida gracias a su rendimiento en benchmarks de terminal y su contexto de 512K tokens, que permite mantener el historial completo de una sesion larga.
- Asistentes de programacion en pipelines de CI/CD: con soporte de tool calling, puede integrarse en flujos que invocan linters, compiladores o APIs de repositorio y corregir errores de forma iterativa.
- Analisis de documentos extensos: la ventana de 512K tokens permite procesar libros tecnicos, expedientes o bases de codigo completas en una sola pasada sin fragmentacion agresiva.
- Atencion al cliente automatizada multi-turno: el contexto largo y el entrenamiento conversacional permiten gestionar conversaciones prolongadas con historial completo y coherencia entre turnos.
- Razonamiento matematico asistido: el entrenamiento con Math-Reasoning lo hace adecuado para resolver problemas paso a paso en entornos educativos o de analisis financiero.
- Evaluacion y generacion de codigo en produccion: su rendimiento en benchmarks de codigo y su licencia Apache 2.0 permiten desplegarlo en herramientas internas sin restricciones comerciales.
- Investigacion sobre entrenamiento de MoE: la publicacion de datos, codigo y futuros checkpoints intermedios lo convierte en una plataforma para estudiar la evolucion de capacidades durante el entrenamiento.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa frente a modelos open-weight (Nemotron 3 Ultra, Inkling xhigh, MiniMax-M3) y cerrados (GLM 5.2 max, GPT 5.6 Luna max, GPT 5.6 Terra high, Claude Sonnet5 max), pero los valores numericos de esa tabla no estan disponibles en la informacion proporcionada. La model card afirma que el modelo iguala o supera a MoE open-weight de hasta 2,6 veces su tamano en benchmarks agenticos y que es competitivo con modelos frontera cerrados. La version NVFP4 muestra, segun el autor, un rendimiento ligeramente inferior al modelo BF16 original en sus evaluaciones.

No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta. El repo ocupa 229,6 GB en safetensors cuantizados; la cuantizacion NVFP4 de los expertos enrutados reduce la huella respecto al BF16, pero no se proporcionan cifras de VRAM por configuracion.
- GPU recomendadas: NVIDIA Blackwell (serie B) o posteriores con soporte nativo NVFP4, segun la model card. No se indica compatibilidad con generaciones anteriores para esta variante cuantizada.
- Cabe en GPU consumer: no disponible. El tamano del modelo y el requisito de hardware Blackwell hacen improbable su despliegue en GPU consumer convencionales, pero no se confirma en la informacion disponible.
- Opciones de despliegue: transformers (libreria declarada); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible. La model card indica que la cuantizacion NVFP4 habilita inferencia mas rapida en hardware compatible, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| K2-Horizon-375B-A23B-NVFP4 | 376,1B totales / 23B activos | 512K | Apache 2.0 | Pesos abiertos (HF) | Competitivo con frontera cerrada segun el autor; ligeramente inferior al BF16 |
| Nemotron 3 Ultra | no disponible | no disponible | no disponible | Open-weight | Comparado en la tabla de la model card |
| MiniMax-M3 | no disponible | no disponible | no disponible | Open-weight | Comparado en la tabla de la model card |
| Inkling (xhigh) | no disponible | no disponible | no disponible | Open-weight | Comparado en la tabla de la model card |

Los datos de parametros, contexto y licencia de los modelos comparables no estan disponibles en la informacion proporcionada. La model card situa a K2-Horizon-375B-A23B como igual o superior a MoE open-weight de hasta 2,6 veces su tamano en benchmarks agenticos.

## Limitaciones y advertencias

- Solo soporta ingles; no hay soporte multilingue declarado.
- La cuantizacion NVFP4 introduce una degradacion ligera de rendimiento respecto al modelo BF16 original, segun el propio autor.
- Requiere GPU NVIDIA Blackwell (serie B) o posterior con soporte nativo NVFP4; no es desplegable en hardware anterior sin conversiones adicionales no documentadas.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan tasas especificas.
- Sesgos conocidos: no disponible.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero el modelo solo ha sido evaluado en ingles.
- El recuento de parametros del sidebar de Hugging Face no coincide con el numero real de parametros porque los tensores cuantizados van empaquetados con tensores de escala adicionales.
- El modelo base es un checkpoint final; los checkpoints intermedios aun no estan publicados en el momento de la informacion disponible.
- No se documentan limitaciones especificas de contexto mas alla de los 512K tokens nativos.

## Enlaces

- Hugging Face: https://huggingface.co/IFM/K2-Horizon-375B-A23B-NVFP4
- Modelo base: https://huggingface.co/IFM/K2-Horizon-375B-A23B
- Codigo de entrenamiento: https://github.com/ifm-ai/xllm
- Codigo de evaluacion: https://github.com/ifm-ai/Eval360
- DATA_NAVIGATOR: https://github.com/ifm-ai/DATA_NAVIGATOR
- Coleccion de datos de entrenamiento: https://huggingface.co/collections/IFM/k2-horizon-training-data
- Paper: arxiv:2611.21003
