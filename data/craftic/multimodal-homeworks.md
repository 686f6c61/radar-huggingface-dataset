# Craftic/multimodal-homeworks

## Resumen
`Craftic/multimodal-homeworks` no es un modelo unitario, sino una coleccion de 35 conjuntos de pesos publicados por el usuario Craftic para cinco trabajos practicos de aprendizaje multimodal. Los pesos se distribuyen en un repositorio de Hugging Face de 6,2 GB, con arquitecturas heterogeneas: CLIP ViT-B/32 adaptado para recuperacion de imagen y texto (FashionCLIP), MiniBLIP para generacion de subtitulos y adaptacion medica, proyectores y LoRA para un pipeline LLaVA sobre Qwen2.5-3B-Instruct, bloques finales de TimeSformer para clasificacion de acciones en video y variantes tipo MiniInternVL para clasificacion de especies vegetales.

El interes del repositorio es educativo y reproducible: cada variante se puede descargar por separado y el autor proporciona un script (`weights.py`) con verificacion SHA-256, ademas de entornos fijados con `uv` por trabajo. Los idiomas declarados son ingles y ruso, y la licencia es "other" con terminos heredados de los modelos base (upstream-terms), por lo que no conviene tratarlo como un artefacto listo para produccion.

Al no existir una unica arquitectura ni una interfaz comun de tipo `AutoModel.from_pretrained`, la evaluacion debe hacerse por subtrabajo. Destaca el uso de cuantizacion no aplicable (se publican pesos completos en safetensors) y la ausencia de datos de benchmarks, parametros agregados o contexto en la model card.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Coleccion heterogenea: CLIP ViT-B/32, MiniBLIP (MiniCLIP-45M), proyector + LoRA sobre Qwen2.5-3B-Instruct, TimeSformer, MiniInternVL/InternVL2.5 |
| Parametros totales | No disponible (agregado). Subtrabajos: MiniCLIP-45M (hw1), 6,21 GB de pesos en 35 variantes; hw2 3,54 GB; hw3 513 MB; hw4 241 MB; hw5 591 MB |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors, sin variantes cuantizadas) |
| Idiomas soportados | Ingles y ruso |
| Licencia | other / upstream-terms (terminos de los modelos base) |
| Formato de pesos | safetensors, PyTorch |

## Arquitectura y entrenamiento
Los cinco trabajos cubren tareas distintas. hw1 adapta CLIP ViT-B/32 (variantes MiniCLIP-45M etiquetadas A-D) con distintos profesores: CLIP, FashionCLIP como segundo maestro y mezcla de datos Fashion200K y GS; se guardan los parametros completos de ambos encoders. hw2 utiliza MiniBLIP con capas compartidas entre encoder y decoder de texto, entrenado con subtitulos sinteticos, CapFilt y adaptacion en ROCO con dos esquemas de learning rate. hw3 publica un proyector lineal y adaptadores LoRA sobre Qwen2.5-3B-Instruct con caracteristicas visuales de CLIP ViT-L/14-336, con ajuste en instrucciones generales, VQAv2 y SLAKE (directo o con curriculum previo en ROCO).

hw4 parte de TimeSformer K400 y sustituye el ultimo bloque y el clasificador para 10 clases de UCF101, con entrenamiento estandar y defensivo. hw5 combina OpenCLIP ViT-B-16-laion2B y BioCLIP como encoders visuales con un decodificador autoregresivo miniaturizado tipo InternVL, comparando estrategias de fragmentacion de imagen (whole, tiles, repeat) frente a InternVL2.5-1B.

No se documentan datos de preentrenamiento propios, numero de tokens, uso de RLHF/DPO ni tecnicas de decodificacion especulativa. Las referencias arXiv de los tags corresponden a los modelos base (CLIP, BLIP, LLaVA, TimeSformer, InternVL), no a entrenamiento propio.

## Capacidades
- Recuperacion de imagen y texto (retrieval text-to-image) en dominio de moda, con variantes FashionCLIP.
- Generacion de subtitulos de imagenes, incluyendo subtitulos sinteticos y refinado CapFilt.
- Adaptacion medica para generacion de subtitulos sobre ROCO.
- Respuesta visual a preguntas (VQA) con pipeline LLaVA + Qwen2.5-3B-Instruct (VQAv2 y SLAKE).
- Clasificacion de acciones en video sobre 10 clases de UCF101 con TimeSformer.
- Clasificacion de especies vegetales con OpenCLIP/BioCLIP y decodificador autoregresivo.
- Ajuste mediante LoRA (solo en hw3) para reentrenamiento ligero.
- Soporte multilingue limitado a ingles y ruso segun los tags.
- No se documenta tool calling, function calling, modo thinking, ni capacidades de audio.

## Casos de uso
- Recuperacion de articulos de moda por descripcion textual: usar las variantes hw1/fashionclip en un motor de busqueda visual; el ajuste con FashionCLIP como maestro mejora la alineacion texto-imagen en el dominio.
- Generacion de subtitulos para catalogos de imagenes: desplegar hw2/mini o hw2/generated con MiniBLIP y filtrar con reglas para automatizar descripciones preliminares.
- Subtitulacion de radiografias para investigacion: usar hw2/medical o hw2/medical_lr como baseline reproducible sobre datos ROCO antes de sustituir por un modelo clinico validado.
- Evaluacion de VQA medica en entornos de investigacion: hw3/medical y hw3/medical_curriculum permiten comparar estrategias de adaptacion (directo frente a curriculum con ROCO) sobre SLAKE.
- Clasificacion de acciones en clips de dominio acotado: hw4 invertido como extractor + clasificador de 10 clases para prototipos de analisis deportivo o seguridad, con la caveat de que solo cubre diez clases de UCF101.
- Identificacion de flora a partir de fotografias: hw5/biology_whole o biology_tiles combinando BioCLIP con decodificador autoregresivo para proyectos de campo o educativos.
- Estudio reproducible de tecnicas de defensa (fine-tuning adversario): comparar hw4/{seed}/clean frente a defend para entender robustez frente a envenenamiento o perturbaciones.
- Reproduccion academica de trabajos multimodales: los entornos fijados con `uv` y las sumas SHA-256 permiten reproducir experimentos en aulas y labores de docencia.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no reporta MMLU, HumanEval, GSM8K, Recall@K, CIDEr, BLEU, accuracy ni metricas comparativas frente a los modelos base.

