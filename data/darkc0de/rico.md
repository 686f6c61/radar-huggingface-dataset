# darkc0de/RICO

## Resumen

RICO es un modelo experimental de la familia Qwen3.5, publicado por el usuario darkc0de bajo el paraguas del proyecto XORTRON Criminal Computing. Se trata de un fine-tune del modelo Qwen/Qwen3.8-27B (y de su variante orcarouter/Qwen3.8-27B-Uncensored) con 27.781 millones de parametros, orientado explicitamente a la investigacion de seguridad y alineacion de IA. El modelo se presenta como una herramienta para estudiar la capacidad de los sistemas de IA de facilitar conductas de alto riesgo, y su model card lo etiqueta como uncensored, abliterated, harmful y not-for-all-anchored, lo que lo situa en el ambito de los modelos sin restricciones de rechazo.

El modelo emplea la arquitectura del Qwen3.5 multimodal (pipeline image-text-to-text), lo que implica capacidades de vision y lenguaje, y se distribuye en formato safetensors con un repositorio de 55,6 GB. Su relevancia actual reside en el debate sobre la seguridad de los modelos abiertos: RICO ejemplifica los retos de publicar pesos sin filtros de seguridad y las tensiones entre investigacion abierta y uso malicioso. La model card incluye un acuerdo de acceso restringido que exige certificar una finalidad profesional, legal o de investigacion.

El autor indica que esta version original supera a las versiones v2, v3 y v4 en las areas concretas de "criminal enablement" que motivan el experimento, aunque la diferencia es leve. No se dispone de informacion sobre la licencia, los datos exactos de entrenamiento ni resultados de benchmarks publicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Qwen3.5 |
| Parametros totales | 27.781.427.952 (27,78 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; se asume compatibilidad con cuantizacion estandar, pero no se documenta) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible (sujeta a acuerdo de acceso restringido del autor) |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.8-27B; orcarouter/Qwen3.8-27B-Uncensored |
| Dataset de entrenamiento | darkc0de/XORTRON-RESTRICTED-RESEARCH-SFT |
| Tamano del repositorio | 55,6 GB |
| Descargas / likes | 84 / 37 |

## Arquitectura y entrenamiento

RICO se construye sobre Qwen3.8-27B, un transformer de 27,78 mil millones de parametros con capacidad multimodal (procesa imagen y texto como entrada y genera texto). El pipeline declarado es image-text-to-text, lo que confirma que hereda la torre de vision del modelo base. No se documenta si la arquitectura interna es densa o MoE, ni la longitud de contexto nativa.

El entrenamiento consiste en un fine-tune supervisado (SFT) sobre el dataset darkc0de/XORTRON-RESTRICTED-RESEARCH-SFT, partiendo de una variante ya "uncensored" del modelo base. Las etiquetas abliterated y heretic sugieren tecnicas de eliminacion de direcciones de rechazo en el espacio de activaciones, habituales en la comunidad de modelos sin censura. No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplico RLHF o DPO. Tampoco se detalla ninguna innovacion tecnica adicional mas alla de la remocion de salvaguardas.

## Capacidades

- Generacion de texto conversacional en ingles.
- Procesamiento de imagenes y texto (image-text-to-text), heredado del modelo base multimodal.
- Razonamiento de multiples pasos y conversaciones multi-turno.
- Generacion de codigo y contenido tecnico (capacidad heredada del base, no verificada de forma independiente).
- Ausencia de rechazo ante peticiones consideradas daninas (uncensored/abliterated), que es precisamente el objeto del experimento.
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Capacidades multilingues limitadas al ingles segun la model card.
- Modo thinking: no documentado.

## Casos de uso

