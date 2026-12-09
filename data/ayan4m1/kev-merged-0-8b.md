# ayan4m1/kev-merged-0.8b

## Resumen

kev-merged-0.8b es un modelo de lenguaje de tipo image-text-to-text obtenido por fusión (merge) del modelo jaredpalmer/kev-0.8b con su modelo base, Qwen/Qwen3.5-0.8B-Base. Lo publica el usuario ayan4m1 en Hugging Face y su propósito es ofrecer en un único artefacto de pesos completos el resultado que de otro modo requeriría cargar el modelo base junto con un adaptador, de modo que no sea necesario gestionar adaptadores en el pipeline de inferencia. El repositorio incluye el script `merge.py` empleado para realizar la fusión.

El modelo pertenece a la familia Qwen3.5 (tag `qwen3_5` en la model card) y conserva la modalidad image-text-to-text del pipeline declarado, además de generación de texto. Con 570.952.895 parámetros reales según los safetensors, es un modelo de escala reducida pensado para despliegues ligeros, prototipado rápido y ejecución en hardware modesto. El repositorio ocupa 2,6 GB y los pesos se distribuyen en formato safetensors de 8 bits.

La relevancia de esta ficha es doble: por un lado, documenta un caso de merge de pesos sobre una base Qwen3.5 pequeña; por otro, advierte de que la información publicada por el autor es mínima (la model card apenas describe el proceso de fusión), por lo que buena parte de las especificaciones técnicas deben tratarse como derivadas del modelo base y no como datos verificados del modelo fusionado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5; tag `qwen3_5`), modalidad image-text-to-text |
| Parametros totales | 570.952.895 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos publicados en 8 bits (tag `8-bit`); otras cuantizaciones no disponibles |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de la pertenencia a la familia Qwen3.5 y del pipeline image-text-to-text. Se trata, por tanto, de un transformer multimodal en la línea de los modelos Qwen con entrada de imagen y texto; no hay datos publicados sobre número de capas, dimensión oculta, mecanismo de atención ni configuración del codificador visual. Tampoco se especifica si emplea atención lineal, decodificación especulativa u otras innovaciones de inferencia.

El entrenamiento del modelo fusionado no está documentado: kev-merged-0.8b es el resultado de una fusión de pesos entre jaredpalmer/kev-0.8b y Qwen/Qwen3.5-0.8B-Base, no de un entrenamiento adicional. No se indica el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO en el modelo de origen. El único detalle técnico aportado es la existencia del script `merge.py` en el repositorio, que documenta el procedimiento de fusión pero no sus hiperparámetros.

## Capacidades

- Generación de texto conversacional, según el tag `conversational` y el pipeline text-generation-inference.
- Procesamiento de entrada conjunta de imagen y texto (pipeline image-text-to-text), aunque no se detalla el alcance de la comprensión visual.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que facilita su despliegue en plataformas de inferencia gestionada.
- Soporte de tool calling / function calling: no disponible en la información publicada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información publicada.
- Capacidades multilingües: limitadas al inglés según el campo `language`.
- Capacidades especiales (modo thinking, audio): no disponible en la información publicada.

## Casos de uso

- Prototipado de asistentes conversacionales en inglés: al ser un modelo de 0,57 mil millones de parámetros con pesos ya fusionados, permite levantar un chatbot funcional sin gestionar adaptadores, ideal para validar flujos de conversación antes de escalar a modelos mayores.
- Despliegue en entornos con recursos limitados: su tamaño reducido y sus pesos en 8 bits permiten ejecutarlo en GPUs de consumo o incluso en CPU con cuantización adicional, útil para demos locales y pruebas de integración.
- Experimentación con modelos multimodales ligeros: el pipeline image-text-to-text permite probar flujos de descripción de imágenes o preguntas sobre imágenes en entornos de investigación con presupuesto de cómputo bajo.
- Evaluación de técnicas de merge de pesos: el repositorio incluye `merge.py`, por lo que sirve como referencia reproducible para estudiar cómo se comporta la fusión de un adaptador con su base en la familia Qwen3.5.
- Generación de texto auxiliar en pipelines de datos: tareas de etiquetado, resumen o reformulación de textos en inglés donde no se requiere un modelo de gran escala y prima el coste por token.
- Base para fine-tuning posterior: al estar bajo licencia Apache 2.0 y en formato transformers/safetensors, puede servir como punto de partida para ajustes específicos de dominio sin restricciones de uso comercial derivadas de la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 570,9 millones de parámetros en 8 bits, los pesos ocupan aproximadamente 0,6 GB; sumando overhead de activaciones y caché KV, un despliegue en FP16 requeriría del orden de 1,2-1,5 GB y en 8 bits alrededor de 0,8-1 GB (estimación, no dato publicado).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060, RTX 4060 o superior es más que suficiente. Para lotes grandes, A100 o H100 no aportan ventaja significativa por el tamaño del modelo.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (GTX 1650 en adelante, con cuantización si es necesario) e incluso en CPU para inferencia no interactiva.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag), y previsiblemente llama.cpp u Ollama si se generan pesos GGUF, aunque no se confirma su disponibilidad en el repositorio.
- Latencia y throughput estimados: no disponibles en la información publicada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ayan4m1/kev-merged-0.8b | 570,9 M | no disponible | image-text-to-text | apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B-Base (modelo base) | ~0,8 B (según nombre) | no disponible | texto (base) | no disponible en esta ficha | Hugging Face |
| jaredpalmer/kev-0.8b (origen del merge) | ~0,8 B (según nombre) | no disponible | no disponible | no disponible en esta ficha | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- La model card es extremadamente escasa: no documenta arquitectura, contexto, datos de entrenamiento ni evaluación, lo que dificulta validar su comportamiento en producción.
- Riesgo de alucinación inherente a un modelo de 0,57 mil millones de parámetros; la capacidad de razonamiento y de seguir instrucciones complejas será limitada en comparación con modelos de mayor escala.
- Idiomas: solo se declara inglés, por lo que su uso en castellano u otros idiomas no está soportado oficialmente y probablemente degrade la calidad.
- Longitud de contexto desconocida: no se puede planificar su uso en tareas que requieran ventanas largas sin verificación empírica previa.
- Al ser un merge de pesos, puede heredar sesgos y limitaciones de ambos modelos de origen, que no están documentados.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar las condiciones de los modelos de origen (Qwen y kev-0.8b) y de los datos con los que se entrenaron.
- El tag `8-bit` sugiere que los pesos publicados están cuantizados; la pérdida de calidad respecto a los pesos originales no está cuantificada.
- El número de descargas (30) y de likes (0) indica una adopción muy baja, por lo que no hay evidencia comunitaria sobre su robustez.

## Enlaces

- Hugging Face: https://huggingface.co/ayan4m1/kev-merged-0.8b
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Modelo de origen del merge: https://huggingface.co/jaredpalmer/kev-0.8b
- Script de fusión: `merge.py` incluido en el repositorio del modelo (https://huggingface.co/ayan4m1/kev-merged-0.8b/blob/main/merge.py)
