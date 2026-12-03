# devilloots/xero-r1-10m

## Resumen

xero-r1-10m es un modelo de lenguaje de razonamiento y uso agéntico desarrollado por el usuario devilloots y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo entrenado desde cero (no es un fine-tuning de un modelo base existente) con un total de 5,24 millones de parámetros y un peso de 10 MB en FP16. Su propósito es servir como modelo experimental de razonamiento agéntico con un modo de pensamiento siempre activo, orientado a tareas de razonamiento de varios pasos en inglés.

El modelo se ha entrenado sobre 20 millones de tokens procedentes de una mezcla de Cosmopedia, FineWeb-Edu y OpenWebMath, seguido de una fase de SFT suave (Gentle SFT) y una fase de aprendizaje por refuerzo con GRPO que combina esquemas de recompensa (Schema) y edición (Edit). Esta combinación de datos y RL sugiere un enfoque orientado a mejorar la coherencia del razonamiento estructurado y la capacidad de autocorrección.

Por su tamaño extremadamente reducido, xero-r1-10m no compite con modelos de propósito general, sino que resulta relevante como banco de pruebas para técnicas de razonamiento agéntico y GRPO en entornos con recursos mínimos, así como para experimentación educativa o de investigación sobre modelos entrenados desde cero. No se dispone de información sobre la longitud de contexto ni sobre resultados de benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles) |
| Parametros totales | 5,24 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 0,1 GB, presumiblemente safetensors) |

## Arquitectura y entrenamiento

La model card indica que se trata de un modelo entrenado desde cero, no derivado de un modelo base preexistente. No se especifican detalles sobre la arquitectura interna (número de capas, dimensión del modelo, mecanismo de atención, uso de normalizaciones o activaciones), por lo que estos datos deben considerarse no disponibles. El tamaño total de 5,24 millones de parámetros y un peso de 10 MB en FP16 sitúan al modelo en la categoría de modelos de juguete o de investigación, muy por debajo de los modelos de propósito general actuales.

El entrenamiento se realizó en tres fases según la información proporcionada: primero un preentrenamiento sobre 20 millones de tokens procedentes de Cosmopedia, FineWeb-Edu y OpenWebMath; después una fase de SFT suave (Gentle SFT); y finalmente una fase de aprendizaje por refuerzo con GRPO que emplea una combinación de recompensas de esquema (Schema) y de edición (Edit). Esta última fase busca reforzar la estructura del razonamiento y la capacidad de revisar o corregir el contenido generado. La model card menciona que el modelo incorpora etiquetas think de forma permanente (always-on), lo que implica que el razonamiento interno se activa en cada generación. No se detallan hiperparámetros, número de pasos de RL, composición exacta del dataset ni estrategias de decodificación.

## Capacidades

- Generación de texto en inglés con razonamiento de varios pasos, gracias al modo de pensamiento siempre activo (etiquetas think).
- Razonamiento matemático básico, apoyado por el entrenamiento sobre OpenWebMath.
- Comportamiento agéntico orientado a tareas estructuradas, derivado de la fase de GRPO con recompensas de esquema.
- Autocorrección y edición de contenido, gracias a la recompensa de edición (Edit) usada en RL.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes multi-paso: parcial, orientado a razonamiento estructurado, sin evidencia de integración con herramientas externas.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales: modo de pensamiento (etiquetas think) activado por defecto; sin visión ni audio.

## Casos de uso

- Experimentación académica sobre GRPO: el modelo sirve como banco de pruebas de bajo coste para estudiar cómo las recompensas de esquema y edición afectan al razonamiento en modelos entrenados desde cero, sin necesidad de grandes clústeres de GPU.
- Enseñanza de entrenamiento de modelos desde cero: permite reproducir un pipeline completo (preentrenamiento, SFT y RL) en un entorno de recursos mínimos, útil en cursos y talleres.
- Pruebas de pipelines de razonamiento agéntico: al tener un modo de pensamiento siempre activo, se puede integrar en prototipos de agentes que requieran cadenas de razonamiento explícitas, aunque con expectativas de calidad limitadas por su tamaño.
- Evaluación de técnicas de autocorrección: la recompensa de edición permite estudiar si el modelo revisa y corrige sus propias salidas en tareas de matemáticas o razonamiento lógico sencillo.
- Generación de texto educativo de dominio acotado: su entrenamiento sobre Cosmopedia y FineWeb-Edu lo hace adecuado para generar explicaciones breves en inglés sobre temas educativos, siempre con revisión humana.
- Investigación sobre eficiencia y escalado: sirve como punto de referencia para comparar curvas de aprendizaje y técnicas de RL en modelos de muy pocos parámetros frente a modelos mayores.
- Prototipado rápido en entornos con CPU: sus 10 MB en FP16 permiten ejecutarlo en cualquier portátil sin GPU, lo que facilita demos y pruebas de concepto de razonamiento agéntico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP16 (10 MB de pesos más memoria de activaciones y contexto); en la práctica, cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria libre; no requiere A100, H100 ni RTX 4090.
- Cabe en GPU consumer: sí, en cualquier modelo (GTX 1050, RTX 3050, RTX 4090, etc.) e incluso en iGPU.
- Opciones de despliegue: al no especificarse el formato de pesos, no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI; si los pesos están en safetensors, sería desplegable con transformers. Para CPU, sería necesario convertir a GGUF si no se ofrece ya.
- Latencia y throughput estimados: no disponibles; por el tamaño, se espera una latencia muy baja en CPU y GPU, aunque la calidad de salida estará limitada por los 5,24 M de parámetros.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| xero-r1-10m | 5,24 M | no disponible | Apache 2.0 | Hugging Face |
| Modelos de razonamiento pequeños (p. ej. Qwen2.5-0.5B) | ~500 M | 32k (típico) | Apache 2.0 | Hugging Face |
| Modelos de juguete tipo TinyLlama | ~1,1 B | 2k-4k | Apache 2.0 | Hugging Face |

No se dispone de información suficiente para establecer una comparativa rigurosa con alternativas de la misma categoría; los modelos citados son de tamaños muy superiores y no se han evaluado en las mismas condiciones. Los datos de contexto y rendimiento de los comparadores son orientativos y no proceden de la información proporcionada.

## Limitaciones y advertencias

- Tamaño extremadamente reducido (5,24 M de parámetros): la calidad, coherencia y profundidad del razonamiento serán muy limitadas en comparación con modelos de miles de millones de parámetros.
- Riesgo elevado de alucinación y de generar contenido factualmente incorrecto, especialmente en dominios fuera de los datos de entrenamiento (Cosmopedia, FineWeb-Edu, OpenWebMath).
- Idiomas: solo inglés según la model card; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Longitud de contexto no documentada: puede truncar conversaciones o razonamientos largos sin previo aviso.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; el uso en producción requeriría validación exhaustiva.
- Modo de pensamiento siempre activo: puede aumentar la longitud de las respuestas y el coste computacional en comparación con modelos sin razonamiento explícito.
- Sin información sobre sesgos, filtros de seguridad ni evaluación de robustez; no se recomienda su uso en aplicaciones sensibles sin auditoría previa.
- El repositorio tiene muy pocas descargas (53) y ningún like, lo que sugiere escasa validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/devilloots/xero-r1-10m
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
