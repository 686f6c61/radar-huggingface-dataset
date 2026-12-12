# benANONYMOUS/mradermacher-Huihui-Qwen4-35B-A3B-abliterated-i1-GGUF

## Resumen

Esta ficha describe una cuantización en formato GGUF del modelo Huihui-Qwen4-35B-A3B-abliterated, una variante "abliterated" (sin censura, con los mecanismos de rechazo suprimidos) del modelo Qwen4-35B-A3B de Alibaba. El trabajo de cuantización lo firma mradermacher, especialista habitual en publicar versiones GGUF de modelos abiertos, y el repositorio lo redistribuye el usuario benANONYMOUS. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 56.376.690.560 parámetros totales según los safetensors del modelo original, de los cuales solo una fracción se activa por token (la nomenclatura A3B indica aproximadamente 3.000 millones de parámetros activos).

El interés de esta publicación reside en dos factores. Por un lado, ofrece el modelo en formato GGUF con cuantizaciones de tipo i1 (imatrix), lo que permite ejecutarlo en hardware de consumo mediante llama.cpp y derivados. Por otro, al tratarse de una variante abliterated, elimina los mecanismos de rechazo del modelo original, algo relevante para investigadores que estudian alineación, robustez y comportamiento de modelos sin filtros.

El repositorio tiene cero descargas y cero interacciones en el momento de la consulta, y su fecha de creación (diciembre de 2026) resulta anómala respecto al ciclo de publicación habitual de modelos Qwen. La información disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es muy limitada: la model card solo aporta la lista de cuantizaciones y metadatos de conversión. Todo lo que no consta explícitamente se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), inferida de la nomenclatura A3B del modelo base |
| Parametros totales | 56.376.690.560 |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3.000 millones activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_M, i1-Q3_K_S, i1-IQ3_S, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (imatrix) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de lo que se deduce de su nombre: un transformer con mezcla de expertos de aproximadamente 56.400 millones de parámetros totales y una fracción activa por token del orden de 3.000 millones (sufijo A3B). No se especifican el número de capas, la dimensión oculta, el número de expertos, el mecanismo de enrutamiento ni si emplea atención lineal o decodificación especulativa.

Respecto al entrenamiento, la model card no aporta datos sobre el volumen de tokens, la composición del dataset ni si hubo fases de RLHF o DPO. La única información técnica relevante es que esta publicación es una cuantización con imatrix (importance matrix) generada a partir del modelo huihui-ai/Huihui-Qwen4-35B-A3B-abliterated, que a su vez es una versión abliterated del Qwen4-35B-A3B: se han suprimido las direcciones de activación asociadas al rechazo para reducir la tasa de respuestas negativas del modelo. La model card menciona además que se trata de un modelo de visión, con archivos mmproj disponibles en el repositorio estático del mismo autor.

## Capacidades

- Generación de texto conversacional multi-turno, según la etiqueta conversational del repositorio.
- Razonamiento y respuesta a instrucciones, heredado del modelo base Qwen.
- Capacidad de visión: la model card indica explícitamente que es un modelo de visión, con archivos mmproj para el procesamiento de imágenes.
- Comportamiento sin censura (abliterated): menor tendencia a rechazar peticiones que el modelo original.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo se declara inglés (en); no se confirman otros idiomas.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo se comporta una versión sin mecanismos de rechazo frente a la original, útil para analizar la eficacia de las técnicas de abliteration y sus efectos colaterales en calidad y coherencia.
- Evaluación de cuantizaciones en MoE: al ofrecerse 23 niveles de cuantización i1, sirve para medir la degradación de calidad de un MoE de 56.000 millones de parámetros a medida que baja el bit-width, con tamaños que van de 20,8 GB a 52,0 GB.
- Despliegue local en estaciones de trabajo: las variantes Q4_K_M (37,0 GB) y Q5_K_M (41,9 GB) permiten ejecutar el modelo en equipos con 48 GB de VRAM o con memoria unificada, usando llama.cpp.
- Procesamiento de documentos con imágenes: gracias a la capacidad de visión y a los archivos mmproj, puede emplearse para extraer información de capturas, formularios o diagramas en pipelines locales.
- Generación de contenido creativo sin restricciones: para proyectos donde los filtros del modelo original resultan limitativos (ficción, guiones, contenido para adultos), asumiendo la responsabilidad legal del uso.
- Análisis de sensibilidad de cuantizaciones para producción: comparar el throughput y la calidad entre i1-IQ4_XS (32,0 GB) e i1-Q4_K_M (37,0 GB) para elegir el equilibrio óptimo en un servidor concreto.
- Fine-tuning sobre la versión GGUF: no recomendado directamente, pero el modelo base en safetensors permite ajuste fino y posterior cuantización con el imatrix incluido (0,5 GB).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra métrica, ni del modelo base ni de las cuantizaciones.

