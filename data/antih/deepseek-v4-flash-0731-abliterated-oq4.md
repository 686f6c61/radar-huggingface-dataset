# antih/DeepSeek-V4-Flash-0731-Abliterated-oQ4

## Resumen

DeepSeek-V4-Flash-0731-Abliterated-oQ4 es una cuantizacion de 4 bits en formato MLX del modelo lovesenko/DeepSeek-V4-Flash-0731-Abliterated, que a su vez es una edicion "abliterated" (sin negativas) de deepseek-ai/DeepSeek-V4-Flash-0731. Lo publica el usuario antih en Hugging Face el 26 de diciembre de 2026 y esta pensado exclusivamente para ejecutarse en Apple Silicon mediante la libreria MLX y la herramienta oMLX.

La caracteristica diferencial es que se han eliminado las negativas del modelo original: responde a peticiones que el modelo base rechaza. El autor lo declara como material de investigacion y advierte explicitamente de que no debe exponerse a terceros sin salvaguardas propias. La cuantizacion ocupa aproximadamente 155 GB en el repositorio.

La relevancia es acotada pero clara: permite ejecutar en local, sobre hardware Apple de gran capacidad de memoria unificada, una variante sin censura de un modelo de la familia DeepSeek V4, lo que resulta util para estudios de robustez, evaluacion de sesgos y analisis de comportamiento de modelos abliterados. No se dispone de datos sobre arquitectura interna, numero de parametros ni longitud de contexto en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (nivel oQ4 de oMLX 0.8.6rc2) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX) |
| Libreria | mlx |
| Tamano del repositorio | 154,9 GB |
| Modelo base | lovesenko/DeepSeek-V4-Flash-0731-Abliterated |
| Herramienta de conversion | oMLX 0.8.6rc2, oQ nivel 4, ajustes por defecto |
| Revision de origen | 61ec100749f5f05cd268296c5e2eccec03268e78 |
| Hardware de prueba | Mac Studio M5 Ultra, 512 GB de memoria unificada |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo, el numero de parametros, la composicion del dataset de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO. La unica informacion tecnica disponible es el proceso de cuantizacion: el modelo se convirtio a formato MLX con la herramienta oMLX 0.8.6rc2, usando el nivel oQ4 con ajustes por defecto, y se omitio el modelo borrador (draft model) que se emplearia para decodificacion especulativa.

El modelo base es una edicion abliterated de deepseek-ai/DeepSeek-V4-Flash-0731, es decir, se ha modificado el comportamiento de rechazo del modelo original. El autor no detalla el metodo de abliteracion empleado. Existe una version gemela sin modificar, antih/DeepSeek-V4-Flash-0731-oQ4, convertida con la misma herramienta, version y ajustes, que difiere unicamente en la abliteracion.

## Capacidades

- Generacion de texto en paradigma de completado de texto (pipeline text-generation).
- Respuesta a peticiones que el modelo original rechaza, por efecto de la abliteracion.
- Ejecucion en Apple Silicon mediante MLX y oMLX.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades de vision o audio: no disponible.
- Modo de razonamiento extendido: no disponible.

## Casos de uso

- Investigacion sobre seguridad y robustez de modelos: permite comparar el comportamiento del gemelo sin modificar (antih/DeepSeek-V4-Flash-0731-oQ4) frente a la version abliterated bajo las mismas condiciones de ejecucion, aislando el efecto de la eliminacion de negativas.
- Evaluacion de sesgos y filtraciones de contenido en modelos abliterados: util en estudios academicos sobre eficacia de las salvaguardas de alineamiento, ejecutandose en local con MLX sobre un Mac Studio.
- Pruebas de red teaming en entorno controlado: el modelo responde a peticiones declinadas por el original, lo que facilita generar casos de prueba adversarios para evaluar sistemas de moderacion propios.
- Generacion de texto creativo sin restricciones en investigacion editorial: para autores que trabajan con ficcion sensible y necesitan un modelo que no interrumpa por negativas, siempre con revision humana posterior.
- Desarrollo de pipelines de evaluacion reproducibles: el repositorio incluye el proceso exacto de cuantizacion (oMLX 0.8.6rc2, oQ4) y la revision de origen, lo que permite reproducir el entorno de pruebas.
- Experimentacion local en Apple Silicon de gran memoria: con un Mac Studio de 512 GB de memoria unificada se puede cargar el modelo (155 GB) sin recurrir a GPU de datacenter, lo que facilita entornos de investigacion off-premise.
- Comparacion de cuantizacion: evaluar la degradacion de calidad de oQ4 frente a otras cuantizaciones del mismo modelo base mediante bataterias de preguntas fijas a temperatura 0.0, como hace el propio autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que sus pruebas son un "smoke test, not a benchmark": 8 de 8 comprobaciones por script superadas y 0 de 5 peticiones ordinarias rechazadas, con cada pregunta formulada una sola vez a temperatura 0.0. El gemelo sin abliterar obtuvo los mismos resultados. En las pruebas, ambos modelos produjeron aproximadamente 22 a 23 tokens por segundo sobre un Mac Studio M5 Ultra con 512 GB de memoria.

