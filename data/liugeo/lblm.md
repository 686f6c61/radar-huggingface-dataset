# LiuGEO/LBLM

## Resumen

LBLM (Lorentz Busemann Language Models for Efficient Hyperbolic Language Modeling) es un checkpoint base de modelo de lenguaje causal publicado por LiuGEO, asociado al articulo presentado en ICLR 2027. Su propuesta principal es sustituir la capa de salida estandar por una capa de logits Lorentz Busemann (`busemann_R`), que puntua los tokens del vocabulario en un espacio hiperbolico de Lorentz. El objetivo declarado es mejorar la eficiencia del modelado de lenguaje hiperbolico manteniendo un coste computacional reducido.

El checkpoint tiene 2.818.575.452 parametros (incluyendo value embeddings), 32 capas, hidden size de 2.048 y 16 cabezas de atencion, con un vocabulario de 32.768 tokens. Se entreno con 20.132.659.200 tokens y se distribuye como checkpoint pretrained sin instruction tuning ni plantilla de chat, por lo que su uso directo es completado de texto. La arquitectura alterna tres capas de atencion de ventana corta por cada capa de atencion de contexto completo.

Es relevante ahora porque explora una alternativa geometrica (hiperbolica) a la capa de salida softmax convencional, con implementacion adaptada de nanochat y soporte en Transformers mediante `trust_remote_code`. El modelo esta publicado bajo licencia Apache 2.0, aunque el repositorio se describe como privado en la model card y requiere una cuenta con acceso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con atencion alterna (3 capas de ventana corta + 1 capa de contexto completo) y capa de salida Lorentz Busemann (`busemann_R`) |
| Parametros totales | 2.818.575.452 (incluyendo value embeddings) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens en total (prompt + completion) |
| Tipos de cuantizacion | No disponible (solo se documentan pesos originales FP32 y BF16; no se publican checkpoints cuantizados) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con aviso MIT heredado de nanochat en `LICENSE.nanochat`) |
| Formato de pesos | Safetensors (20 shards en la raiz) y PyTorch nativo (`model_009600.pt`, `meta_009600.json`, `tokenizer/`) |

Datos adicionales: 32 capas, hidden size 2.048, 16 cabezas de atencion, vocabulario de 32.768 tokens, precision de inferencia por defecto FP32, checkpoint del paso 9.600, tamano del repo 18,0 GB.

## Arquitectura y entrenamiento

LBLM es un transformer causal de tipo decoder-only con 32 capas y un patron de atencion hibrido: tres capas con ventana de atencion corta seguidas de una capa con atencion de contexto completo, lo que reduce el coste de atencion frente a un modelo con atencion densa en todas las capas. La innovacion central es la capa de salida Lorentz Busemann, que calcula los logits del vocabulario mediante una funcion geometrica en el espacio hiperbolico de Lorentz en lugar de una proyeccion lineal seguida de softmax. El tokenizador utiliza un vocabulario de 32.768 tokens, anade automaticamente un token de inicio de documento (ID 32759) y reutiliza ese mismo ID como token de parada y de padding.

El entrenamiento se realizo sobre 20.132.659.200 tokens. No se detalla en la informacion disponible la composicion del dataset ni si se aplicaron etapas de RLHF, DPO o instruction tuning; la model card indica explicitamente que el checkpoint no tiene plantilla de chat ni ajuste por instrucciones. La implementacion adapta el codigo de nanochat (Karpathy), con la nota de licencia MIT correspondiente. Se distribuyen pesos en FP32 y BF16, y la precision de inferencia por defecto es FP32. El checkpoint corresponde al paso 9.600 y se probo con Python 3.10, PyTorch 2.9.1, Transformers 4.57.3 y Safetensors 0.6.2.

## Capacidades

