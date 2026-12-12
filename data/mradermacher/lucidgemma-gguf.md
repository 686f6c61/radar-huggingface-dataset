# mradermacher/lucidgemma-GGUF

## Resumen

Lucidgemma es un modelo de lenguaje y visión (vision-language) construido sobre la familia Gemma 4 y ajustado por BlackCat1337 para tareas de razonamiento espacial, abstención ante oclusiones y robótica. La versión aquí documentada es la cuantización estática en formato GGUF publicada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles. El modelo base declara 25.233 millones de parámetros totales (según los safetensors del repositorio original) y una arquitectura de mezcla de expertos (MoE) según las etiquetas del autor.

El modelo está orientado a un nicho muy concreto: entornos de competición tipo "halo" (white-circle-halo-competition), donde el sistema debe razonar sobre escenas visuales, detectar oclusiones y abstenerse de responder cuando la información es insuficiente. Incorpora además conceptos como razonamiento contrafactual y ajuste fino con la técnica Wise-FT, que busca preservar capacidades previas del modelo base mientras se especializa en la nueva tarea.

La relevancia de esta ficha radica en que es una cuantización GGUF de un modelo especializado poco común, publicada bajo licencia Apache 2.0 y con un pipeline declarado de robótica. No obstante, la información pública disponible es muy limitada: el autor de la cuantización no aporta benchmarks ni detalles de arquitectura, y la model card del modelo base no está incluida en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) según etiquetas del autor; basada en Gemma 4; vision-language |
| Parametros totales | 25.233.142.046 (dato real de safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantización estática); modelo base en safetensors/transformers |

## Arquitectura y entrenamiento

La información disponible indica que el modelo base es Lucidgemma (BlackCat1337/lucidgemma), construido sobre Gemma 4 y con arquitectura de mezcla de expertos. Las etiquetas del autor mencionan explícitamente "moe", "vision-language", "spatial-reasoning", "occlusion-abstention", "counterfactual" y "wise-ft", lo que sugiere un ajuste fino orientado a razonamiento espacial y abstención ante información visual incompleta, con una técnica de regularización (Wise-FT) para preservar el conocimiento del modelo original.

El dataset de entrenamiento declarado es BlackCat1337/gemma-trace-v5-train. No se dispone de información sobre el número de tokens, la composición del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se detallan innovaciones técnicas como decodificación especulativa o atención lineal. La cuantización fue realizada por mradermacher con la herramienta de conversión a GGUF (convert_type: hf, quantize_version: 2), generando cuantizaciones estáticas sin versiones ponderadas/imatrix disponibles en el momento de la publicación.

## Capacidades

