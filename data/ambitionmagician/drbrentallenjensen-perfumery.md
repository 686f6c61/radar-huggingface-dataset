# ambitionmagician/drbrentallenjensen-perfumery

## Resumen

drbrentallenjensen-perfumery es un ajuste fino (fine-tune) de tipo LoRA sobre SmolLM2-1.7B, desarrollado por el usuario ambitionmagician a partir del trabajo de Dr. Brent Allen Jensen. Se trata de un especialista de dominio único centrado en perfumería clásica: responde preguntas sobre ingredientes, métodos y supuestos de la perfumería del siglo XIX, un ámbito en el que supera de forma medible a su modelo base de propósito general. El modelo se distribuye como un único archivo GGUF cuantizado en Q4_K_M de aproximadamente 1 GB, lo que permite ejecutarlo en hardware modesto con respuestas en segundos.

El problema que resuelve es acotado pero concreto: un modelo pequeño generalista rinde de forma mediocre en un dominio histórico muy específico, y este ajuste lo especializa mediante un conjunto de datos cuidadosamente curado. La relevancia es doble: por un lado, demuestra un flujo de trabajo completo de especialización de bajo coste (entrenamiento en un NVIDIA Jetson Orin Nano); por otro, ejemplifica una práctica de evaluación rigurosa con un examen sellado y auditoría de fuga de datos.

Arquitectura transformer decoder-only heredada de SmolLM2-1.7B (1.700 millones de parámetros), ajustada con LoRA (r=8, alpha=16 sobre proyecciones q y v), fusionada y cuantizada a GGUF. El entrenamiento se realizó sobre 328 pares pregunta-respuesta extraídos de dos libros de dominio público del siglo XIX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (SmolLM2-1.7B), ajuste LoRA fusionado |
| Parametros totales | 1.700 millones (1,7B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (único formato publicado) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `drbrentallenjensen-perfumery-Q4_K_M.gguf`, 1.055.608.896 bytes) |

## Arquitectura y entrenamiento

El modelo parte de SmolLM2-1.7B, un transformer decoder-only de 1,7B parámetros con licencia Apache 2.0. Sobre él se aplicó un ajuste fino LoRA con rango 8, alpha 16 y adaptadores sobre las proyecciones de query y value, que posteriormente se fusionaron en los pesos base y se cuantizaron a GGUF Q4_K_M. El entrenamiento se ejecutó durante 300 pasos en un NVIDIA Jetson Orin Nano, un dispositivo de cómputo de gama baja, lo que subraya el carácter de bajo coste del experimento.

Los datos de entrenamiento proceden de dos obras de dominio público: *The Art of Perfumery* (1857) de G. W. Septimus Piesse y *Perfumes and Their Preparation* (1892) de George William Askinson. Se construyeron 328 pares pregunta-respuesta revisados manualmente, divididos en 279 de entrenamiento (149 de Askinson, 130 de Piesse) y 49 de validación (29 de Askinson, 20 de Piesse). Se realizó una auditoría de fuga de datos contra el examen sellado con solapamiento nulo en identificadores, preguntas exactas y preguntas normalizadas. El checkpoint publicado (paso 275) se seleccionó mediante el examen sellado; el checkpoint del paso 300 obtuvo una puntuación inferior (0,3125) y no se publicó.

## Capacidades

