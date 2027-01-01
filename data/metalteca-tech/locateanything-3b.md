# metalteca-tech/LocateAnything-3B

## Resumen
LocateAnything-3B es un modelo de vision-lenguaje especializado en *grounding* visual de alta calidad, desarrollado por NVIDIA dentro de la familia Eagle VLM. Combina un encoder de visión MoonViT-SO-400M (~400 M de parámetros) con el modelo de lenguaje Qwen2.5-3B-Instruct, lo que da un total de 3.830.665.968 parámetros. Su propósito es localizar objetos mediante instrucciones en lenguaje natural: *referring expression grounding*, detección densa multiobjeto, localización de elementos de interfaz gráfica (GUI), localización de texto/OCR y *pointing* en escenas complejas.

La innovación central es **Parallel Box Decoding (PBD)**, un método de decodificación que predice las coordenadas completas de cada *bounding box* en un único paso paralelo en lugar de forma autorregresiva token a token. Según la model card, esto mantiene la consistencia geométrica y ofrece hasta **2,5× más throughput** que enfoques anteriores.

El modelo se entrenó sobre un conjunto multi-dominio a gran escala de **12 millones de imágenes, más de 138 millones de consultas y 785 millones de bounding boxes**, cubriendo escenas naturales, robótica, conducción, interacción con GUI y comprensión de documentos. Está publicado bajo licencia NVIDIA, restringida a uso académico y de investigación no comercial, y está pensado para desarrolladores e investigadores que construyan aplicaciones que requieran localización visual precisa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision encoder MoonViT-SO-400M + LLM Qwen2.5-3B-Instruct, con decodificación paralela de cajas (Parallel Box Decoding) |
| Parametros totales | 3.830.665.968 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors) |
| Idiomas soportados | Inglés (en) |
| Licencia | NVIDIA License (nvidia-license) para uso no comercial; componentes: Qwen Research License (LLM) y MIT (encoder) |
| Formato de pesos | safetensors (tamaño del repo: 7,8 GB) |

## Arquitectura y entrenamiento
LocateAnything-3B sigue un diseño de VLM generalista: un encoder de visión MoonViT-SO-400M (licencia MIT) se combina con el LLM Qwen2.5-3B-Instruct, responsable de razonar sobre la instrucción y generar las coordenadas. Los pesos completos ascienden a 3,83 mil millones de parámetros y el repositorio ocupa 7,8 GB.

La contribución arquitectónica destacada es **Parallel Box Decoding (PBD)**: en vez de emitir token a token las cuatro coordenadas de cada caja (como en frameworks tipo Pix2Seq o DetAny), el modelo predice la caja completa en un solo paso paralelo. El entrenamiento se realizó sobre un dataset de 12M de imágenes, 138M+ de consultas y 785M de bounding boxes provenientes de escenas naturales, robótica, conducción autónoma, interacción con GUI y documentos. La model card no detalla el número de tokens de entrenamiento, la composición exacta de los datasets ni si se empleó RLHF o DPO, aunque sí indica que el modelo se construye como *fine-tuning* de Qwen2.5-3B-Instruct. Este modelo ha contribuido a características de *Computer Use* y *Visual Grounding* en las familias Nemotron y Cosmos de NVIDIA.

## Capacidades
- Localización visual guiada por lenguaje natural: *referring expression grounding*, es decir, identificar la región de la imagen descrita por una frase.
- Detección multi-objeto densa en escenas con aglomeración y objetos de cola larga.
- *Point-based localization* y razonamiento espacial de grano fino.
- Grounding de elementos de interfaz gráfica (GUI) para sistemas interactivos y agentes de *computer use*.
- Localización de texto y soporte para comprensión de documentos y *layout*.
- Grounding en dominios de robótica y conducción autónoma (percepción espacial).
- Detección en conjuntos abiertos (*open-set*) y objetos comunes.
- Pipeline de entrada `image-text-to-text` y soporte `conversational` en `transformers`.
- Generación de cajas en un paso paralelo (PBD), con hasta 2,5× mayor throughput que métodos autorregresivos.
- No se documenta tool calling, function calling, modo *thinking* explícito ni capacidades de audio.

## Casos de uso
- **Anotación automática de datasets de detección**: el modelo puede etiquetar imágenes masivamente generando *bounding boxes* a partir de prompts textuales, acelerando la creación de datasets de detección y *grounding*.
- **Agentes de *computer use* y automatización de escritorio**: la localización de elementos GUI permite a agentes identificar botones, campos o menús en capturas de pantalla para ejecutar acciones de clic y escritura.
- **Percepción en robótica**: el *grounding* de objetos en lenguaje natural permite a un robot identificar la pieza, herramienta o dispositivo que se le indica verbalmente antes de manipularlo.
- **Percepción para conducción autónoma**: la detección densa multiobjeto en escenas de tráfico es útil para señalar vehículos, peatones y señalización, y para tareas de *grounding* en datos de conducción.
- **Comprensión de documentos y OCR con localización**: el modelo puede devolver la región exacta de un campo, tabla o bloque de texto para sistemas de extracción estructurada.
- **Inspección industrial y teledetección**: localización de defectos, componentes o elementos de interés sobre imágenes de planta o de satélite con consultas en lenguaje natural.
- **Búsqueda visual en catálogos**: dado un producto o una descripción, señalar su ubicación concreta en una imagen para sistemas de comercio electrónico o de inventario.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card cita una mejora de hasta 2,5× en throughput respecto a enfoques previos gracias a Parallel Box Decoding, pero no incluye tablas de métricas como MMLU, HumanEval, RefCOCO o LVIS.

