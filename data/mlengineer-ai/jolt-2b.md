# mlengineer-ai/Jolt-2B

## Resumen

Jolt-2B es un adaptador multimodal de tipo "modelo de decisión" desarrollado por mlengineer-ai sobre el modelo base Qwen/Qwen3.5-2B. A diferencia de un modelo generativo convencional, Jolt no produce respuestas en texto libre: recibe un texto (o un texto más una imagen) y un conjunto de respuestas candidatas, y devuelve probabilidades por candidato, una estimación de veracidad o una puntuación ordenada. Resuelve así el problema de la clasificación y el enrutamiento estructurado con un modelo pequeño y especializado, en lugar de forzar a un LLM generativo a producir etiquetas que luego hay que parsear.

El modelo se distribuye como un adaptador compacto (LoRA de rango 8 sobre la parte de lenguaje más un scorer lineal de candidatos) que no duplica los pesos de Qwen: el runtime descarga la revisión pública fijada del modelo base en el primer uso. Esto lo hace muy ligero en disco (el repositorio ocupa 0.0 GB según Hugging Face) y permite reutilizar la infraestructura de Qwen3.5-2B.

Es relevante para quienes necesitan decisiones deterministas y acotadas (enrutamiento de tickets, verificación de afirmaciones, clasificación visual) con un coste de cómputo bajo y una interfaz programática clara, aunque con limitaciones importantes: licencia no comercial, formato de adaptador propietario y una única métrica de desarrollo reportada por el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador sobre transformer Qwen3.5-2B: LoRA de rango 8 (lenguaje) + scorer lineal de candidatos |
| Parametros totales | No disponible (modelo base Qwen3.5-2B; el adaptador añade pesos LoRA rango 8 y un scorer lineal) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (límite de inferencia declarado) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | CC BY-NC-SA 4.0 (adaptador y cabezal de decisión); código de inferencia Apache-2.0; modelo base Qwen3.5-2B bajo Apache-2.0 |
| Formato de pesos | Formato propio de modelo de decisión de Jolt (no safetensors estándar ni GGUF); requiere el runtime incluido |

## Arquitectura y entrenamiento

Jolt-2B parte de Qwen/Qwen3.5-2B (revisión `15852e8c16360a2fea060d615a32b45270f8a8fc`) con el modelo base congelado. Sobre él se entrenan únicamente un LoRA de rango 8 en la torre de lenguaje y un scorer lineal de candidatos. La entrada es texto, o texto más una imagen decodificada; la salida no es texto generado sino puntuaciones sobre un conjunto de 2 a 128 candidatos por pregunta, con modos como `choice` (selección entre criterios) y `noul` (estimación de veracidad booleana).

El entrenamiento sigue la receta del proyecto Dohnuts (PsiACE), del que adapta la suite de tareas de datos públicos y el diseño de particiones, aunque no reutiliza sus pesos. El objetivo de entrenamiento es una "direct-composite loss". El checkpoint publicado corresponde a L2, semilla 44, seleccionado en la actualización 2.800. El adaptador registra huellas (fingerprints) de las particiones de entrenamiento, desarrollo, calibración y test, pero los datos de entrenamiento no se incluyen en el repositorio. La mezcla de datos incluye fuentes con términos distintos, entre ellas ScienceQA (CC BY-NC-SA 4.0).

## Capacidades

- Clasificación y enrutamiento estructurado: dado un texto y una lista de criterios, devuelve la opción elegida con probabilidades.
- Verificación de afirmaciones: modo `noul` para estimar si una condición se cumple (por ejemplo, si se solicita un reembolso).
- Puntuación ordenada de candidatos: devuelve un ranking de hasta 128 opciones por pregunta.
- Procesamiento multimodal: acepta una imagen PIL decodificada junto con una pregunta y criterios (por ejemplo, identificar el animal de una imagen).
- Decisiones acotadas sin generación libre: no produce texto abierto, lo que evita el parseo de etiquetas y reduce la variabilidad de salida.
- Múltiples preguntas por llamada: el diccionario de entrada admite varias decisiones independientes en una sola inferencia.
- Tool calling / function calling: no disponible.
- Agentes y razonamiento multi-paso: no disponible (el modelo es de decisión de un solo paso).
- Capacidades multilingües: no disponible.

## Casos de uso

- Enrutamiento de tickets de soporte: clasificar cada mensaje entrante en equipos como facturación, soporte técnico o ventas usando el modo `choice`, tal como muestra el ejemplo de la model card. Adecuado porque devuelve una etiqueta con probabilidad en lugar de texto que haya que interpretar.
- Verificación de solicitudes en flujos de atención al cliente: detectar si un mensaje solicita un reembolso u otra acción concreta mediante el modo `noul`, para disparar automatizaciones posteriores.
- Clasificación de imágenes en pipelines de moderación o catalogación: pasar una imagen y criterios para asignar una categoría (por ejemplo, tipo de animal o producto) sin necesidad de un modelo generativo de visión completo.
- Triaje de correos o formularios: puntuar y ordenar candidatos de categoría para priorizar colas de trabajo, aprovechando la salida de ranking ordenado.
- Selección entre opciones en asistentes de decisión: dado un contexto y un conjunto de alternativas, elegir la más probable y exponer la distribución de probabilidades al consumidor.
- Etiquetado asistido en anotación de datos: usar las probabilidades por candidato como señal de pre-etiquetado para revisión humana, con contexto de hasta 4.096 tokens.
- Verificación de respuestas en sistemas RAG: comprobar si una afirmación candidata se sostiene frente a un contexto mediante el modo de estimación de veracidad.

