# BrokenArkStudios/Broken-Ark-Storyteller-Lite-GGUF

## Resumen

Broken Ark Storyteller Lite 1B es una adaptación del modelo Gemma 3 1B de Google, publicada por Broken Ark Studios como parte de su aplicación de ficción interactiva AI Storyteller. El modelo está afinado y cuantizado específicamente para generación de narrativa en inglés dentro de la aplicación, con el objetivo de ser lo bastante pequeño y rápido como para ejecutarse en teléfonos de gama baja. Se distribuye únicamente en formato GGUF cuantizado Q4_0, con un tamaño de repositorio de 0,5 GB y 821,9 millones de parámetros.

La modificación principal respecto al modelo base consiste en un vocabulario recortado a los tokens que utilizan las historias en inglés, junto con una recuantización mediante una importance matrix construida a partir de texto narrativo. Según la model card, parte de una variante comunitaria de Gemma 3 1B con rechazos reducidos. El modelo hereda la licencia Gemma y las restricciones de uso de Google, incluida la prohibición de contenido sexualmente explícito.

Es relevante como ejemplo de especialización de un modelo pequeño para una tarea concreta (storytelling interactivo) y de despliegue en el borde (on-device), aunque su alcance es muy limitado: solo inglés, solo narrativa y sin datos públicos de evaluación. El repositorio no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Gemma 3 1B) |
| Parametros totales | 821.873.152 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (GGUF) |
| Idiomas soportados | inglés (en) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura de Gemma 3 1B, un transformer decoder-only de aproximadamente 820 millones de parámetros. No se especifican en la información disponible detalles sobre la arquitectura interna (número de capas, dimensiones ocultas, tipo de atención) ni sobre la longitud de contexto del modelo base. Tampoco se indica si el modelo base emplea atención lineal o ventanas deslizantes.

En cuanto al entrenamiento, la model card indica que se construyó a partir de una variante comunitaria de Gemma 3 1B con rechazos reducidos, y que Broken Ark Studios aplicó dos cambios: recorte del vocabulario a los tokens presentes en historias en inglés y recuantización con una importance matrix generada a partir de texto narrativo. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset de ajuste, ni si hubo fases de RLHF o DPO. La innovación técnica destacable es la especialización del vocabulario y de la cuantización para el dominio narrativo, orientada a reducir el tamaño y mejorar la calidad en su tarea concreta.

## Capacidades

- Generación de texto narrativo en inglés: ficción interactiva, descripciones de escenas y diálogos.
- Conversación multi-turno siguiendo el formato de chat de Gemma 3.
- Continuación de historias con coherencia local dentro del contexto disponible.
- Reducción de rechazos heredada de la variante comunitaria de partida (según la model card).
- Capacidades multilingües: no disponibles; solo inglés.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Ficción interactiva en dispositivos móviles: el modelo está diseñado para ejecutarse en teléfonos de gama baja y descargarse automáticamente en el primer arranque de la aplicación AI Storyteller, generando turnos de historia con latencia aceptable gracias a su tamaño de 0,5 GB en Q4_0.
- Generación de narrativa por turnos en juegos de texto: puede producir descripciones de escena y respuestas de personajes en conversaciones multi-turno siguiendo el formato de chat de Gemma 3.
- Prototipado rápido de experiencias de storytelling: su tamaño reducido permite integrarlo en demos y pruebas de concepto sin infraestructura GPU dedicada.
- Aplicaciones de escritura asistida en inglés: puede sugerir continuaciones o variaciones de escenas dentro de un contexto narrativo acotado.
- Despliegue en el borde sin conexión: al ser un GGUF de 0,5 GB, puede ejecutarse con llama.cpp u Ollama en hardware modesto, útil para aplicaciones offline.
- Filtrado de contenido en la propia aplicación: la model card describe que AI Storyteller aplica las restricciones de la Gemma Prohibited Use Policy, incluida la exclusión de contenido sexual, lo que condiciona cómo debe integrarse el modelo en productos finales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB en Q4_0, dependiendo de la longitud de contexto y del backend.
- GPU recomendadas: no se especifican; el modelo está pensado para ejecución en CPU en teléfonos de gama baja.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 1-2 GB de memoria libre; también en CPU.
- Opciones de despliegue: llama.cpp, Ollama y otros runtimes compatibles con GGUF; la model card no menciona vLLM ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Broken Ark Storyteller Lite 1B | 821,9 M | no disponible | Gemma Terms of Use | GGUF Q4_0 | Especializado en narrativa en inglés, on-device |
| Gemma 3 1B (Google) | ~1 B | no disponible en esta ficha | Gemma Terms of Use | safetensors, GGUF | Modelo base generalista; el modelo evaluado deriva de él |
| Qwen2.5 1.5B | 1,5 B | no disponible en esta ficha | Apache 2.0 (según versión) | safetensors, GGUF | Alternativa generalista multilingüe de tamaño similar |

La comparación con alternativas se limita a características estructurales; no hay datos de rendimiento publicados para el modelo evaluado que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Idiomas: solo inglés; no se ha validado su comportamiento en castellano ni en otros idiomas.
- Sesgos: no documentados; al derivar de Gemma 3 1B y de una variante comunitaria, puede heredar sesgos del modelo base y del ajuste comunitario.
- Alucinación: riesgo presente, como en cualquier modelo generativo de este tamaño; no se han publicado evaluaciones al respecto.
- Contexto: la longitud de contexto no está disponible, lo que dificulta planificar historias largas o conversaciones extensas.
- Licencia: sujeta a los Gemma Terms of Use y a la Gemma Prohibited Use Policy; se prohíbe, entre otros, contenido sexualmente explícito. Cualquier redistribución obliga a que los receptores acepten las mismas condiciones.
- Uso comercial: permitido dentro de los términos de Gemma, pero con las restricciones de la política de uso prohibido; conviene revisar los términos completos antes de integrarlo en un producto.
- Producción: el repositorio no registra descargas ni evaluaciones independientes; la calidad y estabilidad del modelo no están verificadas por terceros.
- Especialización: el recorte de vocabulario y la cuantización orientada a narrativa pueden degradar su comportamiento fuera del dominio de ficción en inglés.

## Enlaces

- Hugging Face: https://huggingface.co/BrokenArkStudios/Broken-Ark-Storyteller-Lite-GGUF
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Sitio del autor (Broken Ark Studios): https://brandonmysliwiec.com/games/index.html