- Generación de texto conversacional en inglés.
- Procesamiento de imágenes y razonamiento visual (vision-language), con especial énfasis en razonamiento espacial.
- Abstención ante oclusiones (occlusion-abstention): el modelo está entrenado para no responder cuando la información visual es insuficiente.
- Razonamiento contrafactual (counterfactual) sobre escenas y situaciones.
- Capacidades orientadas a robótica (pipeline declarado: robotics).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Robótica de manipulación con oclusión parcial: el modelo puede procesar imágenes de una escena donde un objeto está parcialmente oculto y decidir si la información es suficiente para actuar o si debe abstenerse, gracias a su entrenamiento específico en occlusion-abstention.
- Sistemas de percepción para competiciones de halo: el modelo está ajustado para el dominio white-circle-halo-competition, por lo que puede emplearse como componente de razonamiento visual en entornos de competición simulada.
- Análisis de escenas con razonamiento espacial: útil en aplicaciones donde se requiere entender relaciones espaciales entre objetos (posiciones relativas, distancias, solapamientos) a partir de imágenes.
- Evaluación contrafactual de decisiones: el modelo puede emplearse para generar hipótesis sobre qué habría ocurrido si un objeto estuviera en otra posición, apoyando tareas de planificación y verificación.
- Asistente visual conversacional en inglés: al ser un modelo vision-language conversacional, puede integrarse en interfaces de chat que reciban imágenes y texto, siempre que el hardware lo permita.
- Investigación en abstención y calibración: su entrenamiento explícito en no responder ante información incompleta lo hace adecuado para estudiar comportamientos de abstención en modelos multimodales.
- Despliegue en entornos con hardware limitado: gracias a las cuantizaciones GGUF (desde Q2_K, 10,7 GB, hasta Q8_0, 27,0 GB), puede ejecutarse en estaciones de trabajo con GPU de consumo mediante llama.cpp u Ollama, aunque con posibles pérdidas de calidad en las cuantizaciones más agresivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): Q2_K ~10,7 GB; Q3_K_S ~12,3 GB; Q3_K_M ~13,4 GB; Q3_K_L ~13,9 GB; IQ4_XS ~14,2 GB; Q4_K_S ~15,6 GB; Q4_K_M ~16,9 GB; Q5_K_S ~18,1 GB; Q5_K_M ~19,2 GB; Q6_K ~22,7 GB; Q8_0 ~27,0 GB. Añadir el mmproj (0,9 GB en Q8_0 o 1,3 GB en f16) para capacidades multimodales.
- GPU recomendadas: para Q8_0 se requiere una GPU con al menos 32 GB de VRAM (A100 40 GB, H100, RTX A6000). Para Q4_K_M, una RTX 4090 (24 GB) o RTX 3090 (24 GB) puede alojar los pesos, aunque el contexto y el mmproj reducen el margen disponible.
- ¿Cabe en GPU de consumo? Sí, en cuantizaciones bajas (Q2_K a Q4_K_M) cabe en GPUs de 16-24 GB, como RTX 4080, RTX 4090, RTX 3090 o RX 7900 XTX. Las cuantizaciones Q5 y superiores requieren 24 GB o más y dejan poco espacio para el contexto.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF (p. ej., LM Studio). Para el modelo base en safetensors, transformers con aceleración por GPU; vLLM y TGI no están confirmados para esta arquitectura MoE con visión.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa fiable con modelos de la misma categoría. El modelo es un ajuste fino especializado (razonamiento espacial y abstención en robótica) sobre Gemma 4, y no se han publicado benchmarks que permitan compararlo con alternativas como Qwen2.5-VL, Llama 3.2 Vision o PaliGemma. Los datos de parámetros, contexto y rendimiento de esos modelos no están incluidos en la información proporcionada.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Lucidgemma (este) | 25,2 B totales (MoE) | no disponible | Apache 2.0 | GGUF en HF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte para inglés, lo que limita su uso en castellano u otros idiomas.
- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de Gemma 4, puede heredar sesgos del modelo base, pero no se documentan.
- Riesgo de alucinación: no cuantificado; el entrenamiento en abstención ante oclusiones sugiere cierto control, pero no hay evaluación pública.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Gemma 4, que puede tener términos adicionales de uso aceptable no reflejados en esta cuantización.
- Contexto: se desconoce la longitud máxima de contexto, lo que impide garantizar conversaciones multi-turno largas o documentos extensos.
- Cuantizaciones agresivas: Q2_K y Q3_K pueden degradar notablemente la calidad, especialmente en tareas de razonamiento visual; se recomienda Q4_K_M o superior para producción.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no hay versiones imatrix/ponderadas disponibles; el soporte de la comunidad es mínimo.
- Uso en robótica: el pipeline declarado es robotics, pero no se aportan métricas de seguridad ni de robustez en entornos reales; no debe usarse en sistemas críticos sin validación adicional.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/lucidgemma-GGUF
- Modelo base: https://huggingface.co/BlackCat1337/lucidgemma
- Dataset de entrenamiento: https://huggingface.co/datasets/BlackCat1337/gemma-trace-v5-train
- Página de descargas del cuantizador: https://hf.tst.eu/model#lucidgemma-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Perfil GitHub del cuantizador: https://github.com/mradermacher
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
