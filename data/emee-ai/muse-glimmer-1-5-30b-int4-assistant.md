# emee-ai/Muse-Glimmer-1.5-30B-INT4-assistant

## Resumen

Muse-Glimmer-1.5-30B-INT4-assistant es el drafter DFlash-2 empaquetado en INT4 para decodificación especulativa del modelo Muse-Glimmer-1.5-30B-INT4, desarrollado por Meta Superintelligence Labs (repositorio alojado por el usuario emee-ai). No es un modelo generativo independiente: es un componente auxiliar de unos 2,8B de parámetros y 5 capas, entrenado con QAT W4A16, que propone tokens candidatos que el modelo principal verifica en paralelo para acelerar la inferencia local.

El modelo base, Muse-Glimmer 1.5, es un transformer causal denso de unos 29,6B de parámetros con un encoder de percepción ViT-G/14 de 1,8B, contexto de más de 1M de tokens, atención con patrón [Local, Local, Local, Global] y ventana deslizante de 2048, pensado para flujos agénticos y de programación en hardware de consumo. La versión INT4 usa cuantización asimétrica INT4 en pesos con activaciones INT8 dinámicas y está diseñada para hardware con operaciones INT8 nativas (Apple M5+, GPUs NVIDIA pre-Blackwell, AMD/Intel y CPU).

Su relevancia radica en que la decodificación especulativa con un drafter cuantizado reduce la latencia de generación sin cambiar la calidad del modelo verificador, y en que el ecosistema (motor muse-inference, guías de inicio y variantes NVFP4/INT4) está orientado a despliegues locales en lugar de clústeres.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter DFlash-2 (transformer denso de 5 capas) para decodificacion especulativa del modelo base Muse-Glimmer-1.5-30B-INT4 |
| Parametros totales | ~2,8B (drafter); modelo base ~29,6B incluyendo encoder de vision |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1M+ tokens en el modelo base; no disponible para el drafter |
| Tipos de cuantizacion | INT4 asimetrico (grupo 256) en atencion, MLP y proyeccion de caracteristicas; W4A16, sin cuantizar activaciones ni KV-cache |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4-bit, fractional_q4) |

## Arquitectura y entrenamiento

El drafter DFlash-2 es una red de 5 capas y ~2,8B de parámetros entrenada con QAT en W4A16 (pesos INT4 con grupo de 256, activaciones FP16/BF16) sobre atención, MLP y proyección de características. No cuantiza activaciones ni KV-cache, de modo que su función es proponer secuencias de tokens candidatos que el modelo base Muse-Glimmer-1.5-30B-INT4 verifica en una sola pasada, reduciendo el número de pasos de decodificación autorregresiva.

El modelo base sobre el que opera es un transformer causal denso de 52 capas, dimensión oculta 6656, 32 cabezas de consulta y 2 de clave/valor (GQA 16:1), dimensión de cabeza 128, FFN SwiGLU con dimensión intermedia 19,968, RoPE con theta 500.000 aplicado solo en capas locales y patrón de atención [Local, Local, Local, Global] con ventana deslizante de 2048. Incluye un encoder de percepción ViT-G/14 de ~1,8B parámetros (50 capas, ancho 1536, patch 14) y un vocabulario de 202.048 tokens (200.000 BPE + 2.048 especiales). El corte de conocimiento declarado es 2026-02-28.

El entrenamiento del modelo base combina contenido multimodal de fuentes públicas, datos de terceros e información de productos de Meta, curado por proveedores externos y personal de Meta. Las variantes cuantizadas se obtuvieron mediante destilación con conciencia de cuantización (QAD) desde el modelo BF16, y el drafter se entrenó con QAT. No se especifica en la información disponible si hubo RLHF o DPO.

## Capacidades