- Generacion de texto y completado de documentos (text completion), sin modo chat ni seguimiento de instrucciones.
- Modelado de lenguaje causal con puntuacion de vocabulario mediante capa Lorentz Busemann.
- Atencion hibrida con ventana corta y contexto completo, adecuada para dependencias locales y globales dentro de 2.048 tokens.
- Soporte de inferencia por lotes con attention mask (incluido left padding).
- Tokenizador con token de inicio de documento automatico (ID 32759) compartido como stop y padding.
- Carga mediante `AutoModelForCausalLM` y `AutoTokenizer` con `trust_remote_code=True`.
- Evaluacion de perplejidad/CORE y BPB mediante los scripts del repositorio de GitHub con el formato PyTorch nativo.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Investigacion en modelado de lenguaje hiperbolico: el checkpoint sirve como referencia reproducible para comparar la capa de salida Lorentz Busemann frente a softmax estandar en tareas de perplejidad y BPB, usando los scripts de evaluacion del repositorio.
- Completado de texto en dominios tecnicos o cientificos: al ser un modelo base entrenado con 20.132.659.200 tokens, puede usarse para continuar fragmentos de texto dentro de la ventana de 2.048 tokens, por ejemplo en generacion de descripciones o documentacion.
- Experimentos de escalado y ablaciones: su arquitectura hibrida (3 capas de ventana corta + 1 de contexto completo) permite estudiar el impacto de patrones de atencion alternos en modelos de ~2.800 millones de parametros.
- Base para fine-tuning posterior: al estar bajo Apache 2.0 y en formato Transformers, puede adaptarse con SFT o LoRA a tareas concretas antes de desplegarse, aunque el autor no proporciona recetas de ajuste.
- Evaluacion de eficiencia computacional: comparar el coste y la calidad de la capa Busemann frente a cabezas lineales en entornos de investigacion con GPU unica.
- Reproduccion de resultados del articulo ICLR 2027: el checkpoint del paso 9.600 y los metadatos (`meta_009600.json`) permiten replicar las metricas CORE y BPB publicadas por los autores.
- Prototipado de tokenizadores y pipelines de generacion: util para validar el manejo del token de inicio/stop/padding (ID 32759) y el enmascarado de atencion en lotes con padding a la izquierda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 11,3 GB solo para pesos (2.818.575.452 parametros x 4 bytes), mas activaciones y cache KV; en la practica se recomienda al menos 16 GB.
- VRAM estimada en BF16: aproximadamente 5,6 GB para pesos, mas overhead; cabe en GPUs de 12-16 GB con margen.
- GPU recomendadas: A100, H100 o L40S para investigacion y evaluacion a gran escala; RTX 4090 (24 GB) para inferencia en FP32 o BF16 sin problemas; RTX 3090 (24 GB) como alternativa consumer.
- Cabe en GPU consumer: si, en tarjetas con 16 GB o mas en BF16; en FP32 se recomienda 24 GB.
- Opciones de despliegue: Transformers con `trust_remote_code=True` (soporte oficial); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y la arquitectura personalizada probablemente requiera portar `modeling_lblm.py`.
- Latencia y throughput estimados: no disponibles.
- Nota: el checkpoint se distribuye en 20 shards safetensors (18,0 GB de repo) y requiere descargar el conjunto completo antes de cargar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LBLM (LiuGEO) | 2,82 B | 2.048 | Apache 2.0 | Hugging Face (repo descrito como privado con acceso) | Capa de salida Lorentz Busemann, atencion hibrida |
| Modelos base de ~3 B tipo Llama/Qwen | ~3 B | 4.096-32.768 | Licencias abiertas (varian) | Publicos en Hugging Face | Contexto mayor y ecosistema de despliegue maduro; no disponibles datos concretos en esta ficha |
| nanochat (Karpathy) | Variable (configurable) | Variable | MIT | GitHub | Implementacion upstream de la que adapta LBLM; no es un checkpoint comparable directo |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo base sin instruction tuning ni plantilla de chat: no responde a instrucciones de forma fiable y no debe usarse directamente en aplicaciones conversacionales sin ajuste.
- Contexto limitado a 2.048 tokens en total (prompt + completion); prompts mas largos quedan truncados o degradan la calidad.
- Arquitectura personalizada: requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio; se recomienda revisar `modeling_lblm.py` y `configuration_lblm.py` y fijar una revision (commit SHA) concreta.
- El repositorio se describe como privado en la model card y exige iniciar sesion con una cuenta con acceso, lo que limita la reproducibilidad publica pese a la licencia Apache 2.0.
- Riesgo de alucinacion inherente a un modelo base de 2,8 B entrenado con 20,1 B de tokens; no se documentan evaluaciones de seguridad ni mitigaciones.
- Idiomas soportados no disponibles: no hay garantia de cobertura multilingue ni de rendimiento en castellano.
- Sesgos conocidos: no documentados por el autor; al no publicarse la composicion del dataset, no es posible auditar sesgos de entrenamiento.
- No se publican checkpoints cuantizados (GGUF, AWQ, GPTQ), por lo que el despliegue en hardware limitado depende de cuantizar manualmente.
- Compatibilidad de despliegue limitada: al no estar soportado en vLLM, llama.cpp, Ollama ni TGI, el rendimiento en produccion no esta validado.
- El checkpoint corresponde al paso 9.600 y no se indica si es el final del entrenamiento ni si existen versiones posteriores.

## Enlaces

- Hugging Face: https://huggingface.co/LiuGEO/LBLM
- Repositorio GitHub: https://github.com/LiuGEO/LBLM
- Implementacion upstream nanochat: https://github.com/karpathy/nanochat
- Ficheros Transformers: https://huggingface.co/LiuGEO/LBLM/tree/main
- Ficheros PyTorch nativo: https://huggingface.co/LiuGEO/LBLM/tree/main/native
- Scripts de evaluacion: https://github.com/LiuGEO/LBLM#evaluate
