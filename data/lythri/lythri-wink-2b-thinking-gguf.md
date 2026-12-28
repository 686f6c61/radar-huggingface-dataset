# Lythri/Lythri-Wink-2B-Thinking-GGUF

## Resumen

Lythri-Wink-2B-Thinking-GGUF es el repositorio de cuantizaciones GGUF del modelo Lythri-Wink-2B-Thinking, desarrollado por Lythri y pensado para inferencia local en dispositivos (on-device). El modelo base añade un breve paso de razonamiento antes de cada respuesta y está orientado a conversación, apoyo emocional y escritura creativa. Los pesos completos suman 2.522.816.415 parámetros (2,52B), con aproximadamente 1,48B activados según la model card, lo que indica una arquitectura de mezcla de expertos (MoE).

Esta versión GGUF permite ejecutar el modelo con llama.cpp y aplicaciones compatibles (Ollama, LM Studio), con un tamaño de repositorio de 8,2 GB y tres cuantizaciones disponibles: Q8_0, Q6_K y Q5_K_M. La relevancia práctica está en que ofrece un modelo conversacional con razonamiento explícito de tamano reducido y licencia Apache 2.0, apto para hardware de consumo. El modelo no tiene descargas ni likes registrados en el Hub en la fecha de publicación y la información técnica disponible es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun la indicación de parámetros activos; detalles de capas y configuración no disponibles |
| Parametros totales | 2.522.816.415 (2,52B) |
| Parametros activos | Aproximadamente 1,48B |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: Q8_0 (2,75 GiB), Q6_K (2,5 GiB), Q5_K_M (2,4 GiB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones derivadas del modelo base Lythri-Wink-2B-Thinking) |

## Arquitectura y entrenamiento

La model card indica una arquitectura de tipo MoE, dado que distingue 2,52B parámetros totales de aproximadamente 1,48B activados. Los tags del repositorio señalan que los modelos Lythri se construyen sobre Gemma 4, aunque no se describe en detalle la configuración interna, la estrategia de enrutamiento de expertos ni la composición del dataset de entrenamiento.

El modelo incorpora un paso de razonamiento corto previo a cada respuesta (modo thinking, mediante etiquetas think en el prompt), orientado a mejorar la coherencia en diálogo y apoyo emocional. No se documentan en la información disponible el número de tokens de entrenamiento, la metodología de alineamiento (RLHF, DPO u otra) ni innovaciones como decodificación especulativa. La model card advierte explícitamente de una alta sensibilidad a la cuantización y recomienda las variantes de mayor precisión.

## Capacidades

- Generación de texto conversacional para diálogo multi-turno.
- Paso breve de razonamiento interno antes de responder (thinking mode con etiquetas think).
- Apoyo emocional y conversación orientada a compañía, según los tags emotion, emotional-support y companion.
- Escritura creativa (tag creative-writing).
- Ejecución on-device mediante llama.cpp, Ollama y LM Studio.
- Compatibilidad con endpoints de Hugging Face (tag endpoints_compatible).
- Tool calling / function calling: no disponible en la información.
- Capacidades de agentes y razonamiento multi-paso: no documentadas de forma explícita.
- Capacidades multilingües: no disponibles; no se declaran idiomas soportados.
- Visión o audio: no disponibles.

## Casos de uso

