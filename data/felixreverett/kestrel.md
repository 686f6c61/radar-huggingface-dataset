# felixreverett/kestrel

## Resumen

Kestrel es una familia de modelos de traducción automática especializados en criollo mauriciano (Mauritian Creole, código KM), un idioma de bajos recursos con corpus públicos muy limitados. Lo desarrolla Felix Everett como proyecto de fin de máster en el University College London (UCL), bajo la supervisión del profesor Dean Mohamedally, y se distribuye con licencia MIT. El objetivo declarado es democratizar la IA para lenguas de bajos recursos mediante el ajuste fino de modelos abiertos de IBM.

Técnicamente, Kestrel se construye sobre la familia IBM Granite 4.1 en sus variantes de 3B y 8B parámetros, y se publica en cuatro variantes: 3b-kestrel-en, 3b-kestrel-fr, 8b-kestrel-en y 8b-kestrel-fr, cubriendo las direcciones inglés-criollo, criollo-inglés, francés-criollo y criollo-francés. El repositorio de Hugging Face contiene pesos en formato GGUF, lo que facilita el despliegue local en hardware modesto.

La relevancia del proyecto reside en su enfoque metodológico: cuantifica la mejora mediante BLEU y chrF++ frente a los modelos base sin ajustar, mostrando incrementos sustanciales en chrF++ (por ejemplo, de 16,89 a 39,51 en la variante 3B inglés). Es, por tanto, un caso de estudio reproducible sobre ajuste fino de modelos de 3B a 8B parámetros para traducción de bajos recursos, más que un modelo de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de IBM Granite 4.1) |
| Parámetros totales | 3.402.836.480 (variante 3B); variante 8B no disponible en detalle |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF (cuantizaciones concretas no especificadas) |
| Idiomas soportados | inglés, francés y criollo mauriciano |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

