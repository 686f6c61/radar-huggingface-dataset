# Deemug/kakugo-3B-hat-GGUF

## Resumen

Kakugo 3B Haitian Creole (GGUF) es la conversión a formato GGUF, en cuantización Q4_K_M (2,1 GB), del modelo `ptrdvn/kakugo-3B-hat` de Peter Devine, un ajuste fino de `ibm-granite/granite-4.0-micro` orientado al criollo haitiano (códigos `ht`/`hat`). El modelo original está pensado para lenguas de bajos recursos, un nicho donde la mayoría de los LLM comerciales tienen un rendimiento muy limitado.

Con 3.402.836.480 parámetros (aproximadamente 3,4 mil millones), el modelo se distribuye bajo licencia Apache-2.0 y está empaquetado para su uso con llama.cpp, lo que permite ejecutarlo en hardware modesto. La conversión fue realizada con llama.cpp b13559 (`convert_hf_to_gguf.py` y `llama-quantize Q4_K_M`) y está asociada al artículo arXiv 2601.14051.

Su relevancia radica en cubrir una lengua con escasa representación en modelos abiertos, ofreciendo una alternativa ligera y desplegable en dispositivos para aplicaciones conversacionales en criollo haitiano. El autor indica que fue creado para la aplicación móvil Scorpion, aunque funciona en cualquier programa compatible con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: ibm-granite/granite-4.0-micro) |
| Parametros totales | 3.402.836.480 (~3,4 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | criollo haitiano (ht, hat) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo más allá de que deriva de `ibm-granite/granite-4.0-micro`, un modelo de IBM de la familia Granite 4.0. No se especifican en la model card el número de capas, la dimensión de atención ni si emplea mecanismos híbridos o de atención lineal.

Tampoco se documentan en la información proporcionada el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. El ajuste fino fue realizado por Peter Devine para criollo haitiano, y el artículo asociado (arXiv 2601.14051) es la referencia técnica principal. La conversión a GGUF se hizo con llama.cpp b13559, y el autor recomienda usar un `repetition penalty` de 1,05 durante la inferencia.

## Capacidades

- Generación de texto conversacional en criollo haitiano.
- Pipeline declarado: `text-generation`.
- Etiqueta `conversational`, lo que indica soporte para diálogo multi-turno.
- Compatible con endpoints (tag `endpoints_compatible`) y con llama.cpp.
- Capacidades de razonamiento, código, matemáticas, visión o tool calling: no disponibles en la información proporcionada.
- Capacidades multilingües: limitadas al criollo haitiano según los metadatos; no se documenta soporte de otros idiomas.

## Casos de uso

- Asistente conversacional en criollo haitiano para aplicaciones móviles: el modelo fue creado para la app Scorpion y puede integrarse en apps Android/iOS mediante llama.cpp, ofreciendo respuestas en la lengua del usuario con un tamaño de 2,1 GB que cabe en dispositivos de gama media.
- Atención al ciudadano y servicios públicos en Haití: útil para chatbots que respondan consultas administrativas o sanitarias en criollo haitiano, donde los modelos generalistas tienen un rendimiento bajo.
- Traducción y asistencia lingüística: como generador en criollo haitiano puede apoyar tareas de redacción, resumen o reformulación de textos en esa lengua, combinado con un modelo traductor en un pipeline.
- Educación y alfabetización digital: generación de material didáctico o respuestas a preguntas frecuentes en criollo haitiano para plataformas educativas con recursos limitados.
- Despliegue en entornos sin conexión: al ser un GGUF Q4_K_M de 2,1 GB, puede ejecutarse en portátiles o equipos sin GPU mediante llama.cpp, útil en zonas con conectividad intermitente.
- Investigación en lenguas de bajos recursos: punto de partida para experimentos de ajuste fino, evaluación o comparación de modelos en criollo haitiano, con licencia Apache-2.0 permisiva para derivados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa 2,1 GB; se recomienda al menos 3-4 GB de VRAM o RAM para cargar el modelo con margen para el contexto.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060); también funciona en CPU.
- Cabe en GPU de consumo: sí, en la mayoría de GPU consumer con 4 GB o más de VRAM.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y cualquier runtime compatible con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la información proporcionada. Como referencia estructural, el modelo deriva de `ibm-granite/granite-4.0-micro` (IBM, familia Granite 4.0), pero no se han facilitado cifras comparativas de parámetros, contexto, rendimiento ni licencia de ese modelo base en esta ficha.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al ser un ajuste fino sobre un modelo base entrenado con datos mayoritariamente en inglés, pueden persistir sesgos heredados.
- Riesgo de alucinación: no evaluado en la información proporcionada; se recomienda validar las salidas en aplicaciones sensibles.
- Limitaciones de contexto o idioma: el soporte se declara únicamente para criollo haitiano (`ht`, `hat`); la longitud de contexto no está especificada.
- Restricciones de licencia: Apache-2.0, permisiva para uso comercial y derivados, con las obligaciones habituales de atribución y aviso de licencia.
- Caveats para producción: el autor recomienda `repetition penalty` de 1,05; la model card no documenta evaluación de calidad ni benchmarks, por lo que conviene realizar pruebas propias antes de desplegar. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una conversión reciente y poco validada por la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Deemug/kakugo-3B-hat-GGUF
- Modelo base original: https://huggingface.co/ptrdvn/kakugo-3B-hat
- Modelo Granite 4.0 micro (base del ajuste): https://huggingface.co/ibm-granite/granite-4.0-micro
- Artículo: https://arxiv.org/abs/2601.14051
