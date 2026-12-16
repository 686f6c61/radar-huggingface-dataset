# GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q4_K_M

## Resumen

LFM3-1.7B-Uncensored-GGUF-Q4_K_M es una cuantizacion en formato GGUF (Q4_K_M) del modelo LiquidAI/LFM3-1.7B, publicada por el usuario GCSA-AiLab. Se trata de una variante "uncensored" (etiqueta abliterix) en la que se ha modificado el comportamiento de rechazo del modelo base, orientada a despliegue en el borde (edge-deployment) y a generacion de texto conversacional. El modelo cuenta con aproximadamente 1.728 millones de parametros y esta empaquetado en un unico archivo GGUF de unos 1.024 GiB.

El modelo deriva del LFM3-1.7B de LiquidAI, un modelo de lenguaje de 1.7B parametros con soporte para chino e ingles. La cuantizacion Q4_K_M reduce el peso del modelo a ~4 bits por parametro, lo que permite ejecutarlo en hardware modesto, incluidos equipos de consumo. Es relevante para desarrolladores que necesitan un modelo pequeno, cuantizado y sin restricciones de rechazo para tareas de generacion de texto en local, aunque con las advertencias de seguridad y licencia que se detallan mas abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/LFM3-1.7B; arquitectura no especificada en la informacion) |
| Parametros totales | 1.728.801.600 (~1.7B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica version publicada en este repo) |
| Idiomas soportados | zh, en |
| Licencia | lfm-open-license-v1.0 (otra) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base LiquidAI/LFM3-1.7B en los datos proporcionados. El repositorio solo indica que es un modelo de generacion de texto conversacional con 1.728.801.600 parametros, derivado de LiquidAI/LFM3-1.7B, y que ha sido modificado para eliminar comportamientos de rechazo (etiqueta abliterix). No se especifican datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO.

La innovacion tecnica destacable de esta publicacion es la cuantizacion Q4_K_M en GGUF, que comprime el modelo a ~1.024 GiB para facilitar su ejecucion en entornos de borde. La model card advierte que la evaluacion de origen cubre el modelo BF16 original y que debe verificarse el export seleccionado en las tareas propias. No se detalla si la modificacion "uncensored" se aplico antes o despues de la cuantizacion.

## Capacidades

- Generacion de texto conversacional en chino e ingles.
- Comportamiento "uncensored": se han modificado los rechazos del modelo base, lo que puede permitir respuestas a solicitudes que el modelo original rechazaria.
- Despliegue en el borde (edge-deployment) gracias al tamano reducido de la cuantizacion.
- Compatible con endpoints (tag endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: limitadas a zh y en segun los metadatos.
- Modo thinking, vision o audio: no disponible en la informacion.

## Casos de uso

- Generacion de texto en local en equipos de consumo: el archivo GGUF Q4_K_M de ~1.024 GiB permite ejecutar el modelo en portatiles o mini-PC con 8 GB de RAM o VRAM, usando backends compatibles con GGUF.
- Prototipado de chatbots conversacionales en chino e ingles: el modelo esta etiquetado como conversacional y soporta los dos idiomas, lo que facilita pruebas rapidas de dialogos multi-turno sin infraestructura cloud.
- Despliegue en el borde (edge): adecuado para dispositivos con recursos limitados donde no cabe un modelo de mayor tamano, gracias a la cuantizacion Q4_K_M.
- Investigacion sobre comportamiento de rechazo: la variante "uncensored" permite estudiar como cambia el comportamiento del modelo al eliminar los rechazos, comparando con el modelo base LiquidAI/LFM3-1.7B.
- Generacion de texto en pipelines de CI/CD o entornos aislados: al ser un unico archivo GGUF, se puede versionar y distribuir facilmente en entornos sin conexion.
- Evaluacion comparativa de cuantizaciones: util como referencia para medir la perdida de calidad de Q4_K_M frente al BF16 original en tareas de generacion de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la evaluacion de origen cubre el modelo BF16 original y recomienda verificar el export seleccionado en las tareas propias.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1.1-1.5 GB para el archivo Q4_K_M (~1.024 GiB) mas el overhead del runtime; no se proporciona una cifra oficial.
- GPU recomendadas: no disponible en la informacion. Por el tamano, cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores, y en GPUs integradas con suficiente memoria compartida.
- Cabe en GPU de consumo: si, dado el tamano de ~1.024 GiB del archivo GGUF.
- Opciones de despliegue: backends compatibles con GGUF que soporten explicitamente LFM3 (la model card menciona oMLX y advierte que debe usarse un runtime de texto con soporte explicito de LFM3). No se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI en la informacion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| LFM3-1.7B-Uncensored-GGUF-Q4_K_M | ~1.7B | no disponible | zh, en | lfm-open-license-v1.0 | GGUF Q4_K_M |
| LiquidAI/LFM3-1.7B (base) | ~1.7B | no disponible | zh, en | lfm-open-license-v1.0 | no disponible |
| GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF | ~1.7B | no disponible | zh, en | lfm-open-license-v1.0 | GGUF (otras cuantizaciones) |

La comparativa se limita a las variantes del mismo modelo base encontradas en la informacion. No se dispone de datos de rendimiento ni de contexto para comparar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- La modificacion "uncensored" (abliterix) debilita las salvaguardas del modelo base; la model card advierte explicitamente que los cambios en el comportamiento de rechazo pueden debilitar las protecciones y que debe revisarse la calidad y seguridad de las salidas para la tarea concreta.
- Riesgo de alucinacion: no se proporcionan datos especificos; al ser un modelo de 1.7B, el riesgo de alucinacion es inherente a su tamano.
- Limitaciones de idioma: solo se declaran zh y en; no hay soporte declarado para castellano.
- Restricciones de licencia: lfm-open-license-v1.0; deben seguirse los terminos upstream y las leyes aplicables, y conservar los avisos de licencia, copyright y atribucion al redistribuir.
- La evaluacion de origen cubre el modelo BF16 original, no el export Q4_K_M; el rendimiento de la cuantizacion no esta verificado en la informacion.
- No se confirma que backends habituales (llama.cpp, Ollama, vLLM) soporten LFM3; la model card exige un runtime con soporte explicito de LFM3.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- No se debe usar el modelo para causar dano ni infringir la ley.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q4_K_M
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q4_K_M/blob/main/LICENSE
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q4_K_M/blob/main/docs/en.md
- Documentacion en chino simplificado: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q4_K_M/blob/main/docs/zh-CN.md
- Documentacion en chino tradicional: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q4_K_M/blob/main/docs/zh-TW.md
- Documentacion en japones: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q4_K_M/blob/main/docs/ja.md
- Documentacion en coreano: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q4_K_M/blob/main/docs/ko.md
- Documentacion en frances: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q4_K_M/blob/main/docs/fr.md
- Documentacion en portugues: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q4_K_M/blob/main/docs/pt.md
- Repositorio relacionado: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF
- Archivo de pesos: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q4_K_M/blob/main/LFM3-Q4_K_M.gguf
