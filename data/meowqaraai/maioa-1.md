# MeowqaraAI/maioa-1

## Resumen

MAIOA 1 (MNAI All In One AI) es un modelo experimental de aproximadamente 0,1B de parametros desarrollado por MeowqaraAI (MeowSamOPDZN Studio), entrenado desde cero y publicado en Hugging Face bajo licencia MIT. Se presenta como un modelo multimodal "any-to-any" con pipeline de generacion de texto, aunque la model card solo describe con detalle su backbone de texto y su uso conversacional.

Su arquitectura es un transformer de tipo Mixture of Experts (MoE) con 48 expertos por capa, 2 expertos enrutados activos por token y 1 experto compartido, entrenado con FSDP. El entrenamiento combino una fase de preentrenamiento de unos 500M de tokens sobre FineWeb, FineWeb-Edu y MeowWeb-0.2, seguida de fine-tuning en matematicas, ciencia y un ajuste final de identidad y chat.

Es relevante como ejemplo de un modelo MoE pequeno entrenado integramente desde cero y publicado con su pipeline de datos, util para experimentacion educativa y como referencia de arquitecturas MoE de baja escala. Sus propios autores lo describen como un modelo pequeno y experimental, con capacidad limitada en matematicas y restringido practicamente al ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) sobre backbone transformer tipo Llama |
| Parametros totales | ~0,1B (backbone de texto) |
| Parametros activos | 2 de 48 expertos enrutados por token + 1 experto compartido (numero de parametros activos no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato propietario `.maio` MoGS, descrito como mezcla de GGUF y SafeTensor) |
| Idiomas soportados | Ingles (y algo de Hinglish segun la model card) |
| Licencia | MIT |
| Formato de pesos | SafeTensor y `.maio` (MoGS, Mixture of GGUF and SafeTensor) |

## Arquitectura y entrenamiento

El backbone de texto es un transformer con capas MoE: cada capa contiene 48 expertos, de los que se enrutan 2 por token, mas 1 experto compartido siempre activo. El modelo se entreno desde cero con FSDP (Fully Sharded Data Parallel) y el repositorio ocupa aproximadamente 0,7 GB.

El entrenamiento se estructuro en tres fases segun la model card: (1) preentrenamiento con FineWeb, FineWeb-Edu y MeowWeb-0.2, con unos 500M de tokens; (2) fine-tuning en matematicas y ciencia usando los datasets MeowMath-0.1/0.2/0.3, MeowSci-0.1 y MeowReas-0.1/0.2; y (3) un ajuste final de identidad y chat para que el modelo reconozca su nombre y autor. Tambien se menciona `coder-sft` entre los datasets. No se detalla si hubo RLHF o DPO, ni la composicion exacta del dataset MeowAll.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte limitado de Hinglish.
- Razonamiento basico y resolucion de matematicas simples (el autor advierte de errores en matematicas mas complejas).
- Explicacion de ciencia escolar en lenguaje sencillo.
- Capacidad de chat con identidad propia (conoce su nombre y autor tras el fine-tune de identidad).
- Etiquetas de multimodalidad y "any-to-any" (image-to-text, text-to-image) declaradas en el repo, aunque la model card no documenta el funcionamiento de los modulos de vision.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento explicito (thinking mode): no disponible.

## Casos de uso

- Chat conversacional educativo en ingles: el modelo puede mantener conversaciones simples y explicar conceptos de ciencia escolar en lenguaje sencillo, gracias a su fine-tuning especifico en ciencia y chat.
- Experimentacion con arquitecturas MoE de baja escala: util como referencia para estudiar enrutamiento de expertos (48 expertos, 2 activos + 1 compartido) en modelos de 0,1B entrenados desde cero.
- Prototipado rapido de aplicaciones de chat: su tamano reducido (repo de 0,7 GB) permite cargarlo en entornos con recursos muy limitados para pruebas de concepto.
- Generacion de respuestas cortas en pipelines de bajo coste: adecuado para tareas de texto simple donde no se requiere alta precision, como resumenes breves o respuestas a preguntas factuales sencillas.
- Base para fine-tuning posterior: al estar bajo licencia MIT y entrenado desde cero, puede servir como punto de partida para ajustes especificos en dominios pequenos.
- Investigacion sobre pipelines de datos: los datasets publicados (MeowWeb, MeowMath, MeowReas, etc.) permiten reproducir o ampliar el proceso de entrenamiento.
- Evaluacion de formatos de empaquetado: el formato `.maio` (MoGS) y la libreria `maioai` pueden probarse como alternativa de distribucion de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~0,1B de parametros, la inferencia en precision completa (fp32) requiere del orden de 0,4-0,5 GB de VRAM; en fp16/bf16 aproximadamente 0,2-0,3 GB. Estimacion orientativa, no confirmada por el autor.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: libreria `maioai` con el archivo `.maio` (MoGS); script `maioa-1-chat.py` con `torch`, `tokenizers` y `safetensors`; al estar basado en transformers y etiquetado como Llama, es compatible con el ecosistema transformers (vLLM, llama.cpp, Ollama y TGI no estan confirmados por el autor).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| MAIOA 1 | ~0,1B (MoE, 48 expertos, 2 activos + 1 compartido) | no disponible | MIT | Entrenado desde cero, solo ingles, experimental |
| SmolLM-135M (HuggingFace) | 135M denso | 2K-8K segun version | Apache 2.0 | Modelo denso pequeno, ampliamente evaluado |
| Qwen2.5-0.5B | 0,5B denso | 32K | Apache 2.0 | Multilingue, con benchmarks publicados |
| TinyLlama-1.1B | 1,1B denso | 2K | Apache 2.0 | Entrenado sobre 3T tokens, ecosistema amplio |

La comparativa es orientativa: MAIOA 1 es el unico MoE de la lista y el unico entrenado desde cero con ~500M de tokens, muy por debajo de los volumenes de entrenamiento de los modelos citados. No hay benchmarks publicados para MAIOA 1 que permitan comparar rendimiento.

## Limitaciones y advertencias

- Modelo experimental y muy pequeno (~0,1B): capacidad de razonamiento y conocimiento factual muy limitada.
- El autor advierte explicitamente de errores, especialmente en matematicas complejas; las respuestas deben verificarse.
- Entrenado con unos 500M de tokens, un volumen muy reducido frente a modelos comparables, lo que implica riesgo alto de alucinacion y conocimiento incompleto.
- Soporte de idiomas practicamente limitado al ingles (con algo de Hinglish); no hay soporte documentado de castellano.
- Las capacidades multimodales (image-to-text, text-to-image) aparecen en las etiquetas del repo pero no estan documentadas en la model card; no deben asumirse operativas.
- Longitud de contexto no documentada: no se recomienda para tareas que requieran ventanas largas.
- Licencia MIT: permite uso comercial, pero el estado experimental del modelo desaconseja su uso en produccion sin validacion previa.
- El formato `.maio` (MoGS) y la libreria `maioai` son propietarios del autor; la compatibilidad con herramientas estandar no esta confirmada.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/MeowqaraAI/maioa-1
- Datasets citados: Meowqara/MeowAll, MeowqaraAI/MeowMath-0.1, MeowqaraAI/MeowMath-0.2, MeowqaraAI/MeowMath-0.3, MeowqaraAI/MeowSci-0.1, MeowqaraAI/MeowWeb-0.1, MeowqaraAI/MeowWeb-0.2, MeowqaraAI/MeowReas-0.1, MeowqaraAI/MeowReas-0.2, MeowqaraAI/coder-sft (todos en https://huggingface.co/datasets/)
- Paper, blog o demo adicionales: no disponible.
