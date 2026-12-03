# AiRukua/kilat-small-150M-instruct

## Resumen

Kilat Small 150M Instruct (v3) es la version ajustada por instrucciones y alineada por preferencias del modelo base AiRukua/kilat-small-150M, un modelo de lenguaje preentrenado desde cero sobre 10.000 millones de tokens del corpus FineWeb-Edu. Lo desarrolla Abdul Wahid Rukua (AiRukua) y resuelve el problema de disponer de un asistente conversacional ligero, desplegable en hardware modesto, con una arquitectura hibrida poco convencional para su escala.

La arquitectura, denominada Kilat v2.0 Macro-Synergy, combina un 50% de atencion con decaimiento exponencial global de coste O(1) y un 50% de atencion latente tipo MLA, sobre un bloque MoE estilo DeepSeekMoE con Top-2 de 8 expertos mas uno compartido. El modelo totaliza 151.467.204 parametros (151,5M) pero solo activa 66,5M por token, y su cache KV es unas 12 veces menor que la de una atencion multi-cabeza estandar (3,01 MB con N=2048 y batch 1 en BF16).

Es relevante ahora porque demuestra que tecnicas de modelos grandes (MoE con experto compartido, MLA, decaimiento global, alineacion con DPO regularizado) pueden aplicarse a un modelo de 150M con licencia Apache 2.0, pesos en safetensors de 0,9 GB y una huella en BF16 de aproximadamente 303 MB, lo que lo hace apto para entornos con recursos muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 50% atencion con decaimiento exponencial global (O(1)) + 50% atencion latente MLA; bloque MoE DeepSeekMoE Top-2/8 + 1 experto compartido (Kilat v2.0 Macro-Synergy) |
| Parametros totales | 151.467.204 (151,5M) |
| Parametros activos | 66,5M por token |
| Longitud de contexto | no disponible (la model card solo documenta calculos de cache KV a N=2048) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor no documenta GGUF ni otras cuantizaciones) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (requiere trust_remote_code por codigo custom) |

## Arquitectura y entrenamiento

El modelo parte de un preentrenamiento desde cero sobre 10.000 millones de tokens de FineWeb-Edu. La arquitectura Kilat v2.0 Macro-Synergy reparte las capas de atencion al 50% entre un mecanismo de decaimiento exponencial global con coste O(1) y una atencion latente MLA, lo que reduce drasticamente el tamano de la cache KV (3,01 MB a N=2048, batch 1, BF16, frente a una MHA estandar). El bloque de mezcla es un MoE estilo DeepSeekMoE con seleccion Top-2 sobre 8 expertos mas un experto compartido, de modo que solo se activan 66,5M parametros por token.

El postentrenamiento en esta version v3 consta de dos fases. Primero, un SFT multiturno en formato ChatML con ruido de embedding NEFTune (alpha=5.0). Despues, un DPO regularizado tipo RPO con beta=0.5, lr=1e-6 y un ancla NLL rpo_alpha=0.2 calibrada al estilo SmolLM2, pensada para evitar el desplazamiento de verosimilitud tipico en modelos pequenos. Los conjuntos de datos de ajuste son HuggingFaceTB/smol-smoltalk, HuggingFaceTB/everyday-conversations-llama3.1-2k y HuggingFaceH4/ultrafeedback_binarized. Se anaden tokens especiales dedicados de ChatML (`<|im_start|>` = 50257, `<|im_end|>` = 50258) inicializados con mean_resizing, con eos_token = `<|im_end|>` y pad_token = `<|endoftext|>` (50256), de forma que el fin de turno no coincide con el token de fin de documento del preentrenamiento.

## Capacidades

