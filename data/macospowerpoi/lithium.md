# macospowerpoi/Lithium

## Resumen
Lithium es un modelo de generacion de texto de 4.326.350.848 parametros (aproximadamente 4,3 mil millones) desarrollado por el autor macospowerpoi para la "estudio Heliotropic" y distribuido en Hugging Face bajo licencia Apache 2.0. Se publica como un unico archivo GGUF cuantizado de 2,8 GB (`lithium-4b.gguf`) pensado para ejecutarse en un ordenador domestico, incluso en tarjetas graficas con 4 GB de VRAM, mediante llama.cpp o llama-server.

El modelo esta orientado a conversacion y asistencia practica en ruso e ingles: ayuda con codigo, terminal y estudio, y segun su model card admite explicitamente cuando no sabe algo. Su relevancia actual radica en ser una alternativa ligera y de bajo coste de inferencia para despliegues locales, con soporte nativo de llama.cpp (`--jinja`, contexto configurable), cuantizacion generada con imatrix y compatibilidad con endpoints.

La informacion publicada es escasa: no se detallan datos de entrenamiento, arquitectura interna ni resultados de benchmarks, por lo que varios campos de esta ficha se marcan como "no disponible".

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de tipo transformer para generacion de texto, sin detalle publicado) |
| Parametros totales | 4.326.350.848 (segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens en el ejemplo de lanzamiento (`-c 8192`); no se especifica el maximo entrenado |
| Tipos de cuantizacion | GGUF cuantizado (archivo de 2,8 GB, aproximadamente 4 bits); cuantizacion generada con imatrix |
| Idiomas soportados | ruso (ru) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento
No hay informacion publicada sobre la arquitectura interna mas alla de tratarse de un modelo de generacion de texto de aproximadamente 4,3 mil millones de parametros con pesos empaquetados en GGUF. El autor no detalla si la base es densa o de mezcla de expertos, ni el numero de capas, cabezas de atencion o dimension de embedding.

Tampoco se documentan el volumen de tokens de entrenamiento, la composicion del dataset, el uso de RLHF, DPO u otras tecnicas de alineacion, ni innovaciones tecnicas concretas. La unica referencia tecnica es el aviso en la model card de que la cuantizacion se ha producido con imatrix, un metodo de calibracion por importancia que reduce la perdida de calidad en cuantizaciones de 4 bits, y que el modelo se ejecuta con `llama-server -m lithium-4b.gguf --jinja -c 8192`, lo que implica soporte de plantilla de chat en formato Jinja.

## Capacidades
- Generacion de texto conversacional en ruso e ingles.
- Asistencia con codigo, uso de terminal y tareas de estudio, segun la descripcion del autor.
- Conversacion multi-turno mediante plantilla de chat compatible con `--jinja` en llama.cpp.
- Reconocimiento explicito de desconocimiento ("не знаю") como comportamiento deseado.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso
- Asistencia conversacional local en escritorio: el modelo cabe en 2,8 GB en disco y en GPUs de 4 GB, por lo que puede integrarse en un asistente de escritorio como el asistente "Дофамин" que menciona el autor, con respuestas cortas en ruso.
- Ayuda con comandos de terminal: para un usuario que necesita explicar o corregir comandos de shell en ruso, el modelo responde de forma concisa y puede desplegarse offline con llama-server.
- Soporte basico de programacion en entornos sin GPU dedicada: al ejecutarse en GGUF con llama.cpp, es viable en portatiles o equipos con 4 GB de VRAM o incluso en CPU, para autocompletado y explicacion de fragmentos de codigo.
- Apoyo al estudio en ruso: resumen de apuntes y explicaciones breves en una ventana de 8192 tokens, adecuada para documentos cortos, mediante un endpoint compatible con llama.cpp.
- Chatbot ligero embebido en aplicaciones web o moviles: el peso reducido y la licencia Apache 2.0 permiten empaquetarlo en aplicaciones que requieren inferencia local sin servidor externo.
- Filtrado y clasificacion conversacional sencilla en ingles o ruso: generacion de respuestas breves para tareas de triaje o FAQs dentro de un pipeline que invoque llama.cpp como backend.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: aproximadamente 3 GB para el archivo GGUF de 2,8 GB en cuantizacion de ~4 bits, mas overhead de contexto (crece con `-c 8192`).
- Segun el propio autor, cabe en una GPU de 4 GB de VRAM.
- GPU recomendadas: no se publican recomendaciones especificas; el requisito minimo indicado es una tarjeta con 4 GB. No hay datos para A100, H100 o RTX 4090.
- Cabe en GPU de consumo con al menos 4 GB de VRAM; opcion viable tambien en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-server -m lithium-4b.gguf --jinja -c 8192`), cualquier runtime compatible con GGUF, y endpoints compatibles.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No se dispone de datos comparativos publicados en la informacion proporcionada. El modelo se posiciona en la categoria de modelos conversacionales de ~4B cuantizados en GGUF para hardware de gama baja, pero no hay cifras de rendimiento para comparar con alternativas concretas.

| Modelo | Parametros | Contexto | Licencia | Formato | Benchmarks |
|---|---|---|---|---|---|
| Lithium | 4.326.350.848 | 8192 (configurado) | Apache 2.0 | GGUF | no disponible |
| Alternativas ~4B con soporte de ruso | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- El autor advierte de que el modelo es pequeno y puede equivocarse, especialmente en nombres propios, fechas y codigo complejo; recomienda verificar lo importante.
- Riesgo de alucinacion no cuantificado por falta de benchmarks.
- Idiomas limitados a ruso e ingles segun los metadatos; no se declara soporte de castellano ni otros idiomas.
- No hay informacion sobre sesgos, datos de entrenamiento ni alineacion, lo que dificulta evaluar riesgo en produccion.
- Contexto configurado en 8192 tokens en el ejemplo; no se conoce el maximo entrenado.
- Licencia Apache 2.0: permite uso comercial con atribucion y cumplimiento de las condiciones de la licencia, pero el autor remite a los archivos `LICENSE` y `NOTICE` para detalles de origen y licencias; conviene revisarlos antes de un uso comercial.
- Repositorio con algunas descargas (571) y 0 likes en el momento de la consulta: ecosistema pequeno, sin soporte comunitario garantizado.

## Enlaces
- Hugging Face: https://huggingface.co/macospowerpoi/Lithium
- Asistente que usa el modelo (Dофамин): https://mark48729756.github.io/dofamin/
- Repositorio llama.cpp (runtime indicado): https://github.com/ggerganov/llama.cpp