- Decodificación especulativa: propone tokens candidatos para el modelo base Muse-Glimmer-1.5-30B-INT4 y acelera la generación en hardware local compatible.
- Integración con el motor muse-inference, que expone un servidor HTTP local para conectar aplicaciones de IA existentes.
- Soporte de tool calling y flujos agénticos heredado del modelo base verificado.
- Razonamiento multi-paso y programación en el modelo base, con trazas de razonamiento y secuencias de llamadas a herramientas más concisas que en la versión 1.0.
- Manejo de contexto largo (1M+ tokens) en el modelo base, reforzado con entrenamiento en contexto extendido.
- Multimodalidad en el modelo base: entrada de texto, imagen y vídeo; salida de texto. Hasta 4.096 tokens visuales por imagen.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Aceleración de inferencia local de Muse-Glimmer 1.5: el drafter se carga junto al modelo INT4 en el motor muse-inference para reducir la latencia por token en GPUs de consumo y en Apple Silicon con Neural Accelerators, sin modificar la calidad del modelo verificador.
- Asistentes de programación en estación de trabajo: el modelo base completa tareas de código multi-paso con contexto de 1M+ tokens, y el drafter INT4 mantiene la velocidad de respuesta en equipos con 16-24 GB de VRAM.
- Agentes autónomos con llamadas a herramientas: el modelo base ejecuta secuencias de tool calling más concisas, y la decodificación especulativa reduce el coste computacional de cada paso del bucle agéntico.
- Procesamiento de documentos largos con imágenes: el encoder ViT-G/14 permite analizar hasta 4.096 tokens visuales por imagen junto a texto de contexto extendido, útil en revisión de contratos, informes o capturas de pantalla.
- Despliegue en hardware heterogéneo: la variante INT4 (INT4w/INT8a) está pensada para CPUs, GPUs AMD/Intel y NVIDIA pre-Blackwell, lo que permite servir el modelo en entornos sin Tensor Cores NVFP4.
- Evaluación comparativa de esquemas de cuantización: el repositorio permite medir la degradación de precisión entre NVFP4 (1,3 % de pérdida media) e INT4 (2,0 %) en tareas reales de agente y código.
- Integración en pipelines de CI/CD para revisión de código: el modelo base con tool calling puede invocarse desde scripts que analizan repositorios y generan parches, con el drafter acelerando las ejecuciones repetidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica la degradación media de precisión de cada esquema de cuantización frente al modelo BF16: 1,3 % para NVFP4 y 2,0 % para INT4.

## Requisitos de hardware

- VRAM estimada para el drafter: el repositorio ocupa 1,8 GB en safetensors INT4, por lo que el drafter requiere aproximadamente 2 GB adicionales sobre el modelo base.
- El modelo base INT4 de ~29,6B parámetros ocupa del orden de 15-16 GB en pesos INT4 (grupo 256) más KV-cache; no se proporciona una cifra oficial de VRAM.
- GPU recomendadas: NVIDIA Blackwell para la variante NVFP4 (Tensor Cores nativos); NVIDIA pre-Blackwell, AMD/Intel y Apple M5+ con Neural Accelerators para la variante INT4.
- Cabe en GPU de consumo de 24 GB (por ejemplo, RTX 4090) con la variante INT4, según el tamaño de pesos declarado; no hay confirmación oficial de latencias.
- Opciones de despliegue: motor muse-inference (PyTorch, ExecuTorch y Helion), con servidor HTTP local; la model card menciona GGUF (Q4_1/Q8_0) para el encoder de percepción y soporte de tool calling, pero no detalla compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. La model card afirma una aceleración mediante decodificación especulativa en hardware de consumo compatible, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-INT4-assistant (este) | ~2,8B (drafter) | 1M+ (modelo base) | Apache 2.0 | Drafter DFlash-2 INT4 W4A16 para decodificacion especulativa |
| Muse-Glimmer-1.5-30B-INT4 | ~29,6B | 1M+ | Apache 2.0 | Modelo base verificado, cuantizacion INT4 |
| Muse-Glimmer-1.5-30B NVFP4 | ~29,6B | 1M+ | Apache 2.0 | Variante para NVIDIA Blackwell, perdida media 1,3 % |
| Drafters especulativos de otros ecosistemas (EAGLE, Medusa) | no disponible | no disponible | variable | No hay datos comparativos en la informacion disponible |

## Limitaciones y advertencias

- El drafter no es un modelo autónomo: solo tiene sentido junto a Muse-Glimmer-1.5-30B-INT4 y un motor que soporte decodificación especulativa DFlash-2.
- La model card advierte de que el soporte nativo de Muse Glimmer 1.5 aún no está en los motores upstream y remite a una guía temporal de inicio; el despliegue en producción puede requerir el motor muse-inference.
- La cuantización INT4 introduce una pérdida media de precisión del 2,0 % frente al modelo BF16 (1,3 % en NVFP4); en tareas sensibles a la precisión conviene validar con evaluaciones propias.
- Riesgo de alucinación inherente al modelo base: no se han publicado tasas de alucinación ni evaluaciones de seguridad en la información disponible.
- Sesgos conocidos: no disponibles. Los datos de entrenamiento incluyen información de productos y servicios de Meta, lo que puede introducir sesgos de dominio.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingüe más allá de lo que declare el modelo base.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las condiciones de la licencia y las de los componentes de terceros del ecosistema muse-inference.
- El recuento de parámetros del repositorio está marcado como no verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- El repositorio tiene 10 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada y poca validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/emee-ai/Muse-Glimmer-1.5-30B-INT4-assistant
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Colección Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guía de inicio: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Paper del encoder de percepción: https://arxiv.org/abs/2504.13181
- Paper de cuantización de KV-cache: https://arxiv.org/abs/2609.19969
- Blog de DFlash-2: https://inco.ai/blog/dflash2/
- Documentación de QAD (NVIDIA): https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
