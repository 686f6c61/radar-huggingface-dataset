# meta-models/Muse-Glimmer-1.5-30B-INT4-assistant

## Resumen

Muse-Glimmer-1.5-30B-INT4-assistant es un drafter DFlash-2 empaquetado en INT4, publicado por Meta Superintelligence Labs, pensado para decodificacion especulativa junto al modelo Muse-Glimmer-1.5-30B-INT4. No es un modelo generativo autonomo: es un modulo auxiliar de aproximadamente 2,8B parametros y 5 capas que propone tokens candidatos que el modelo principal verifica, acelerando la inferencia local sin alterar la distribucion de salida.

El modelo base, Muse Glimmer 1.5, es un transformer causal denso de unos 29,6B parametros con un encoder de percepcion ViT-G/14 de 1,8B, contexto de mas de 1M de tokens y soporte nativo de imagen y video como entrada. La variante INT4 aplica destilacion con conciencia de cuantizacion (QAD) para servir pesos en INT4 asimetrico (grupo 256) con activaciones INT8 dinamicas, orientada a hardware con operaciones INT8 nativas (Apple M5+, NVIDIA pre-Blackwell, AMD/Intel y CPU).

La relevancia de esta ficha concreta radica en que el drafter reduce la latencia de generacion en despliegues locales de un modelo de 30B cuantizado, un escenario cada vez mas habitual para agentes de codigo y flujos multi-paso. La licencia Apache 2.0 facilita su integracion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter DFlash-2 (transformer denso, 5 capas) para decodificacion especulativa; modelo base: transformer causal denso con encoder de percepcion ViT-G/14 |
| Parametros totales | ~2,8B (drafter); ~29,6B (modelo base, incluyendo encoder visual) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1M+ tokens (modelo base) |
| Tipos de cuantizacion | W4A16 INT4 (grupo 256) en atencion, MLP y proyeccion de features del drafter; sin cuantizacion de activaciones ni de KV cache |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo de 1,8 GB) |

## Arquitectura y entrenamiento

El drafter DFlash-2 es una red de 5 capas y unos 2,8B parametros entrenada con QAT en esquema W4A16: los pesos de atencion, MLP y proyeccion de features se cuantizan a INT4 con grupo de 256, mientras que las activaciones y la KV cache permanecen en BF16/FP16. Esta configuracion lo hace compatible con el esquema INT4 (INT4w/INT8a) del modelo base, cuyo LLM usa pesos INT4 asimetricos y activaciones INT8 dinamicas por token, con KV cache global en INT4 asimetrico (grupo 32) y local en BF16/FP16.

El modelo base emplea atencion con patron repetido [Local, Local, Local, Global], ventana deslizante de 2048, atencion con compuerta, GQA 32/2 (ratio 16:1), dimension de cabeza 128, SwiGLU con dimension intermedia 19.968, 52 capas, dimension oculta 6656, RoPE con theta 500.000 solo en capas locales y vocabulario de 202.048 tokens (200.000 BPE + 2.048 especiales). El encoder de percepcion es un ViT-G/14 de 50 capas, anchura 1536 y patch 14, con hasta 4.096 tokens visuales por imagen. El conocimiento tiene corte a 2026-02-28 y los datos de entrenamiento provienen de fuentes publicas, terceros y productos de Meta. No se detallan en la informacion disponible el numero de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Decodificacion especulativa: propone tokens candidatos que el modelo principal Muse-Glimmer-1.5-30B-INT4 verifica en paralelo, reduciendo la latencia de generacion.
- Aceleracion en hardware con operaciones INT8 nativas: Apple M5+ Neural Accelerators, NVIDIA pre-Blackwell, AMD/Intel y CPU.
- Integracion con el motor muse-inference (PyTorch, ExecuTorch y Helion), que expone un servidor HTTP local con soporte de tool calling.
- Hereda del modelo base las capacidades de codigo, tareas agenticas multi-paso y manejo de contexto largo de 1M+ tokens.
- Hereda del modelo base la entrada multimodal (texto, imagen y video); el drafter opera sobre la generacion de texto.
- No disponible informacion sobre soporte multilingue especifico del drafter.

## Casos de uso

