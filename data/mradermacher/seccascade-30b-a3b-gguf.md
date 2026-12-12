# mradermacher/SecCascade-30B-A3B-GGUF

## Resumen

SecCascade-30B-A3B es un modelo de lenguaje especializado en ciberseguridad, auditoría de código y análisis de vulnerabilidades, desarrollado por PRISSETIK y distribuido en formato GGUF por mradermacher. Se trata de un ajuste fino (fine-tuning) sobre una base de la familia Nemotron de NVIDIA, con arquitectura híbrida MoE (Mixture of Experts) y Mamba2, que combina capas de atención con capas de espacio de estados para manejar contextos largos de forma eficiente. El modelo cuenta con 31.577.940.288 parámetros totales y una designación "A3B" que indica aproximadamente 3.000 millones de parámetros activos por token, lo que reduce el coste computacional en inferencia frente a un modelo denso del mismo tamaño.

El modelo está orientado a tareas de AppSec: revisión de código en busca de vulnerabilidades, clasificación CWE, generación de parches de seguridad y razonamiento sobre técnicas de ataque. Ha sido entrenado con datasets específicos del dominio como CIRCL/vulnerability-cwe-patch, CyberNative/Code_Vulnerability_Security_DPO_v2 y saidutta69/CyberSec-Reasoning-Premium, además de datos generales de código y razonamiento (nvidia/OpenCodeReasoning, nvidia/Nemotron-Cascade-2-SFT-Data). Incorpora una fase de DPO (Direct Preference Optimization) para alinear las respuestas hacia salidas de seguridad de mayor calidad.

Esta ficha corresponde a la cuantización GGUF estática publicada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles. El modelo base es PRISSETIK/SecCascade-30B-A3B y la licencia es la NVIDIA Open Model License, lo que condiciona el uso comercial. Los idiomas declarados son inglés y ruso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con MoE y Mamba2 (familia Nemotron) |
| Parametros totales | 31.577.940.288 |
| Parametros activos | aproximadamente 3.000 millones (designación A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, IQ4_XS, Q3_K_M, Q3_K_L, Q4_K_S, Q5_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | inglés, ruso |
| Licencia | NVIDIA Open Model License |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura híbrida que combina capas de atención con capas Mamba2 (modelo de espacio de estados), siguiendo el diseño de la familia Nemotron de NVIDIA. Esta combinación busca mantener la calidad de la atención en tareas que requieren recuperación precisa de información, al tiempo que reduce el coste de memoria y cómputo en secuencias largas gracias a las capas de espacio de estados. La componente MoE con aproximadamente 3.000 millones de parámetros activos por token permite un throughput alto en inferencia con un coste de activación contenido.

El entrenamiento parte del modelo base PRISSETIK/SecCascade-30B-A3B y utiliza una mezcla de datasets: datos SFT de Nemotron (nvidia/Nemotron-Cascade-2-SFT-Data), datos de razonamiento sobre código (nvidia/OpenCodeReasoning), datos específicos de ciberseguridad y razonamiento (saidutta69/CyberSec-Reasoning-Premium), parches de vulnerabilidades con clasificación CWE (CIRCL/vulnerability-cwe-patch), preferencias de seguridad en código (CyberNative/Code_Vulnerability_Security_DPO_v2) y técnicas de ataque (CIRCL/vulnerability-attack-techniques). Se aplicó una fase de DPO para alinear las respuestas. No se dispone de información sobre el número exacto de tokens de entrenamiento ni sobre la composición porcentual del dataset.

## Capacidades

- Generación de texto y razonamiento general, con énfasis en dominios técnicos de seguridad.
- Auditoría de código y detección de vulnerabilidades, incluyendo clasificación según CWE.
- Generación y sugerencia de parches de seguridad a partir de vulnerabilidades identificadas.
- Razonamiento sobre técnicas de ataque (mitre/attack techniques) y modelos de amenaza.
- Capacidades de programación y razonamiento sobre código (heredadas de OpenCodeReasoning).
- Soporte conversacional multi-turno (tag conversational).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Idiomas: inglés y ruso.
- No se ha documentado soporte explícito de tool calling, function calling, agentes autónomos, visión, audio ni modo de razonamiento extendido (thinking mode) en la información disponible.

## Casos de uso

- Revisión de código en pipelines de CI/CD: el modelo puede analizar diffs y ficheros de código para detectar patrones de vulnerabilidad conocidos (inyección SQL, XSS, desbordamientos) y clasificarlos por CWE, integrándose como paso de auditoría automatizada antes del merge.
- Generación de parches de seguridad: dado un fragmento de código vulnerable y su CWE asociado, el modelo puede proponer una corrección, aprovechando el entrenamiento sobre CIRCL/vulnerability-cwe-patch.
- Triaje de informes de vulnerabilidades: clasificación y priorización de hallazgos de escáneres SAST/DAST, mapeando cada hallazgo a su CWE y sugiriendo severidad y contexto explotable.
- Formación y concienciación en seguridad: generación de explicaciones didácticas sobre técnicas de ataque y su mitigación, útil para equipos de AppSec y programas de formación interna.
- Asistencia a analistas SOC: resumen y enriquecimiento de alertas y técnicas de ataque, apoyándose en el entrenamiento sobre CIRCL/vulnerability-attack-techniques para contextualizar indicadores.
- Documentación de seguridad y threat modeling: redacción de descripciones de riesgos, contramedidas y modelos de amenaza a partir de la arquitectura de un sistema descrita en lenguaje natural.
- Despliegue local en entornos air-gapped: al distribuirse en GGUF, puede ejecutarse en estaciones de trabajo sin conexión, lo que resulta adecuado para auditorías de código confidencial en entornos con requisitos estrictos de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada según cuantización: Q2_K y Q3_K_S ocupan aproximadamente 18 GB; IQ4_XS 18,3 GB; Q4_K_M 24,6 GB; Q5_K_M 26,1 GB; Q6_K y Q8_0 en torno a 33,6-33,7 GB. A estas cifras hay que sumar el espacio para el contexto KV cache, que crece con la longitud de secuencia.
- GPU recomendadas: para Q4_K_M en adelante se recomienda una GPU con 24 GB o más (RTX 3090, RTX 4090, A10G, L4 con 24 GB). Para Q6_K y Q8_0 conviene una A100 40 GB, H100 o RTX A6000 (48 GB). Las cuantizaciones Q2_K/Q3_K_S pueden caber en GPUs de 16-20 GB con contexto reducido.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) con cuantizaciones Q4_K_M o inferiores y contexto moderado; en GPUs de 16 GB solo con cuantizaciones muy agresivas y contexto corto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y servidores compatibles con GGUF. Para el modelo base en safetensors, vLLM o TGI si la arquitectura híbrida Mamba2/MoE está soportada por el runtime correspondiente (no confirmado en la información disponible).
- Latencia y throughput: no disponible. Al tratarse de un MoE con aproximadamente 3.000 millones de parámetros activos, se espera un throughput superior al de un modelo denso de 30B, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Formato |
|---|---|---|---|---|---|
| SecCascade-30B-A3B (este) | 31,6B totales / ~3B activos | no disponible | Ciberseguridad y auditoría de código | NVIDIA Open Model License | GGUF, safetensors |
| Qwen3-30B-A3B | 30B totales / ~3B activos | no disponible | Propósito general, razonamiento | Apache 2.0 (según modelo base Qwen) | GGUF, safetensors |
| Nemotron (familia base) | variable | no disponible | Propósito general | NVIDIA Open Model License | safetensors |