## Requisitos de hardware

- VRAM estimada según cuantización: desde 20,8 GB (i1-IQ1_S, calidad muy degradada) hasta 52,0 GB (i1-Q6_K). La opción recomendada por el autor, i1-Q4_K_M, ocupa 37,0 GB.
- GPU recomendadas: para las cuantizaciones altas (Q5_K_M, Q6_K) se necesita una A100 80 GB, H100 o varias GPU consumer con memoria agregada; para Q4_K_M, una RTX 4090 (24 GB) no es suficiente por sí sola, pero dos RTX 4090 o una RTX 6000 Ada (48 GB) sí permiten alojarlo.
- GPU de consumo: las cuantizaciones IQ2 (22,8-25,0 GB) e IQ3 (26,9-31,5 GB) caben en configuraciones de 24-32 GB con offloading parcial a RAM; las IQ4 en adelante requieren 32-48 GB o más.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; los archivos mmproj permiten el modo visión en llama.cpp.
- Latencia y throughput: no disponible. Al ser un MoE con ~3.000 millones de parámetros activos, el throughput por token debería ser notablemente superior al de un modelo denso de 56.000 millones, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Huihui-Qwen4-35B-A3B-abliterated (i1-GGUF) | 56.376.690.560 | ~3.000 M (inferido) | no disponible | apache-2.0 | GGUF |
| Qwen4-35B-A3B (original, sin abliterar) | ~56.400 M | ~3.000 M (inferido) | no disponible | no disponible | safetensors |
| Versión estática del mismo modelo (mradermacher) | 56.376.690.560 | ~3.000 M (inferido) | no disponible | apache-2.0 | GGUF |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas. La diferencia principal frente al modelo original es la supresión de rechazos; frente a la versión estática del mismo autor, la diferencia es el método de cuantización (imatrix frente a estática), que suele ofrecer mejor calidad a igual tamaño.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo, pero no garantiza un comportamiento seguro: el modelo puede generar contenido dañino, ilegal o sexualmente explícito sin filtros, y el usuario asume la responsabilidad legal.
- La supresión de direcciones de activación puede degradar capacidades generales (razonamiento, coherencia, seguimiento de instrucciones) respecto al modelo original; no hay evaluaciones publicadas que cuantifiquen esta pérdida.
- Riesgo elevado de alucinación, especialmente en las cuantizaciones de baja precisión (IQ1, IQ2, Q2_K), que el propio autor describe como "for the desperate" o "very low quality".
- Solo se declara soporte de inglés; el rendimiento en castellano no está verificado.
- La longitud de contexto no está documentada, lo que impide planificar aplicaciones que dependan de ventanas largas.
- El repositorio tiene cero descargas y fecha de creación anómala (diciembre de 2026), lo que impide verificar su procedencia y fiabilidad; conviene contrastar los pesos con el repositorio original de huihui-ai antes de usarlos en producción.
- La licencia apache-2.0 del repositorio no exime de cumplir las condiciones del modelo base ni de las normas de uso aceptable aplicables en la jurisdicción del usuario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/benANONYMOUS/mradermacher-Huihui-Qwen4-35B-A3B-abliterated-i1-GGUF
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
- Versión estática del mismo autor: https://huggingface.co/mradermacher/Huihui-Qwen4-35B-A3B-abliterated-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Huihui-Qwen4-35B-A3B-abliterated-i1-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
