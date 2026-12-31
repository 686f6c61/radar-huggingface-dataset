# mradermacher/LFM3-1.7B-Heretic-Abliterated-Thai-GGUF

## Resumen

LFM3-1.7B-Heretic-Abliterated-Thai-GGUF es un conjunto de cuantizaciones en formato GGUF del modelo cwt114/LFM3-1.7B-Heretic-Abliterated-Thai, un derivado de la familia LFM3 (Liquid Foundation Model 3) de 1.728.801.600 parámetros, afinado para tailandés e inglés y modificado mediante técnicas de "abliteration" para eliminar los mecanismos de rechazo (uncensored). El repositorio lo publica mradermacher, conocido por generar cuantizaciones estáticas de modelos abiertos para su uso en llama.cpp y entornos de inferencia local.

El modelo base pertenece a la familia Liquid LFM3, orientada a despliegue en dispositivos edge y conversación, con soporte declarado para tailandés (th) e inglés (en). La versión "Heretic-Abliterated" indica que se ha aplicado una técnica de abliteración (modificación de pesos para suprimir comportamientos de negativa) sobre el modelo original, lo que lo convierte en una variante sin censura orientada a usos de investigación y generación libre.

Su relevancia radica en que ofrece un modelo conversacional de tamano reducido (~1,7B parámetros) con cuantizaciones que van desde 0,9 GB (Q2_K) hasta 3,6 GB (f16), lo que permite ejecutarlo en hardware muy modesto, incluyendo CPU, GPUs de consumo y navegadores mediante transformers.js/WebGPU, con soporte específico para tailandés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Liquid LFM3 (familia liquid, transformer con custom_code) |
| Parametros totales | 1.728.801.600 (~1,7B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | th (tailandés), en (inglés) |
| Licencia | lfm1.0 (license: other, license_name: lfm1.0) |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base en transformers/safetensors |

## Arquitectura y entrenamiento

El modelo base es un LFM3 de la familia Liquid, con 1.728.801.600 parámetros y código personalizado (custom_code) en transformers. La model card del repositorio de cuantizaciones no detalla la arquitectura interna más allá de las etiquetas "liquid", "lfm3", "edge" y "conversational", ni proporciona información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La variante "Heretic-Abliterated" implica una modificación post-entrenamiento mediante abliteración, una técnica que identifica y suprime direcciones en el espacio de activaciones asociadas a comportamientos de rechazo, produciendo un modelo "uncensored". El afinado para tailandés ("Thai") sugiere un ajuste específico para mejorar el rendimiento en ese idioma, aunque no se dispone de detalles sobre el corpus utilizado. El repositorio de mradermacher solo contiene cuantizaciones estáticas (no hay cuantizaciones ponderadas/imatrix disponibles en el momento de la publicación).

## Capacidades

- Generación de texto conversacional en tailandés e inglés.
- Modelo orientado a despliegue en edge (dispositivos con recursos limitados).
- Comportamiento "uncensored" gracias a la abliteración: menor tendencia a rechazar peticiones.
- Compatibilidad con transformers.js, ONNX y WebGPU para inferencia en navegador.
- Compatibilidad con endpoints (tag "endpoints_compatible").
- Soporte de cuantizaciones GGUF para llama.cpp y derivados.
- No se dispone de información sobre tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Asistente conversacional en tailandés para dispositivos edge: el modelo puede ejecutarse en CPU o GPUs de gama baja con cuantizaciones Q4_K_M (~1,2 GB), gestionando diálogos multi-turno en tailandés e inglés en entornos con poca memoria.
- Inferencia en navegador mediante transformers.js y WebGPU: al estar disponible en GGUF y con soporte declarado para transformers.js/ONNX/WebGPU, puede integrarse en aplicaciones web que ejecuten el modelo localmente sin servidor.
- Prototipado de chatbots sin censura para investigación: la variante abliterada permite estudiar el comportamiento de modelos sin mecanismos de rechazo en entornos controlados de investigación.
- Traducción y generación de contenido bilingüe th-en: el soporte declarado para ambos idiomas lo hace adecuado para tareas de generación y reescritura en tailandés con salida en inglés.
- Despliegue en Raspberry Pi o mini-PC: con cuantizaciones Q2_K (0,9 GB) o Q3_K_S (1,0 GB) puede ejecutarse en hardware de muy bajo consumo para asistentes locales.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 12 niveles de cuantización, útil para medir el impacto de la cuantización en calidad y velocidad en un modelo de 1,7B.
- Generación de texto creativo sin restricciones en entornos de investigación: para experimentos de escritura libre donde se requiere ausencia de filtros de contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~1 GB (Q2_K) y ~2 GB (Q8_0) para los pesos; el f16 requiere ~3,6 GB. Añadir margen para el contexto KV.
- GPU recomendadas: cualquier GPU con >=2 GB de VRAM para cuantizaciones Q4/Q5; RTX 3060, RTX 4090, A100 o H100 son sobradas para este tamano.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna (incluso integradas) con cuantizaciones Q4_K_M o inferiores; también en CPU.
- Opciones de despliegue: llama.cpp, Ollama (a partir de GGUF), transformers.js, ONNX/WebGPU; vLLM y TGI no están confirmados para esta arquitectura con custom_code.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| LFM3-1.7B-Heretic-Abliterated-Thai (este) | ~1,7B | no disponible | th, en | lfm1.0 | GGUF |
| LFM3-1.7B base (familia Liquid) | ~1,7B | no disponible | en (principal) | lfm1.0 | safetensors/GGUF |
| Qwen2.5-1.5B | 1,5B | 32K (referencia) | multilingüe | Apache 2.0 | safetensors/GGUF |
| Llama-3.2-1B | 1,2B | 128K (referencia) | multilingüe | Llama 3.2 | safetensors/GGUF |

Nota: los datos de Qwen2.5-1.5B y Llama-3.2-1B se incluyen como referencia de categoría; no provienen de la información proporcionada en esta ficha y deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- La abliteración elimina mecanismos de rechazo, lo que incrementa el riesgo de generar contenido inapropiado, dañino o no alineado; no se recomienda su uso en producción orientada al público general sin filtros adicionales.
- Riesgo de alucinación propio de un modelo de 1,7B parámetros; la precisión factual será limitada.
- Soporte de idiomas restringido a tailandés e inglés; el rendimiento en castellano no está garantizado ni documentado.
- La licencia lfm1.0 (license: other) puede imponer restricciones al uso comercial; es necesario revisar el archivo LICENSE del repositorio base antes de desplegar.
- No se dispone de información sobre la longitud de contexto soportada, lo que limita la planificación de casos de uso con contextos largos.
- Las cuantizaciones Q2_K y Q3_K_S sacrifican calidad; para producción se recomienda Q4_K_M o superior.
- El repositorio no incluye cuantizaciones ponderadas/imatrix; solo cuantizaciones estáticas.
- El modelo base tiene muy pocas descargas y likes (0 en el momento de la consulta), lo que indica escasa validación comunitaria.
- La arquitectura con custom_code puede requerir versiones específicas de transformers y no es compatible con todos los motores de inferencia.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/LFM3-1.7B-Heretic-Abliterated-Thai-GGUF
- Modelo base: https://huggingface.co/cwt114/LFM3-1.7B-Heretic-Abliterated-Thai
- Página de descargas del autor: https://hf.tst.eu/model#LFM3-1.7B-Heretic-Abliterated-Thai-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Gráfica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
