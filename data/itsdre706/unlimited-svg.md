# itsDre706/Unlimited-SVG

## Resumen

Unlimited SVG Works (identificador `itsDre706/Unlimited-SVG`, aunque la model card original atribuye el desarrollo a Baidu) es un modelo multimodal vision-lenguaje especializado en convertir imágenes en gráficos vectoriales SVG editables y estructurados. El modelo se presenta como una adaptación de DeepSeek-OCR y emplea una arquitectura de mezcla de expertos (MoE) que activa aproximadamente 0,5B de parámetros por token, sobre un total de 3.336 millones de parámetros.

El problema que aborda es la generación de SVG completos para imágenes complejas, que suele superar los 10.000 tokens de salida. Para mitigarlo, el codificador visual DeepEncoder comprime una imagen de 2048 × 2048 píxeles en solo 1024 tokens visuales, preservando texto pequeño, trazos finos y coordenadas espaciales exactas. Combinado con el cómputo disperso del MoE, el modelo mantiene generación en tiempo real más allá de los 10.000 tokens.

Es relevante porque propone una alternativa local y ligera a APIs frontier para vectorización de imágenes, con licencia MIT y despliegue posible en GPU de consumo. No obstante, el repositorio de Hugging Face presenta cero descargas y cero likes, y no incluye información sobre idiomas soportados ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con mezcla de expertos (MoE), basada en DeepSeek-OCR (deepseek_vl_v2) |
| Parametros totales | 3.336.106.240 (3,34B) |
| Parametros activos | ~0,5B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (inferencia documentada en BF16) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (tambien compatible con vLLM y Transformers) |

## Arquitectura y entrenamiento

El modelo se construye sobre DeepSeek-OCR, con un codificador visual (DeepEncoder) que comprime imágenes de 2048 × 2048 en 1024 tokens visuales. La parte de lenguaje es un transformer MoE que activa solo ~0,5B parámetros por token, lo que reduce el coste por paso de decodificación y permite sostener secuencias de salida muy largas (más de 10.000 tokens) con latencia viable.

La model card no detalla el volumen de datos de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF o DPO. Tampoco se especifican innovaciones adicionales más allá de la compresión visual agresiva y el enrutamiento disperso del MoE. La inferencia se documenta con `attn_implementation="eager"` y precisión BF16.

## Capacidades

- Generación de SVG estructurado y editable a partir de una imagen de entrada (image-text-to-text).
- Vectorización de diagramas CAD, gráficos, esquemas y figuras con preservación de geometría y texto.
- Conversión de escenas naturales y fotografías a trazos vectoriales (con temperatura de muestreo más alta).
- Procesamiento de imágenes de hasta 2048 × 2048 sin tiling, con padding y composición sobre fondo gris.
- Manejo de transparencias (canal alfa compuesto sobre blanco antes de la inferencia).
- Generación determinista en modo greedy (`do_sample=False`, `temperature=0`).
- Ajuste de temperatura para equilibrar fidelidad geométrica frente a variedad de trazos.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Vectorización de diagramas técnicos y CAD: con temperatura baja (0–0,3) el modelo preserva coordenadas y texto exactos, lo que permite generar SVG editables para documentación de ingeniería sin redibujar manualmente.
- Conversión de gráficos y charts a SVG: útil para pipelines de publicación donde se necesita salida vectorial escalable a partir de capturas o figuras rasterizadas.
- Digitalización de logotipos e iconos: la compresión a 1024 tokens visuales conserva trazos finos, adecuada para reconstruir marcas simples en formato vectorial.
- Generación de ilustraciones vectoriales a partir de fotos: con temperatura 0,5–0,8 se obtienen trazos más variados, útil para estilización artística o contenido web ligero.
- Automatización de assets para diseño gráfico: integración en flujos que reciben imágenes y devuelven SVG listos para edición en Illustrator o Inkscape.
- Procesamiento local en estaciones de trabajo: al activar solo ~0,5B parámetros y caber en GPU de consumo en BF16, permite vectorización por lotes sin depender de APIs externas.
- Extracción de esquemas de documentación escaneada: reconstrucción de diagramas de manuales o papers como SVG buscables y escalables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo pesa 6,7 GB en safetensors; en BF16 se requiere aproximadamente 7 GB solo para pesos, más overhead de activaciones y caché KV, por lo que se recomienda un mínimo de 12–16 GB de VRAM.
- GPU recomendadas: A100, H100 o L40S para despliegue de producción; RTX 4090 (24 GB) para uso local cómodo.
- GPU de consumo: cabe en RTX 4090 y previsiblemente en RTX 3090 (24 GB); en GPUs de 12–16 GB requeriría cuantización, no documentada oficialmente.
- Opciones de despliegue: Transformers (documentado con `trust_remote_code=True`, `torch_dtype=torch.bfloat16`, `attn_implementation="eager"`), vLLM (soportado según la model card, con `temperature` configurable), y demo en Hugging Face Spaces (ZeroGPU). llama.cpp, Ollama y TGI no están documentados.
- Latencia y throughput: la model card afirma generación en tiempo real más allá de 10.000 tokens gracias al MoE con ~0,5B activos, pero no se aportan cifras concretas de tokens/s ni latencia medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Unlimited SVG | 3,34B totales / ~0,5B activos | no disponible | Imagen a SVG | MIT | Hugging Face, ModelScope |
| DeepSeek-OCR (base) | no disponible | no disponible | OCR / imagen a texto | no disponible | Hugging Face |
| GPT-6.2 Astra / Claude Fable 5.2 (referencias citadas por el autor) | no disponible | no disponible | Multimodal general | Propietaria | API |

La model card cita a GPT-6.2 Astra y Claude Fable 5.2 como alternativas frontier para conversión SVG, pero no aporta datos comparativos de rendimiento. No se dispone de benchmarks que permitan una comparación cuantitativa con DeepSeek-OCR ni con otros modelos de vectorización.

## Limitaciones y advertencias

- El repositorio `itsDre706/Unlimited-SVG` tiene cero descargas y cero likes, y la model card apunta al modelo oficial `baidu/Unlimited-SVG`; conviene verificar la procedencia y autenticidad de estos pesos antes de usarlos en producción.
- No se han publicado benchmarks, por lo que el rendimiento real frente a alternativas no está validado de forma independiente.
- No hay información sobre sesgos, composición del dataset ni evaluación de alucinación.
- La generación de SVG largos puede entrar en bucles repetitivos en escenas naturales si se usa temperatura demasiado baja; el autor recomienda 0,5–0,8 para fotos.
- La ventana de contexto no está documentada, lo que dificulta planificar entradas/salidas extremas.
- Los idiomas soportados no están especificados, lo que limita su uso en aplicaciones multilingües.
- La licencia MIT permite uso comercial, pero al derivar de DeepSeek-OCR conviene revisar las condiciones de la licencia del modelo base.
- La inferencia documentada requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; hay que auditar ese código antes de desplegarlo.
- El soporte de tool calling y razonamiento multi-paso no está confirmado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/itsDre706/Unlimited-SVG
- Modelo oficial en Hugging Face: https://huggingface.co/baidu/Unlimited-SVG
- Repositorio GitHub: https://github.com/baidu/Unlimited-SVG
- ModelScope: https://modelscope.cn/models/baidu/Unlimited-SVG
- Blog del proyecto: https://Unlimited-SVG.github.io
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/akhaliq/Unlimited-SVG-ZeroGPU
- Twitter de Baidu: https://x.com/Baidu_Inc
