# lugman/Qwen2.5-1.5B-KK-SGR-Astra-No-Distance-GPT-OSS

## Resumen

Qwen2.5-1.5B-KK-SGR-Astra-No-Distance-GPT-OSS es un ajuste fino (fine-tuning) del modelo Qwen2.5-1.5B-Instruct de Alibaba, publicado por el usuario lugman en Hugging Face. Se trata de un modelo de generacion de texto de 1.543.714.304 parametros (aproximadamente 1,5 mil millones) construido sobre la arquitectura transformer densa Qwen2, con licencia Apache 2.0 y entrenado con las herramientas de Unsloth y la libreria TRL de Hugging Face.

El modelo parte de la version Instruct de Qwen2.5-1.5B, que ya incorpora ajuste por instrucciones y alineamiento conversacional. El autor no documenta en la model card que datos de entrenamiento adicionales, que tecnica de ajuste (LoRA, QLoRA, full fine-tuning) ni que objetivos concretos persigue el fine-tuning; el nombre del repositorio sugiere un experimento personal de ajuste sin una descripcion tecnica publica.

La relevancia de este modelo es limitada: cuenta con cero descargas y cero likes en el momento de la consulta, no publica benchmarks ni detalles de entrenamiento, y su model card es practicamente la plantilla por defecto de Unsloth. Resulta util como ejemplo de fine-tuning ligero de Qwen2.5 con Unsloth, pero no como modelo de produccion sin una evaluacion adicional por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2), decoder-only |
| Parametros totales | 1.543.714.304 (segun safetensors) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B-Instruct soporta hasta 32.768 tokens, pero el fine-tuning no lo documenta) |
| Tipos de cuantizacion | No disponible (el repo publica safetensors sin variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 de Qwen2.5-1.5B-Instruct: un transformer decoder-only denso con atencion de causalidad estandar, normalizacion RMSNorm, activacion SwiGLU y embeddings de tokens compartidos con la cabeza de salida. Al tratarse de un fine-tuning, la arquitectura base no se modifica; solo se ajustan los pesos sobre el checkpoint Instruct de Unsloth.

El autor indica que el entrenamiento se realizo con Unsloth y la libreria TRL de Hugging Face, lo que sugiere un ajuste supervisado (SFT) o posiblemente DPO/ORPO con LoRA o QLoRA, aunque no se especifica la tecnica, el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF. No se documentan innovaciones tecnicas adicionales: no hay decodificacion especulativa, atencion lineal ni modos de razonamiento extendido mas alla de lo que ofrece el modelo base.

## Capacidades

- Generacion de texto conversacional en ingles, heredada de Qwen2.5-1.5B-Instruct.
- Razonamiento basico y respuesta a instrucciones de complejidad baja-media, limitado por el tamano de 1,5B parametros.
- Generacion de codigo y matematicas a nivel introductorio, coherente con el modelo base.
- Soporte de tool calling y function calling heredado del formato de chat de Qwen2.5 (no verificado tras el fine-tuning).
- Capacidad multilingue reducida: la model card solo declara ingles, aunque el modelo base soporta mas idiomas.
- No se documentan capacidades de vision, audio ni modo thinking explicito.

## Casos de uso

- Prototipado rapido de chatbots: el modelo puede servir para validar un flujo conversacional en local con un unico GPU de consumo antes de invertir en modelos mayores, gracias a sus ~1,5B parametros.
- Generacion de texto en ingles para tareas de resumen o reescritura de baja criticidad: adecuado para pipelines internos donde el coste por token importa mas que la precision absoluta.
- Fine-tuning experimental con Unsloth: util como punto de partida para desarrolladores que quieran reproducir el flujo de ajuste ligero documentado por Unsloth sobre Qwen2.5.
- Asistente de codigo para autocompletado simple: puede integrarse en editores o scripts para sugerencias de una o dos lineas, con revision humana obligatoria.
- Clasificacion y etiquetado de texto mediante prompting: su tamano permite ejecutarlo en CPU o GPU modesta para tareas de extraccion de entidades o categorizacion.
- Educacion e investigacion: sirve como caso de estudio de fine-tuning de modelos pequenos con licencia permisiva (Apache 2.0) para experimentos academicos.
- Generacion de respuestas en entornos con recursos limitados: cabe en GPUs de 8 GB en cuantizacion de 4 bits, lo que permite desplegarlo en portatiles o dispositivos edge.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no incluye evaluaciones en la model card ni referencias a MMLU, HumanEval, GSM8K u otras pruebas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,1 GB en FP16 (1,54B parametros x 2 bytes), unos 1,6 GB en cuantizacion de 4 bits y alrededor de 0,8 GB en 2 bits (estimacion teorica, sin contar overhead de activaciones ni cache KV).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM en FP16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna de 6 GB o mas; tambien en CPU con llama.cpp u Ollama.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp, Ollama (previa conversion a GGUF) y endpoints compatibles de Hugging Face.
- Latencia y throughput: no disponibles; al ser un modelo de 1,5B, se espera una latencia baja (decenas de milisegundos por token en GPU moderna), pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen2.5-1.5B-KK-SGR-Astra-No-Distance-GPT-OSS | 1,54B | No disponible | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen2.5-1.5B-Instruct | 1,54B | 32.768 tokens | Apache 2.0 | Hugging Face, ampliamente usado |
| SmolLM2-1.7B-Instruct | 1,7B | 8.192 tokens (ampliable) | Apache 2.0 | Hugging Face |
| Llama-3.2-1B-Instruct | 1,24B | 128.000 tokens | Llama 3.2 Community License | Hugging Face, con restricciones de uso |

El modelo de lugman no aporta ventajas documentadas frente a Qwen2.5-1.5B-Instruct, del que deriva; la comparativa se limita a tamano y licencia, sin datos de rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de Qwen2.5, hereda los sesgos del dataset de entrenamiento original, no evaluados tras el fine-tuning.
- Riesgo de alucinacion: alto en tareas de conocimiento factual, tipico de modelos de 1,5B parametros.
- Limitaciones de contexto e idioma: la model card solo declara ingles; el contexto maximo no esta documentado y podria haberse reducido respecto al modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Caveat para produccion: cero descargas, cero likes y ausencia total de evaluaciones hacen desaconsejable su uso en produccion sin una validacion exhaustiva propia. Se recomienda comparar contra el modelo base Qwen2.5-1.5B-Instruct antes de adoptarlo.
- El nombre del repositorio sugiere un experimento personal sin objetivo claro; no hay informacion sobre el dataset de ajuste ni sobre posibles regresiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Qwen2.5-1.5B-KK-SGR-Astra-No-Distance-GPT-OSS
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Libreria TRL de Hugging Face: https://github.com/huggingface/trl
- Modelo Qwen2.5-1.5B-Instruct original: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
