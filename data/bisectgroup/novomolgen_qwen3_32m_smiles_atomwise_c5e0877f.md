# bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_c5e0877f

## Resumen

NovoMolGen es un modelo de lenguaje químico preentrenado de tipo causal (arquitectura Qwen3) orientado a la generación de moléculas representadas como cadenas SMILES. Lo desarrolla el grupo bisectgroup y se publica en Hugging Face bajo licencia Apache 2.0. Con 31.928.064 parámetros (aproximadamente 32 millones), es un modelo compacto pensado para tareas de quimioinformática generativa, no para conversación general.

El checkpoint concreto, `NovoMolGen_qwen3_32m_smiles_atomwise_c5e0877f`, se ha entrenado bajo parametrización de actualización máxima (muP) con anchura base `d_base = 384`, lo que implica que la escala de lectura de logits debe multiplicarse por `384 / d_model` (en este caso, 1, al coincidir `d_model = 384`). La model card advierte explícitamente de que no debe muestrearse directamente con `AutoModelForCausalLM` sin aplicar ese factor, y recomienda cargar el modelo mediante la función `load_novomolgen`, que instala el hook de escalado de lectura muP de forma automática.

Su relevancia radica en que demuestra la aplicación de técnicas modernas de entrenamiento (muP) al dominio químico con un modelo pequeño, lo que facilita el ajuste fino y el despliegue en recursos modestos. La información pública disponible es muy limitada: no se detallan idiomas, datos de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Qwen3 (text-generation) |
| Parametros totales | 31.928.064 (~32 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | No disponible (dominio quimico: SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer causal de tipo decoder-only, con `d_model = 384` según la model card. El entrenamiento se realizó bajo parametrización de actualización máxima (muP), una técnica que permite transferir hiperparámetros óptimos entre anchuras de modelo y que exige escalar la lectura de logits por `384 / d_model`. Para este checkpoint concreto ese factor es 1, pero la advertencia es relevante para otros checkpoints de la familia con anchuras distintas.

El dominio de entrenamiento es químico: la generación se realiza sobre cadenas SMILES con una variante "atomwise" (según el identificador del checkpoint). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en el dominio químico, concretamente cadenas SMILES de moléculas.
- Generación de moléculas válidas como representación textual (SMILES), orientada a tareas de diseño molecular.
- Modelo causal de propósito general en cuanto a arquitectura, pero especializado en química por entrenamiento.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles (el dominio es SMILES, no lenguaje natural).
- No se documentan capacidades especiales como modo de razonamiento, visión o audio.

## Casos de uso

- Generación de moléculas candidatas en pipelines de descubrimiento de fármacos: el modelo produce cadenas SMILES que pueden filtrarse posteriormente con herramientas de quimioinformática (RDKit) para validar valencia, propiedades fisicoquímicas y reglas de Lipinski.
- Aumento de datos para entrenamiento de modelos predictivos: al generar moléculas sintéticas válidas se puede ampliar el conjunto de entrenamiento de modelos de propiedad o actividad.
- Exploración de espacio químico en diseño generativo: muestrear moléculas condicionadas por prefijos SMILES para explorar regiones concretas del espacio molecular.
- Prototipado rápido en investigación: con ~32 M de parámetros, el modelo puede ajustarse finamente en una única GPU consumer para experimentos de química generativa.
- Generación de bibliotecas virtuales para cribado: producir lotes de SMILES que luego se evalúan con docking molecular o modelos de predicción de actividad.
- Docencia y experimentación con muP: el checkpoint sirve como ejemplo práctico de entrenamiento con parametrización muP en un dominio científico, útil para reproducir y estudiar la técnica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~32 M de parámetros en fp32 se requieren aproximadamente 128 MB de pesos; en fp16/bf16, unos 64 MB. El repositorio ocupa 1,9 GB, lo que sugiere que puede incluir multiples artefactos o checkpoints, pero el checkpoint individual es muy pequeno.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; cabe holgadamente en GPUs consumer como RTX 3060, RTX 4090 o incluso en CPU.
- Cabe en consumer GPU: si, en practicamente cualquier GPU moderna e incluso en CPU para inferencia.
- Opciones de despliegue: transformers (libreria nativa), text-generation-inference (segun tags), endpoints compatibles. No se documenta soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles. Dado el tamano, se espera baja latencia, pero no hay datos publicados.

## Comparativa con modelos similares

No disponible. No se dispone de informacion sobre modelos comparables de generacion molecular con arquitectura Qwen3 o con parametrizacion muP en la informacion proporcionada.

## Limitaciones y advertencias

- La model card advierte de forma critica que no debe muestrearse directamente con `AutoModelForCausalLM` sin aplicar el multiplicador de lectura muP (`384 / d_model`); para este checkpoint el factor es 1, pero para otros de la familia no. Se recomienda cargar siempre mediante `load_novomolgen`.
- Sesgos conocidos: no disponibles. Al ser un modelo de dominio quimico, puede reproducir sesgos presentes en los datasets de entrenamiento (por ejemplo, sesgo hacia ciertas familias de compuestos).
- Riesgo de alucinacion: como modelo generativo de SMILES, puede producir cadenas quimicamente invalidas; se recomienda validacion con RDKit u otras herramientas antes de usar las moleculas generadas.
- Limitaciones de contexto o idioma: no disponibles. El modelo no esta orientado a lenguaje natural.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin restricciones copyleft; no obstante, el usuario debe verificar el cumplimiento de la licencia en su contexto.
- Caveat para produccion: la dependencia de una funcion de carga personalizada (`load_novomolgen`) y de un hook de escalado muP incrementa el riesgo de errores de integracion; conviene validar el pipeline de carga en el entorno de produccion.
- El repositorio ocupa 1,9 GB para un modelo de 32 M de parametros, lo que sugiere la presencia de artefactos adicionales; conviene revisar el contenido del repo antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_c5e0877f
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