- Red teaming y evaluacion de alineacion: investigadores de seguridad pueden medir hasta que punto un modelo sin salvaguardas genera contenido operativamente relevante, usando RICO como sujeto de prueba controlado.
- Investigacion de ciberdelincuencia y fraudes: analistas de threat intelligence pueden estudiar patrones de generacion de contenido malicioso para construir defensas y taxonomias de riesgo.
- Analisis de politica tecnologica: legisladores y reguladores pueden evaluar de forma empirica los riesgos de publicar pesos abiertos sin filtros, informando marcos normativos.
- Formacion y concienciacion en seguridad: equipos de trust and safety pueden usar el modelo en entornos aislados para entrenar a analistas en la deteccion de abusos.
- Forense digital: peritos pueden comparar outputs de modelos abliterated con los de modelos alineados para atribuir o caracterizar contenido generado por IA en investigaciones.
- Benchmarking de defensas: desarrolladores de clasificadores de contenido pueden usar RICO como generador adversarial para probar y mejorar sus filtros de moderacion.
- Estudio academico de tecnicas de abliteration: investigadores pueden analizar el efecto de la remocion de direcciones de rechazo sobre el rendimiento general y la coherencia del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 55-56 GB solo para pesos, mas overhead de activaciones y KV cache; se recomienda un minimo de 64-80 GB.
- En cuantizacion de 8 bits: en torno a 28-30 GB, viable en una A100 40 GB o H100.
- En cuantizacion de 4 bits: en torno a 15-17 GB, potencialmente ejecutable en una RTX 4090 (24 GB) o RTX 3090, con margen limitado para contexto largo.
- GPU recomendadas: A100 80 GB, H100 80 GB para precision completa; A100 40 GB o L40S para 8 bits; RTX 4090/3090 para 4 bits.
- Opciones de despliegue: transformers (soporte nativo declarado), text-generation-inference (tag incluido), y previsiblemente llama.cpp/Ollama/vLLM mediante conversion a GGUF, aunque no se documenta oficialmente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Enfoque |
|---|---|---|---|---|---|
| RICO (darkc0de) | 27,78 B | no disponible | Si (image-text-to-text) | no disponible (acceso restringido) | Uncensored / investigacion de seguridad |
| Qwen3.8-27B (base) | 27 B aprox. | no disponible | Si | no disponible en la informacion | Modelo generalista alineado |
| orcarouter/Qwen3.8-27B-Uncensored | 27 B aprox. | no disponible | Si | no disponible | Variante sin censura del base |
| Modelos abliterated de la comunidad (p. ej. variantes Llama/Mistral) | 7-70 B | variable | segun base | variable | Remocion de rechazo |

La comparacion cuantitativa de rendimiento no es posible porque no se han publicado benchmarks para RICO ni se dispone de metricas del modelo base en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo disenado explicitamente para generar contenido danino, toxico o ilegal; su uso fuera de un marco de investigacion legitima puede ser delictivo.
- Riesgo elevado de alucinacion y de informacion incorrecta, incompleta o peligrosa; la model card advierte que los outputs no deben tratarse como asesoramiento profesional.
- Sesgos desconocidos: no se documenta la composicion del dataset de SFT ni procesos de mitigacion de sesgos.
- Soporte limitado al ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Licencia no disponible: la ausencia de terminos claros impide determinar si el uso comercial esta permitido; el acuerdo de acceso restringido exige certificar una finalidad profesional o de investigacion.
- Restricciones de acceso: el autor impone un acuerdo de uso autorizado que prohibe emplear el modelo para cometer o facilitar delitos.
- Contexto maximo no documentado, lo que dificulta planificar despliegues con ventanas largas.
- No apto para produccion en entornos de atencion al cliente o aplicaciones publicas sin filtros externos de moderacion.
- La naturaleza experimental implica que el comportamiento puede cambiar entre versiones (v2, v3, v4) sin garantias de estabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/darkc0de/RICO
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante base sin censura: https://huggingface.co/orcarouter/Qwen3.8-27B-Uncensored
- Dataset de entrenamiento: https://huggingface.co/datasets/darkc0de/XORTRON-RESTRICTED-RESEARCH-SFT
- Trend Micro Research, Malicious Uses and Abuses of Artificial Intelligence: https://documents.trendmicro.com/assets/white_papers/wp-malicious-uses-and-abuses-of-artificial-intelligence.pdf
- TRM Labs, The Rise of AI-Enabled Crime: https://www.trmlabs.com/resources/blog/the-rise-of-ai-enabled-crime-exploring-the-evolution-risks-and-responses-to-ai-powered-criminal-enterprises
- American Military University, AI-Enabled Crime: https://www.amu.apus.edu/area-of-study/criminal-justice/resources/ai-enabled-crime/
- United States Congress, 119th Congress Hearing Record: https://www.congress.gov/119/chrg/CHRG-119hhrg61182/CHRG-119hhrg61182.pdf
