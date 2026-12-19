# mlx-community/Nemotron-SEA-LION-v5-E4B-4bit

## Resumen

Nemotron-SEA-LION-v5-E4B-4bit es una cuantizacion de 4 bits en formato MLX del modelo aisingapore/Nemotron-SEA-LION-v5-E4B, desarrollado por AI Singapore y adaptado para Apple Silicon por la comunidad mlx-community. El modelo resuelve el problema de ejecutar un LLM multilingue orientado al sudeste asiatico en hardware de consumo con memoria unificada limitada, reduciendo el peso en disco a aproximadamente 3,91 GB en safetensors.

El modelo base emplea la arquitectura Gemma4 con 8.000 millones de parametros totales y 4.000 millones efectivos (configuracion MoE), con una ventana de contexto de 64.000 tokens. La cuantizacion es afina de 4 bits con group_size=64, generada con mlx-lm, e incluye ficheros de verificacion (checksums.sha256 y mlx_smoke_test.txt).

Su relevancia actual radica en que cubre nueve idiomas (ingles, chino, birmano, indonesio, filipino, malayo, tamil, tailandes y vietnamita) bajo licencia MIT, lo que permite uso comercial sin restricciones y despliegue local en Mac con chip M1-M4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4 (MoE) |
| Parametros totales | 8.000 millones (8B) |
| Parametros activos | 4.000 millones (4B efectivos) |
| Longitud de contexto | 64.000 tokens (64K) |
| Tipos de cuantizacion | 4-bit afina MLX, group_size=64 |
| Idiomas soportados | en, zh, my, id, fil, ms, ta, th, vi |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Gemma4 en configuracion Mixture of Experts: 8.000 millones de parametros totales con 4.000 millones activos por token. La cuantizacion de 4 bits afina con group_size=64 reduce el peso a 3,91 GB en disco, manteniendo la estructura MoE del modelo original.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card del repositorio solo indica que la conversion se realizo con mlx-lm y que se incluyen ficheros de verificacion (checksums.sha256 y mlx_smoke_test.txt) para validar la integridad de los pesos.

## Capacidades

- Generacion de texto conversacional en nueve idiomas, con enfasis en lenguas del sudeste asiatico (indonesio, malayo, filipino, tailandes, vietnamita, birmano, tamil) ademas de ingles y chino.
- Modo de razonamiento: la salida de la prueba de humo muestra el uso de etiquetas think para el razonamiento interno antes de la respuesta final.
- Contexto largo de 64.000 tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Capacidad de seguir instrucciones con restricciones de formato y concision (demostrado en la prueba de humo con una peticion en indonesio).
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling, agentes, vision ni audio.

## Casos de uso

- Atencion al cliente en indonesio y malayo: el modelo gestiona conversaciones multi-turno con hasta 64.000 tokens de contexto, suficiente para mantener el historial de una sesion completa e incorporar documentacion de producto en el prompt.
- Generacion de contenido local para pymes del sudeste asiatico: la prueba de humo demuestra respuestas concisas y practicas en indonesio (por ejemplo, consejos de gestion de flujo de caja para UMKM), lo que encaja en asistentes de negocio para mercados locales.
- Traduccion y localizacion entre los nueve idiomas soportados: util para equipos que necesitan versiones en indonesio, malayo, tailandes o vietnamita de material en ingles o chino, con la ventaja de ejecutarse en local sin enviar datos a la nube.
- Prototipado en Mac con Apple Silicon: al ocupar 3,91 GB en disco y unos 4,2 GB de memoria pico segun la prueba de humo, permite desarrollar y probar aplicaciones de LLM en portatiles M1-M4 sin GPU dedicada.
- Procesamiento de documentos largos en contexto de 64K: resumen, extraccion de datos y preguntas y respuestas sobre informes extensos en cualquiera de los idiomas soportados.
- Educacion y asistencia en lengua materna: el soporte de tamil, birmano y filipino lo hace adecuado para tutoria o asistencia en comunidades donde los modelos occidentales tienen cobertura limitada.
- Investigacion sobre cuantizacion MLX: el repositorio incluye checksums y un registro de prueba de humo, lo que facilita reproducir y validar experimentos de cuantizacion de 4 bits en arquitecturas MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento proporcionados son de la prueba de humo en el host de conversion: 39 tokens de prompt a 0,497 tokens por segundo y 96 tokens generados a 11,560 tokens por segundo, con un pico de memoria de 4,238 GB. Estas cifras corresponden al host Linux de conversion y no son representativas de Apple Silicon.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 3,91 GB en disco y 4,238 GB de pico de memoria segun la prueba de humo del repositorio.
- GPU recomendadas: chips Apple Silicon M1-M4 con memoria unificada; el formato MLX no esta pensado para GPU NVIDIA.
- Cabe en hardware de consumo: si, en Mac con Apple Silicon y al menos 8 GB de memoria unificada (con margen para el sistema operativo).
- Opciones de despliegue: mlx-lm (libreria oficial del formato), con comandos como mlx_lm.generate. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ya que los pesos estan en formato MLX.
- Latencia y throughput: la prueba de humo reporta 11,560 tokens por segundo en generacion sobre el host de conversion; no hay datos medidos en Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Nemotron-SEA-LION-v5-E4B-4bit | 8B totales / 4B activos | 64K | 9 (SEA + en, zh) | MIT | MLX 4-bit |
| aisingapore/Nemotron-SEA-LION-v5-E4B | 8B totales / 4B activos | 64K | 9 (SEA + en, zh) | MIT | safetensors (sin cuantizar) |
| Otros modelos SEA de 7-8B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa mas relevante es con el modelo base sin cuantizar: misma arquitectura, mismo contexto y misma licencia, pero con mayor huella de memoria. No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion: no se documentan evaluaciones de fidelidad; como cualquier LLM de 4B activos, puede generar informacion incorrecta con apariencia de certeza.
- La cuantizacion de 4 bits introduce perdida de precision respecto al modelo base; no se proporcionan metricas de degradacion.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Cobertura idiomatica desigual: el modelo declara nueve idiomas, pero no se especifica el nivel de calidad por idioma; los idiomas con menos datos de entrenamiento (birmano, tamil) probablemente rindan peor.
- Restricciones de licencia: MIT permite uso comercial, modificacion y redistribucion con atribucion; no hay restricciones documentadas adicionales.
- Caveat de produccion: el formato MLX solo es compatible con Apple Silicon; para despliegue en servidores con GPU NVIDIA o en la nube habria que usar el modelo base en safetensors.
- El repositorio de cuantizacion tiene 0 descargas y 0 likes en el momento de la consulta, y la model card menciona un autor de conversion distinto (ridloabelian) al de la organizacion publicadora (mlx-community); conviene verificar la procedencia antes de usarlo en produccion.
- La fecha de creacion del repositorio (2026-12-18) es posterior a la fecha actual, lo que sugiere que los metadatos pueden no ser fiables.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlx-community/Nemotron-SEA-LION-v5-E4B-4bit
- Modelo base: https://huggingface.co/aisingapore/Nemotron-SEA-LION-v5-E4B
- Perfil del autor de la conversion: https://huggingface.co/ridloabelian
- Coleccion de cuantizaciones SEA/indonesio: https://huggingface.co/collections/ridloabelian/local-llm-and-edge-quantization