- Asistentes de codigo en local: el drafter acelera la generacion token a token de un modelo de 30B cuantizado en estaciones de trabajo con GPU consumer o Apple Silicon, manteniendo la calidad del modelo base.
- Agentes multi-paso con tool calling: al reducir la latencia por paso, el coste total de cadenas agenticas largas (planificacion, llamadas a herramientas, verificacion) disminuye de forma proporcional al factor de aceptacion especulativa.
- Despliegue en portatiles Apple M5+: el esquema INT4 del drafter y del modelo base aprovecha los Neural Accelerators con operaciones INT8 nativas, permitiendo servir el modelo sin GPU dedicada.
- Servidores HTTP locales para aplicaciones existentes: el motor muse-inference expone un endpoint local al que apuntar aplicaciones de chat o IDE sin cambios de integracion.
- Procesamiento de repositorios grandes: el contexto de 1M+ tokens del modelo base permite analizar codebases completos, y el drafter reduce el tiempo de respuesta en tareas de resumen o refactorizacion.
- Prototipado de pipelines multimodales: el modelo base acepta imagen y video; el drafter acelera la parte de generacion textual en tareas como descripcion de capturas o analisis de documentos visuales.
- Evaluacion comparativa de decodificacion especulativa: util como referencia para medir tasas de aceptacion y throughput de DFlash-2 frente a decodificacion autoregresiva estandar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el esquema NVFP4 presenta una perdida media de precision del 1,3% frente al modelo BF16, mientras que el esquema INT4 presenta un 2,0%, con consumo de memoria similar entre ambos.

## Requisitos de hardware

- Repo del drafter: 1,8 GB en safetensors; el modelo base de 30B cuantizado requiere bastante mas memoria (no se especifica cifra exacta en la informacion disponible).
- GPU recomendadas: NVIDIA Blackwell para NVFP4 nativo; NVIDIA pre-Blackwell, AMD/Intel y Apple M5+ para el esquema INT4 con activaciones INT8 nativas.
- Compatible con CPU mediante el esquema INT4 (W4A16 con activaciones BF16/FP16 en runtimes sin aceleracion INT8).
- Despliegue: motor muse-inference (PyTorch, ExecuTorch, Helion) con servidor HTTP local; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles; la model card solo afirma aceleracion mediante decodificacion especulativa en hardware soportado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-INT4-assistant (este) | ~2,8B (drafter) | 1M+ (base) | Apache 2.0 | Drafter DFlash-2 INT4 para el modelo base de 30B |
| Muse-Glimmer-1.5-30B-INT4 | ~29,6B | 1M+ | Apache 2.0 | Modelo base cuantizado INT4; sin drafter |
| Muse-Glimmer-1.5-30B (BF16) | ~29,6B | 1M+ | Apache 2.0 | Version sin cuantizar del modelo base |
| Drafters especulativos genericos (p. ej. EAGLE, Medusa) | No disponible | No aplica | Variable | Alternativas de la misma categoria; no hay datos comparativos en la informacion disponible |

## Limitaciones y advertencias

- El drafter no es un modelo autonomo: solo tiene sentido junto a Muse-Glimmer-1.5-30B-INT4 y su calidad depende de la tasa de aceptacion del modelo principal.
- La cuantizacion INT4 introduce una perdida media de precision del 2,0% frente a BF16 (1,3% en NVFP4), segun la model card.
- No se dispone de informacion sobre sesgos, idiomas soportados ni evaluaciones de alucinacion.
- La model card advierte de que el soporte nativo en motores upstream aun no estaba disponible en el momento de la publicacion; se requiere la guia de inicio temporal o el motor muse-inference.
- El recuento de parametros del repo no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datos de entrenamiento de terceros.
- El modelo base tiene corte de conocimiento a 2026-02-28; la informacion posterior no esta cubierta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4-assistant
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Coleccion Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guia de inicio: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Paper del encoder de percepcion: https://arxiv.org/abs/2504.13181
- Paper sobre cuantizacion de KV cache: https://arxiv.org/abs/2609.19969
- Blog de DFlash-2: https://inco.ai/blog/dflash2/
- Blog de QAD de NVIDIA: https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
