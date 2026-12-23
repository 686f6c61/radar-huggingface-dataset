# LatitudeGames/Shimmer-Pro-31B-GGUF

## Resumen

Shimmer-Pro-31B-GGUF es la version cuantizada en formato GGUF del modelo Shimmer-Pro-31B, desarrollado por LatitudeGames. Se trata de un ajuste de estilo (style-tune) orientado a text adventure y roleplay, construido sobre una arquitectura de la familia Gemma 4. El modelo cuenta con 32.106.631.740 parametros (aproximadamente 32,1 mil millones) y esta etiquetado con el idioma ingles como unico soportado.

Su relevancia radica en que ofrece pesos GGUF listos para inferencia local, lo que facilita su despliegue en entornos con recursos limitados mediante herramientas como llama.cpp u Ollama. La cuantizacion emplea imatrix, una tecnica que preserva mejor la calidad al reducir la precision de los pesos. La licencia Apache 2.0 permite uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Familia Gemma 4 (transformer; detalles concretos no disponibles) |
| Parametros totales | 32.106.631.740 (~32,1 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con imatrix (niveles concretos no disponibles) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Gemma 4, aunque la informacion disponible no detalla el numero de capas, cabezas de atencion ni la longitud de contexto nativa. Se trata de un style-tune sobre el modelo base LatitudeGames/Shimmer-Pro-31B, orientado especificamente a generar narrativa interactiva de tipo text adventure y roleplay. No se han publicado datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica destacable en esta publicacion es el uso de imatrix durante la cuantizacion GGUF, que permite calibrar la perdida de precision por capa y mantener mejor la calidad del modelo en comparacion con cuantizaciones estandar. El repositorio ocupa 215,0 GB, lo que refleja la inclusion de multiples niveles de cuantizacion.

## Capacidades

- Generacion de texto conversacional en ingles, con enfasis en narrativa interactiva y roleplay.
- Estilo afinado para text adventure: descripcion de escenarios, gestion de turnos y coherencia narrativa.
- Soporte de conversaciones multi-turno (etiqueta "conversational").
- Compatible con endpoints (etiqueta "endpoints_compatible").
- No disponible: soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio o modo thinking.
- Capacidades multilingues limitadas al ingles segun los metadatos.

## Casos de uso

- Motores de text adventure: el modelo puede generar descripciones de escenarios, respuestas a acciones del jugador y transiciones narrativas coherentes gracias a su ajuste de estilo especifico para este genero.
- Roleplay conversacional: adecuado para personajes con personalidad consistente en sesiones multi-turno, aprovechando la etiqueta "conversational" y el style-tune.
- Prototipado de juegos narrativos: permite a desarrolladores indies integrar un motor de narrativa local sin depender de APIs externas, gracias al formato GGUF y la licencia Apache 2.0.
- Inferencia local en estaciones de trabajo: al estar cuantizado en GGUF con imatrix, puede ejecutarse en equipos con GPU de consumo alta o en CPU con llama.cpp, facilitando pruebas offline.
- Generacion de contenido de ficcion interactiva: util para escritores que necesitan variaciones de escenas o dialogos con un tono narrativo concreto.
- Evaluacion de style-tunes: sirve como referencia para investigadores que comparan tecnicas de ajuste de estilo sobre modelos Gemma 4 en tareas creativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; la model card sugiere tomar el 80 % de la capacidad de VRAM como guia, dejando el 20 % restante para el contexto.
- Para un modelo de ~32 B en GGUF, las cuantizaciones de 4 bits suelen requerir del orden de 18-20 GB de VRAM, aunque el dato concreto no esta publicado.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, cabria esperar que requiera GPU profesionales (A100, H100) o consumer de gama alta (RTX 4090) en cuantizaciones bajas.
- Compatibilidad con GPU de consumo: probable en cuantizaciones de 4 bits o inferiores en GPUs con 24 GB o mas, aunque no confirmado por el autor.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; la etiqueta "endpoints_compatible" sugiere soporte en plataformas de endpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Shimmer-Pro-31B-GGUF | ~32,1 B | No disponible | Apache 2.0 | GGUF | Style-tune para text adventure y roleplay, solo ingles |
| Shimmer-Pro-31B (base) | ~32,1 B | No disponible | Apache 2.0 | No disponible | Modelo original sin cuantizar |
| Alternativas de ~30 B en GGUF | No disponible | No disponible | No disponible | GGUF | No se dispone de datos concretos en la informacion proporcionada |

No se dispone de informacion suficiente para establecer una comparativa detallada con modelos equivalentes de la misma categoria.

## Limitaciones y advertencias

- Solo soporta ingles; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en narrativa larga sin anclaje factual.
- La longitud de contexto no esta documentada, lo que dificulta planificar sesiones de roleplay extensas.
- El style-tune puede sesgar las respuestas hacia el registro de text adventure, reduciendo su utilidad en tareas generales.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene revisar las condiciones del modelo base Gemma 4 subyacente, ya que pueden aplicar terminos adicionales.
- No hay benchmarks publicados que permitan validar el rendimiento frente a alternativas.
- El repositorio ocupa 215 GB por incluir multiples cuantizaciones; es necesario seleccionar el archivo adecuado segun la VRAM disponible.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/LatitudeGames/Shimmer-Pro-31B-GGUF
- Modelo base: https://huggingface.co/LatitudeGames/Shimmer-Pro-31B