## Benchmarks y rendimiento

La única métrica numérica publicada en la información disponible es la precisión macro de desarrollo del 82,89 % en la partición de selección de checkpoint. El propio autor advierte de que esta cifra seleccionó el checkpoint dentro de su ejecución y no es una puntuación de test independiente; los datos de test no se usaron para la selección. La model card incluye gráficas (JevBench, 18 benchmarks de texto y 8 de imagen) y un informe `model_comparison_dashboard.html`, pero los valores numéricos no están disponibles en el texto proporcionado.

| Benchmark | Resultado |
|---|---|
| Precisión macro de desarrollo (partición de selección de checkpoint) | 82,89 % |
| JevBench | No disponible (solo gráfica) |
| 18 benchmarks de texto | No disponible (solo gráfica) |
| 8 benchmarks de imagen | No disponible (solo gráfica) |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al ejecutarse sobre Qwen3.5-2B en precisión nativa, cabe holgadamente en GPUs de consumo, aunque el runtime exige CUDA.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA; el modelo base de 2B no requiere A100 ni H100.
- GPU de consumo: sí, previsiblemente en RTX 3060/4060 y superiores, dado el tamaño del modelo base de 2B.
- Requisitos de software: Python 3.12 o superior, PyTorch con CUDA y GPU CUDA habilitada.
- Opciones de despliegue: runtime propio de Jolt (`jolt.predictor.Predictor`); no compatible con `AutoModel.from_pretrained`, vLLM, llama.cpp, Ollama ni TGI según la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jolt-2B | Base 2B + LoRA rango 8 y scorer | 4.096 tokens | Modelo de decisión multimodal (adaptador) | CC BY-NC-SA 4.0 (adaptador) | Hugging Face, runtime propio |
| Jolt-0.8B | Base 0.8B + adaptador | No disponible | Modelo de decisión | CC BY-NC-SA 4.0 | Hugging Face |
| Jolt-4B | Base 4B + adaptador | No disponible | Modelo de decisión | CC BY-NC-SA 4.0 | Hugging Face |
| Jolt-9B | Base 9B + adaptador | No disponible | Modelo de decisión | CC BY-NC-SA 4.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes ni frente a modelos generativos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No genera respuestas en texto libre: solo devuelve decisiones sobre candidatos predefinidos (entre 2 y 128 por pregunta).
- Límite de contexto de 4.096 tokens en inferencia.
- La precisión del 82,89 % es una métrica de desarrollo que sirvió para seleccionar el checkpoint, no una evaluación independiente en test.
- Licencia CC BY-NC-SA 4.0 en el adaptador y el cabezal: restringe el uso comercial. El autor indica que los registros disponibles no acreditan autorización comercial para los pesos entrenados y recomienda revisar los términos de los datasets de origen (incluida ScienceQA).
- Formato de adaptador propietario: no se carga con `AutoModel.from_pretrained`; requiere el runtime incluido y Python 3.12+ con CUDA.
- El repositorio no incluye los pesos base de Qwen: el runtime los descarga en el primer uso, lo que requiere conectividad y añade una dependencia externa.
- Idiomas soportados no declarados: el rendimiento fuera del inglés (u otros idiomas de entrenamiento) es incierto.
- Riesgo de alucinación en la estimación de veracidad: el modo `noul` produce una probabilidad, no una garantía; conviene calibrar y validar en el dominio de producción.
- Sesgos: no se documentan sesgos conocidos, pero la mezcla de datos incluye fuentes con distintos términos y posibles sesgos de dominio no evaluados.
- Sin datos publicados de latencia ni throughput, lo que dificulta planificar despliegues de alta concurrencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlengineer-ai/Jolt-2B
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Variante Jolt-0.8B: https://huggingface.co/mlengineer-ai/Jolt-0.8B
- Variante Jolt-4B: https://huggingface.co/mlengineer-ai/Jolt-4B
- Variante Jolt-9B: https://huggingface.co/mlengineer-ai/Jolt-9B
- Proyecto Dohnuts (referencia de receta): https://huggingface.co/PsiACE/Dohnuts-0.1.0-0.8B
- Documentación de datos y evaluación de Dohnuts: https://github.com/PsiACE/dohnuts/blob/main/docs/data-and-evaluation.md
- Dataset ScienceQA: https://github.com/lupantech/ScienceQA/blob/main/README.md
- Logo del modelo: https://huggingface.co/mlengineer-ai/Jolt-2B/resolve/main/jolt.png
- Gráfica JevBench: https://huggingface.co/mlengineer-ai/Jolt-2B/resolve/main/jevbench.png
- Gráfica de benchmarks de texto: https://huggingface.co/mlengineer-ai/Jolt-2B/resolve/main/text_bench.png
- Gráfica de benchmarks de imagen: https://huggingface.co/mlengineer-ai/Jolt-2B/resolve/main/image_bench.png
