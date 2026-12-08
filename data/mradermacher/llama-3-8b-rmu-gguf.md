# mradermacher/Llama-3-8B-RMU-GGUF

## Resumen

Llama-3-8B-RMU-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo longphann/Llama-3-8B-RMU, un fine-tuning del Llama 3 de 8.000 millones de parametros publicado por Meta. Las cuantizaciones las produce mradermacher, un conocido generador de quants en la comunidad de Hugging Face, con el objetivo de facilitar la inferencia en CPU y GPUs de consumo mediante llama.cpp y herramientas compatibles.

El modelo base sigue la arquitectura transformer decoder-only de Llama 3, con 8.030.261.248 parametros totales segun los pesos en safetensors. El sufijo RMU hace referencia al fine-tuning aplicado por longphann, si bien la model card del repositorio cuantizado no detalla el dataset ni el procedimiento de entrenamiento empleado. El repositorio incluye 14 variantes de cuantizacion desde Q2_K (3,3 GB) hasta f16 (16,2 GB), lo que cubre un rango amplio de presupuestos de memoria.

La relevancia de esta ficha es practica: permite desplegar un modelo de 8B en hardware modesto, pero conviene tener presente que se trata de un derivado de terceros sin benchmarks publicados en la informacion disponible, con licencia no declarada y solo idioma ingles declarado. Es un artefacto de conveniencia para experimentacion, no una version oficial de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3), segun modelo base |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (el modelo base Llama 3 soporta 8.192 tokens, dato no confirmado para este fine-tuning) |
| Tipos de cuantizacion | Q2_K, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Llama 3, con 8.000 millones de parametros, atencion multi-cabeza con RoPE y tokenizador BPE de 128.256 entradas (caracteristicas estandar de Llama 3 8B). El fine-tuning RMU aplicado por longphann no esta documentado en la model card del repositorio cuantizado: no se especifican tokens de entrenamiento, composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o SFT. Tampoco se indica si se modifico la ventana de contexto o el tokenizador respecto al original.

La innovacion tecnica de este repositorio es exclusivamente la cuantizacion. mradermacher genera quants estaticos (no ponderados ni imatrix, segun indica la propia model card) con la herramienta de llama.cpp. El repositorio incluye la grafica comparativa de perplejidad de ikawrakow y la referencia a las notas de Artefact2 sobre eleccion de tipos de cuantizacion. No hay decodificacion especulativa, atencion lineal ni otras optimizaciones propias.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Llama 3 8B.
- Razonamiento basico y respuesta a instrucciones, condicionado al fine-tuning RMU no documentado.
- Generacion de codigo y matematicas a nivel de un modelo 8B de su generacion (sin benchmarks publicados que lo confirmen para este derivado).
- Tool calling y function calling: no confirmado para este fine-tuning; Llama 3 base lo soporta de forma limitada, pero no hay evidencia de que el fine-tuning lo preserve.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Experimentacion local en CPU: las variantes Q4_K_S y Q4_K_M (4,8 y 5,0 GB) permiten ejecutar el modelo en un portatil moderno con llama.cpp, util para prototipar sin GPU.
- Despliegue en GPUs de consumo: la variante Q8_0 (8,6 GB) cabe en una RTX 3060 de 12 GB o superior, adecuada para pruebas de calidad cercana al original.
- Evaluacion de fine-tunings de terceros: sirve para comparar el comportamiento del RMU frente al Llama 3 8B original en tareas controladas antes de adoptar un derivado.
- Generacion de texto en ingles para pipelines internos: con Q5_K_M (5,8 GB) se obtiene un equilibrio razonable calidad/memoria para tareas de resumen o clasificacion.
- Entornos con restricciones de memoria extrema: la variante Q2_K (3,3 GB) permite ejecucion en dispositivos con 4 GB de RAM, a costa de perdida notable de calidad.
- Base para cuantizaciones adicionales o merges: el repositorio ofrece el f16 (16,2 GB) como punto de partida para re-cuantizar o combinar con otras tecnicas.
- Investigacion sobre robustez de cuantizacion: la bateria de 14 variantes permite medir degradacion de perplejidad y calidad por tipo de quant en un mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia (segun variante): Q2_K 3,3 GB; Q4_K_M 5,0 GB; Q6_K 6,7 GB; Q8_0 8,6 GB; f16 16,2 GB. Anadir entre 1 y 2 GB adicionales para el contexto KV cache.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para las variantes Q6_K y Q8_0. A100 y H100 no son necesarias para un modelo 8B, pero funcionan.
- Cabe en GPU de consumo: si, desde una GTX 1660 6 GB con Q4_K_S hasta una RTX 4090 con f16.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, koboldcpp. vLLM y TGI no consumen GGUF de forma nativa (requieren el modelo en safetensors).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Llama-3-8B-RMU-GGUF (este) | 8,03B | no disponible | no disponible | GGUF | Fine-tuning de terceros sin benchmarks |
| Llama-3-8B-Instruct (Meta) | 8,03B | 8.192 | Llama 3 Community License | safetensors, GGUF | Version oficial con benchmarks publicados |
| Mistral-7B-Instruct-v0.3 | 7,24B | 32.768 | Apache 2.0 | safetensors, GGUF | Alternativa permisiva con contexto mayor |
| Qwen2-7B-Instruct | 7,62B | 131.072 | Apache 2.0 | safetensors, GGUF | Contexto muy superior y licencia permisiva |

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido; hay que consultar la licencia del modelo base longphann/Llama-3-8B-RMU y, en ultima instancia, la Llama 3 Community License de Meta.
- Solo ingles declarado: no se recomienda su uso en castellano sin evaluacion previa.
- Fine-tuning de terceros sin documentacion: se desconoce el dataset, el objetivo del entrenamiento (el sufijo RMU no se explica) y si introduce sesgos o comportamientos no deseados.
- Riesgo de alucinacion: inherente a los modelos 8B de su generacion, agravado por la falta de benchmarks que validen su calidad.
- Cuantizaciones estaticas sin imatrix: la model card indica que no hay quants ponderados disponibles; las variantes de baja calidad (Q2_K, Q3_K_M) degradan notablemente la perplejidad.
- Sin garantias de soporte: repositorio con 43 descargas y 0 likes, actualizado por ultima vez en 2026 pero sin actividad de la comunidad.
- No apto para produccion critica sin evaluacion propia: al no haber benchmarks ni model card detallada, cualquier despliegue debe ir precedido de una bateria de pruebas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Llama-3-8B-RMU-GGUF
- Modelo base: https://huggingface.co/longphann/Llama-3-8B-RMU
- Pagina de descargas del autor: https://hf.tst.eu/model#Llama-3-8B-RMU-GGUF
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de perplejidad por tipo de quant (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