- Generacion de texto conversacional multiturno en formato ChatML, con plantilla Jinja2 nativa compatible con apply_chat_template que inserta el prompt de sistema por defecto si se omite.
- Inferencia en streaming mediante TextStreamer de transformers.
- Razonamiento basico y explicaciones breves (el ejemplo de la model card pide explicar la gravedad en dos frases).
- Coherencia de identidad y de creador (ejemplos de widget sobre quien creo el modelo).
- Capacidades multilingues: solo ingles declarado.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Asistente conversacional embebido en aplicaciones de escritorio o moviles: con 151,5M parametros totales y 66,5M activos, el modelo cabe en BF16 en unos 303 MB, por lo que puede ejecutarse en CPU o en GPUs integradas dentro de un cliente local sin depender de la nube.
- Chatbot de soporte de primer nivel en ingles: la plantilla ChatML y los tokens de fin de turno dedicados permiten mantener conversaciones multiturno sin reinicios prematuros del contexto, adecuado para respuestas breves y guionizadas.
- Generacion de texto asistida en herramientas de documentacion: redaccion de parrafos cortos, resumenes y reformulaciones en ingles con latencia baja gracias al coste O(1) de la mitad de sus capas de atencion.
- Prototipado e investigacion en arquitecturas hibridas: util como banco de pruebas reproducible de MoE con experto compartido, MLA y decaimiento global a escala pequena, con pesos abiertos y licencia Apache 2.0.
- Filtrado y clasificacion ligera de conversaciones: al ser un modelo instruct pequeno, puede emplearse para etiquetar o reescribir turnos en pipelines de preprocesamiento donde un modelo mayor seria sobredimensionado.
- Educacion y demostraciones: su huella reducida y su receta de alineacion documentada (NEFTune + RPO-DPO) lo hacen util para ensenar el ciclo completo de postentrenamiento en cursos y talleres.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 303 MB para los pesos, segun la model card; en FP32 se duplicaria hasta unos 600 MB.
- Cache KV: 3,01 MB con N=2048, batch 1 y BF16, unas 12 veces menor que una MHA estandar, lo que reduce el coste de contextos largos.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre; el modelo esta pensado para ejecutarse tambien en CPU.
- Cabe en GPU de consumo: si, incluidas GTX 1050 Ti, RTX 3050, RTX 4060 y superiores; tambien en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers >= 4.46.0 con trust_remote_code=True y accelerate; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al requerir codigo custom la compatibilidad con esos motores no esta garantizada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos por token | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Kilat Small 150M Instruct | 151,5M | 66,5M | no disponible | Apache 2.0 | MoE hibrido con MLA y decaimiento global; solo ingles |
| SmolLM2-135M-Instruct | 135M | 135M (denso) | 8.192 tokens (segun documentacion publica de HuggingFaceTB) | Apache 2.0 | Denso, sin MoE; su receta de alineacion inspira la de Kilat |
| Qwen2.5-0.5B-Instruct | 494M | 494M (denso) | 32.768 tokens (segun documentacion publica de Qwen) | Apache 2.0 | Mayor capacidad pero 3,3 veces mas parametros; multilingue |

Los datos de SmolLM2-135M-Instruct y Qwen2.5-0.5B-Instruct provienen de su documentacion publica y no de una evaluacion conjunta; no hay benchmarks de Kilat para comparar rendimiento de forma directa.

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran capacidades en castellano ni en otros idiomas.
- Con 66,5M parametros activos por token, la profundidad de razonamiento y el conocimiento factual son limitados; es esperable una tasa alta de alucinacion en preguntas abiertas o de actualidad.
- No se documentan sesgos evaluados ni filtros de seguridad; el corpus FineWeb-Edu y los datasets de preferencias pueden introducir sesgos de genero, culturales o de estilo.
- La longitud de contexto no esta publicada, por lo que no se puede garantizar un comportamiento estable mas alla de N=2048, el unico valor documentado en los calculos de cache.
- Requiere trust_remote_code=True, lo que implica ejecutar codigo del autor; conviene auditar el repositorio antes de desplegarlo en produccion.
- Aunque la licencia es Apache 2.0 y permite uso comercial, la ausencia de benchmarks y de evaluaciones de seguridad hace recomendable una validacion propia antes de cualquier despliegue real.
- El ajuste con NEFTune y RPO-DPO esta calibrado para modelos pequenos; no hay evidencia publicada de que el modelo mantenga la coherencia mas alla de 256 tokens nuevos, el valor usado en los ejemplos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AiRukua/kilat-small-150M-instruct
- Modelo base: https://huggingface.co/AiRukua/kilat-small-150M
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset smol-smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Dataset everyday-conversations-llama3.1-2k: https://huggingface.co/datasets/HuggingFaceTB/everyday-conversations-llama3.1-2k
- Dataset ultrafeedback_binarized: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