Kestrel parte de los modelos base IBM Granite 4.1 de 3B y 8B parámetros, que son transformers decoder-only de propósito general. Sobre ellos se aplica ajuste fino supervisado para la tarea de traducción bidireccional entre inglés/francés y criollo mauriciano. El conjunto de datos utilizado es `prajdabre/KreolMorisienMT`, un corpus público de traducción para criollo mauriciano. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación principal no es arquitectónica sino metodológica: el proyecto evalúa sistemáticamente el ajuste fino de modelos de tamaño medio (3B y 8B) sobre una lengua de bajos recursos, comparando cada variante ajustada contra su base correspondiente. La evaluación emplea BLEU y chrF++, y el autor justifica el uso de chrF++ citando a Mathur et al. (2020), que señala su menor sesgo en puntuaciones bajas típicas de lenguas de bajos recursos. No se documentan técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Traducción automática bidireccional inglés-criollo mauriciano y francés-criollo mauriciano.
- Traducción inversa criollo-inglés y criollo-francés.
- Especialización en una lengua de bajos recursos con corpus limitado.
- Despliegue local gracias a pesos GGUF y tamaño de 3B/8B parámetros.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` en Hugging Face).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Traducción de documentación administrativa: el modelo puede traducir textos oficiales del inglés o francés al criollo mauriciano para servicios públicos en Mauricio, donde el criollo es la lengua vehicular mayoritaria pero carece de herramientas de traducción comercial.
- Localización de interfaces y software: integración en pipelines de localización para traducir cadenas de UI y mensajes de error al criollo mauriciano, aprovechando el formato GGUF para ejecución en servidores modestos.
- Preservación lingüística y archivo digital: traducción de material educativo y literario al criollo para proyectos de documentación y revitalización lingüística, dado el carácter abierto (MIT) de los pesos.
- Atención al ciudadano en kioscos o portales: traducción de preguntas frecuentes y formularios entre francés/inglés y criollo, con el modelo ejecutándose localmente para evitar dependencias de APIs externas.
- Investigación en traducción de bajos recursos: uso como línea base reproducible para comparar técnicas de ajuste fino, aumentación de datos o adaptación de dominio en lenguas con corpus pequeños.
- Generación de subtítulos y contenido audiovisual: traducción de subtítulos del inglés o francés al criollo para medios locales, con revisión humana posterior dada la naturaleza de la métrica chrF++.
- Prototipado académico: empleo en cursos y proyectos de PLN para demostrar el flujo completo de ajuste fino de un modelo de 3B-8B sobre un corpus de bajos recursos.

## Benchmarks y rendimiento

Resultados en chrF++ publicados en la model card. Las columnas indican dirección de traducción; las filas, modelo y variante.

| Modelo | EN-KM | KM-EN | Media |
|---|---:|---:|---:|
| 3b-base | 12,62 | 20,52 | 16,89 |
| 3b-kestrel-en | 35,97 | 42,73 | 39,51 |
| 8b-base | 13,97 | 27,86 | 21,10 |
| 8b-kestrel-en | 37,30 | 41,95 | 39,74 |

| Modelo | FR-KM | KM-FR | Media |
|---|---:|---:|---:|
| 3b-base | 17,00 | 18,78 | 17,94 |
| 3b-kestrel-fr | 34,67 | 34,24 | 34,46 |
| 8b-base | 16,91 | 28,30 | 23,04 |
| 8b-kestrel-fr | 36,28 | 36,99 | 36,70 |

No se han publicado resultados de BLEU desglosados ni de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible. El autor advierte que estas métricas no ofrecen una visión concluyente de la calidad de traducción y recomienda análisis humano.

## Requisitos de hardware

- VRAM estimada para la variante 3B: aproximadamente 2-2,5 GB en cuantización Q4_K_M, 3-4 GB en Q8_0 y unos 6,5 GB en FP16.
- VRAM estimada para la variante 8B: aproximadamente 5-5,5 GB en Q4_K_M, 8-9 GB en Q8_0 y unos 16 GB en FP16.
- GPU recomendadas: RTX 3060 12 GB o RTX 4060 Ti 16 GB para la variante 8B en cuantizaciones bajas; RTX 4090, A100 o H100 para FP16 y mayor throughput.
- Cabe en GPU de consumo: sí, ambas variantes en cuantización Q4 caben en GPUs de 8 GB o más; la variante 3B cabe incluso en 4-6 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; el repo incluye la etiqueta `endpoints_compatible`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kestrel 3B/8B | 3,4B / ~8B | no disponible | Traducción EN/FR-KM | MIT | Hugging Face (GGUF) |
| IBM Granite 4.1 3B/8B base | 3,4B / ~8B | no disponible | Propósito general | Apache 2.0 (según familia Granite) | Hugging Face |
| NLLB-200 (Meta) | 600M-54B | 512 tokens | Traducción multilingüe 200 lenguas | CC-BY-NC 4.0 | Hugging Face |
| M2M-100 (Meta) | 418M-12B | 1024 tokens | Traducción multilingüe 100 lenguas | MIT | Hugging Face |

Kestrel se distingue por su especialización exclusiva en criollo mauriciano y por partir de Granite 4.1, mientras que NLLB-200 y M2M-100 cubren muchas lenguas pero con menor profundidad por idioma. La licencia MIT de Kestrel es más permisiva que la CC-BY-NC de NLLB-200 para uso comercial. No se dispone de comparaciones directas de chrF++ entre Kestrel y NLLB-200 o M2M-100 en la información proporcionada.

## Limitaciones y advertencias

- El criollo mauriciano es una lengua de bajos recursos; el corpus de entrenamiento es limitado y puede no cubrir dominios especializados (legal, médico, técnico).
- Las métricas chrF++ y BLEU no garantizan calidad de traducción; el autor recomienda evaluación humana antes de uso en producción.
- Riesgo de alucinación y de traducciones literalmente incorrectas en frases idiomáticas o culturalmente específicas.
- No se documentan sesgos específicos, pero al derivar de Granite 4.1 puede heredar sesgos de los datos de preentrenamiento en inglés y francés.
- El modelo está especializado en traducción; no debe esperarse buen rendimiento en generación libre, razonamiento o código.
- La licencia MIT permite uso comercial, pero la procedencia académica y la ausencia de validación en producción aconsejan revisión humana.
- No se especifican la longitud de contexto ni el comportamiento con entradas largas; conviene limitar las traducciones a fragmentos cortos.
- El tamaño del repositorio (61,6 GB) sugiere múltiples cuantizaciones y variantes; verificar qué archivo GGUF corresponde a cada modelo antes de descargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/felixreverett/kestrel
- Modelo base IBM Granite 4.1 3B: https://huggingface.co/ibm-granite/granite-4.1-3b
- Modelo base IBM Granite 4.1 8B: https://huggingface.co/ibm-granite/granite-4.1-8b
- Dataset KreolMorisienMT: https://huggingface.co/datasets/prajdabre/KreolMorisienMT
- Referencia sobre chrF++ (Mathur et al., 2020): https://aclanthology.org/2020.acl-main.448/
