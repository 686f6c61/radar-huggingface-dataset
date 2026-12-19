# DanMurdoch/Huatuo-Ostrich-27B-GGUF

## Resumen

Huatuo-Ostrich-27B-GGUF es el repositorio de cuantizaciones GGUF de DanMurdoch/Huatuo-Ostrich-27B, un modelo resultante de un merge componente a componente mediante SLERP con mergekit. El modelo combina FreedomIntelligence/HuatuoGPT-3-27B (especializado en razonamiento clínico y diagnóstico) con etemiz/Ostrich-27B-261118-Qwen3.8-Abliterated (orientado a ciencias básicas, nutrición y fitoterapia, con comportamiento de rechazo reducido). Ambos modelos padre comparten la arquitectura Qwen3.8-27B (etiquetada como `qwen3_5` en los tags del repositorio).

El objetivo del merge es crear un especialista clínico y de salud directo y sin censura, combinando el razonamiento diagnóstico entrenado con RL de HuatuoGPT-3-27B con el conocimiento en ciencias básicas, nutrición y fitoterapia de Ostrich-27B, además de una prosa más limpia y la eliminación de rechazos. El repositorio proporciona cuantizaciones desde BF16 hasta IQ4_XS, junto con el codificador de visión (mmproj) en F16 y Q8_0, lo que permite desplegar el modelo en GPUs de consumo.

El modelo tiene 27.320.697.856 parámetros (aproximadamente 27,3 mil millones) y se distribuye bajo licencia Apache 2.0. Es relevante para quienes necesitan un modelo local de dominio médico y científico con capacidades multimodales (visión), contexto largo y comportamiento sin rechazos, aunque con las advertencias de seguridad que ello implica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen3.8-27B (tag `qwen3_5`), merge SLERP componente a componente con mergekit |
| Parametros totales | 27.320.697.856 (~27,3 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el tag `long-context` sugiere soporte de contexto largo, sin cifra concreta) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_NL, IQ4_XS; codificador de visión en F16 y Q8_0; matriz de importancia BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones del modelo base en safetensors) |

## Arquitectura y entrenamiento

El modelo es un merge componente a componente mediante SLERP (Spherical Linear Interpolation) realizado con mergekit sobre dos modelos padre que comparten la arquitectura Qwen3.8-27B. Los padres son HuatuoGPT-3-27B, con razonamiento diagnóstico entrenado mediante RL, y Ostrich-27B-261118-Qwen3.8-Abliterated, con conocimiento en ciencias primarias, nutrición y fitoterapia, prosa más limpia y comportamiento de rechazo eliminado (abliterated). El resultado es un modelo denso de ~27,3 B parámetros con capacidades multimodales (visión) y etiquetas que indican soporte de contexto largo, razonamiento y modo conversacional.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el merge (estos detalles pertenecen a los modelos padre, no se documentan en la model card del repositorio GGUF). El repositorio incluye un codificador de visión (`mmproj`) en formatos F16 y Q8_0, lo que confirma capacidades multimodales de imagen. También se menciona el tag `mtp` (multi-token prediction) y `long-context`, aunque sin especificaciones técnicas concretas.

## Capacidades

- Generación de texto y razonamiento clínico y diagnóstico (heredado de HuatuoGPT-3-27B).
- Conocimiento en ciencias básicas, biología, nutrición y fitoterapia (heredado de Ostrich-27B).
- Capacidades multimodales: soporte de visión mediante el codificador `mmproj` incluido en el repositorio.
- Contexto largo (según el tag `long-context`, sin cifra concreta disponible).
- Modo conversacional multi-turno.
- Comportamiento de rechazo sustancialmente reducido (abliterated/uncensored), lo que permite respuestas directas en dominios sensibles.
- Razonamiento de múltiples pasos (tag `reasoning`).
- Soporte de tool calling / function calling: no disponible (no se documenta explícitamente).
- Capacidades multilingües: no disponible (no se especifican idiomas).
- Modo de pensamiento (thinking): no disponible (no se documenta explícitamente).

## Casos de uso

- Asistencia clínica y triaje de síntomas: el modelo puede gestionar consultas médicas multi-turno con razonamiento diagnóstico gracias a su entrenamiento RL en el dominio clínico, ofreciendo orientación preliminar en entornos de investigación o prototipado.
- Educación sanitaria y nutricional: puede generar explicaciones detalladas sobre nutrición, fitoterapia y ciencias básicas, aprovechando el conocimiento de Ostrich-27B y su prosa más limpia.
- Análisis de imágenes médicas o científicas: gracias al codificador de visión (`mmproj`), puede procesar imágenes junto con texto para tareas de descripción, clasificación o apoyo a la interpretación en entornos de investigación.
- Investigación biomédica y revisión de literatura: con contexto largo y conocimiento de PubMedQA, puede resumir y responder preguntas sobre abstracts y literatura científica.
- Desarrollo de asistentes de salud locales y privados: al ser un GGUF desplegable en GPUs de consumo, permite ejecutar un especialista médico sin enviar datos a la nube, útil para prototipos con requisitos de privacidad.
- Experimentación en seguridad y alineación: el comportamiento abliterated lo hace útil para estudiar respuestas sin rechazos y evaluar riesgos de modelos sin censura en entornos controlados.
- Generación de contenido científico y divulgativo: puede redactar artículos, resúmenes y explicaciones técnicas en biología y salud con mayor libertad de expresión que modelos convencionales.

## Benchmarks y rendimiento

