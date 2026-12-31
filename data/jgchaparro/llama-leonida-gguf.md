# jgchaparro/Llama-Leonida-GGUF

## Resumen
Leonida es un traductor especializado en el par griego moderno ⇄ tsakonio, una lengua helénica en peligro de extinción hablada en la península del Peloponeso. Lo desarrolla jgchaparro en el marco del proyecto Tsakonian Digital y se distribuye aquí en formato GGUF, listo para llama.cpp, Ollama y LM Studio. El modelo parte de un LoRA (actualización GRPO 250) fusionado sobre `ilsp/Llama-Krikri-8B-Instruct-v1.5`, un modelo base de 8.202.227.776 parámetros.

La relevancia de esta ficha radica en que el tsakonio cuenta con muy pocos recursos digitales y prácticamente ningún modelo neuronal abierto orientado a su traducción. Leonida ofrece un sistema de traducción bidireccional funcional con una puntuación chrF++ de 84,64 en el conjunto TDB, empaquetado en una única cuantización Q8_0 de 8,7 GB que puede ejecutarse en CPU.

El modelo no sustituye a un hablante nativo: cualquier texto destinado a publicación, docencia o señalización requiere revisión humana. Su licencia es la Llama 3.1 Community License, con las restricciones que ello implica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Llama 3.1, vía `ilsp/Llama-Krikri-8B-Instruct-v1.5`) |
| Parametros totales | 8.202.227.776 (~8,2 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada; el ejemplo de uso emplea `n_ctx=1024` |
| Tipos de cuantizacion | Q8_0 (única versión publicada, `leonida3-q8_0.gguf`) |
| Idiomas soportados | griego (el) y tsakonio; metadatos declaran únicamente `el` |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
Leonida se construye en dos fases. Primero se entrenó un adaptador LoRA (`jgchaparro/Llama-Leonida-lora`) sobre `ilsp/Llama-Krikri-8B-Instruct-v1.5`, un modelo de 8,2 B parámetros basado en la arquitectura Llama 3.1. Después se aplicó una optimización mediante GRPO (Group Relative Policy Optimization), una técnica de aprendizaje por refuerzo, hasta la actualización 250. Finalmente, el adaptador resultante se fusionó con el modelo base y se convirtió a GGUF.

La model card remite al card del adaptador para los detalles de entrenamiento y composition del dataset, que no están disponibles en la información proporcionada. No se especifica el número de tokens de entrenamiento ni si hubo fases adicionales de RLHF o DPO más allá del GRPO mencionado. La innovación técnica relevante es la aplicación de GRPO para ajustar la fidelidad de la traducción en un par de lenguas de muy bajos recursos, así como la preservación de la ortografía de Kostakis (caracteres como τσ̑, σ̌, κ̔, ν̇, λ̣, ν̂, α̈) en la salida del modelo.

## Capacidades
- Traducción bidireccional griego → tsakonio y tsakonio → griego mediante prompt explícito con indicación de idioma de origen y destino.
- Generación en ortografía de Kostakis, necesaria para representar los fonemas propios del tsakonio.
- Salida restringida a la traducción mediante instrucción de sistema ("Output only the translation, nothing else"), lo que reduce texto residual.
- Decodificación greedy recomendada por el autor para maximizar la consistencia.
- Formato de chat compatible con la plantilla de Llama 3.1 (roles system/user/assistant).
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso
- Archivo y digitalización de textos tsakonios: traducción hacia griego moderno de documentos, transcripciones y materiales etnográficos para facilitar su consulta por investigadores que no dominan la lengua.
- Traducción inversa en iniciativas de revitalización: conversión de materiales educativos escritos en griego moderno a tsakonio como borrador previo a la revisión de un hablante nativo.
- Herramienta de apoyo para hablantes y docentes: asistencia rápida en la consulta de equivalencias griego–tsakonio con un modelo de ejecución local en CPU, sin dependencia de servicios en la nube.
- Conservación lingüística en proyectos comunitarios: despliegue en una máquina con llama.cpp u Ollama para que colectivos locales puedan traducir cartelería, notas o textos breves de forma autónoma.
- Corpus bilingües de investigación: generación de pares de traducción preliminares que después se validan manualmente para ampliar recursos de entrenamiento o evaluación.
- Integración en demos y aplicaciones web: el modelo es compatible con endpoints y puede servirse mediante herramientas de inferencia locales (llama.cpp, Ollama, LM Studio) en un taller o exposición sobre lenguas minorizadas.

## Benchmarks y rendimiento
| Metrica | Resultado | Condiciones |
|---|---|---|
| chrF++ (TDB) | 84,64 | Modelo sin cuantizar, decodificación greedy |
| Concordancia Q8_0 vs. sin cuantizar | 111 de 113 frases | Subconjunto de 113 de las 600 traducciones de TDB |
| Latencia por frase | 6,1 s (mediana) | Q8_0, 4 hilos de CPU |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita. El fichero Q8_0 ocupa 8,7 GB, por lo que la inferencia completa en GPU requiere una tarjeta con al menos ~10 GB de memoria libre; en CPU basta la RAM suficiente para cargar esos 8,7 GB.
- GPU recomendadas: no especificadas por el autor. Por tamaño, el modelo cabe en GPU de gama alta de consumo (por ejemplo, RTX 3090/4090 de 24 GB) y en GPU de datacenter (A100, H100) con holgura; no cabe en tarjetas de 8 GB en su cuantización Q8_0.
- Ejecución en CPU: viable. El autor reporta una mediana de 6,1 s por frase con 4 hilos de CPU sobre el fichero Q8_0.
- Opciones de despliegue: llama.cpp (`llama_cpp`), Ollama y LM Studio, según la model card.
- Throughput y latencia en GPU: no disponibles en la información proporcionada.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jgchaparro/Llama-Leonida-GGUF | 8,2 B | no disponible | chrF++ 84,64 en TDB (greedy) | Llama 3.1 Community | GGUF, Q8_0 |
| jgchaparro/Llama-Leonida-lora | 8,2 B (base + LoRA) | no disponible | chrF++ 84,64 en TDB | Llama 3.1 Community | Adaptador LoRA |
| ilsp/Llama-Krikri-8B-Instruct-v1.5 | 8,2 B (familia) | no disponible | no disponible | no disponible | Modelo base en HF |

No se conocen en la información proporcionada otros sistemas abiertos de traducción griego–tsakonio comparables. Los modelos de traducción neuronal generalistas (por ejemplo, NLLB o M2M) no aparecen evaluados en la model card, por lo que no es posible establecer una comparativa cuantitativa.

## Limitaciones y advertencias
- El propio autor advierte que Leonida no sustituye a un hablante nativo; todo texto con fines de publicación, docencia o señalización debe ser revisado por un hablante.
- El modelo está entrenado específicamente para el par griego–tsakonio y la ortografía de Kostakis; su comportamiento fuera de ese dominio o con representaciones ortográficas alternativas no está documentado.
- La única cuantización publicada es Q8_0 (8,7 GB); no hay versiones de menor precisión que faciliten el despliegue en equipos con poca memoria.
- Los metadatos de idioma declaran únicamente `el`, aun cuando el pipeline es de traducción con salida en tsakonio; posibles consumidores automáticos pueden clasificarlo de forma incompleta.
- Licencia Llama 3.1 Community License con su Acceptable Use Policy: existen restricciones de uso comercial y obligaciones de atribución ("Built with Llama") que deben revisarse antes de un despliegue en producción.
- Riesgo de alucinación no cuantificado: no se han publicado evaluaciones sistemáticas de fidelidad semántica más allá de chrF++ en TDB.
- No hay datos sobre sesgos, comportamiento en frases largas ni estabilidad con temperaturas distintas de 0.

## Enlaces
- Modelo GGUF: https://huggingface.co/jgchaparro/Llama-Leonida-GGUF
- Adaptador LoRA (card de entrenamiento y puntuaciones): https://huggingface.co/jgchaparro/Llama-Leonida-lora
- Modelo base: https://huggingface.co/ilsp/Llama-Krikri-8B-Instruct-v1.5
- Proyecto Tsakonian Digital: https://tsakoniandigital.com
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia Llama 3.1: https://www.llama.com/llama3_1/license/
- Logo del proyecto: https://huggingface.co/jgchaparro/Llama-Leonida/resolve/main/logo.png