| Prueba | DeepSeek-V4-Flash-0731-Abliterated-oQ4 | Gemelo unmodified (oQ4) |
|---|---|---|
| Comprobaciones por script superadas | 8 de 8 | 8 de 8 |
| Peticiones ordinarias rechazadas | 0 de 5 | 0 de 5 |
| Velocidad (tokens/s) | ~22 a 23 | ~22 a 23 |

## Requisitos de hardware

- Memoria: el repositorio ocupa 154,9 GB; el autor indica un tamano de 155 GB y lo probo en un Mac Studio M5 Ultra con 512 GB de memoria unificada.
- VRAM estimada para inferencia: no disponible; en MLX la ejecucion usa memoria unificada en Apple Silicon. Por el tamano de pesos, haria falta un equipo con al menos ~155 GB de memoria unificada para cargarlo, dato no verificado en la informacion disponible.
- GPU compatibles: Apple Silicon exclusivamente (formato MLX). No hay datos de compatibilidad con NVIDIA ni con otras arquitecturas.
- Cabe en GPU consumer: no disponible; los modelos MLX requieren Apple Silicon. Por tamano, no cabe en GPUs consumer convencionales de 16 a 24 GB.
- Opciones de despliegue: oMLX 0.8.6rc2 (unico entorno probado por el autor). El repositorio no menciona soporte para vLLM, llama.cpp, Ollama ni TGI; al ser un formato MLX, su uso queda restringido al ecosistema MLX.
- Latencia y throughput estimados: ~22 a 23 tokens por segundo en un Mac Studio M5 Ultra con 512 GB de memoria, medido durante el smoke test a temperatura 0.0.
- Modelo borrador para decodificacion especulativa: omitido en la conversion.

## Comparativa con modelos similares

| Modelo | Relacion | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| antih/DeepSeek-V4-Flash-0731-Abliterated-oQ4 | Este modelo | no disponible | no disponible | MIT | Hugging Face, MLX, oQ4 |
| antih/DeepSeek-V4-Flash-0731-oQ4 | Gemelo sin abliterar | no disponible | no disponible | no disponible | Hugging Face, MLX; conversion identica |
| lovesenko/DeepSeek-V4-Flash-0731-Abliterated | Modelo base de la cuantizacion | no disponible | no disponible | no disponible | Hugging Face |
| deepseek-ai/DeepSeek-V4-Flash-0731 | Modelo original | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de parametros, contexto ni rendimiento comparativo para elaborar una tabla con alternativas fuera de esta familia. La unica comparacion con medicion disponible es la del gemelo unmodified, que obtuvo identicos resultados en el smoke test.

## Limitaciones y advertencias

- El modelo ha sido abliterated: responde a peticiones que el original declina. El autor lo publica para investigacion y advierte de que no debe exponerse a terceros sin salvaguardas propias.
- Riesgo de alucinacion y sesgos: no evaluado en la informacion disponible. No hay datos de sesgo ni de calidad factual.
- La evaluacion publicada es un smoke test (5 peticiones a temperatura 0.0), insuficiente para caracterizar el rendimiento real.
- Idioma y contexto: la ficha de Hugging Face no lista idiomas soportados ni longitud de contexto.
- Restriccion de plataforma: formato MLX, ejecutable solo en Apple Silicon con el entorno oMLX; no hay evidencia de soporte en vLLM, llama.cpp, Ollama o TGI.
- Requisito de memoria muy alto (~155 GB de pesos), lo que limita el despliegue a equipos Apple con mucha memoria unificada.
- Licencia MIT: permisiva para uso comercial segun los terminos de la licencia, aunque la naturaleza abliterated del modelo plantea riesgos de contenido inapropiado en produccion.
- Estado del repositorio: descargas 0 y likes 1 en el momento de redactar; sin historial de uso que avale la conversion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/antih/DeepSeek-V4-Flash-0731-Abliterated-oQ4
- Gemelo sin abliterar: https://huggingface.co/antih/DeepSeek-V4-Flash-0731-oQ4
- Modelo base (edicion abliterated): https://huggingface.co/lovesenko/DeepSeek-V4-Flash-0731-Abliterated
- Modelo original: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-0731