- Aplicaciones de compañía y apoyo emocional en escritorio o móvil: el modelo está entrenado para mantener conversaciones empáticas con un paso de razonamiento corto, y su cuantización Q8_0 de 2,75 GiB permite ejecutarlo íntegramente en local sin servicios en la nube.
- Chatbot offline en hardware de consumo con llama.cpp: usando `llama-cli -hf Lythri/Lythri-Wink-2B-Thinking-GGUF:Q8_0`, se puede integrar un asistente conversacional en una aplicación nativa sin dependencia de red.
- Prototipado rápido con Ollama: la publicación en el Hub permite lanzar el modelo con `ollama run hf.co/Lythri/Lythri-Wink-2B-Thinking-GGUF:Q8_0` para pruebas de prompts y evaluación cualitativa.
- Escritura creativa asistida en local: el tag creative-writing sugiere uso para generación de relatos, diálogos y borradores en herramientas de autor sin latencia de red, con temperatura recomendada de 0,8.
- Agente conversacional embebido en herramientas de escritorio: al ser compatible con endpoints de Hugging Face y llama.cpp, puede conectarse a interfaces tipo LM Studio o aplicaciones locales para asistentes personales.
- Investigación sobre modelos pequeños con razonamiento explícito: adecuado para experimentar con el modo thinking y comparar cuantizaciones (Q8_0 frente a Q6_K y Q5_K_M) en un modelo de 2,52B parámetros con licencia permisiva.
- Desarrollo de aplicaciones de privacidad estricta: todos los pesos se ejecutan localmente, lo que evita enviar transcripciones de conversaciones sensibles a proveedores externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 2,4 y 2,75 GiB de pesos según cuantización (Q5_K_M, Q6_K, Q8_0), más overhead de contexto y buffers de llama.cpp; la cifra exacta de VRAM total no está publicada.
- GPU recomendadas: no especificadas por el autor; con 2,52B parámetros y 1,48B activos, cualquier GPU con 4-8 GB de VRAM es suficiente en la práctica.
- GPU de consumo: cabe en tarjetas como RTX 3060, RTX 4060, RTX 4090 o integradas con memoria unificada suficiente, en función de la longitud de contexto utilizada.
- Despliegue: llama.cpp (`llama-cli`), Ollama y LM Studio, según la model card.
- Parámetros de muestreo recomendados: temp 0,8, top-p 0,95, top-k 64, repeat-penalty 1,05.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la información proporcionada. A continuación se comparan únicamente parámetros y licencia con alternativas del mismo rango de tamano, sin datos de rendimiento:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Lythri-Wink-2B-Thinking-GGUF | 2,52B totales / ~1,48B activos | No disponible | Apache 2.0 | GGUF en Hugging Face |
| Gemma 2 2B (referencia de tamano similar) | 2,6B | No disponible en esta ficha | Gemma Terms of Use | Pesos y GGUF en Hugging Face |
| Qwen2.5 1.5B-Instruct (referencia de tamano similar) | 1,5B | No disponible en esta ficha | Apache 2.0 | Pesos y GGUF en Hugging Face |

Los datos de contexto y rendimiento de los modelos de referencia no están en la información disponible; la comparativa es solo orientativa por tamano y licencia.

## Limitaciones y advertencias

- La model card advierte de una alta sensibilidad a la cuantización: recomienda las variantes de mayor precisión posibles y desaconseja cuantizaciones de bits más bajos.
- Según la documentación del autor, los modelos Lythri se construyen sobre Gemma 4 y se publican bajo Apache 2.0; conviene verificar la compatibilidad de condiciones si se combinan o derivan.
- No se declaran idiomas soportados: no hay confirmación de cobertura multilingüe.
- No hay datos de benchmarks ni de evaluación publicados en la información disponible, lo que impide estimar accuracy, tasa de alucinación o calidad objetiva en tareas específicas.
- No se documentan sesgos conocidos ni riesgos de alucinación específicos más allá de los intrínsecos a modelos de 2,5B parámetros en dominios fuera del diálogo y la escritura creativa.
- La longitud de contexto no está publicada, por lo que no se pueden planificar aplicaciones que dependan de ventanas amplias.
- Uso en producción: el repositorio tiene 0 descargas y 0 likes en el momento de la publicación, y no hay evidencia pública de validación externa.
- El tamaño del repo (8,2 GB) incluye las tres cuantizaciones; descargar solo el fichero GGUF deseado evita descargar el conjunto completo.

## Enlaces

- Hugging Face (repositorio GGUF): https://huggingface.co/Lythri/Lythri-Wink-2B-Thinking-GGUF
- Modelo base: https://huggingface.co/Lythri/Lythri-Wink-2B-Thinking
- DOI (Zenodo): https://doi.org/10.5281/zenodo.23179311
- Banner del proyecto: https://huggingface.co/spaces/Lythri/README/resolve/main/Banner_flat.png
