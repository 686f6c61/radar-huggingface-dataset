# Andrew93110/decider-r2-c3

## Resumen

decider-r2-c3 es un modelo multimodal de tipo image-text-to-text publicado por el usuario Andrew93110 en Hugging Face, derivado del modelo base MachinePulseAI/karpo-decision-31B. Se trata de una entrada privada de competición: los pesos y el resto de archivos están sujetos a acceso restringido (gated), concedido manualmente por el autor, aunque la licencia declarada es Apache-2.0, heredada del modelo padre. El repositorio ocupa 62,6 GB y contiene 31.273.088.876 parámetros reales en formato safetensors.

La relevancia del modelo es limitada fuera de su contexto de competición: no hay model card técnica, no se documentan datos de entrenamiento, benchmarks ni idiomas soportados, y el número de descargas es de 65 con cero likes. La etiqueta `gemma4` sugiere una arquitectura de la familia Gemma, pero no se confirma en la información disponible. Cualquier evaluación seria requiere solicitar acceso y realizar pruebas propias.

Por tanto, esta ficha recoge los datos verificables del repositorio y marca explícitamente como "no disponible" todo aquello que el autor no ha publicado. No debe interpretarse como una recomendación de uso en producción sin una validación previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `gemma4` en el repo, sin confirmar) |
| Parametros totales | 31.273.088.876 (31,3 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo safetensors en el repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Modalidad | image-text-to-text (vision + lenguaje) |
| Modelo base | MachinePulseAI/karpo-decision-31B |
| Tamano del repositorio | 62,6 GB |
| Libreria | transformers |
| Acceso | gated (restringido, concedido por el autor) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna, el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF, DPO o ajuste supervisado. La etiqueta `gemma4` apunta a una familia de transformers decoder-only con capacidades multimodales, y el pipeline declarado (image-text-to-text) confirma la presencia de un codificador visual, pero no hay detalles sobre el mecanismo de fusión visión-lenguaje, el tipo de atención ni innovaciones técnicas como decodificación especulativa o atención lineal.

El modelo se presenta como un derivado de MachinePulseAI/karpo-decision-31B, del que tampoco se documentan detalles en la información disponible. El nombre "decider-r2-c3" y la mención a "private competition entry" indican un ajuste orientado a una tarea de decisión concreta, probablemente con datos privados de la competición, lo que impide reproducir el entrenamiento.

## Capacidades

- Generación de texto y razonamiento multimodal a partir de imágenes y prompts de texto (pipeline image-text-to-text).
- Procesamiento de imágenes junto con lenguaje, según la etiqueta del repositorio.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Evaluación en competición: el modelo está diseñado como entrada para una competición privada, por lo que su uso principal es la participación en dicha evaluación con acceso concedido por el autor.
- Investigación comparativa de derivados: sirve para estudiar cómo se comporta un ajuste sobre karpo-decision-31B frente al modelo base, siempre que se obtenga acceso a ambos.
- Pruebas de pipelines multimodales con transformers: al estar en formato safetensors y librería transformers, puede cargarse en entornos de experimentación para validar flujos image-text-to-text.
- Prototipado interno de tareas de decisión: el nombre "decider" sugiere un uso en clasificación o selección de opciones a partir de contexto visual y textual, adecuado para pruebas internas no críticas.
- Benchmarking propio de modelos de 31 B: útil como punto de comparación en evaluaciones internas de latencia y calidad frente a otros modelos del mismo tamaño.
- Docencia y experimentación académica: con acceso concedido, puede emplearse en cursos o laboratorios para ilustrar el ajuste de modelos multimodales de gran tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 62,5 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomiendan 80 GB o más.
- VRAM estimada en cuantización de 8 bits: alrededor de 31-35 GB, viable en una A100 40 GB o H100.
- VRAM estimada en cuantización de 4 bits: alrededor de 16-20 GB, posible en RTX 4090 (24 GB) o RTX 3090, aunque la parte visual añade consumo adicional.
- GPU recomendadas: A100 80 GB, H100 80 GB, H200; para cuantización agresiva, RTX 4090, RTX 3090 o L40S.
- Cabe en GPU de consumo: sí, en 4 bits y con margen ajustado en tarjetas de 24 GB; no en 16 GB sin cuantización muy agresiva.
- Opciones de despliegue: transformers (librería declarada), vLLM y TGI si el modelo es compatible, llama.cpp/Ollama solo si se generan GGUF (no incluidos en el repo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| decider-r2-c3 | 31,3 B | no disponible | Apache-2.0 | gated | Derivado de karpo-decision-31B, multimodal |
| MachinePulseAI/karpo-decision-31B | no disponible | no disponible | no disponible | no disponible | Modelo base declarado |
| Gemma 3 27B (referencia de familia) | 27 B | 128 K | Gemma license | abierto | Alternativa abierta de tamano comparable, aunque de distinta familia y condiciones |
| Qwen2.5-VL 32B (referencia multimodal) | 32 B | 128 K | Apache-2.0 | abierto | Alternativa multimodal abierta de tamano similar |

Las filas de Gemma 3 y Qwen2.5-VL se incluyen como referencia de categoría; los datos de decider-r2-c3 y de su modelo base no están publicados, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- Acceso restringido: los pesos están gated y solo se conceden a petición del autor, lo que limita la reproducibilidad y la auditoría independiente.
- Ausencia de documentación técnica: no hay información sobre datos de entrenamiento, sesgos, idiomas ni evaluación, lo que impide estimar riesgos de alucinación o sesgo.
- Licencia Apache-2.0 heredada del padre, pero el autor retiene el control de acceso; conviene revisar los archivos LICENSE, licenses/ y NOTICE del repositorio antes de cualquier uso comercial.
- Origen de competición: el ajuste puede estar sobreajustado a la tarea del certamen y degradarse en dominios generales.
- Sin benchmarks publicados: no hay evidencia de calidad frente a alternativas abiertas del mismo tamaño.
- Riesgo de alucinación y sesgos: no evaluable con la información disponible; se recomienda validación humana en cualquier uso sensible.
- Compatibilidad de despliegue no verificada: la etiqueta transformers no garantiza soporte en vLLM, TGI o llama.cpp sin conversión previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Andrew93110/decider-r2-c3
- Modelo base declarado: https://huggingface.co/MachinePulseAI/karpo-decision-31B
- Perfil del autor: https://huggingface.co/Andrew93110
