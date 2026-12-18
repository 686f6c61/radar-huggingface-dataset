# kjarni-ai/Qwen2.5-0.5B-Instruct

## Resumen
Qwen2.5-0.5B-Instruct es el modelo de chat mas pequeno de la familia Qwen 2.5, desarrollado por el equipo Qwen de Alibaba y publicado en septiembre de 2024 bajo licencia Apache 2.0. Con aproximadamente 500 millones de parametros, esta disenado para ejecutarse con rapidez en CPU y para tareas de respuesta corta, clasificacion y generacion de salida estructurada, mas que para razonamiento largo.

La ficha corresponde a `kjarni-ai/Qwen2.5-0.5B-Instruct`, un rehosting de los pesos originales de `Qwen/Qwen2.5-0.5B-Instruct` (revision `7ae557604adf67be50417f59c2c2f167def9a775`) sin modificaciones en los archivos, salvo el README y un archivo GGUF 4-bit `q4_k_m` tomado de `Qwen/Qwen2.5-0.5B-Instruct-GGUF`. El objetivo del rehosting es ofrecer una via de ejecucion local mediante la libreria Kjarni, sin runtime de Python ni servicio en la nube, con bindings en Python, Rust, C#, C++ y Go.

Es relevante porque permite desplegar un modelo de chat multilingue en hardware muy modesto, incluso en CPU, con pesos de aproximadamente 1 GB en precision completa y una fraccion de eso en cuantizacion de 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen2); detalles finos no disponibles en la informacion proporcionada |
| Parametros totales | Aproximadamente 0,5 mil millones (segun la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32.768 tokens (segun la model card) |
| Tipos de cuantizacion | GGUF 4-bit `q4_k_m` incluido; pesos de precision completa en safetensors |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, vi, th, ar (13 listados en la metadata; la model card menciona "mas de 29 idiomas") |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento
El modelo pertenece a la familia Qwen2.5, basada en transformer. La informacion proporcionada no detalla el numero de capas, dimensiones, mecanismo de atencion ni si emplea atencion con ventana deslizante; estos datos deben consultarse en la model card original de Qwen. Tampoco se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La model card indica que los modelos Qwen2.5 Instruct siguen instrucciones, generan salida estructurada como JSON y leen hasta 32.768 tokens en mas de 29 idiomas. El rehosting de kjarni-ai no introduce cambios tecnicos: los archivos son identicos byte a byte a los originales de Qwen, con la excepcion del README y el GGUF 4-bit.

## Capacidades
- Generacion de texto conversacional en modo chat.
- Seguimiento de instrucciones y generacion de salida estructurada (JSON).
- Clasificacion de texto y respuestas cortas.
- Capacidades multilingues: 13 idiomas listados en metadata y mas de 29 mencionados en la model card.
- Contexto de hasta 32.768 tokens.
- Ejecucion local mediante Kjarni con bindings en Python, Rust, C#, C++ y Go, y ejecucion opcional en GPU.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso
- Clasificacion de texto en produccion: el modelo puede etiquetar tickets, correos o comentarios en lotes, ejecutandose en CPU gracias a su tamano reducido y a la cuantizacion 4-bit, con coste de infraestructura minimo.
- Generacion de JSON garantizado: la model card enlaza una guia sobre salida JSON con Pydantic y el cliente de OpenAI; el modelo es adecuado para extraer campos estructurados de texto corto.
- Asistentes de chat embebidos: integrable en aplicaciones de escritorio o moviles mediante los bindings nativos de Kjarni (C#, C++, Rust, Go, Python) sin necesidad de servidor ni runtime de Python.
- Respuestas cortas en atencion al cliente: para preguntas frecuentes y respuestas de una o dos frases, donde la latencia baja en CPU es prioritaria.
- Traduccion y tareas multilingues ligeras: con soporte declarado para 13 idiomas en metadata y mas de 29 segun la model card, puede usarse para normalizacion o traduccion de textos breves.
- Prototipado y pruebas de pipelines: util como modelo de referencia rapido en entornos de desarrollo o CI para validar prompts y formatos de salida antes de escalar a modelos mayores.
- Filtrado y moderacion basica: clasificacion de contenido en categorias predefinidas con salida estructurada, ejecutandose localmente sin enviar datos a la nube.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la model card original de Qwen para datos de entrenamiento, benchmarks y uso previsto.

## Requisitos de hardware
- VRAM estimada: aproximadamente 1 GB en precision completa (pesos de unos 1 GB segun la model card); una fraccion de eso con el GGUF 4-bit `q4_k_m`.
- GPU recomendadas: no se especifican modelos concretos; la model card indica que funciona en cualquier CPU y que se puede activar GPU con `--gpu` o `device="gpu"`.
- Cabe en GPU de consumo: si, por el tamano reducido de los pesos, aunque no se listan modelos concretos.
- Opciones de despliegue: libreria Kjarni (CLI, Python, Rust, C#, C++, Go); los formatos safetensors y GGUF son compatibles con herramientas habituales, aunque la informacion proporcionada solo documenta Kjarni.
- Latencia y throughput: no disponibles; la model card solo indica que es rapido en cualquier CPU y que la version 4-bit genera mas rapido en CPU.

## Comparativa con modelos similares
No se dispone de datos de benchmarks ni de comparativas en la informacion proporcionada. Como referencia de categoria, el modelo compite con otros modelos de chat de aproximadamente 0,5 mil millones de parametros, pero no se aportan cifras para comparar parametros, contexto, rendimiento o licencia de alternativas concretas.

## Limitaciones y advertencias
- Modelo de aproximadamente 0,5 mil millones de parametros: la propia model card lo recomienda para respuestas cortas, clasificacion y salida estructurada, no para razonamiento largo.
- Riesgo de alucinacion elevado en tareas de conocimiento factual o razonamiento complejo, propio de su escala.
- No se documenta soporte de tool calling, agentes ni vision; no debe asumirse.
- La metadata lista 13 idiomas mientras la model card menciona mas de 29; la cobertura real por idioma no esta verificada.
- Licencia Apache 2.0: permite uso comercial, pero conviene conservar el aviso de licencia y la atribucion.
- El rehosting no esta afiliado ni respaldado por Alibaba ni por el equipo Qwen; para detalles de entrenamiento y uso previsto, consultar la model card original.
- El recuento de parametros de la metadata de Hugging Face no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/kjarni-ai/Qwen2.5-0.5B-Instruct
- Modelo base original: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- GGUF original de Qwen: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF
- Web de Kjarni: https://kjarni.ai
- Guia de salida JSON estructurada: https://kjarni.ai/blog/structured-output-local-llm-pydantic/
- Repositorio de Kjarni: https://github.com/kjarni-ai/kjarni
- Releases de Kjarni: https://github.com/kjarni-ai/kjarni/releases/latest
