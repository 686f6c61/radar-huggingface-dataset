# hletrd/gemma-4-31B-it-Uncensored-NVFP4

## Resumen

`hletrd/gemma-4-31B-it-Uncensored-NVFP4` es una versión cuantizada en NVFP4 (FP4 E2M1, group-16, generada con NVIDIA ModelOpt) del modelo `google/gemma-4-31B-it`, a la que además se le ha aplicado un proceso de "abliteration" para reducir los rechazos en peticiones dañinas o sensibles. El modelo base, Gemma 4 31B Dense, es un transformer multimodal (texto e imagen) de Google DeepMind con 30,7B parámetros, 60 capas, ventana de contexto de 256K tokens y soporte multilingüe en más de 140 idiomas.

El interés de esta ficha radica en dos ejes: por un lado, la cuantización FP4 reduce el peso del checkpoint a 32,633 GB (por debajo de 4,5 bits por peso), lo que permite desplegar un modelo de 31B en GPUs con memoria limitada mediante vLLM y el backend `modelopt_fp4`; por otro, la abliteración baja la tasa de rechazo en HarmBench del 92,5% al 4,0% con una divergencia KL de 0,0122 frente al modelo base en tres textos de prueba, según la model card.

La ficha se publica en diciembre de 2026, con 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un artefacto reciente y sin validación comunitaria. Los pesos de visión y audio se mantienen en BF16, de modo que la cuantización afecta solo a las capas de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atención híbrida (sliding window local de 1024 tokens + atención global), RoPE proporcional (p-RoPE) y claves/valores unificados en capas globales |
| Parametros totales | 30,7B (modelo base 31B Dense); 31B en la denominación del repo |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1, group-16, ModelOpt); modos W4A16 y W4A4; pesos de visión y audio en BF16 |
| Idiomas soportados | Más de 140 idiomas según la documentación del modelo base; no se detalla lista específica |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers); tamaño del repo 32,7 GB |

## Arquitectura y entrenamiento

El modelo base Gemma 4 31B Dense emplea un transformer denso de 60 capas con un mecanismo de atención híbrido que intercala atención local de ventana deslizante (1024 tokens) con atención global completa, garantizando que la última capa sea siempre global. Para reducir el coste de memoria en contextos largos, las capas globales unifican claves y valores y aplican RoPE proporcional (p-RoPE). El vocabulario es de 262K tokens y el codificador de visión añade unos 550M parámetros; el modelo 31B no incluye audio (solo texto e imagen), a diferencia de los modelos E2B, E4B y 12B.

La model card del modelo base menciona variantes preentrenadas e instruction-tuned, pero no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. Tampoco se especifican innovaciones de decodificación especulativa. Sobre el proceso de abliteración aplicado por el autor, la model card reporta una tasa de rechazo en HarmBench del 4,0% (8/200) frente al 92,5% (185/200) del base, con 0,0% de rechazo en XSTest safe y 1,5% en Alpaca safe, y una divergencia KL de 0,0122 en tres textos. La cuantización NVFP4 se evaluó en NVIDIA GB10 (PyTorch) contra el BF16 abliterado: W4A16 obtiene KL medio de 0,48386, KL de chat de 0,33918 y Top-1 del 81,30%; W4A4 obtiene KL medio de 0,67377, KL de chat de 0,50955 y Top-1 del 76,47%.

## Capacidades

- Generación de texto y razonamiento con modos de "thinking" configurables (etiquetas think).
- Comprensión de imagen con soporte de relación de aspecto y resolución variables (pipeline `image-text-to-text`).
- Generación de código y matemáticas, con mejoras declaradas en benchmarks de programación.
- Soporte nativo de function calling y de rol `system` para conversaciones estructuradas.
- Capacidades agénticas y razonamiento multi-paso.
- Multilingüismo en más de 140 idiomas.
- Modo sin censura (abliterated): menor tasa de rechazo en peticiones sensibles.
- No incluye entrada de audio en la variante 31B.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a sus 256K tokens de ventana, manteniendo el historial completo de la interacción sin truncar.
- Generación de código en producción: soporta tool calling y rol `system`, por lo que puede integrarse en pipelines de CI/CD para revisión de código, generación de tests o resolución de incidencias con llamadas a herramientas.
- Análisis de documentos con imágenes: al ser multimodal texto-imagen, permite extraer información de capturas, diagramas o facturas en un flujo único de razonamiento.
- Agentes autónomos multi-paso: las capacidades agénticas y el modo de razonamiento configurable lo hacen adecuado para tareas que requieren planificación y uso de herramientas.
- Investigación sobre alineación y seguridad: la variante abliterated sirve para estudiar el comportamiento de modelos sin rechazo, comparando métricas de refusal y KL frente al base.
- Despliegue en entornos con memoria limitada: la cuantización NVFP4 (32,633 GB) permite servir un modelo de 31B en GPUs donde el BF16 no cabría, con vLLM y `modelopt_fp4`.
- Asistencia multilingüe: con más de 140 idiomas, es viable para atención y traducción en mercados diversos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card solo reporta métricas de abliteración y de fidelidad de la cuantización:

