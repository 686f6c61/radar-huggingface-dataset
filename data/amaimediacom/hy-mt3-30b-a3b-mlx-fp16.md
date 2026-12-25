# AMAImediacom/Hy-MT3-30B-A3B-MLX-fp16

## Resumen
Hy-MT3-30B-A3B-MLX-fp16 es una conversión a FP16 sin cuantizar, en formato MLX, del modelo de traducción multilingüe Hy-MT3-30B-A3B de Tencent. El modelo original forma parte de la tercera generación de la familia Hy de traducción automática de Tencent y emplea una arquitectura MoE con 30.064.725.888 parámetros totales, de los cuales 3B se activan por token. La versión publicada por AMAImediacom está orientada a la ejecución en macOS sobre Apple Silicon (M1 Max y posteriores) mediante MLX/Metal, sin cuantización afín ni pesos empaquetados, conservando la precisión IEEE F16 original.

La ficha se centra en la conversión MLX de AMAImediacom, que hereda la licencia Apache 2.0 y la arquitectura del repositorio original `tencent/Hy-MT3-30B-A3B`. Cubre más de 90 idiomas y se integra en la plataforma NOESIS Professional Multilingual Dubbing Automation Platform (framework DHCF-FNO). Su relevancia actual reside en que permite ejecutar un modelo MoE de 30B en hardware Apple con memoria unificada, sin paso de de-cuantización, lo que facilita flujos de doblaje y traducción multilingüe en local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HYV3ForCausalLM (MoE, 128 expertos, 8 expertos por token) |
| Parametros totales | 30.064.725.888 |
| Parametros activos | 3B (aproximadamente) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 sin cuantizar (F16, sin cuantización afín; 766 tensores F16, 0 tensores cuantizados) |
| Idiomas soportados | Más de 90 idiomas, incluyendo zh, en, es, fr, de, it, pt, ru, ar, ja, ko, hi, vi, th, id, tr, nl, pl, uk, entre otros |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (13 shards, F16) y definición de modelo `hy_v3.py` para MLX |

## Arquitectura y entrenamiento
El modelo sigue una arquitectura MoE de tipo transformer causal (HYV3ForCausalLM) con 128 expertos y 8 expertos activados por token. El repositorio de AMAImediacom incluye el archivo de modelado personalizado `hy_v3.py` y declara `model_type: hy_v3`. Los pesos se distribuyen en 13 shards safetensors con un total de 60.129.541.527 bytes (aproximadamente 56 GiB), todos en F16, sin tensores cuantizados. La conversión no aplica cuantización afín de grupo ni empaquetado U32/U8; cada tensor se almacena directamente como punto flotante de media precisión IEEE, con `dtype: float16` en `config.json`.

No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. El modelo pertenece a la familia Hy-MT3 de Tencent, que incluye tamaños de 1.8B, 7B y 30B-A3B (MoE); el informe técnico está referenciado en el arXiv 2611.27673, pero su contenido no está detallado en la model card. La innovación destacable de esta conversión es la preservación de la precisión FP16 completa del lanzamiento original para su carga directa en MLX/Metal sin necesidad de GGUF ni de una segunda copia del modelo.

## Capacidades
- Traducción automática multilingüe entre más de 90 idiomas.
- Generación de texto en el dominio de la traducción (pipeline `translation`).
- Soporte de conversación mediante plantilla `chat_template.jinja`.
- Ejecución en macOS sobre Apple Silicon mediante MLX/Metal, con memoria unificada.
- Carga directa con el runtime MLX, sin conversión a GGUF ni de-cuantización a 4 bits.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se han documentado en la información disponible capacidades de visión, audio, tool calling o razonamiento multi-paso.

