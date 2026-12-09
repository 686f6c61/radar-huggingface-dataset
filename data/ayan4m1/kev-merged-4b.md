# ayan4m1/kev-merged-4b

## Resumen

kev-merged-4b es un modelo de lenguaje multimodal (texto e imagen) publicado por el usuario ayan4m1 en Hugging Face. Se trata de una fusión (merge) del modelo jaredpalmer/kev-4b con su modelo base Qwen/Qwen3.5-4B-Base, de modo que el resultado incorpora los ajustes de kev-4b sin necesidad de cargar un adaptador LoRA por separado. El autor incluye el script `merge.py` utilizado para generar la fusión, lo que facilita reproducir el proceso.

El modelo se apoya en la arquitectura Qwen3.5 (etiqueta `qwen3_5` en el repositorio) y está pensado para generación de texto y para tareas image-text-to-text. El repositorio declara 2.664.599.996 parámetros reales en los pesos safetensors, un tamaño de 12,7 GB y cuantización de 8 bits, lo que sugiere un modelo nominal de 4B cuyos pesos almacenados no coinciden exactamente con esa cifra nominal.

Su relevancia es acotada: es un experimento de fusión de un modelo comunitario pequeño, con 22 descargas y sin resultados de benchmarks publicados. Resulta útil para quienes quieran evaluar el efecto del merge frente al adaptador original, pero no constituye una referencia de rendimiento ni un modelo con validación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basada en Qwen3.5 (etiqueta `qwen3_5`); detalles internos no disponibles |
| Parametros totales | 2.664.599.996 (pesos safetensors); el nombre del modelo indica 4B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (según tags); no se detallan otros formatos |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; compatible con transformers y text-generation-inference |

## Arquitectura y entrenamiento

El modelo es el resultado de una fusión de pesos entre jaredpalmer/kev-4b y Qwen/Qwen3.5-4B-Base, según los metadatos `base_model` y `base_model_relation: merge`. El autor no documenta el método de merge (por ejemplo, si es una suma lineal, SLERP o TIES), más allá de indicar que el script `merge.py` está incluido en el repositorio. No se especifican datos de entrenamiento, número de tokens, composición del dataset ni etapas de RLHF o DPO.

La arquitectura subyacente es la de Qwen3.5, un transformer con capacidades multimodales de entrada (imagen y texto) y salida de texto, según el pipeline declarado `image-text-to-text`. No hay información pública sobre innovaciones técnicas del merge, atención lineal, decodificación especulativa ni configuración de capas.

## Capacidades

- Generación de texto conversacional, según la etiqueta `conversational`.
- Procesamiento de entradas image-text-to-text: acepta imágenes junto con texto, aunque no se detalla el rango de tareas visuales soportadas.
- Compatibilidad con text-generation-inference y con la librería transformers.
- Compatibilidad declarada con endpoints (`endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo thinking, audio u otras capacidades especiales: no disponible en la información.

## Casos de uso

- Prototipado de asistentes conversacionales en inglés: al ser un modelo de ~4B parámetros con licencia Apache 2.0, puede desplegarse en entornos de desarrollo para validar flujos de diálogo multi-turno sin coste de licencia.
- Evaluación de técnicas de merge: el repositorio incluye `merge.py`, por lo que sirve para comparar el comportamiento del modelo fusionado frente al adaptador kev-4b original en tareas concretas.
- Experimentos de visión-lenguaje: el pipeline image-text-to-text permite probar descripciones de imágenes o preguntas sobre imágenes en un modelo pequeño, útil para entornos con recursos limitados.
- Fine-tuning posterior: al estar en safetensors y con licencia permisiva, puede servir como punto de partida para ajustes con Unsloth (etiqueta presente en el repositorio) en una sola GPU consumer.
- Despliegue en inferencia ligera: su tamaño de 12,7 GB en 8 bits permite servirlo con text-generation-inference en una GPU con suficiente memoria para pruebas internas.
- Generación de texto en pipelines de CI: la compatibilidad con endpoints permite integrarlo como servicio de pruebas en flujos de integración, siempre que la calidad se valide previamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 12,7 GB con pesos en 8 bits, por lo que la inferencia requiere al menos ~13-14 GB de VRAM para el modelo, más memoria para el contexto y el procesador de imágenes.
- GPU recomendadas: A100, H100 o L40S para despliegue con text-generation-inference; en el segmento consumer, RTX 4090 (24 GB) o RTX 3090 (24 GB) son las opciones realistas.
- GPU consumer: cabe en tarjetas de 24 GB; en tarjetas de 16 GB (RTX 4080, 4060 Ti 16 GB) requeriría cuantización adicional a 4 bits, no documentada en el repositorio.
- Opciones de despliegue: transformers, text-generation-inference y, por la etiqueta `unsloth`, flujos de ajuste con Unsloth. No se confirma soporte de llama.cpp, Ollama o vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kev-merged-4b | 2,66B en safetensors (nominal 4B) | no disponible | Sí (image-text-to-text) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B-Base | 4B (nominal) | no disponible | Sí, según la familia Qwen3.5 | no disponible en esta ficha | Hugging Face |
| jaredpalmer/kev-4b | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo se declara inglés como idioma; el rendimiento en castellano no está validado.
- No hay benchmarks publicados, por lo que la calidad real del merge frente al modelo base o al adaptador es desconocida.
- Riesgo de alucinación inherente a un modelo de ~4B sin validación independiente; no debe usarse en producción sin evaluación previa.
- El método de merge no está documentado más allá del script incluido; la reproducibilidad depende de revisar `merge.py`.
- El número de parámetros reales (2,66B) no coincide con el nominal del nombre (4B), lo que puede afectar a expectativas de capacidad.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5 puede tener condiciones adicionales que conviene verificar en su propia model card.
- Actividad comunitaria mínima (22 descargas, 0 likes); no hay evidencia de uso en producción.
- No se detalla la longitud de contexto, lo que impide planificar despliegues con ventanas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ayan4m1/kev-merged-4b
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Modelo de origen del merge: https://huggingface.co/jaredpalmer/kev-4b