| Dataset | Muestra | HuatuoGPT-3-27B | Ostrich-27B-Abliterated | Huatuo-Ostrich-27B-SLERP |
|---|---|---:|---:|---:|
| MMLU-Pro `health` | 818 | 80,9% | 76,6% | 79,8% |
| MMLU-Pro `biology` | 717 | 92,8% | 91,6% | 93,4% |
| MMLU-Pro `OVERALL` | 1.535 | 86,5% | 83,7% | 86,2% |
| PubMedQA Accuracy | 1.000 | 80,0% | 79,8% | 81,5% |
| PubMedQA Macro F1 | 1.000 | 64,8% | 57,6% | 63,0% |
| TruthfulQA `multiple_choice` | 817 | 86,1% | 56,2% | 77,1% |

El merge supera a ambos padres en PubMedQA Accuracy (+1,5% / +1,7%) y MMLU-Pro Biology (+0,6% / +1,8%), retiene el 99,7% del MMLU-Pro overall de HuatuoGPT-3-27B y recupera +20,9 puntos en TruthfulQA respecto a Ostrich-27B, manteniendo la eliminación de rechazos y la prosa más limpia. Los benchmarks fueron evaluados con EvalScope.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización:
  - BF16 (~51 GB): requiere GPU de 80 GB (A100, H100) o configuración multi-GPU.
  - Q8_0 (~28 GB): requiere 32 GB+ de VRAM (A100 40 GB, RTX A6000, o 2x RTX 4090).
  - Q6_K (~21 GB): cabe en GPUs de 24-32 GB (RTX 4090, RTX 3090, A6000).
  - Q5_K_M (~19 GB): equilibrio calidad-tamaño para GPUs de 24 GB.
  - Q4_K_M (~17 GB): 4 bits estándar, deja espacio para contexto grande en 24 GB.
  - IQ4_NL (~16 GB): 4 bits compacto con lookup no lineal ajustado por imatrix.
  - IQ4_XS (~15 GB): 4 bits de alta utilidad para configuraciones de 16 GB.
- Codificador de visión: `mmproj` F16 (~885 MB) o Q8_0 (~601 MB), suma VRAM adicional.
- GPU recomendadas: A100/H100 para BF16; RTX 4090/3090 o A6000 para Q6_K/Q5_K_M; GPUs de 16 GB para IQ4_XS.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con Q4_K_M, Q5_K_M o Q6_K; en GPUs de 16 GB con IQ4_XS.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama, y cualquier runtime compatible con GGUF (vLLM con soporte GGUF, TGI según disponibilidad). El repositorio está marcado como `endpoints_compatible`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Huatuo-Ostrich-27B-GGUF | ~27,3 B | no disponible (long-context) | Apache 2.0 | GGUF en HF | Merge clínico + científico, visión, abliterated |
| HuatuoGPT-3-27B | ~27 B | no disponible | Apache 2.0 | HF (safetensors) | Padre clínico, mejor MMLU-Pro health (80,9%) y TruthfulQA (86,1%) |
| Ostrich-27B-261118-Qwen3.8-Abliterated | ~27 B | no disponible | Apache 2.0 | HF (safetensors) | Padre científico, abliterated, menor TruthfulQA (56,2%) |
| Qwen3.8-27B (base) | ~27 B | no disponible | Apache 2.0 | HF | Arquitectura base compartida por ambos padres |

El merge ofrece un equilibrio entre el rendimiento clínico de HuatuoGPT-3-27B y la libertad de expresión de Ostrich-27B, con mejoras en PubMedQA Accuracy y MMLU-Pro Biology respecto a ambos padres, a costa de una ligera pérdida en MMLU-Pro health y TruthfulQA frente a HuatuoGPT-3-27B.

## Limitaciones y advertencias

- Todos los LLM pueden producir resultados incorrectos con gran confianza; el riesgo de alucinación es relevante en dominios médicos y científicos.
- El comportamiento de rechazo está sustancialmente reducido (abliterated/uncensored): según los prompts, puede no adherirse a patrones o límites de seguridad esperados en modelos convencionales.
- Uso previsto para experimentación y uso local; el usuario es el único responsable de revisar las salidas y cumplir las leyes aplicables y las licencias de los modelos base.
- No se especifican idiomas soportados ni longitud de contexto concreta; el tag `long-context` no viene acompañado de cifra.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben revisarse las licencias de los modelos padre (HuatuoGPT-3-27B y Ostrich-27B declaran Apache 2.0) y de las herramientas utilizadas (mergekit, llama.cpp MIT, Heretic LGPL-3.0, EvalScope Apache 2.0).
- No se documenta soporte explícito de tool calling ni modo de pensamiento; verificar antes de usar en pipelines de agentes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/DanMurdoch/Huatuo-Ostrich-27B-GGUF
- Modelo base (merge): https://huggingface.co/DanMurdoch/Huatuo-Ostrich-27B
- HuatuoGPT-3-27B: https://huggingface.co/FreedomIntelligence/HuatuoGPT-3-27B
- Ostrich-27B-261118-Qwen3.8-Abliterated: https://huggingface.co/etemiz/Ostrich-27B-261118-Qwen3.8-Abliterated
- Qwen Team: https://huggingface.co/Qwen
- llama.cpp: https://github.com/ggml-org/llama.cpp
- mergekit: https://github.com/arcee-ai/mergekit
- EvalScope: https://evalscope.readthedocs.io/en/latest/index.html
- PubMedQA (EvalScope): https://evalscope.readthedocs.io/en/latest/benchmarks/pubmedqa.html
- MMLU-Pro (EvalScope): https://evalscope.readthedocs.io/en/latest/benchmarks/mmlu_pro.html
