# kishan53/railmind-astra-india

## Resumen

RailMind Astra India es un proyecto de investigación independiente centrado en la asistencia a pasajeros de Indian Railways. En el momento de la publicación del repositorio, el proyecto se encuentra en fase de andamiaje (scaffold) y de investigación documentada: no existe un modelo entrenado ni pesos publicados. El autor lo describe explícitamente como "scaffold + source-backed research; not a trained model release", y el repositorio no contiene adaptadores LoRA, pesos fusionados ni exportaciones GGUF propias de RailMind.

El modelo candidato sobre el que se planea construir es Qwen/Qwen3.5-0.8B-Base, con licencia Apache-2.0, junto con una cuantización Q4_0 GGUF de aproximadamente 537 MiB como opción para despliegue móvil. Conviene subrayar que este checkpoint base no ha sido entrenado por el proyecto: es únicamente el punto de partida previsto para un futuro ajuste mediante QLoRA supervisado. El repositorio actual incluye el diseño arquitectónico, la política de seguridad y anti-alucinación, el esquema SQLite para hechos de estaciones, instalaciones y grafos de rutas, y los helpers de recuperación con fallo cerrado (fail-closed).

La relevancia del proyecto es más metodológica que de rendimiento: propone una arquitectura de asistencia ferroviaria que combina un modelo compacto offline con una base de datos de recuperación específica de estación, enrutamiento verificado sobre grafos interiores y herramientas de datos en vivo autorizadas. No obstante, al no existir un modelo entrenado ni resultados de evaluación, cualquier uso en producción es hoy inviable. El proyecto tampoco está afiliado ni respaldado por Indian Railways.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo candidato: Qwen3.5-0.8B-Base, transformer denso) |
| Parámetros totales | No disponible para RailMind; el candidato base tiene 0,8B |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q4_0 GGUF (candidato móvil, ~537 MiB) |
| Idiomas soportados | No disponible |
| Licencia | No disponible para RailMind; el candidato base es Apache-2.0 |
| Formato de pesos | No disponible (no hay pesos RailMind publicados; el candidato base existe en GGUF Q4_0) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado, por lo que no se puede describir una arquitectura propia de RailMind. El diseño previsto parte de Qwen3.5-0.8B-Base, un transformer denso de 0,8 mil millones de parámetros, sobre el que se aplicaría un ajuste QLoRA supervisado. El repositorio incluye un entrypoint de entrenamiento QLoRA "guarded" (con salvaguardas), pero no se ha ejecutado ningún trabajo de entrenamiento: la model card indica que no se ha lanzado ningún Hugging Face Job de pago y que la creación de un Space Gradio con cómputo devolvió un requisito de facturación/PRO.

El componente diferencial del proyecto no es el modelo, sino la capa de recuperación y verificación: un esquema SQLite para hechos de estación a nivel de campo, instalaciones y grafos de rutas, junto con helpers de recuperación fail-closed y de rutas accesibles. La política de seguridad y anti-alucinación está documentada, pero no se especifican detalles sobre volumen de tokens de entrenamiento, composición del dataset, ni si habrá RLHF o DPO. El plan de datos incluye objetivos aún no cumplidos: 2.000 registros reales lícitos de preguntas y problemas de pasajeros, al menos 50.000 ejemplos verificados de entrenamiento/validación y 2.000 preguntas de benchmark independientes. El autor advierte explícitamente de no usar el conjunto sintético previo de 2.000 preguntas del proyecto RailMind-India como si fueran preguntas reales de pasajeros.

## Capacidades

- No hay capacidades verificadas de un modelo RailMind, ya que no existe checkpoint entrenado.
- El modelo candidato Qwen3.5-0.8B-Base aportaría generación de texto y razonamiento básico, pero sus capacidades concretas no se detallan en la información disponible.
- Recuperación de hechos específicos de estación mediante base de datos SQLite (diseño, no implementación funcional publicada).
- Enrutamiento sobre grafos interiores verificados y helpers de rutas accesibles (diseño).
- Integración prevista con herramientas de datos en vivo autorizadas (no implementada).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Asistencia a pasajeros en estaciones: el diseño prevé responder consultas sobre instalaciones y servicios de una estación concreta consultando la base de datos SQLite de hechos a nivel de campo, reduciendo la dependencia de la memoria del modelo. No obstante, al no existir modelo entrenado, hoy no es desplegable.
- Orientación indoor en estaciones: el grafo de rutas verificado permitiría calcular rutas accesibles entre puntos de una estación. Es un componente de diseño, no una funcionalidad operativa.
- Consultas offline en dispositivos móviles: la elección de un GGUF Q4_0 de ~537 MiB apunta a despliegue en Android sin conexión, pero no se han realizado pruebas en Android según la model card.
- Investigación sobre anti-alucinación en dominios ferroviarios: el repositorio documenta una política de seguridad y recuperación fail-closed que puede servir como referencia metodológica para otros proyectos.
- Base para un chatbot público de asistencia ferroviaria: el plan incluye un Space Gradio, pero no se creó por requisitos de facturación.
- Evaluación comparativa de asistentes de dominio específico: el protocolo de evaluación está documentado, pero no se han publicado resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para un modelo RailMind (no existe). Para el candidato base Qwen3.5-0.8B-Base en Q4_0, el archivo GGUF ocupa ~537 MiB, por lo que cabría en GPUs de consumo con holgura, aunque no se aportan cifras de VRAM ni de latencia.
- GPU recomendadas: no disponibles.
- ¿Cabe en GPU de consumo? El tamaño del candidato base Q4_0 (~537 MiB) sugiere que sí, pero no se han realizado pruebas publicadas.
- Opciones de despliegue: no se especifican (vLLM, llama.cpp, Ollama, TGI no se mencionan en la información).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RailMind Astra India | No disponible (candidato 0,8B) | No disponible | Sin benchmarks | No disponible | Sin pesos publicados |
| Qwen3.5-0.8B-Base (candidato) | 0,8B | No disponible | No disponible | Apache-2.0 | Disponible en Hugging Face |
| Alternativas de asistencia ferroviaria | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables de asistencia ferroviaria con recuperación específica de estación.

## Limitaciones y advertencias

- El repositorio no contiene un modelo entrenado, adaptadores, pesos fusionados ni GGUF de RailMind; no es utilizable en producción.
- El proyecto no está afiliado ni respaldado por Indian Railways; cualquier uso que sugiera lo contrario sería engañoso.
- No se han completado los hitos de datos: faltan los 2.000 registros reales de pasajeros, los 50.000 ejemplos de entrenamiento/validación y las 2.000 preguntas de benchmark.
- El conjunto sintético previo de 2.000 preguntas no debe presentarse como preguntas reales de pasajeros, según advierte el propio autor.
- No hay integración con API de trenes en vivo autorizada.
- No se han realizado pruebas en Android ni exportación GGUF propia.
- La licencia del proyecto no está disponible, lo que impide evaluar restricciones de uso comercial.
- No se dispone de información sobre sesgos, riesgo de alucinación medido ni limitaciones idiomáticas del modelo candidato.
- La política anti-alucinación y de recuperación fail-closed está documentada, pero no validada empíricamente.

## Enlaces

- Modelo/código en Hugging Face: https://huggingface.co/kishan53/railmind-astra-india
- Dataset/investigación: https://huggingface.co/datasets/kishan53/railmind-astra-india-data
- Modelo candidato base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base (referenciado en la model card)
