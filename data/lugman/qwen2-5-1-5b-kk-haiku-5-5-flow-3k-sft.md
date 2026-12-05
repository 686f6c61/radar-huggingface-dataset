# lugman/Qwen2.5-1.5B-KK-Haiku-5.5-Flow-3K-SFT

## Resumen

Qwen2.5-1.5B-KK-Haiku-5.5-Flow-3K-SFT es un ajuste fino (SFT) del modelo Qwen2.5-1.5B-Instruct, publicado por el usuario lugman en Hugging Face. El modelo base es el Instruct de 1.500 millones de parametros de la familia Qwen2.5 de Alibaba, un transformer decoder-only denso con atencion de tipo GQA y ventana de contexto nativa de 32.768 tokens. El nombre del repositorio sugiere un entrenamiento orientado a la generacion de haikus o composicion poetica en ingles ("KK-Haiku-5.5-Flow-3K"), aunque la model card no documenta el dataset ni el objetivo exacto del ajuste.

El modelo se entreno con Unsloth y la libreria TRL de Hugging Face, lo que indica un pipeline de SFT ligero, probablemente con LoRA o QLoRA, sobre el checkpoint Instruct original. El repositorio ocupa 9,3 GB, lo que sugiere que se subieron tanto los pesos en precision completa (bf16/fp16) como posibles adaptadores o checkpoints intermedios. La licencia es Apache 2.0, heredada del modelo base, lo que permite uso comercial sin restricciones adicionales.

Su relevancia practica es limitada: se trata de un experimento de ajuste fino de nicho con 82 descargas y sin resultados de evaluacion publicados. Resulta util como referencia para quienes quieran reproducir un fine-tuning con Unsloth sobre Qwen2.5-1.5B o como base para tareas creativas de generacion poetica en ingles, pero no es un modelo generalista recomendable para produccion sin una evaluacion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), atencion GQA, RoPE, SwiGLU |
| Parametros totales | 1.543.714.304 (1,54 B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (heredado de Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | no disponible en la model card; el modelo base admite GGUF, AWQ y GPTQ en el ecosistema |
| Idiomas soportados | en (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen2.5-1.5B-Instruct: un transformer decoder-only denso con 28 capas, atencion con query/key/value agrupadas (GQA), normalizacion RMSNorm pre-norm, activacion SwiGLU y embeddings de token de 151.936 entradas. El contexto nativo del modelo base es de 32.768 tokens, ampliable a 131.072 mediante YaRN. El ajuste fino no modifica la arquitectura, solo los pesos.

El entrenamiento se realizo con Unsloth, una libreria que optimiza el fine-tuning de modelos transformers mediante kernels Triton personalizados y reduccion de memoria, combinada con TRL de Hugging Face. La model card no especifica el numero de pasos, el tamano del dataset, la composicion de los datos ni si se aplicaron tecnicas de RLHF o DPO. El sufijo "3K" del nombre sugiere unas 3.000 muestras de entrenamiento, pero es una inferencia no confirmada. No se documentan innovaciones tecnicas adicionales mas alla del uso de Unsloth para acelerar el entrenamiento.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo Instruct base.
- Generacion creativa de poesia, presumiblemente haikus segun el nombre del repositorio.
- Razonamiento basico y respuesta a instrucciones de complejidad media, limitado por el tamano de 1,5 B.
- Soporte de tool calling y function calling heredado de Qwen2.5-Instruct (no verificado tras el ajuste fino).
- Capacidades multilingues del modelo base (29 idiomas en Qwen2.5), aunque la model card solo declara ingles.
- No dispone de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Generacion de haikus y poesia breve en ingles: el ajuste fino parece orientado a este dominio, por lo que puede emplearse para producir composiciones poeticas con estructura 5-7-5 en aplicaciones creativas o generadores de contenido.
- Prototipado de chatbots ligeros: con 1,54 B de parametros puede ejecutarse en CPU o GPU de gama baja para demos conversacionales en ingles sin requisitos de infraestructura elevados.
- Fine-tuning experimental con Unsloth: sirve como referencia reproducible para desarrolladores que quieran replicar un pipeline SFT sobre Qwen2.5-1.5B con TRL.
- Generacion de texto en entornos con recursos limitados: su tamano permite desplegarlo en dispositivos edge o contenedores pequenos con cuantizacion de 4 bits.
- Educacion y experimentacion: util en cursos o talleres sobre ajuste fino de LLM donde se necesite un modelo pequeno con licencia permisiva.
- Base para nuevos ajustes de dominio: al estar bajo Apache 2.0, puede reentrenarse para tareas especificas de generacion creativa o estilistica en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 3,1 GB solo para pesos, mas overhead de activaciones y cache KV (en torno a 4-5 GB en total con contexto moderado).
- VRAM estimada en cuantizacion 4 bits (GGUF Q4_K_M): alrededor de 1 GB para pesos, 2-3 GB en total.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas (RTX 3060, RTX 4060, RTX 4070); en servidor, A10, L4, A100 o H100 para mayor throughput.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas con 6 GB o mas, e incluso en CPU con llama.cpp.
- Opciones de despliegue: transformers, vLLM, llama.cpp, Ollama (previa conversion a GGUF), TGI y endpoints compatibles.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen2.5-1.5B-KK-Haiku-5.5-Flow-3K-SFT | 1,54 B | 32.768 | Apache 2.0 | Hugging Face (82 descargas) |
| Qwen2.5-1.5B-Instruct | 1,54 B | 32.768 | Apache 2.0 | Hugging Face (ampliamente usado) |
| SmolLM2-1.7B-Instruct | 1,7 B | 8.192 | Apache 2.0 | Hugging Face |
| Llama-3.2-1B-Instruct | 1,24 B | 131.072 | Llama 3.2 Community | Hugging Face (requiere aceptar licencia) |

El modelo ajustado no aporta mejoras documentadas frente a su base Instruct; la comparativa se limita a parametros, contexto y licencia, ya que no hay benchmarks publicados para este checkpoint.

## Limitaciones y advertencias

- No se han publicado evaluaciones, por lo que se desconoce si el ajuste fino degrada capacidades del modelo base (olvido catastrofico).
- El dataset de entrenamiento no esta documentado: se desconoce su composicion, tamano y posibles sesgos.
- La model card solo declara ingles, aunque el modelo base soporta 29 idiomas; el ajuste fino puede haber reducido el rendimiento multilingue.
- Riesgo de alucinacion inherente a un modelo de 1,5 B, especialmente en tareas de conocimiento factual.
- El nombre sugiere un dominio muy especifico (haikus), por lo que su comportamiento fuera de ese dominio puede ser inferior al del Instruct original.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- El repositorio de 9,3 GB incluye probablemente checkpoints redundantes; conviene verificar que archivos se descargan.
- No recomendado para produccion sin una evaluacion previa frente al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/lugman/Qwen2.5-1.5B-KK-Haiku-5.5-Flow-3K-SFT
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct
- Unsloth (GitHub): https://github.com/unslothai/unsloth
- TRL de Hugging Face: https://github.com/huggingface/trl
- Familia Qwen2.5 (blog de Alibaba): https://qwenlm.github.io/blog/qwen2.5/
