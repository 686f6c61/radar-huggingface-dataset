# maimnd/alpha-omni-2

## Resumen

ALPHA OMNI 2 es un adaptador LoRA desarrollado por maimnd (Sadik Laskar) sobre el modelo base Qwen/Qwen2.5-Omni-3B, un modelo multimodal de la familia Qwen2.5-Omni de Alibaba. El adaptador se ha entrenado para modificar el comportamiento del componente "Thinker" (la parte lingüística del modelo) con el objetivo de conseguir un estilo de respuesta más directo, en inglés prioritario, con salidas estructuradas en JSON y listas, y con cierta conciencia ante inyecciones de prompt.

El modelo hereda las capacidades multimodales del base: visión, comprensión de audio, comprensión de vídeo, generación de voz y razonamiento textual. Sin embargo, el entrenamiento LoRA solo afecta al componente de lenguaje; los codificadores multimodales, el aligner y el generador de voz permanecen congelados. Se trata de un adaptador de investigación con un volumen de entrenamiento muy reducido (26 pasos, 26 ejemplos), por lo que debe considerarse un experimento de ajuste fino más que un modelo listo para producción.

Es relevante ahora como ejemplo de adaptación ligera sobre modelos omni de 3B parámetros, y para quienes quieran evaluar cómo un LoRA de bajo rango (rank 4) modifica el estilo de respuesta de un modelo multimodal sin reentrenar los encoders. La licencia es la Qwen Research License, restringida a investigación y evaluación no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 4, alpha 8) sobre Qwen2.5-Omni-3B (transformer multimodal con componentes Thinker/Talker) |
| Parametros totales | No disponible (adaptador LoRA; el base Qwen2.5-Omni-3B tiene 3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Qwen2.5-Omni-3B) |
| Tipos de cuantizacion | No disponible (el repo solo contiene pesos LoRA en safetensors) |
| Idiomas soportados | Ingles (politica de entrenamiento); sin bloqueo tecnico garantizado |
| Licencia | other (Qwen Research License Agreement, solo investigacion no comercial) |
| Formato de pesos | safetensors (adaptador LoRA; no incluye GGUF ni pesos completos) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-Omni-3B, un modelo multimodal que combina un componente de lenguaje (Thinker) con codificadores de visión y audio, un aligner y un generador de voz (Talker). El entrenamiento LoRA se dirigió exclusivamente al componente Thinker; los encoders multimodales, el aligner y el generador de voz quedaron congelados, por lo que las capacidades de percepción y síntesis de voz no se han modificado respecto al base.

Los detalles de entrenamiento son muy limitados: método LoRA con rank 4 y alpha 8, 26 pasos registrados, 26 ejemplos de entrenamiento y 8 de evaluación, sobre una GPU Google Colab Tesla T4. No se especifica el número de tokens, la composición del dataset, ni si hubo RLHF o DPO. Los objetivos declarados (respuesta directa, reducción de repeticiones, JSON estructurado, conciencia de incertidumbre, ejemplos de inyección de prompt) son objetivos de entrenamiento, no garantías certificadas de rendimiento o seguridad.

## Capacidades

- Generación de texto y razonamiento sobre el componente Thinker del base.
- Comprensión de visión, audio y vídeo heredada del Qwen2.5-Omni-3B (encoders congelados).
- Generación de voz heredada del base (Talker congelado).
- Respuestas en estilo "Direct Answer" y reducción de respuestas repetitivas (objetivo de entrenamiento).
- Salidas estructuradas en JSON y listas (objetivo de entrenamiento).
- Respuestas conscientes de la incertidumbre (objetivo de entrenamiento).
- Conciencia ante ejemplos de inyección de prompt (objetivo de entrenamiento, no garantía de seguridad).
- Comportamiento de instrucción en inglés prioritario (sin bloqueo técnico de idioma).
- No se documenta soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Evaluación de adaptadores LoRA sobre modelos omni: útil para investigadores que quieran medir cómo un LoRA de rank 4 altera el estilo de respuesta del componente lingüístico sin tocar los encoders multimodales.
- Generación de respuestas estructuradas en JSON: el adaptador se entrenó para producir salidas en JSON y listas, lo que puede emplearse en prototipos de extracción de datos o formateo de respuestas.
- Asistente multimodal de investigación: al heredar visión, audio y vídeo del base, puede usarse en experimentos de comprensión de imágenes o audio con respuestas en inglés directo.
- Prototipos de atención al cliente en inglés: el estilo "Direct Answer" y la reducción de repeticiones pueden encajar en pruebas de conversación multi-turno, siempre con filtros de idioma externos.
- Pruebas de robustez frente a inyección de prompt: los ejemplos de entrenamiento permiten evaluar si el adaptador muestra mayor resistencia, sin asumir garantías de seguridad.
- Experimentos de generación de voz con respuestas breves: el Talker del base permanece disponible para síntesis, aunque el estilo del texto lo marca el adaptador.
- Docencia y demostraciones: por su tamaño (base de 3B) y su naturaleza de adaptador, es adecuado para entornos de aprendizaje con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma específica para el adaptador; el base Qwen2.5-Omni-3B requiere varios GB según cuantización y si se cargan los componentes de audio y voz.
- GPU recomendadas: el entrenamiento se realizó en una Tesla T4 (Google Colab), lo que indica que el adaptador es ligero; para inferencia del base se recomienda al menos una GPU con memoria suficiente para el modelo de 3B y sus encoders.
- Cabe en GPU de consumo: probablemente sí para el base en cuantizaciones bajas, aunque no se documenta en la información proporcionada.
- Opciones de despliegue: transformers (librería declarada); no se documenta soporte de vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ALPHA OMNI 2 (adaptador) | LoRA sobre 3B | No disponible | Qwen Research (no comercial) | Hugging Face (adaptador) |
| Qwen2.5-Omni-3B (base) | 3B | No disponible en esta ficha | Qwen Research | Hugging Face |
| Otros adaptadores LoRA sobre Qwen2.5-Omni | Variable | No disponible | Según autor | Hugging Face |

No se dispone de datos de rendimiento comparativo ni de alternativas concretas documentadas en la información proporcionada.

## Limitaciones y advertencias

- Entrenamiento muy reducido: 26 pasos y 26 ejemplos, lo que limita la fiabilidad de los objetivos declarados.
- Es un adaptador LoRA, no un modelo autónomo; requiere cargar Qwen/Qwen2.5-Omni-3B y no incluye GGUF.
- Los encoders multimodales, el aligner y el generador de voz están congelados: las capacidades de visión, audio y voz no se han mejorado.
- La política de inglés no es un bloqueo técnico; se recomienda implementar filtros de idioma de entrada y salida.
- Los objetivos de seguridad (conciencia de inyección de prompt) no son garantías certificadas.
- Riesgo de alucinación inherente al modelo base, no evaluado en esta ficha.
- Licencia Qwen Research: solo investigación y evaluación no comercial; el uso comercial requiere licencia separada.
- Sin datos de benchmarks, sesgos o evaluación de calidad publicados.
- Fecha de creación del repo: 2026-12-06; descargas y likes: 0, lo que indica ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/maimnd/alpha-omni-2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Omni-3B
- Contacto del autor: sadiklaskar.dev@gmail.com
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