La comparación con Qwen3-30B-A3B es pertinente por tamaño y arquitectura MoE similar, pero SecCascade está especializado en seguridad mientras que Qwen3 es de propósito general. No se dispone de datos de benchmarks que permitan comparar rendimiento de forma cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse con datos de ciberseguridad en inglés y ruso, puede presentar sesgos hacia esos idiomas y hacia convenciones de seguridad occidentales.
- Riesgo de alucinación: como todo modelo generativo, puede inventar CWEs, referencias a parches o técnicas de ataque inexistentes. En auditoría de seguridad, las salidas deben validarse manualmente antes de aplicarse.
- Limitaciones de contexto e idioma: solo se declaran inglés y ruso; el rendimiento en castellano no está garantizado. La longitud de contexto no está documentada, lo que dificulta planificar análisis de ficheros grandes.
- Licencia: NVIDIA Open Model License, no es una licencia de código abierto permisiva. El uso comercial está sujeto a los términos de dicha licencia (restricciones de redistribución y atribución); conviene revisarla antes de desplegar en producción.
- El modelo está orientado a seguridad ofensiva y defensiva; su uso para generar exploits o ataques reales puede vulnerar políticas de uso aceptable y legislación aplicable.
- Las cuantizaciones GGUF estáticas de baja precisión (Q2_K, Q3_K_S) pueden degradar notablemente la calidad en tareas de razonamiento de seguridad; se recomienda Q4_K_M o superior para uso serio.
- No se dispone de información sobre evaluación de seguridad del propio modelo (red teaming, tasas de falsos positivos en detección de vulnerabilidades).

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/mradermacher/SecCascade-30B-A3B-GGUF
- Modelo base: https://huggingface.co/PRISSETIK/SecCascade-30B-A3B
- Página de descargas de mradermacher para este modelo: https://hf.tst.eu/model#SecCascade-30B-A3B-GGUF
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Dataset Nemotron-Cascade-2-SFT-Data: https://huggingface.co/datasets/nvidia/Nemotron-Cascade-2-SFT-Data
- Dataset OpenCodeReasoning: https://huggingface.co/datasets/nvidia/OpenCodeReasoning
- Dataset CyberSec-Reasoning-Premium: https://huggingface.co/datasets/saidutta69/CyberSec-Reasoning-Premium
- Dataset vulnerability-cwe-patch (CIRCL): https://huggingface.co/datasets/CIRCL/vulnerability-cwe-patch
- Dataset Code_Vulnerability_Security_DPO_v2 (CyberNative): https://huggingface.co/datasets/CyberNative/Code_Vulnerability_Security_DPO_v2
- Dataset vulnerability-attack-techniques (CIRCL): https://huggingface.co/datasets/CIRCL/vulnerability-attack-techniques
- Repositorio de peticiones de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
