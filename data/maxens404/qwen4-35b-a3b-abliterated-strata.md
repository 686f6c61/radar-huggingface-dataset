# Maxens404/Qwen4-35B-A3B-abliterated-Strata

## Resumen

Qwen4-35B-A3B-abliterated-Strata es una cuantizacion GGUF derivada de Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, segun el sufijo A3B de la nomenclatura del modelo base. La version Strata la publica el usuario de Hugging Face Maxens404 (con enlaces cruzados a la cuenta SC117) y aplica el procedimiento de "abliteration", una tecnica de edicion de pesos que reduce los mecanismos de rechazo aprendidos en el ajuste de alineamiento.

El modelo conserva la arquitectura multimodal del base (pipeline image-text-to-text) y anade soporte de razonamiento, contexto largo y prediccion multi-token (MTP), segun las etiquetas del repositorio. Se distribuye en formato GGUF y con cuantizacion denominada q4-lite, con un repositorio de 122,2 GB y 20.480.395.008 pesos completos registrados en los metadatos del Hub. Su relevancia practica reside en que permite ejecutar un MoE de 35B en hardware de consumo o GPU de gama media-alta con cuantizacion de 4 bits, y en que la abliteracion lo orienta a casos de red-teaming y evaluacion de seguridad, donde los modelos alineados rechazan consultas legitimas de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer multimodal (image-text-to-text); detalles de capas no disponibles |
| Parametros totales | 35B (segun nombre del modelo y base Qwen/Qwen4-35B-A3B) |
| Parametros activos | ~3B (inferido del sufijo A3B; confirmacion exacta no disponible) |
| Longitud de contexto | no disponible (etiqueta "long-context" sin cifra) |
| Tipos de cuantizacion | GGUF q4-lite (variante "strata-v1.2", "strata-v3"); cuantizaciones adicionales de otros repos enlazados (UD, GSQ-RCO, Basalt, Swift) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es un Qwen4-35B-A3B, es decir, un transformer con arquitectura de mezcla de expertos en el que cada token activa unicamente una fraccion del total de 35B de parametros, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamano. El etiquetado indica capacidad image-text-to-text, por lo que la arquitectura incluye un codificador visual del que no se publican detalles. Tambien aparecen etiquetas de razonamiento y de prediccion multi-token (MTP), una tecnica de decodificacion especulativa integrada por el propio modelo para acelerar la generacion.

No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni hiperparametros. La unica modificacion respecto al base documentada implicitamente por las etiquetas y por el nombre del repo es la abliteracion: una edicion de pesos que suprime las direcciones de activacion asociadas a comportamientos de rechazo, junto con una cuantizacion posterior a formato GGUF, referida en las etiquetas como "tensor-transplant" y "quantization". No hay descripcion tecnica publicada del procedimiento ni del pipeline de cuantizacion utilizados.

## Capacidades

