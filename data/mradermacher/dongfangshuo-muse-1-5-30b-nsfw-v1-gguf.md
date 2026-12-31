# mradermacher/Dongfangshuo-Muse-1.5-30B-NSFW-v1-GGUF

## Resumen
Dongfangshuo-Muse-1.5-30B-NSFW-v1-GGUF es la version cuantizada en formato GGUF de un modelo de lenguaje de 30 000 millones de parametros desarrollado por Dongfangshuo. La conversión, publicada por mradermacher el 31 de diciembre de 2026, ofrece una batería estática de cuantizaciones (desde Q2_K hasta Q8_0) más los ficheros mmproj para el componente multimodal, lo que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y sus derivados.

El modelo base está orientado a escritura creativa y roleplay sin censura, con soporte declarado para chino (zh) e inglés (en), y se distribuye bajo licencia Apache 2.0. Su interés histórico radica en que el repositorio ocupa 197,5 GB con 0 descargas y 0 "likes" en el momento de la consulta, por lo que no existe validación comunitaria ni benchmarks publicados; además, la model card del cuantizador no detalla la arquitectura del transformer subyacente, la longitud de contexto ni los datos de entrenamiento.

La ficha debe leerse por tanto como una referencia sobre todo de disponibilidad de formatos y de las cifras de cuantización reales de cada fichero, y no como una valoración de capacidad del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el model card solo indica transformer, LoRA y soporte multimodal por la presencia de ficheros mmproj; no especifica si es MoE, denso o híbrido) |
| Parametros totales | 30 billion (según el ID y las etiquetas del repo; el recuento de parámetros aparece sin verificar y no debe inferirse de él el tamaño de los pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF estáticas: Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K y Q8_0; ficheros mmproj-Q8_0 y mmproj-f16. No hay cuantizaciones ponderadas/imatrix disponibles por el momento |
| Idiomas soportados | zh, en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el repositorio base) |

Tamaños reales de los ficheros GGUF publicados (en GB):

| Fichero | Tipo | Tamaño (GB) | Notas |
|---|---|---:|---|
| Dongfangshuo-Muse-1.5-30B-NSFW-v1.Q2_K.gguf | Q2_K | 10.8 | |
| Dongfangshuo-Muse-1.5-30B-NSFW-v1.Q3_K_S.gguf | Q3_K_S | 12.6 | |
| Dongfangshuo-Muse-1.5-30B-NSFW-v1.Q3_K_M.gguf | Q3_K_M | 13.8 | calidad inferior |
| Dongfangshuo-Muse-1.5-30B-NSFW-v1.Q3_K_L.gguf | Q3_K_L | 14.8 | |
| Dongfangshuo-Muse-1.5-30B-NSFW-v1.Q4_K_S.gguf | Q4_K_S | 16.2 | rápido, recomendado |
| Dongfangshuo-Muse-1.5-30B-NSFW-v1.Q4_K_M.gguf | Q4_K_M | 17.0 | rápido, recomendado |
| Dongfangshuo-Muse-1.5-30B-NSFW-v1.Q5_K_S.gguf | Q5_K_S | 19.4 | |
| Dongfangshuo-Muse-1.5-30B-NSFW-v1.Q5_K_M.gguf | Q5_K_M | 19.9 | |
| Dongfangshuo-Muse-1.5-30B-NSFW-v1.Q6_K.gguf | Q6_K | 23.0 | muy buena calidad |
| Dongfangshuo-Muse-1.5-30B-NSFW-v1.Q8_0.gguf | Q8_0 | 29.7 | rápido, mejor calidad |
| Dongfangshuo-Muse-1.5-30B-NSFW-v1.mmproj-Q8_0.gguf | mmproj-Q8_0 | 2.2 | suplemento multimodal |
| Dongfangshuo-Muse-1.5-30B-NSFW-v1.mmproj-f16.gguf | mmproj-f16 | 3.9 | suplemento multimodal |

## Arquitectura y entrenamiento
La model card del cuantizador únicamente declara la etiqueta "muse-glimmer", el tamaño "30b", la precisión "bf16" del modelo fuente y la utilización de LoRA, junto con las etiquetas "uncensored", "creative-writing", "roleplay" y "not-for-all-americas" (en la práctica, "not-for-all-audiences"). No se publica información sobre el número de capas, el mecanismo de atención (atención lineal, GQA o equivalente), el tipo de tokenizador ni si el modelo es denso o de mezcla de expertos.

Tampoco se detallan los datos de entrenamiento: no consta el número de tokens, la composición del dataset, la existencia de fases de RLHF, DPO o preferencias, ni el proceso de cuantización previa a la conversión a GGUF. El cuantizador indica que realizó conversiones estáticas con "output_tensor_quantised: 1" y "convert_type: hf", y que no ha planificado cuantizaciones ponderadas o imatrix; si alguien las necesita, debe solicitarlas abriendo una discusión en la comunidad. La arquitectura multimodal se infiere únicamente de la inclusión de los ficheros mmproj, sin que se especifique el codificador visual.

## Capacidades
- Generación de texto conversacional y creativo, con orientación explícita a escritura creativa y roleplay sin censura.
- Conversaciones multi-turno, con soporte multimodal (imagen) a través de los ficheros mmproj.
- Capacidades multilingües limitadas a chino e inglés según los metadatos del repositorio.
- Integración con endpoints compatibility (etiqueta "endpoints_compatible") para su despliegue en infraestructura compatible.
- No consta: razonamiento matemático, generación de código, tool calling, function calling, uso como agente, modo de razonamiento o etiquetas think, ni capacidades de audio o vídeo.

