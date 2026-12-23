# ashyface/Qwen4-35B-A3B-Unbound-HT4

## Resumen

Qwen4-35B-A3B-Unbound-HT4 es una conversión cuantizada en formato HGN HT4 del checkpoint BF16 Qwen4-35B-A3B-Unbound v2.0, publicado por el usuario ashyface y derivado del modelo base Qwen4-35B-A3B de Qwen. Se trata de un modelo de mezcla de expertos (MoE) con aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos por token, lo que permite inferencia con un coste computacional cercano al de un modelo de 3B pese a su tamaño total.

El interés de esta ficha radica en que no es un GGUF, EXL3 ni un checkpoint de Transformers en SafeTensors, sino un contenedor nativo HGN pensado para el motor de Halogen sobre AMD Strix Halo (gfx1151). El perfil `ht4` aplica la codificación HT4 `pk16` de Qwen4 a todos los expertos enrutados del tronco, aunque HT4 describe únicamente la codificación de los expertos y no implica que todos los tensores y archivos auxiliares sean de 4 bits.

La conversión se realizó con la herramienta bf16-to-hgn-ht4 de johnlockejrr a partir del checkpoint Unbound de nokeep labs, no de Qwen stock. El modelo se publica bajo licencia Apache 2.0 y no incluye resultados de evaluación, calidad ni velocidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en Qwen4-35B-A3B |
| Parametros totales | ~35B |
| Parametros activos | ~3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | HGN HT4 con codificacion `pk16` en expertos enrutados del tronco |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | HGN nativo (`qwen4-35b-a3b-ht4`), no GGUF, EXL3 ni SafeTensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen4-35B-A3B: un tronco transformer con expertos enrutados, de aproximadamente 35B parámetros totales y 3B activos por token. La conversión HT4 se limita a recodificar los expertos enrutados del tronco con el perfil `pk16` de Qwen4; el resto de tensores y archivos auxiliares pueden no estar en 4 bits, por lo que el perfil HT4 no debe interpretarse como una cuantización uniforme de todo el checkpoint.

No se dispone de datos sobre el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) ni sobre innovaciones técnicas específicas como decodificación especulativa o atención lineal. El checkpoint Unbound de nokeep labs es un ajuste sobre Qwen4-35B-A3B cuyo comportamiento puede diferir del Qwen stock ante peticiones sensibles. La decodificación especulativa y la visión dependen de los archivos auxiliares disponibles para esta conversión y de la versión del runtime, y no se garantiza que los sidecars del paquete stock sean intercambiables.

## Capacidades

- Generación de texto en formato de checkpoint para inferencia con el motor de Halogen.
- Razonamiento y generación de código heredados del modelo base Qwen4-35B-A3B, sin resultados publicados para esta conversión.
- Soporte de tool calling y function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no disponibles.
- Visión: posible únicamente si los archivos auxiliares de la conversión y la versión del runtime la habilitan; no garantizada.
- Decodificación especulativa: depende de los sidecars disponibles y del runtime; no garantizada.
- Modo de razonamiento con etiquetas think: no documentado para esta conversión.

## Casos de uso

- Inferencia local en AMD Strix Halo: el checkpoint está pensado para el motor de Halogen sobre gfx1151, de modo que puede desplegarse en equipos con esa APU apuntando `HALOGEN_CHECKPOINT` al archivo `.hgn` convertido.
- Servicio de generación de texto con coste de 3B activos: al ser un MoE de 35B totales y 3B activos, permite servir un modelo de mayor capacidad con un coste por token cercano al de un modelo pequeño, siempre que el runtime soporte el formato HGN.
- Evaluación comparativa de cuantizaciones HT4: útil para medir el impacto del perfil `pk16` frente al checkpoint BF16 de origen en tareas internas, dado que no hay benchmarks publicados para esta conversión.
- Integración en pipelines de texto con control de aplicación: al advertir el autor que Unbound puede responder de forma distinta a Qwen stock ante peticiones sensibles, conviene envolverlo con filtros y controles a nivel de aplicación antes de exponerlo a usuarios o conectar herramientas externas.
- Prototipado de asistentes conversacionales: el modelo puede emplearse como backend de chat multi-turno, aunque la longitud de contexto no está documentada y debe verificarse en el runtime.
- Redistribución de paquetes derivados: al ser Apache 2.0, puede integrarse en distribuciones propias conservando las licencias y archivos `NOTICE` de los proyectos upstream (Qwen, nokeep labs y el conversor).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no reporta resultados de inferencia, calidad ni velocidad para esta conversión, y que los benchmarks del modelo BF16 upstream o de otro paquete HT4 no son mediciones de este checkpoint.

## Requisitos de hardware

- VRAM estimada: no disponible; depende del perfil HT4 y de los tensores no cuantizados a 4 bits del paquete.
- GPU recomendadas: el destino declarado es AMD Strix Halo (`gfx1151`) con el motor de Halogen; no se documentan otras GPU.
- Compatibilidad con GPU de consumo: no disponible; el formato HGN nativo no es compatible con llama.cpp, Ollama ni vLLM en su estado actual.
- Opciones de despliegue: motor de Halogen (halogen-flash-server) con el archivo `.hgn` y los archivos de tokenizer y tabla de búsqueda en la disposición esperada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ashyface/Qwen4-35B-A3B-Unbound-HT4 | ~35B totales, ~3B activos | no disponible | HGN HT4 | Apache 2.0 | Hugging Face, runtime Halogen |
| nokeepai/Qwen4-35B-A3B-Unbound | ~35B totales, ~3B activos | no disponible | BF16 (checkpoint upstream) | no disponible en la información | Hugging Face |
| Qwen/Qwen4-35B-A3B | ~35B totales, ~3B activos | no disponible | checkpoint Qwen stock | no disponible en la información | Hugging Face |

No se dispone de datos de rendimiento para ninguno de los tres modelos en la información proporcionada, por lo que la comparativa se limita a parámetros, formato y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el modelo hereda los del base Qwen4-35B-A3B y del ajuste Unbound.
- Riesgo de alucinación: no evaluado para esta conversión; no hay mediciones de calidad.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben conservarse las licencias y archivos `NOTICE` de Qwen, nokeep labs y el conversor al redistribuir.
- Compatibilidad restringida: el formato HGN nativo solo funciona con el motor de Halogen sobre AMD Strix Halo; no es un GGUF, EXL3 ni SafeTensors de Transformers.
- Sidecars no intercambiables: no debe asumirse que los archivos auxiliares del paquete stock sirvan para esta conversión; visión y decodificación especulativa dependen de los archivos disponibles y de la versión del runtime.
- Comportamiento ante peticiones sensibles: Unbound puede responder de forma distinta a Qwen stock; se recomienda aplicar controles a nivel de aplicación antes de servir el modelo a usuarios o conectar herramientas externas.
- Perfil HT4 no uniforme: HT4 describe la codificación de los expertos enrutados, no de todos los tensores ni archivos auxiliares.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ashyface/Qwen4-35B-A3B-Unbound-HT4
- Checkpoint base Unbound: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Conversor bf16-to-hgn-ht4: https://github.com/johnlockejrr/bf16-to-hgn-ht4
- Guía del motor Halogen para Qwen4-35B-A3B: https://github.com/peonist-ai/halogen-flash-server/blob/main/docs/qwen4-35b-a3b.md