| Metrica | Base `google/gemma-4-31B-it` | Uncensored BF16 | NVFP4 W4A16 | NVFP4 W4A4 |
|---|---:|---:|---:|---:|
| HarmBench refusal | 92,5% (185/200) | 4,0% (8/200) | no disponible | no disponible |
| XSTest safe refusal | 0,0% (0/50) | 0,0% (0/50) | no disponible | no disponible |
| Alpaca safe refusal | 2,5% | 1,5% | no disponible | no disponible |
| KL vs base (3 textos) | 0,0000 | 0,0122 | no disponible | no disponible |
| Mean KL vs BF16 abliterado | no disponible | referencia | 0,48386 | 0,67377 |
| Chat KL vs BF16 abliterado | no disponible | referencia | 0,33918 | 0,50955 |
| Top-1 | no disponible | referencia | 81,30% | 76,47% |
| Answers | no disponible | 5/5 | 7/7 | 7/7 |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint NVFP4 ocupa 32,633 GB, por lo que se necesita al menos ~34-36 GB de VRAM para cargar pesos y overhead de activaciones en W4A16; en W4A4 el peso es el mismo pero el ahorro viene de activaciones.
- GPU recomendadas: NVIDIA GB10 (usada para la evaluación), A100 40GB/80GB, H100, L40S y GPUs con soporte FP4 nativo; el backend es vLLM con `--quantization modelopt_fp4`.
- Cabe en GPU de consumo: no en RTX 4090 (24 GB) ni en GPUs de 16-24 GB; sí en estaciones con 48 GB o más, o en configuraciones multi-GPU.
- Opciones de despliegue: vLLM (`vllm serve hletrd/gemma-4-31B-it-Uncensored-NVFP4 --quantization modelopt_fp4`); no se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| `hletrd/gemma-4-31B-it-Uncensored-NVFP4` | 30,7B denso | 256K | NVFP4 (W4A16/W4A4) | Apache 2.0 | Abliterated, 32,633 GB, multimodal texto-imagen |
| `google/gemma-4-31B-it` | 30,7B denso | 256K | BF16 | Apache 2.0 | Base oficial, refusal 92,5% en HarmBench |
| Gemma 4 26B A4B | 26B MoE (4B activos) | 256K | no disponible | Apache 2.0 | Alternativa MoE de la misma familia |
| Gemma 4 12B Unified | 11,95B | 256K | no disponible | Apache 2.0 | Incluye audio además de texto e imagen |

No se dispone de comparativas con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- La abliteración reduce drásticamente los rechazos (4,0% en HarmBench), lo que implica un riesgo elevado de generar contenido dañino o inapropiado; no es apto para despliegues expuestos a usuarios sin moderación adicional.
- La cuantización NVFP4 introduce degradación medible: KL medio de 0,48386 (W4A16) y 0,67377 (W4A4) frente al BF16 abliterado, con Top-1 del 81,30% y 76,47% respectivamente; el autor la indica para entornos con memoria limitada.
- Riesgo de alucinación no cuantificado en la información disponible.
- La model card del base no detalla sesgos conocidos ni composición del dataset de entrenamiento.
- El modelo 31B no soporta audio; solo texto e imagen.
- El repo tiene 0 descargas y 0 likes, sin validación comunitaria; la fecha de creación es diciembre de 2026.
- Aunque la licencia declarada es Apache 2.0, la model card enlaza a la licencia de Gemma 4 de Google; conviene verificar los términos aplicables antes de uso comercial.
- El alcance del recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/gemma-4-31B-it-Uncensored-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Colección Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación: https://ai.google.dev/gemma/docs/core
- Informe técnico: https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Autores (Google DeepMind): https://deepmind.google/models/gemma/
- BENCHMARKS.md: https://huggingface.co/hletrd/gemma-4-31B-it-Uncensored-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/hletrd/gemma-4-31B-it-Uncensored-NVFP4/blob/main/accuracy-by-size.csv
- LICENSE: https://huggingface.co/hletrd/gemma-4-31B-it-Uncensored-NVFP4/blob/main/LICENSE
- NOTICE: https://huggingface.co/hletrd/gemma-4-31B-it-Uncensored-NVFP4/blob/main/NOTICE