- Generación de texto especializada en perfumería clásica del siglo XIX: ingredientes, métodos de preparación y supuestos de la época.
- Respuesta a preguntas de dominio acotado extraídas del conocimiento de las dos obras fuente.
- Ejecución local eficiente en hardware de consumo gracias a su tamaño (1,7B) y cuantización Q4_K_M.
- Inferencia rápida: el autor indica respuestas en segundos en hardware ordinario.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas al inglés.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Consulta histórica de perfumería: un investigador o aficionado pregunta por ingredientes y métodos de preparación recogidos en tratados del siglo XIX, y el modelo responde apoyándose en el conocimiento especializado adquirido de las dos obras fuente.
- Asistente educativo sobre historia de la perfumería: en un contexto docente, sirve para ilustrar prácticas y supuestos de la perfumería victoriana, con la advertencia de que no constituye consejo cosmético moderno.
- Prototipado de especialistas de dominio de bajo coste: sirve como referencia reproducible de un pipeline completo (curado de datos, LoRA, fusión, cuantización GGUF y evaluación con examen sellado) para equipos que quieran replicar la metodología en otros dominios.
- Despliegue en dispositivos de borde: al ocupar aproximadamente 1 GB en Q4_K_M, puede ejecutarse en placas como el propio Jetson Orin Nano o en portátiles sin GPU dedicada, útil para demos offline de un especialista temático.
- Base para experimentos de evaluación: su examen sellado y su auditoría de fuga lo convierten en un caso de estudio para diseñar protocolos de evaluación en ajustes finos de dominio.
- Generación de material divulgativo histórico: redacción de fichas o resúmenes sobre prácticas de perfumería del siglo XIX a partir de las fuentes, siempre con revisión humana dada la naturaleza histórica del contenido.

## Benchmarks y rendimiento

Examen sellado de 50 preguntas (25 por libro), generadas a partir de pasajes reservados nunca usados en entrenamiento, puntuadas con F1 de conjuntos de tokens:

| Modelo | F1 global | Askinson | Piesse |
|---|---|---|---|
| Base (SmolLM2-1.7B) | 0,2488 | 0,2081 | 0,2894 |
| Este modelo (ckpt-00275) | 0,3171 | 0,2509 | 0,3834 |

La mejora sobre la base es de +0,0684, superando el umbral de publicación fijado en +0,05, con mejora en ambos libros. El checkpoint del paso 300 obtuvo 0,3125 y no se publicó. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB de pesos en Q4_K_M; con overhead de contexto y runtime, del orden de 1,5-2 GB en la práctica.
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM; el autor entrenó en un NVIDIA Jetson Orin Nano, lo que da idea del perfil de hardware objetivo.
- Cabe en GPU de consumo: sí, en modelos con 4 GB o más de VRAM (por ejemplo, GTX 1650, RTX 3050 en adelante), y también en CPU.
- Opciones de despliegue: llama.cpp, Ollama y otros runtimes compatibles con GGUF; no se documenta soporte para vLLM o TGI en la información disponible.
- Latencia y throughput: el autor indica respuestas en segundos en hardware ordinario; no se publican cifras concretas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drbrentallenjensen-perfumery | 1,7B | no disponible | F1 0,3171 en examen sellado propio | Apache 2.0 | GGUF en Hugging Face |
| SmolLM2-1.7B (base) | 1,7B | no disponible | F1 0,2488 en el mismo examen | Apache 2.0 | Pesos originales en Hugging Face |
| Alternativas especializadas en perfumería | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación con datos verificables es contra su propio modelo base. No se dispone de información sobre otros especialistas comparables en este dominio.

## Limitaciones y advertencias

- Conocimiento estrictamente histórico: entrenado solo con textos del siglo XIX, refleja ingredientes, métodos y supuestos de esa época.
- Las fórmulas históricas pueden no cumplir los estándares modernos de seguridad o cosmética; las respuestas no constituyen consejo cosmético de producción ni instrucciones para componer o aplicar productos.
- Fuera de la perfumería clásica cubierta por los dos libros, hereda las limitaciones del modelo base y, además, el ajuste estrecha deliberadamente su alcance.
- Riesgo de alucinación en preguntas que se alejen de las fuentes, dado el tamaño reducido del modelo y del conjunto de entrenamiento (328 pares).
- Idiomas: solo inglés; no se documenta soporte de castellano.
- Ventana de contexto: no disponible en la información proporcionada; conviene verificarla antes de usarlo con entradas largas.
- Licencia Apache 2.0: permite uso comercial, pero el contenido histórico y las advertencias de seguridad del autor deben tenerse en cuenta en cualquier despliegue.
- Modelo con cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en producción ni validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-perfumery
- Modelo base SmolLM2-1.7B: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B
- Obra fuente: G. W. Septimus Piesse, *The Art of Perfumery* (1857)
- Obra fuente: George William Askinson, *Perfumes and Their Preparation* (1892)