- Generacion de texto y razonamiento de varios pasos, con soporte de modo de pensamiento (etiquetas think, segun la etiqueta "reasoning" de la model card).
- Procesamiento de entradas de imagen y texto combinadas (pipeline image-text-to-text).
- Capacidad de contexto largo, indicada en etiquetas pero sin longitud concreta especificada.
- Decodificacion acelerada mediante prediccion multi-token (MTP).
- Capacidades multilingues limitadas a ingles y chino.
- Comportamiento menos restrictivo en contenido sensible debido a la abliteracion, orientado a red-teaming y evaluacion de alineamiento.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Red-teaming y evaluacion de alineamiento: permite generar respuestas que un modelo alineado rechazaria, lo que facilita construir conjuntos de prompts adversariales y auditar los filtros de seguridad de otros sistemas.
- Investigacion sobre abliteracion: comparar el comportamiento del modelo ablacionado frente al Qwen4-35B-A3B original permite medir que capacidades y que sesgos se alteran al eliminar los mecanismos de rechazo.
- Analisis de imagenes con descripcion libre: el pipeline image-text-to-text admite tareas de captioning y VQA en contextos de investigacion donde se prefieren respuestas sin filtros editoriales.
- Procesamiento de documentos largos en ingles o chino: el soporte de contexto largo declarado permite resumir o extraer informacion de textos extensos, aunque la longitud exacta debe verificarse en pruebas empíricas.
- Ejecucion en hardware limitado: al ser un MoE de ~3B activos con cuantizacion q4, puede desplegarse en una GPU de consumo para prototipado de agentes de conversacion o generacion de codigo con baja latencia.
- Base para fine-tuning especializado en entornos controlados: la licencia Apache 2.0 permite derivar modelos adaptados a dominios concretos sin restricciones copyleft.
- Generacion de datos sinteticos para entrenamiento: su perfil menos restrictivo permite producir conjuntos de datos dificiles de obtener con modelos alineados, utiles para robustecer clasificadores de contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay cifras de MMLU, HumanEval, GSM8K ni de tareas multimodales ni comparativas con modelos similares en la model card ni en los metadatos del Hub.

## Requisitos de hardware

- VRAM estimada para inferencia: con cuantizacion de 4 bits (q4-lite), el peso ronda los 20-22 GB considerando 35B de parametros; los pesos activos (~3B) reducen el coste computacional por token, no la memoria necesaria.
- Es probable que quepa en GPUs de consumo de 24 GB (RTX 3090, RTX 4090) usando GGUF con offload parcial o completo, aunque el repo pesa 122,2 GB por incluir multiples variantes y debera descargarse solo el archivo GGUF correspondiente.
- Para contexto largo y lotes grandes, se recomienda A100 40/80 GB o H100.
- Opciones de despliegue: llama.cpp y Ollama para GGUF en local; vLLM y TGI son compatibles con el base en safetensors, pero no se confirma soporte directo de este GGUF en vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B MoE / ~3B activos | no disponible | no publicada en esta ficha | apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-abliterated-Strata | 35B MoE / ~3B activos | no disponible | no publicado | apache-2.0 | Hugging Face (GGUF) |
| Qwen4-35B-A3B-abliterated-Basalt | 35B MoE | no disponible | no publicado | apache-2.0 | Hugging Face (variante enlazada) |
| Qwen4-35B-A3B-abliterated-UD-GGUF | 35B MoE | no disponible | no publicado | apache-2.0 | Hugging Face (variante enlazada) |

La comparativa con modelos de otra familia (por ejemplo, MoE de tamano equivalente) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion elimina mecanismos de rechazo y previsiblemente aumenta la probabilidad de generar contenido sensible o danino; no debe exponerse a usuarios no supervisados.
- Riesgo de alucinacion no cuantificado: al ser un modelo cuantizado en 4 bits, la precision numerica es menor que en versiones en fp16/bf16, lo que puede degradar tareas de razonamiento y matematicas.
- Idiomas: solo se declaran ingles y chino; el rendimiento en castellano no esta garantizado ni documentado.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni asume responsabilidad por el contenido generado tras la abliteracion.
- Los datos de contexto, parametros activos y composicion de entrenamiento no estan documentados en la model card, por lo que conviene verificarlos antes de emplear el modelo en produccion.
- El repositorio ocupa 122,2 GB y puede contener varias cuantizaciones y archivos; es necesario seleccionar el GGUF concreto segun la VRAM disponible.
- No se publican benchmarks, por lo que cualquier afirmacion de calidad o rendimiento queda pendiente de validacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Maxens404/Qwen4-35B-A3B-abliterated-Strata
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio relacionado (SC117 / Qwen4-35B-A3B-abliterated-Strata): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- Variante UD GGUF: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Variante GSQ-RCO GGUF: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Variante Basalt: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
- Variante Swift: https://huggingface.co/SC117/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Version en chino del README: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata/blob/main/README.zh-CN.md