## Casos de uso
- Roleplay conversacional en local: el modelo está etiquetado como "roleplay" y "uncensored", y las cuantizaciones Q4_K_M (17,0 GB) permiten ejecutarlo en una GPU de 24 GB con contexto razonable, sin depender de servicios externos.
- Escritura creativa y generación literaria: su orientación a "creative-writing" lo hace adecuado para continuar textos o generar diálogos, siempre que el usuario filtre el contenido NSFW en entornos publicados.
- Prototipado de personajes conversacionales para aplicaciones privadas: al no existir filtros declarados, es útil para pruebas de personalidad de personajes en prototipos internos donde no haya menores ni usuarios no advertidos.
- Evaluación comparativa de cuantizaciones: los 10 ficheros GGUF publicados permiten medir el impacto en perplejidad y latencia entre Q2_K (10,8 GB) y Q8_0 (29,7 GB), algo útil para dimensionar despliegues en hardware heterogéneo.
- Generación de datos sintéticos en chino e inglés: para tareas de aumento de datasets de diálogo, con revisión posterior obligatoria dado el sesgo "uncensored".
- Despliegue en equipos de sobremesa con llama.cpp u Ollama: la pila de cuantizaciones estáticas de mradermacher está pensada para el ecosistema GGUF, y los ficheros mmproj permiten añadir comprensión de imagen a este tipo de entornos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. No figuran métricas de MMLU, HumanEval, GSM8K ni de perplejidad por cuantización, y el repositorio presenta 0 descargas y 0 "likes" en el momento de la consulta.

## Requisitos de hardware
- VRAM estimada (solo pesos del modelo, sin overhead de contexto):
  - Q2_K: ~10,8 GB de pesos; en GPU de 12 GB exige cuantización y contexto corto.
  - Q3_K_S / Q3_K_M / Q3_K_L: ~12,6-14,8 GB; cabe en GPU de 16 GB con margen limitado.
  - Q4_K_S / Q4_K_M: ~16,2-17,0 GB; apto para RTX 4090 o dos GPU de 8 GB.
  - Q5_K_S / Q5_K_M: ~19,4-19,9 GB; encaja en RTX 4090 de 24 GB.
  - Q6_K / Q8_0: ~23,0-29,7 GB; requiere 24-32 GB, por ejemplo A6000 o dos RTX 4090.
- GPU recomendadas: para cuantizaciones bajas, RTX 4080 o 4090; para Q6_K/Q8_0, RTX 4090 (24 GB) o A6000/L40S (48 GB); A100/H100 solo si se desea holgura de contexto o inferencia en lote.
- Componente multimodal: los ficheros mmproj suman 2,2 GB (Q8_0) o 3,9 GB (f16) adicionales a la VRAM.
- Despliegue: llama.cpp, Ollama y cualquier frontend que consuma GGUF; el repositorio base declara compatibilidad con transformers y la etiqueta "endpoints_compatible". No consta soporte específico de vLLM o TGI.
- Latencia y throughput: no disponibles (no se publican mediciones).

## Comparativa con modelos similares
No hay modelos directamente comparables documentados en la información proporcionada. No se dispone de datos de benchmarks ni de la arquitectura base que permitan emparejarlo con alternativas de la misma categoría (por ejemplo, modelos de escritura creativa sin censura de ~30B en GGUF). Indicar "no disponible".

| Criterio | Este modelo | Alternativa 1 | Alternativa 2 |
|---|---|---|---|
| Modelo | Dongfangshuo-Muse-1.5-30B-NSFW-v1-GGUF | no disponible | no disponible |
| Parámetros | 30B (sin verificar) | no disponible | no disponible |
| Contexto | no disponible | no disponible | no disponible |
| Licencia | Apache 2.0 | no disponible | no disponible |

## Limitaciones y advertencias
- La model card etiqueta el modelo como "not-for-all-audiences" y "uncensored", por lo que puede producir contenido no apto para todos los públicos; requiere filtrado y control de acceso en despliegues abiertos.
- No se dispone de información sobre sesgos, riesgos de alucinación ni límites de contexto; al carecer de benchmarks, la calidad no puede medirse objetivamente.
- Idiomas oficialmente soportados: solo chino e inglés; su rendimiento en castellano no está documentado.
- Licencia Apache 2.0 en el repositorio del cuantizador; no se especifica si el modelo base exige condiciones adicionales, por lo que conviene verificarlo antes de uso comercial.
- El repositorio declara "Alcance del recuento de parámetros sin verificar", de modo que el dato de 30B no es una cifra certificada.
- Los ficheros mmproj indican un componente multimodal cuya naturaleza y rendimiento no se detallan.
- Con 0 descargas y 0 "likes", no existe validación de la comunidad ni informes independientes de calidad.
- Riesgo de compromiso de la cadena de suministro: modelo de autor poco conocido; auditar los ficheros antes de integrarlos en producción.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/mradermacher/Dongfangshuo-Muse-1.5-30B-NSFW-v1-GGUF
- Modelo base: https://huggingface.co/dongfangshuo/Dongfangshuo-Muse-1.5-30B-NSFW-v1
- Página de resumen del cuantizador: https://hf.tst.eu/model#Dongfangshuo-Muse-1.5-30B-NSFW-v1-GGUF
- Guía de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de calidad de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos al cuantizador: https://huggingface.co/mradermacher/model_requests
- Empresa que respalda el cuantizador: https://www.nethype.de/
