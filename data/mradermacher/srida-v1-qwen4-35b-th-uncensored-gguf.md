# mradermacher/Srida-v1-Qwen4-35B-TH-Uncensored-GGUF

## Resumen

Srida-v1-Qwen4-35B-TH-Uncensored-GGUF es una cuantización estática en formato GGUF del modelo botnick/Srida-v1-Qwen4-35B-TH-Uncensored, un ajuste fino mediante LoRA sobre la base Qwen4-35B-A3B. El trabajo de cuantización lo firma mradermacher, un mantenedor habitual de cuantizaciones GGUF en Hugging Face. El modelo está orientado a conversación y generación de texto en tailandés e inglés, con un enfoque declarado "uncensored" (sin filtros de rechazo), lo que lo hace relevante para quienes necesitan un modelo sin capas de moderación en esos idiomas.

La arquitectura subyacente es un transformer de tipo Mixture of Experts (MoE) con 56.376.690.560 parámetros totales, según los datos de safetensors del repositorio. El nombre comercial indica "35B-A3B", lo que sugiere 35.000 millones de parámetros totales y 3.000 millones activos por token, aunque esta cifra no coincide con el recuento real de parámetros del tensor, que es de 56.376 millones. El repositorio GGUF ocupa 413 GB e incluye cuantizaciones desde Q2_K hasta Q8_0, además de suplementos multimodales mmproj.

