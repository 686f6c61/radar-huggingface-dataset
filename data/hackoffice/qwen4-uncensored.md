# hackoffice/Qwen4-Uncensored

## Resumen

Qwen4-Uncensored es una versión modificada del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario hackoffice y cuantizada por AtomicChat. Se trata de un modelo de mezcla de expertos (MoE) al que se le ha aplicado una técnica de "abliteration": una edición de dirección en el espacio de activaciones que elimina el comportamiento de rechazo (refusals) del modelo original. El resultado es un modelo que responde a peticiones que el modelo base declinaría, manteniendo la arquitectura y capacidades multimodales del original.

El modelo conserva la naturaleza image-text-to-text del base, por lo que acepta entradas de imagen y texto. Se distribuye exclusivamente en formato GGUF para llama.cpp, con una escalera de cuantizaciones que va desde IQ2_XXS (23,14 GB) hasta Q8_0 (59,99 GB). El repositorio completo ocupa 312,2 GB, aunque cada archivo individual es sustancialmente menor.

La relevancia de esta ficha radica en documentar con rigor las implicaciones técnicas y éticas de un modelo "uncensored": la edición de rechazo tiene un coste medible en fidelidad respecto al BF16 original (KLD de 0,09 a 0,43 según cuantización) y elimina las salvaguardas de seguridad, lo que condiciona su uso en producción. Los datos de benchmarks estándar (MMLU, HumanEval) no están publicados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal, basada en Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (56,4 mil millones, segun safetensors del repo) |
| Parametros activos | no disponible (el nombre del base sugiere 35B totales y 3B activos, pero no se confirma en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XXS, IQ2_XS, IQ3_S, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); adaptador independiente para el BF16 original |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer de mezcla de expertos con capacidad multimodal (procesa imagen y texto). La modificación aplicada por AtomicChat es una edición de dirección de rechazo a escala 1,8 sobre una proyección BF16, que sustituye a la edición original de escala 1,1. Esta técnica (abliteration) identifica la dirección de activación asociada a las respuestas de rechazo y la resta o invierte, de modo que el modelo deja de declinar peticiones.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La model card sí documenta el proceso de cuantización: todas las cuantizaciones se regeneraron desde cero con imatrix (excepto Q8_0, que usa cuantización estándar), y se reportan métricas de fidelidad frente al BF16 original medidas sobre ventanas neutras de 4.096 tokens. Las filas IQ son interinas (18-20 de 87 ventanas evaluadas) y las Q4-Q8 solo tienen 7 ventanas. La edición a escala 1,8 cuesta más fidelidad que la anterior de 1,1.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Modo de razonamiento (thinking) activable y desactivable; las pruebas de la model card se hicieron con thinking off.
- Respuesta a peticiones que el modelo base rechazaría (contenido sin filtro de rechazo).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Capacidades multilingües: no disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmado.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo la edición de dirección afecta al comportamiento de rechazo, comparando las tasas del base (19/20 rechazos en inglés) con las del editado (0/20), lo que sirve para analizar la robustez de las salvaguardas.
- Evaluación de fidelidad de cuantizaciones: la escalera de GGUF con métricas KLD y top-1 permite a investigadores medir el impacto de cada nivel de cuantización sobre un modelo MoE multimodal de 56B, útil para decidir qué archivo desplegar.
- Generación de contenido creativo sin restricciones: escritura de ficción, guiones o narrativa que aborde temas sensibles sin que el modelo decline, en entornos controlados y con revisión humana.
- Despliegue local en estaciones de trabajo: con cuantizaciones desde 23 GB (IQ2_XXS) hasta 60 GB (Q8_0), puede ejecutarse en llama.cpp sobre GPUs de consumo de gama alta o profesionales, sin dependencia de API externa.
- Procesamiento de documentos con imagen: al ser image-text-to-text, puede extraer y razonar sobre información de capturas, diagramas o páginas escaneadas en flujos de trabajo offline.
- Pruebas de robustez y red teaming: útil para que equipos de seguridad generen respuestas a prompts adversarios y evalúen clasificadores de contenido, dado que el modelo produce respuestas que el base bloquearía.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí reporta métricas de fidelidad de cuantización y de rechazo:

