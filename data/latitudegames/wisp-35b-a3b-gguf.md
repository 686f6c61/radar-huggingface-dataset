# LatitudeGames/Wisp-35B-A3B-GGUF

## Resumen

Wisp-35B-A3B-GGUF es la distribucion cuantizada en formato GGUF del modelo Wisp-35B-A3B, desarrollado por LatitudeGames. Se trata de un ajuste de estilo (style-tune) orientado a text adventure y roleplay, construido sobre una arquitectura Qwen4 de tipo Mixture of Experts con 35B de parametros totales y 3B activos por token, segun la nomenclatura del identificador. El modelo base declarado es LatitudeGames/Wisp-35B-A3B y los pesos completos ocupan 56.376.690.560 parametros en los metadatos del Hub.

La relevancia de esta ficha radica en que permite ejecutar localmente un modelo de 35B con activacion dispersa (solo 3B activos) en hardware de consumo mediante cuantizacion GGUF, algo impracticable con modelos densos del mismo tamano. El repositorio incluye variantes cuantizadas con imatrix para preservar calidad en rangos de baja precision, y esta pensado para su uso con runtimes compatibles con GGUF como llama.cpp u Ollama. La licencia es Apache 2.0, lo que facilita el uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), familia Qwen4 |
| Parametros totales | 35B (56.376.690.560 parametros en pesos completos segun metadatos del Hub) |
| Parametros activos | 3B (segun nomenclatura A3B del identificador) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix (variantes concretas no detalladas en la informacion disponible) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 607.6 GB con multiples cuantizaciones) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture of Experts de la familia Qwen4, con 35B de parametros totales y aproximadamente 3B activos por token. Esta configuracion reduce el coste computacional de inferencia frente a un modelo denso equivalente, manteniendo la capacidad de representacion de un modelo grande. El ajuste de estilo se ha realizado sobre el modelo base LatitudeGames/Wisp-35B-A3B, orientado especificamente a narrativa interactiva y roleplay.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. La cuantizacion GGUF se ha generado con imatrix, una tecnica que calibra los factores de cuantizacion por capa para minimizar la perdida de calidad en precisiones bajas.

## Capacidades

- Generacion de texto narrativo en ingles, con enfasis en estilo de text adventure y roleplay.
- Conversacion multi-turno orientada a personajes y escenarios interactivos.
- Razonamiento y coherencia narrativa a lo largo de contextos extensos (longitud exacta no disponible).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales (vision, audio, thinking mode): no disponibles en la informacion proporcionada.

## Casos de uso

- Motores de text adventure: el modelo puede generar descripciones de escenarios, respuestas a comandos del jugador y transiciones narrativas coherentes, aprovechando su ajuste especifico en este dominio y su naturaleza MoE que reduce el coste por token.
- Roleplay conversacional: integrado en aplicaciones de chat con personajes, el modelo mantiene consistencia de personaje y estilo a lo largo de conversaciones multi-turno en ingles.
- Generacion de contenido narrativo para videojuegos: util para prototipar dialogos ramificados y descripciones dinamicas en fases de diseno, con despliegue local en estaciones de trabajo.
- Simulacion de mundos interactivos: el modelo puede actuar como narrador en entornos de simulacion textual, respondiendo a acciones del usuario con coherencia interna.
- Fine-tuning posterior: al publicarse bajo Apache 2.0 y en formato GGUF, sirve como base para ajustes adicionales o para distribucion en aplicaciones de escritorio sin dependencias de la nube.
- Evaluacion de tecnicas de cuantizacion: el repositorio con multiples variantes GGUF e imatrix es util para investigar el impacto de la cuantizacion en modelos MoE de 35B.
- Despliegue en hardware de consumo: al activar solo 3B parametros por token, es viable ejecutarlo en GPUs consumer con suficiente VRAM para la cuantizacion elegida, habilitando aplicaciones offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion. Como referencia, el autor sugiere usar el 80% de la VRAM disponible para los pesos y reservar el 20% restante para el contexto. Para un modelo de 35B en GGUF, las cuantizaciones de 4 bits suelen requerir del orden de 20-25 GB, aunque no se detallan tamanos exactos por variante en la informacion disponible.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU consumer: viable en GPUs con 24 GB o mas de VRAM para cuantizaciones bajas (por ejemplo, RTX 3090, RTX 4090), aunque no se confirma en la informacion disponible.
- Opciones de despliegue: llama.cpp, Ollama y otros runtimes compatibles con GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia estandar.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada. Como referencia estructural, se comparan caracteristicas declaradas:

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Wisp-35B-A3B-GGUF | 35B (3B activos) | no disponible | Apache 2.0 | GGUF |
| Modelo base Wisp-35B-A3B | 35B (3B activos) | no disponible | Apache 2.0 | no disponible |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo esta ajustado para text adventure y roleplay en ingles, por lo que su rendimiento en tareas generales o en otros idiomas puede ser limitado.
- Solo se declara soporte de ingles (en); no hay evidencia de capacidades multilingues.
- No se dispone de datos sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento no se detallan, por lo que conviene revisar la trazabilidad antes de usos sensibles.
- El repositorio ocupa 607.6 GB por incluir multiples cuantizaciones; es necesario seleccionar la variante adecuada segun la VRAM disponible.
- No se especifica la longitud de contexto soportada, lo que dificulta planificar aplicaciones con ventanas largas.
- El numero de descargas (40) y likes (0) es bajo, por lo que el modelo tiene poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/LatitudeGames/Wisp-35B-A3B-GGUF
- Modelo base: https://huggingface.co/LatitudeGames/Wisp-35B-A3B
