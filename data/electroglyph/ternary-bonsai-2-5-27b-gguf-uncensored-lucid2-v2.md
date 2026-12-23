# electroglyph/Ternary-Bonsai-2.5-27B-GGUF-uncensored-lucid2-v2

## Resumen

Ternary-Bonsai-2.5-27B-GGUF-uncensored-lucid2-v2 es un repositorio de pesos cuantizados en formato GGUF publicado por el usuario electroglyph en Hugging Face. El nombre indica que se trata de una variante del modelo Bonsai 2.5 de 27.000 millones de parametros, cuantizada en ternario (probablemente con esquema de pesos de tres niveles) y con una ajuste adicional etiquetado como "uncensored" y "lucid2-v2", lo que sugiere una modificacion orientada a reducir rechazos de contenido y a ajustar el estilo de respuesta.

La informacion disponible en Hugging Face es minima: el repositorio no declara pipeline, licencia ni idiomas soportados, y no incluye model card con detalles de arquitectura, entrenamiento o benchmarks. El unico dato verificable es la existencia del repositorio, su formato GGUF y su fecha de creacion en diciembre de 2026.

Su relevancia actual es limitada pero no nula: los modelos cuantizados en ternario permiten ejecutar modelos de 27B en hardware de consumo con un consumo de memoria muy reducido, y las variantes "uncensored" son demandadas en comunidades de inferencia local. Sin embargo, la ausencia de documentacion tecnica obliga a tratar cualquier afirmacion sobre su rendimiento como no verificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere un transformer de 27B, sin confirmar) |
| Parametros totales | 27B (segun el nombre del repositorio; no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ternario (segun el nombre) y formato GGUF |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura en la model card del repositorio. El nombre del modelo indica "Ternary-Bonsai-2.5-27B", lo que sugiere una cuantizacion ternaria de un modelo base denominado Bonsai 2.5 de 27B, pero no hay confirmacion de si la cuantizacion ternaria se aplica en post-entrenamiento o durante el entrenamiento, ni de si la arquitectura es un transformer denso o un MoE.

Tampoco hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado. Las etiquetas "uncensored" y "lucid2-v2" sugieren un ajuste adicional para reducir filtros de seguridad y mejorar la coherencia, pero no se documenta el metodo ni los datos utilizados.

## Capacidades

- Generacion de texto: capacidad basica esperada de un modelo de 27B, no verificada.
- Razonamiento y matematicas: no disponible.
- Generacion de codigo: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Comportamiento "uncensored": el nombre indica que se ha reducido el filtrado de contenido, pero no hay documentacion sobre el alcance de esa modificacion.

## Casos de uso

- Inferencia local en hardware de consumo: el formato GGUF y la cuantizacion ternaria permiten, en principio, ejecutar un modelo de 27B en GPU con poca VRAM o en CPU, lo que lo hace adecuado para entornos sin acceso a clusters. La viabilidad real depende de que el archivo GGUF sea valido y de que el esquema ternario este soportado por el runtime.
- Experimentacion con cuantizacion ternaria: util para investigadores que quieran evaluar la degradacion de calidad de un modelo de 27B al pasar a pesos de tres niveles, siempre que se disponga de una evaluacion propia.
- Prototipado de asistentes sin restricciones: la etiqueta "uncensored" apunta a usos donde se requiere menor tasa de rechazos, como generacion creativa o analisis de contenido sensible, con las advertencias legales y eticas correspondientes.
- Integracion en pipelines con llama.cpp u Ollama: al ser GGUF, puede cargarse en runtimes habituales de inferencia local, aunque la compatibilidad con la cuantizacion ternaria debe verificarse.
- Evaluacion comparativa de variantes "lucid": util para comparar el estilo de respuesta frente a otras versiones del mismo modelo base.
- Docencia y demostraciones de cuantizacion: ejemplo practico de como se distribuye un modelo grande en formatos de baja precision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. Con cuantizacion ternaria, un modelo de 27B podria ocupar del orden de 10-15 GB, pero no hay confirmacion del esquema exacto ni de si incluye pesos de escala adicionales.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: plausible en tarjetas con 16-24 GB de VRAM si la cuantizacion ternaria es efectiva, pero no verificado.
- Opciones de despliegue: llama.cpp, Ollama y otros runtimes compatibles con GGUF, sujeto a que soporten el formato ternario.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables ni resultados que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Ausencia total de model card: no hay informacion sobre arquitectura, entrenamiento, licencia ni idiomas, lo que impide evaluar su idoneidad para produccion.
- Licencia no declarada: no se puede determinar si el uso comercial esta permitido; debe consultarse con el autor antes de cualquier despliegue.
- Riesgo de alucinacion: no evaluado; sin benchmarks ni documentacion, no hay garantia de calidad.
- La etiqueta "uncensored" implica un filtrado de seguridad reducido, con los riesgos legales y eticos asociados en aplicaciones publicas.
- La cuantizacion ternaria puede degradar la calidad respecto al modelo original; no hay datos que cuantifiquen esa perdida.
- Repositorio con 0 descargas y 1 like: no hay evidencia de uso comunitario ni de validacion por terceros.
- Compatibilidad del formato GGUF ternario con runtimes estandar no confirmada; puede requerir versiones especificas o parches.
- Fecha de creacion en diciembre de 2026: verificar que el repositorio y los archivos sean autenticos y no una publicacion de prueba.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/electroglyph/Ternary-Bonsai-2.5-27B-GGUF-uncensored-lucid2-v2