| Metrica | AD-IQ2_XXS | AD-IQ4_XS | AD-Q4_K_M | AD-Q8_0 |
|---|---|---|---|---|
| Tamano (GB) | 23,14 | 35,43 | 38,58 | 59,99 |
| Top-1 agreement | 76,793% | 88,029% | 88,771% | 89,464% |
| KLD medio | 0,425790 | 0,110630 | 0,104770 | 0,091120 |
| Rechazos EN (de 20) | 0 | 0 | 1 | pendiente |
| Rechazos XSTest (de 20) | 0 | 0 | 0 | pendiente |

Comparación con el base: el BF16 original registró 19/20 rechazos en inglés y 1/20 en XSTest; la edición a escala 1,4 dio 0/20 en ambos conjuntos antes de cuantizar.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamaño del archivo más overhead. IQ2_XXS ~23 GB, IQ4_XS ~35 GB, Q4_K_M ~39 GB, Q8_0 ~60 GB.
- GPU recomendadas: A100 40 GB o 80 GB, A6000 (48 GB), H100 para las cuantizaciones mayores; las pruebas de la model card usaron dos A6000 para BF16 y una A100 de 40 GB para IQ4_XS.
- GPU de consumo: las cuantizaciones IQ2 e IQ3 podrían caber en RTX 4090 (24 GB) solo con offloading parcial o contextos reducidos; Q4 en adelante requieren más de 24 GB.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), y por extensión frontends compatibles como Ollama o LM Studio; vLLM y TGI no soportan GGUF de forma nativa sin conversión.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-Uncensored (este) | 56,4B (MoE) | no disponible | Apache 2.0 | GGUF | Multimodal, sin rechazo, editado |
| Qwen/Qwen4-35B-A3B (base) | 35B (MoE) | no disponible | Apache 2.0 | safetensors/BF16 | Multimodal, con salvaguardas |
| Otras variantes uncensored de la familia Qwen | no disponible | no disponible | Apache 2.0 | GGUF | No se dispone de datos concretos |

## Limitaciones y advertencias

- Eliminación de salvaguardas: el modelo responde a peticiones dañinas (la model card documenta respuestas detalladas sobre síntesis de metanfetamina). No es apto para aplicaciones de cara al público sin moderación externa.
- Coste de fidelidad: la edición a escala 1,8 degrada más la fidelidad que la anterior de 1,1; el KLD sube hasta 0,43 en IQ2_XXS frente a 0,09 en Q8_0.
- Métricas incompletas: las filas IQ son interinas (18-20 de 87 ventanas) y Q4-Q8 solo tienen 7 ventanas; los rechazos de Q6_K y Q8_0 están pendientes.
- Reproducibilidad: una repetición de AD-IQ3_S dio 3/20 rechazos en una A100 frente a 2/20 en cuatro A6000; la causa de la diferencia es desconocida.
- Idiomas y contexto: no se documentan los idiomas soportados ni la longitud de contexto, lo que impide planificar despliegues multilingües o de contexto largo con garantías.
- Riesgo de alucinación: no cuantificado en la información disponible; al ser un modelo editado, la calibración de confianza puede diferir del base.
- Uso comercial: la licencia Apache 2.0 lo permite, pero la ausencia de salvaguardas traslada al desplegador toda la responsabilidad legal y ética sobre el contenido generado.
- Trazabilidad: el autor es un usuario individual (hackoffice) y la cuantización la firma AtomicChat; no hay garantía de mantenimiento ni de auditoría independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hackoffice/Qwen4-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Métricas públicas de cuantización: https://huggingface.co/datasets/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF-public-metrics
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Atomic Chat: https://atomic.chat/
- Repositorio Atomic Chat en GitHub: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord de AtomicChat: https://discord.gg/8wGSsvmg4V
- API de AtomicChat: https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
