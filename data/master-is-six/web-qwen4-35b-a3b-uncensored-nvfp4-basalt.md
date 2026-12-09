# master-is-six/Web-Qwen4-35B-A3B-Uncensored-NVFP4-Basalt

## Resumen

Web-Qwen4-35B-A3B-Uncensored-NVFP4-Basalt es un empaquetado cuantizado del modelo Qwen4-35B-A3B de Alibaba Qwen, publicado por el usuario master-is-six. Se trata de una variante "abliterated" (eliminacion de rechazos de seguridad) y post-entrenada del modelo base, empaquetada en el formato nativo Basalt v2 para GPU Blackwell e incluyendo el proyector de vision, por lo que admite entrada de imagen y texto. El repositorio ocupa 34,4 GB y el pack principal pesa 32,02 GiB.

El modelo conserva la arquitectura original Qwen4-35B-A3B, un transformer de tipo Mixture of Experts con 35 mil millones de parametros totales y 3 mil millones activos por token, segun se deduce de la nomenclatura A3B. El empaquetado combina expertos enrutados en NVFP4, proyecciones densas y de cabeza en int8, hiperconexiones en FP8, un modulo Engram/PLE en IQ4_NL, el proyector de vision (mmproj), Multi-Token Prediction nativo y un block drafter DFlash 2 de RadixArk para decodificacion especulativa.

Es relevante porque ejemplifica la tendencia a publicar empaquetados de inferencia de baja distorsion para hardware Blackwell con cuantizacion mixta por capas, manteniendo contexto largo (hasta 262144 tokens en la invocacion de ejemplo) y capacidades multimodales. La licencia es Apache 2.0, aunque el caracter "uncensored" implica que el modelo ha sido modificado para reducir los rechazos de seguridad, lo que condiciona su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con vision, MTP y block drafter especulativo |
| Parametros totales | 35B (segun nomenclatura del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (segun nomenclatura A3B) |
| Longitud de contexto | 262144 tokens en la invocacion de ejemplo (max-context) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), int8 (proyecciones densas y cabeza), FP8 (hiperconexiones), IQ4_NL (Engram/PLE) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt v2 nativo (archivo `.basalt`, 32,02 GiB); SHA-256 b320d64c84532db11f302d43b7e5d555441d568af20bc1d4f451cd572d9b60c0 |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture of Experts (MoE) con 35B parametros totales y 3B activos, segun la nomenclatura Qwen4-35B-A3B. El empaquetado Basalt v2 aplica cuantizacion mixta por tipo de capa: los expertos enrutados en NVFP4 (formato de 4 bits para Blackwell), las proyecciones densas y de cabeza en int8, las hiperconexiones en FP8 y el modulo Engram/PLE en IQ4_NL. Incluye ademas el proyector de vision (mmproj) para entrada de imagen, Multi-Token Prediction (MTP) nativo y un block drafter DFlash 2 de RadixArk para decodificacion especulativa.

