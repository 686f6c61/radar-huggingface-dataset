# jjrussell10/sft3b-tulu3-dG2_lt50

## Resumen

El modelo `jjrussell10/sft3b-tulu3-dG2_lt50` es un ajuste fino supervisado (SFT) de aproximadamente 3.500 millones de parametros, derivado de `jjrussell10/pt3b-dG2_lt50` y entrenado sobre el dataset Tulu 3. Lo publica el usuario jjrussell10 en Hugging Face bajo acceso restringido. La nomenclatura sugiere un experimento de investigacion sobre el efecto del SFT con Tulu 3 en un checkpoint intermedio de 3B, con la etiqueta `dG2_lt50` probablemente referida a una ablacion o configuracion interna del autor.

El modelo se distribuye en formato safetensors con la libreria transformers y la arquitectura declarada `olmo2`, lo que lo vincula a la familia OLMo 2 de AI2. Esto es relevante porque OLMo 2 es una de las familias de modelos totalmente abiertas (pesos, datos y receta de entrenamiento publicados), y este checkpoint representa un ejemplo de reutilizacion de esa base para experimentos de post-entrenamiento.

No obstante, la informacion publica es muy limitada: no hay model card descriptiva, no se declaran idiomas, no hay resultados de benchmarks ni detalles sobre hiperparametros de entrenamiento. Cualquier evaluacion en produccion requeriria validacion propia. El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y el acceso esta restringido, lo que limita su uso como referencia reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | olmo2 (transformer decoder-only, segun tag de Hugging Face) |
| Parametros totales | 3.503.016.192 (~3,5B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo safetensors en el repo) |
| Idiomas soportados | no disponible |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | safetensors |
| Modelo base | jjrussell10/pt3b-dG2_lt50 |
| Dataset de SFT | Tulu 3 (segun nombre del modelo) |
| Tamano del repo | 14,0 GB |

## Arquitectura y entrenamiento

La arquitectura declarada es `olmo2`, la familia de transformers decoder-only de AI2. OLMo 2 emplea atencion con RoPE, normalizacion RMSNorm reordenada para estabilidad del entrenamiento y una mezcla de datos abierta en sus versiones oficiales. El checkpoint aqui descrito es un ajuste fino supervisado de un modelo base intermedio (`pt3b-dG2_lt50`), presumiblemente un preentrenamiento de 3B con algun filtro o configuracion denotada por `dG2_lt50`. No se dispone de informacion sobre el numero de tokens de preentrenamiento ni sobre la composicion exacta del dataset.

El SFT se ha realizado sobre Tulu 3, el dataset de instrucciones de AI2 que combina datos de razonamiento, matematicas, codigo, conversacion y seguridad, con un pipeline de curacion y filtrado. No se documentan hiperparametros (learning rate, epochs, batch size), ni si hubo DPO o RLHF posterior. Tampoco se especifica si el modelo conserva capacidades de tool calling o thinking mode del modelo base. Toda esta informacion debe considerarse no disponible.

## Capacidades

- Generacion de texto conversacional (pipeline declarado: text-generation, tag conversational).
- Ajuste fino sobre Tulu 3, lo que sugiere capacidad para instrucciones generales, matematicas y codigo, aunque sin verificacion publica.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso

- Experimentacion academica sobre post-entrenamiento: el modelo sirve como punto de comparacion para estudiar como el SFT con Tulu 3 afecta a un checkpoint de 3B, util en trabajos de ablacion sobre recetas de instruccion.
- Prototipado de asistentes conversacionales ligeros: con 3,5B de parametros puede desplegarse en una sola GPU consumer y usarse para validar flujos de chat antes de escalar a modelos mayores.
- Generacion de codigo en entornos controlados: si el SFT sobre Tulu 3 conserva las capacidades del base, podria emplearse para autocompletado o generacion de snippets en herramientas internas, siempre con validacion humana.
- Evaluacion de robustez y sesgos: al ser un checkpoint abierto (aunque gated), permite auditar el efecto de Tulu 3 sobre alineamiento y seguridad en modelos de 3B.
- Fine-tuning posterior especifico de dominio: su tamano manejable permite reentrenar sobre datos propios (legal, medico, soporte) con recursos modestos.
- Investigacion sobre eficiencia de inferencia: util para medir latencia y throughput de arquitecturas OLMo 2 en GPUs consumer con cuantizacion a 4 u 8 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: ~7 GB para los pesos, mas overhead de activaciones y KV cache (estimacion orientativa, no confirmada por el autor).
- VRAM estimada en cuantizacion 8 bits: ~4 GB; en 4 bits: ~2-3 GB (asumiendo compatibilidad con llama.cpp/GGUF, no confirmada).
- GPU recomendadas: cualquier GPU con 8-16 GB de VRAM (RTX 3060 12 GB, RTX 4070, RTX 4090) para FP16; A100/H100 no necesarias por el tamano.
- Cabe en GPU consumer: si, previsiblemente en RTX 3060 12 GB o superiores en FP16.
- Opciones de despliegue: transformers (soportado oficialmente), vLLM y TGI si la arquitectura olmo2 esta soportada en la version correspondiente; llama.cpp/Ollama solo si se generan pesos GGUF (no disponibles en el repo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| jjrussell10/sft3b-tulu3-dG2_lt50 | ~3,5B | no disponible | other (gated) | Restringida |
| OLMo 2 7B (AI2) | ~7B | 4.096 tokens (ampliable) | Apache 2.0 | Abierta |
| Llama 3.2 3B Instruct (Meta) | ~3,2B | 128.000 tokens | Llama 3.2 Community License | Abierta (gated) |
| Qwen2.5 3B Instruct (Alibaba) | ~3,1B | 32.768 tokens | Apache 2.0 | Abierta |

La comparativa con OLMo 2 7B, Llama 3.2 3B y Qwen2.5 3B es orientativa por tamano y categoria; no hay datos de rendimiento de este checkpoint para comparar de forma cuantitativa.

## Limitaciones y advertencias

- Ausencia de model card: no se documentan datos de entrenamiento, hiperparametros ni evaluaciones, lo que impide garantizar comportamiento en produccion.
- Riesgo de alucinacion: inherente a modelos de 3B y no cuantificado para este checkpoint.
- Sesgos: desconocidos; Tulu 3 incluye datos de seguridad, pero no hay auditoria publicada para este ajuste.
- Idiomas: no se declaran; no se debe asumir soporte multilingue.
- Licencia `other`: requiere aceptar condiciones en Hugging Face y revisar los terminos del modelo base y del dataset Tulu 3 antes de uso comercial.
- Acceso restringido (gated): puede limitar la reproducibilidad y el uso en pipelines automatizados.
- Sin garantias de soporte: 0 descargas y 0 likes; no hay comunidad ni mantenimiento conocido.
- No se dispone de pesos GGUF ni cuantizaciones publicadas; habria que generarlas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jjrussell10/sft3b-tulu3-dG2_lt50
- Modelo base: https://huggingface.co/jjrussell10/pt3b-dG2_lt50
- Dataset Tulu 3 (AI2): https://huggingface.co/datasets/allenai/tulu-3-sft-mixture
- Familia OLMo 2 (AI2): https://huggingface.co/allenai/OLMo-2-1124-7B
- Paper OLMo 2: https://arxiv.org/abs/2501.00656