La licencia es Apache 2.0, heredada del modelo base Qwen4-35B-A3B, lo que permite uso comercial. El modelo se distribuye principalmente para su uso con llama.cpp y otras herramientas compatibles con GGUF, y está pensado para despliegues locales o en servidores con suficiente memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts), segun tags del modelo |
| Parametros totales | 56.376.690.560 (dato real de safetensors) |
| Parametros activos | no disponible (el nombre indica A3B, no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; mmproj Q8_0 y f16 |
| Idiomas soportados | tailandes (th), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer de tipo Mixture of Experts. Sobre él se aplicó un ajuste fino LoRA para producir botnick/Srida-v1-Qwen4-35B-TH-Uncensored, del cual esta ficha es la versión cuantizada en GGUF. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Tampoco se especifica la innovación técnica concreta del ajuste LoRA más allá de su carácter "uncensored" y su enfoque bilingüe tailandés-inglés.

La cuantización la realiza mradermacher con su pipeline habitual: conversión desde pesos Hugging Face a GGUF y generación de cuantizaciones estáticas (no imatrix en este repositorio; las versiones ponderadas/imatrix están en un repositorio separado, Srida-v1-Qwen4-35B-TH-Uncensored-i1-GGUF). El repositorio incluye además suplementos multimodales mmproj en Q8_0 y f16, lo que indica que el modelo base conserva capacidades de visión que pueden habilitarse con llama.cpp.

## Capacidades

- Generación de texto conversacional en tailandés e inglés.
- Razonamiento y respuesta multi-turno (el tag "conversational" está presente).
- Capacidades multimodales (visión) a través de los ficheros mmproj incluidos, aunque no se detalla su alcance.
- Modo "uncensored": el ajuste elimina o reduce los rechazos de contenido, orientado a usos sin moderación.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües limitadas a tailandés e inglés según los tags.

## Casos de uso

- Atención al cliente en tailandés: el modelo puede gestionar conversaciones multi-turno en tailandés e inglés, adecuado para empresas que operan en Tailandia y necesitan un asistente local sin depender de APIs externas.
- Generación de contenido editorial en tailandés: redacción de artículos, resúmenes y textos creativos en tailandés con un modelo que no aplica filtros de rechazo, útil para medios o editoriales con requisitos de libertad expresiva.
- Investigación lingüística: estudio del comportamiento de modelos MoE bilingües tailandés-inglés y análisis de sesgos o de la eficacia de ajustes LoRA "uncensored".
- Procesamiento de documentos con imágenes: gracias a los suplementos mmproj, puede emplearse para tareas de descripción o extracción de información de imágenes en entornos con llama.cpp.
- Despliegue local en hardware de gama alta: al estar en GGUF, puede ejecutarse con llama.cpp en estaciones de trabajo con suficiente RAM/VRAM, sin necesidad de infraestructura cloud.
- Prototipado de chatbots sin restricciones: para pruebas internas de sistemas conversacionales donde se requiere evaluar respuestas sin capas de moderación.
- Traducción tailandés-inglés: uso como motor de traducción en pipelines locales, aunque sin benchmarks publicados que confirmen su calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada según cuantización: Q2_K ~25,7 GB; Q3_K_S ~27,9 GB; Q3_K_M ~29,6 GB; Q3_K_L ~31,0 GB; IQ4_XS ~31,8 GB; Q4_K_S ~35,3 GB; Q4_K_M ~36,7 GB; Q5_K_S ~40,8 GB; Q5_K_M ~41,6 GB; Q6_K ~51,8 GB; Q8_0 ~60,4 GB; F16 no listado pero superior a 100 GB.
- GPU recomendadas: para Q4_K_M se necesita al menos 40 GB de VRAM (A100 40GB, A100 80GB, H100). Para Q2_K o Q3_K_S, una RTX 4090 de 24 GB no es suficiente por sí sola; se requeriría CPU offloading o configuraciones multi-GPU.
- ¿Cabe en consumer GPU? No de forma completa en ninguna GPU de consumo actual (máximo 24 GB en RTX 4090). Solo las cuantizaciones más bajas (Q2_K, 25,7 GB) se acercan, pero siguen superando los 24 GB, por lo que requieren offloading parcial a RAM del sistema.
- Opciones de despliegue: llama.cpp, Ollama (si se importa el GGUF), y cualquier runtime compatible con GGUF. No se indica soporte para vLLM o TGI en formato GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Srida-v1-Qwen4-35B-TH-Uncensored-GGUF | 56,4B totales (MoE) | no disponible | Apache 2.0 | GGUF | Bilingüe th/en, uncensored |
| mradermacher/Qwen3-30B-A3B-abliterated-GGUF | ~30B (MoE, A3B) | no disponible | no disponible | GGUF | Alternativa abliterated de Qwen3, no específicamente tailandesa |
| Qwen4-35B-A3B (base) | 35B (MoE, A3B) | no disponible | Apache 2.0 | safetensors | Modelo base sin ajuste uncensored |

La comparativa se limita a alternativas del mismo ecosistema Qwen y al modelo base, ya que no se dispone de datos de rendimiento ni de otros modelos tailandeses comparables en la información proporcionada.

## Limitaciones y advertencias

- El ajuste "uncensored" elimina filtros de rechazo, lo que puede generar contenido inapropiado, ofensivo o inseguro; no es apto para aplicaciones públicas sin moderación adicional.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay benchmarks que cuantifiquen su fiabilidad.
- Idiomas limitados a tailandés e inglés; no se garantiza un rendimiento aceptable en castellano u otros idiomas.
- Longitud de contexto no documentada; no se puede planificar su uso en tareas de contexto largo sin verificación empírica.
- El recuento real de parámetros (56,4B) difiere de la denominación comercial "35B-A3B", lo que puede afectar a las estimaciones de memoria y a la planificación de despliegue.
- Aunque la licencia es Apache 2.0, el modelo base Qwen4-35B-A3B puede tener condiciones adicionales; se recomienda revisar la licencia del modelo base antes de uso comercial.
- El repositorio ocupa 413 GB, lo que requiere espacio de almacenamiento considerable para descargar todas las cuantizaciones.
- No hay información sobre sesgos específicos del ajuste LoRA ni sobre la composición del dataset de entrenamiento.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/mradermacher/Srida-v1-Qwen4-35B-TH-Uncensored-GGUF
- Modelo base (LoRA): https://huggingface.co/botnick/Srida-v1-Qwen4-35B-TH-Uncensored
- Modelo base original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Srida-v1-Qwen4-35B-TH-Uncensored-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Srida-v1-Qwen4-35B-TH-Uncensored-GGUF
- Solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- GitHub de mradermacher: https://github.com/mradermacher
- README de referencia para GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