El autor describe el proceso como "abliteration de baja distorsion" mas un post-entrenamiento completo en multiples etapas sobre el modelo Web-Qwen4-35B-A3B-Uncensored. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card no aporta informacion detallada sobre el pipeline de post-entrenamiento mas alla de esa mencion.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de 35B con 3B activos.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text, con proyector de vision incluido).
- Soporte de contexto largo: hasta 262144 tokens en la configuracion de ejemplo.
- Decodificacion especulativa mediante block drafter DFlash 2 y MTP nativo, orientada a mejorar el throughput.
- Capacidad de "uncensored": el post-entrenamiento reduce los rechazos de seguridad del modelo base.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en GPU Blackwell: el pack Basalt v2 esta disenado para ejecutarse con el runtime Basalt en hardware Blackwell, con cuantizacion NVFP4 y KV cache int8, lo que permite desplegar un modelo de 35B en un unico dispositivo de gama alta.
- Procesamiento de documentos largos con vision: gracias al proyector de vision y a la ventana de hasta 262144 tokens, puede usarse para analizar informes, contratos o articulos con imagenes intercaladas en una sola pasada.
- Generacion de contenido sin filtros de seguridad: el caracter uncensored lo hace adecuado para entornos de investigacion sobre seguridad, red teaming y estudios de alineacion, donde se necesita medir el comportamiento del modelo sin rechazos.
- Investigacion en cuantizacion y empaquetado: sirve como referencia practica de cuantizacion mixta (NVFP4, int8, FP8, IQ4_NL) y de decodificacion especulativa con DFlash 2 y MTP.
- Asistentes conversacionales de contexto largo: la ventana de 262144 tokens permite mantener historiales extensos y documentos de referencia en memoria sin truncar.
- Prototipado rapido de aplicaciones multimodales: el formato Basalt y el comando de servicio permiten levantar un endpoint con vision dinamica y KV cache int8 para pruebas de concepto.
- Evaluacion comparativa de modelos abliterated: util para comparar la degradacion de capacidades tras la abliteracion frente al modelo base Qwen4-35B-A3B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el pack ocupa 32,02 GiB en disco; en inferencia se necesita ademas espacio para el KV cache int8, por lo que se recomienda un minimo de 40-48 GB de VRAM para contexto moderado y mas para contextos cercanos a 262144 tokens.
- GPU recomendadas: hardware Blackwell (por ejemplo, RTX 5090 o GPUs de datacenter Blackwell) por el uso de NVFP4; el runtime Basalt v2 es nativo para esta generacion.
- Cabe en consumer GPU: probablemente en una RTX 5090 (32 GB) solo con contexto corto y ajustes agresivos; para contexto largo se requiere una GPU de mayor VRAM.
- Opciones de despliegue: runtime Basalt (`bin/basalt serve`), con flags `--kv int8`, `--max-context 262144`, `--ple-io ram` y `--vision dynamic`. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada; el uso de NVFP4, MTP y DFlash 2 sugiere optimizacion para throughput, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Web-Qwen4-35B-A3B-Uncensored-NVFP4-Basalt | 35B totales / 3B activos | 262144 | Apache 2.0 | Basalt v2 | Cuantizacion mixta NVFP4/int8/FP8, vision, MTP, DFlash 2 |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache 2.0 | safetensors | Modelo original sin abliterar ni cuantizar |
| master-is-six/Web-Qwen4-35B-A3B-Uncensored | 35B totales / 3B activos | no disponible | Apache 2.0 | no disponible | Version abliterated sin cuantizar en Basalt |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B totales / 3B activos | no disponible | no disponible | no disponible | Variante con block drafter DFlash 2 |

## Limitaciones y advertencias

- El modelo es "uncensored": el post-entrenamiento elimina o reduce los rechazos de seguridad, lo que puede producir contenido inapropiado, ofensivo o danino. No es apto para aplicaciones de cara al publico sin filtros adicionales.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar hechos, especialmente en tareas de conocimiento factual y con contexto largo.
- La cuantizacion mixta (NVFP4, int8, FP8, IQ4_NL) introduce perdida de calidad respecto al modelo original; el autor la describe como "baja distorsion", pero no se aportan metricas que lo cuantifiquen.
- Dependencia de hardware Blackwell y del runtime Basalt: no hay soporte documentado para otras plataformas ni para formatos estandar como GGUF o safetensors.
- Idiomas soportados no declarados; no se garantiza un rendimiento multilingue equilibrado.
- Licencia Apache 2.0 permite uso comercial, pero el caracter uncensored y la falta de benchmarks hacen recomendable una evaluacion propia antes de desplegarlo en produccion.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de comunidad ni de validacion externa.
- El SHA-256 esta verificado por el autor, pero conviene comprobarlo tras la descarga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-NVFP4-Basalt
- Modelo base abliterated: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Runtime Basalt: https://github.com/jesdga95/basalt
