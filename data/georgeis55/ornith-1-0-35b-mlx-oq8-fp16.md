# georgeis55/Ornith-1.0-35B-MLX-oQ8-fp16

## Resumen

Ornith-1.0-35B-MLX-oQ8-fp16 es una cuantizacion en 8 bits del modelo base ornith-ai/Ornith-1.0-35B, publicada por el usuario georgeis55. El modelo original emplea una arquitectura de tipo mezcla de expertos (MoE), segun el identificador de arquitectura `qwen3_5_moe` presente en los metadatos, y esta pensado para generacion de texto conversacional. Esta version concreta se ha construido especificamente para Apple Silicon mediante la libreria MLX y la herramienta de cuantizacion de precision mixta oQ (oMLX v0.4.4).

La relevancia de esta ficha radica en que permite ejecutar un modelo de 35B parametros nominales en equipos con memoria unificada de Apple, algo inviable en precision completa. La cuantizacion oQ8 usa grupos de 64 con 8 bits y mantiene determinadas capas sensibles en FP16, un compromiso entre tamano y fidelidad numerica. El repositorio ocupa 38,6 GB y se distribuye en formato safetensors de MLX.

El modelo se publica bajo licencia MIT y esta orientado a inferencia local en macOS con chip Apple Silicon a traves de oMLX. No se dispone de informacion sobre el proceso de entrenamiento del modelo base ni sobre sus capacidades detalladas mas alla de la generacion de texto conversacional declarada en el pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), identificador `qwen3_5_moe` |
| Parametros totales | No disponible (el recuento de parametros no esta verificado; no debe inferirse del tamano del repo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | oQ8: 8 bits con grupos de 64 y capas sensibles en FP16 (perfil de precision mixta) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors de MLX |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia de arquitecturas `qwen3_5_moe`, lo que indica un transformer con capas de mezcla de expertos. La version distribuida aqui es una cuantizacion realizada con oQ (oMLX v0.4.4), que aplica cuantizacion de precision mixta: pesos en 8 bits con tamano de grupo 64 y capas seleccionadas conservadas en FP16 por su sensibilidad numerica. Este esquema reduce el peso en memoria respecto a FP16 manteniendo mayor calidad que una cuantizacion uniforme de 8 bits.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si el modelo base empleo tecnicas de ajuste como RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas del modelo original en la informacion disponible.

## Capacidades

- Generacion de texto conversacional, segun el pipeline declarado (`text-generation`, `conversational`).
- Arquitectura MoE con identificador `qwen3_5_moe`, lo que sugiere soporte de razonamiento y generacion de codigo propios de esa familia, aunque no se detallan en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el modelo esta empaquetado en MLX y pensado para oMLX, de modo que puede ejecutarse en un Mac con memoria unificada suficiente sin depender de GPU dedicada ni de servicios en la nube.
- Prototipado de asistentes conversacionales en escritorio: al ser un modelo de generacion de texto conversacional con licencia MIT, es adecuado para integrar en aplicaciones de escritorio macOS que requieran privacidad de datos y funcionamiento offline.
- Evaluacion de modelos MoE cuantizados: util para investigadores que quieran comparar la calidad de una cuantizacion oQ8 con FP16 en tareas de generacion de texto.
- Desarrollo de pipelines de generacion de texto en entornos de investigacion: la licencia MIT permite uso academico y comercial sin restricciones de atribucion mas alla de la propia licencia.
- Pruebas de despliegue con oMLX: sirve como caso de referencia para validar el flujo de descarga (`hf download`) y carga del modelo en el runtime oMLX.
- Experimentacion con precision mixta: permite estudiar el impacto de mantener capas sensibles en FP16 frente a cuantizacion uniforme en tareas de generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 38,6 GB en disco; se requiere al menos esa cantidad de memoria unificada disponible para cargar los pesos, mas overhead del runtime.
- GPU recomendadas: exclusivamente Apple Silicon (M-series) con memoria unificada suficiente; no esta pensado para GPU NVIDIA o AMD.
- Cabe en consumer GPU: no aplica en el sentido habitual; requiere un Mac con memoria unificada de al menos ~40 GB o superior para margen de trabajo.
- Opciones de despliegue: oMLX (runtime objetivo), libreria MLX de Apple; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.0-35B-MLX-oQ8-fp16 | No disponible (MoE, 35B nominales) | No disponible | MIT | Safetensors MLX (oQ8) | Hugging Face, 10 descargas |
| ornith-ai/Ornith-1.0-35B (base) | No disponible (MoE, 35B nominales) | No disponible | No disponible | No disponible | Hugging Face |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con modelos alternativos concretos de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan sesgos del modelo base ni de la cuantizacion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo modelo generativo de texto, existe riesgo de generar contenido incorrecto.
- Limitaciones de contexto o idioma: no disponible; no se especifica la longitud de contexto ni los idiomas soportados.
- Restricciones de licencia: licencia MIT, permite uso comercial con atribucion; sin restricciones adicionales documentadas.
- Caveats para produccion: la cuantizacion oQ8 con capas sensibles en FP16 puede introducir degradacion de calidad respecto al modelo base en precision completa; el modelo esta orientado exclusivamente a Apple Silicon via MLX/oMLX, lo que limita su portabilidad a otros entornos. El recuento de parametros no esta verificado y no debe inferirse del tamano del repositorio. El numero de descargas (10) y likes (0) es muy bajo, por lo que no hay evidencia comunitaria sobre su calidad en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/georgeis55/Ornith-1.0-35B-MLX-oQ8-fp16
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.0-35B
- Herramienta oQ / oMLX: https://github.com/jundot/omlx