## Casos de uso
- Doblaje y localización multilingüe automatizada: el modelo se integra en la plataforma NOESIS de AMAImedia para traducir guiones y subtítulos entre más de 90 idiomas, aprovechando su origen en un sistema de automatización de doblaje.
- Traducción de documentación técnica en equipos de desarrollo: traducir README, guías y comentarios de código entre idiomas como inglés, español, chino, alemán o japonés en local sobre un Mac con Apple Silicon.
- Localización de productos y sitios web: generar versiones multilingües de contenido de marketing y UI para mercados con idiomas de bajos recursos incluidos en la lista (por ejemplo, km, my, ug, sd, yi, ceb).
- Investigación en traducción automática: evaluar el comportamiento de un MoE de 30B con 3B activos en tareas de traducción sin necesidad de infraestructura GPU dedicada.
- Procesamiento de corpus multilingües en investigación: traducir y normalizar conjuntos de datos en idiomas de bajos recursos para entrenamiento o análisis lingüístico en un entorno local.
- Asistentes de traducción en tiempo real en escritorio macOS: integrar el modelo con MLX en aplicaciones nativas para traducir texto o conversaciones en memoria unificada sin conexión a servicios en la nube.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM/memoria estimada para inferencia: los pesos pesan aproximadamente 56 GiB en F16; al ser MLX sobre Apple Silicon se utiliza memoria unificada, por lo que se recomienda al menos 64 GB de memoria unificada.
- GPU recomendadas: Apple Silicon de la serie M con 64 GB o más de memoria unificada (M1 Max y posteriores, M2/M3 Ultra). No está pensado para GPU NVIDIA/CUDA en este formato.
- Cabe en GPU de consumo: no en GPUs de consumo convencionales de 8-24 GB; requiere un sistema Apple Silicon con al menos 64 GB de memoria unificada.
- Opciones de despliegue: MLX / Metal en macOS con el archivo personalizado `hy_v3.py`. No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI para este formato concreto.
- Latencia y throughput: no disponible.
- Nota del autor: su hardware local es un RTX 3060 Laptop de 6 GB y 64 GB de DDR5; indica que los trabajos de 9B o superiores requieren GPUs alquiladas H200/Blackwell.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Hy-MT3-30B-A3B-MLX-fp16 (AMAImediacom) | 30.064.725.888 | 3B aprox. | no disponible | Apache 2.0 | safetensors F16 / MLX | Hugging Face |
| tencent/Hy-MT3-30B-A3B (original) | 30B-A3B | 3B aprox. | no disponible | Apache 2.0 | no disponible | Hugging Face / ModelScope |
| Hy-MT3-7B | 7B | no aplica | no disponible | Apache 2.0 | no disponible | Hugging Face / ModelScope |
| Hy-MT3-1.8B | 1.8B | no aplica | no disponible | Apache 2.0 | no disponible | Hugging Face / ModelScope |

La comparativa detallada de rendimiento entre modelos no está disponible en la información proporcionada.

## Limitaciones y advertencias
- La conversión está diseñada específicamente para macOS Apple Silicon con MLX; no es directamente utilizable en entornos CUDA sin conversión adicional.
- El tamaño de 60,1 GB en el repositorio y 56 GiB de pesos F16 excluyen su ejecución en GPUs de consumo con menos de 64 GB de memoria unificada.
- No se dispone de datos sobre longitud de contexto, benchmarks, sesgos o tasas de alucinación.
- Aunque la licencia es Apache 2.0, la conversión se distribuye como trabajo derivado y los autores originales retienen todos los derechos sobre los pesos y la arquitectura originales.
- La model card incluye llamadas a donaciones y financiación; no afectan a la licencia, pero conviene tenerlas en cuenta al evaluar la procedencia del paquete.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicación reciente sin validación comunitaria.
- No se ha verificado en la información disponible la compatibilidad con bibliotecas de inferencia distintas de MLX ni con servidores de endpoints en producción.

## Enlaces
- Repositorio Hugging Face de la conversión: https://huggingface.co/AMAImediacom/Hy-MT3-30B-A3B-MLX-fp16
- Repositorio original de Tencent: https://huggingface.co/tencent/Hy-MT3-30B-A3B
- Colección Hy-MT3 en Hugging Face: https://huggingface.co/collections/tencent/hy-mt3
- Colección Hy-MT3 en ModelScope: https://modelscope.cn/collections/Tencent-Hunyuan/Hy-MT3
- Sitio oficial de Tencent AI Studio: https://aistudio.tencent.ai/chat/HunyuanDefault?from=modelSquare&modelId=hunyuan-translation-pro-chat-g
- Repositorio GitHub: https://github.com/Tencent-Hunyuan/Hy-MT3
- Informe técnico Hy-MT3 (arXiv 2611.27673): https://arxiv.org/pdf/2611.27673
- README en chino: https://huggingface.co/tencent/Hy-MT3-30B-A3B/blob/main/README_CN.md
- Organización AMAImedia: https://www.amaimedia.com
- X (Twitter) del autor: https://x.com/AMAImediacom
- LinkedIn del autor: https://www.linkedin.com/in/ilia-bolotnikov
- Telegram del autor: https://t.me/AMAImediacom