## Requisitos de hardware
- VRAM estimada (inferencia): hw4 (~241 MB) y hw5 (~591 MB) caben en GPUs de consumo con 4-8 GB; hw3 (~513 MB de LoRA + proyector, requiere cargar Qwen2.5-3B-Instruct y CLIP ViT-L/14-336 en fp16, aproximadamente 7-8 GB en total); hw1 (~1,33 GB) y hw2 (~3,54 GB) requieren 4-8 GB en fp16.
- GPU recomendadas: RTX 3060 12 GB, RTX 4090, A10, L4 para los subtrabajos mas pequenos; A100/H100 solo si se procesan lotes grandes o se fine-tunea.
- Cabe en GPU de consumo: si, todos los subtrabajos caben en GPUs de 8-12 GB en precision fp16 salvo cargas por lotes muy grandes; hw1 y hw2 pueden quedar ajustados en 8 GB si se anaden features visuales adicionales.
- Opciones de despliegue: no hay integracion con vLLM, TGI, llama.cpp u Ollama; el autor recomienda `weights.py` + PyTorch en el entorno de cada trabajo con `uv`. Los checkpoints de LoRA de hw3 se aplican sobre Qwen2.5-3B-Instruct cargado por separado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Craftic/multimodal-homeworks | No disponible (35 variantes) | No disponible | No disponible | other/upstream-terms | Hugging Face (6,2 GB), descargas 0 |
| openai/clip-vit-base-patch32 | ~150M | 77 tokens de texto | Benchmark CLIP estandar publicado | MIT (familia CLIP) | Hugging Face |
| facebook/timesformer-base-finetuned-k400 | ~121M | 96 frames | Accuracy K400 publicada | CC-BY-NC 4.0 | Hugging Face |
| Qwen/Qwen2.5-3B-Instruct | ~3B | 32K tokens | Benchmarks Qwen publicados | Apache 2.0 | Hugging Face |

La coleccion no publica resultados comparativos, por lo que la tabla solo sirve para encuadrar los modelos base; no se pueden establecer conclusiones de rendimiento relativas.

## Limitaciones y advertencias
- Licencia "other" con terminos upstream heredados (upstream-terms): es imprescindible revisar cada modelo base (CLIP, TimeSformer CC-BY-NC, BioCLIP, Qwen2.5-3B-Instruct) antes de uso comercial; TimeSformer tiene restriccion no comercial.
- Ausencia total de benchmarks: no hay evidencia empirica publicada sobre calidad final tras el ajuste, ni comparativas frente a los modelos base originales.
- No existe interfaz unificada (`AutoModel.from_pretrained` no es compatible); el codigo de carga y la definicion de arquitectura viven en el repositorio de GitHub del autor, lo que complica la integracion.
- La mayoria de variantes son especificas de tarea y dominio (moda, radiologia ROCO/SLAKE, 10 clases de UCF101, flora) y no generalizan fuera de su ambito.
- Idiomas declarados solo ingles y ruso; el comportamiento en castellano u otros idiomas no esta documentado.
- Riesgo de alucinacion relevante en subtitulado y VQA generativo (hw2, hw3), especialmente en dominio medico: no usar en contextos clinicos reales sin validacion.
- Descargas 0 y sin soporte comunitario: el mantenimiento y la seguridad de las dependencias del repositorio no estan garantizados.
- Repositorio en estado reciente (creado y actualizado el 2026-12-29) sin historial de uso que permita validar estabilidad.

## Enlaces
- Hugging Face: https://huggingface.co/Craftic/multimodal-homeworks
- Repositorio GitHub: https://github.com/CrafticEA/multimodal-homeworks
- Script de carga (`weights.py`): https://github.com/CrafticEA/multimodal-homeworks/blob/main/weights.py
- Listado completo de archivos: https://huggingface.co/Craftic/multimodal-homeworks/tree/main
- Manifiesto y sumas SHA-256: https://huggingface.co/Craftic/multimodal-homeworks/blob/main/manifest.json
- Modulo hw0 (introduccion): https://github.com/CrafticEA/multimodal-homeworks/tree/main/hw0
- Configuracion de revisiones en hw3: https://github.com/CrafticEA/multimodal-homeworks/blob/main/hw3/llava_lab/config.py
- Protocolo de clases hw4: https://github.com/CrafticEA/multimodal-homeworks/blob/main/hw4/data/protocol/class_split_proposal.json
- Protocolo de dataset hw5: https://github.com/CrafticEA/multimodal-homeworks/blob/main/hw5/data/protocol/dataset.json
- Modelo base Qwen2.5-3B-Instruct: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- CLIP ViT-L/14-336: https://huggingface.co/openai/clip-vit-large-patch14-336
- TimeSformer K400: https://huggingface.co/facebook/timesformer-base-finetuned-k400
- OpenCLIP ViT-B-16: https://huggingface.co/laion/CLIP-ViT-B-16-laion2B-s34B-b88K
- BioCLIP: https://huggingface.co/imageomics/bioclip