## Requisitos de hardware
- **VRAM estimada (inferencia)**: con 3,83 mil millones de parámetros, en FP16/BF16 se requieren aproximadamente 7,7 GB solo de pesos, más el *overhead* del encoder y del KV cache (en torno a 9-11 GB en total según resolución y longitud de contexto). En cuantización de 8 bits cabe alrededor de 4-5 GB y en 4 bits alrededor de 2,5-3,5 GB; no se publican cuantizaciones específicas del autor.
- **GPU recomendadas**: H100, A100 o L40S para servicio en producción; L4 o RTX 6000 Ada para entornos de laboratorio.
- **Consumer GPU**: es probable que quepa en GPUs de consumo con 16-24 GB (RTX 4080/4090/3090) si se usa cuantización de 8 o 4 bits, aunque no hay cifras públicas confirmadas.
- **Opciones de despliegue**: la model card indica soporte de `transformers` con `custom_code`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- **Latencia y throughput**: no disponibles más allá de la mejora relativa de 2,5× en throughput atribuida a PBD.

## Comparativa con modelos similares
No hay comparativas publicadas en la información proporcionada. Como alternativas de la misma categoría (grounding visual en modelos de menor tamaño) pueden citarse modelos generalistas como Qwen2.5-VL-3B o Florence-2-Large, pero no se dispone de métricas comparativas en la model card.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LocateAnything-3B | 3,83 B | No disponible | NVIDIA License (solo no comercial) | HF `nvidia/LocateAnything-3B` |
| Qwen2.5-VL-3B | 3,7 B | No disponible | Apache 2.0 | HF `Qwen/Qwen2.5-VL-3B-Instruct` |
| Florence-2-Large | 0,77 B | No disponible | MIT | HF `microsoft/Florence-2-large` |

*(Las filas de los modelos alternativos se ofrecen como referencia de categoría; no proceden de la información proporcionada y sus valores deberían confirmarse en las fichas oficiales.)*

## Limitaciones y advertencias
- **Licencia**: NVIDIA License restringe el uso a fines académicos y de investigación no comercial. Cualquier uso comercial requiere autorización expresa de NVIDIA; la redistribución debe conservar la licencia y los avisos de atribución.
- **Idiomas**: solo inglés; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- **Sesgos**: el sesgo específico del dataset de entrenamiento (12M de imágenes, 785M de cajas) no está documentado; en dominios de detección visual son habituales sesgos hacia objetos comunes y hacia composiciones frecuentes en la web.
- **Alucinación**: aunque el foco es la localización geométrica, el modelo puede devolver cajas plausibles pero incorrectas cuando la instrucción es ambigua o el objeto no aparece en la imagen.
- **Longitud de contexto**: no documentada; la model card no especifica cuántas imágenes o *frames* admite por petición.
- **Resolución de entrada**: no documentada; puede afectar a la precisión en objetos pequeños.
- **Producción**: el modelo se publica para investigación y desarrollo, sin garantías ("as is"); el autor advierte del riesgo asociado a su uso.
- **Componentes de terceros**: Qwen2.5-3B-Instruct (Qwen Research License) y MoonViT-SO-400M (MIT); las restricciones de esas licencias pueden aplicar en cascada.

## Enlaces
- [Hugging Face: metalteca-tech/LocateAnything-3B](https://huggingface.co/metalteca-tech/LocateAnything-3B)
- [Hugging Face: nvidia/LocateAnything-3B (repositorio original)](https://huggingface.co/nvidia/LocateAnything-3B)
- [Espacio de demostración en Hugging Face](https://huggingface.co/spaces/nvidia/LocateAnything)
- [GitHub NVlabs/Eagle — Embodied](https://github.com/NVlabs/Eagle/tree/main/Embodied)
- [GitHub NVlabs/Eagle](https://github.com/NVlabs/EAGLE)
- [Paper LocateAnything (PDF técnico)](https://research.nvidia.com/labs/lpr/locate-anything/LocateAnything.pdf)
- [Webpage de LocateAnything](https://research.nvidia.com/labs/lpr/locate-anything/)
- [arXiv:2605.27365 — LocateAnything](https://arxiv.org/abs/2605.27365)
- [arXiv:2504.07491 — Kimi-VL](https://arxiv.org/abs/2504.07491)
- [arXiv:2109.10852 — Pix2Seq](https://arxiv.org/abs/2109.10852)
- [arXiv:2510.12798 — Detect Anything via Next Point Prediction](https://arxiv.org/abs/2510.12798)
- [arXiv:2303.05499](https://arxiv.org/abs/2303.05499)
- [arXiv:1405.0312](https://arxiv.org/abs/1405.0312)
- [arXiv:1908.03195](https://arxiv.org/abs/1908.03195)
- [arXiv:2504.07981](https://arxiv.org/abs/2504.07981)
- [Qwen2.5-3B-Instruct en Hugging Face](https://huggingface.co/Qwen/Qwen2.5-3B-Instruct)
- [MoonViT-SO-400M en Hugging Face](https://huggingface.co/moonshotai/MoonViT-SO-400M)
- [NVIDIA Nemotron](https://www.nvidia.com/en-us/ai-data-science/foundation-models/nemotron/)
- [NVIDIA Cosmos](https://www.nvidia.com/en-us/ai/cosmos/)
