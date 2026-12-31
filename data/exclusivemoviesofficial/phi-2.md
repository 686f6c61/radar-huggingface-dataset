# ExclusiveMoviesOfficial/phi-2

## Resumen

Phi-2 es un modelo de lenguaje de tipo Transformer con 2.779 millones de parametros desarrollado originalmente por Microsoft Research. Se entreno con las mismas fuentes de datos que Phi-1.5, ampliadas con textos sinteticos de PLN y paginas web filtradas por valor educativo y de seguridad. Su objetivo es ofrecer un modelo pequeno y abierto para la comunidad investigadora que permita estudiar retos de seguridad como la reduccion de toxicidad, la comprension de sesgos sociales y la mejora de la controlabilidad.

La ficha corresponde a `ExclusiveMoviesOfficial/phi-2`, una republicacion de los pesos de `microsoft/phi-2` (revision `810d367871c1d460086d9f82db8696f2e0a0fcd0`) realizada por EXCLUSIVE MOVIES LTD el 6 de diciembre de 2026. Segun la propia model card, los 16 archivos compartidos con el repositorio original son identicos byte a byte (verificado por sha256 el 9 de diciembre de 2026) y no se ha realizado ningun entrenamiento, ajuste fino, evaluacion ni modificacion por parte de esta organizacion.

Es relevante ahora porque, pese a su tamano reducido (2.7B), Phi-2 declara un rendimiento cercano al estado del arte entre modelos de menos de 13B en pruebas de sentido comun, comprension del lenguaje y razonamiento logico, lo que lo convierte en una opcion ligera para inferencia en hardware de consumo. No obstante, el repositorio presenta una discrepancia de licencia: los metadatos del Hub indican `proprietary-exclusive-movies-ltd`, mientras que la model card declara `mit` como licencia del modelo fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (decoder-only, segun la model card de Microsoft) |
| Parametros totales | 2.779.683.840 (2.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | en (ingles) |
| Licencia | `proprietary-exclusive-movies-ltd` en metadatos del Hub; la model card declara `mit` (licencia del modelo fuente `microsoft/phi-2`) |
| Formato de pesos | safetensors (tamano del repo: 5.6 GB) |

## Arquitectura y entrenamiento

Phi-2 es un Transformer de 2.7B parametros. Segun la model card heredada de Microsoft, se entreno con las mismas fuentes de datos que Phi-1.5, a las que se anadio una nueva fuente compuesta por textos sinteticos de PLN y sitios web filtrados por seguridad y valor educativo. No se aplico ajuste fino mediante RLHF (refuerzo a partir de retroalimentacion humana).

La model card advierte de un problema conocido de desbordamiento de atencion (attention overflow) en FP16 en la funcion `PhiAttention.forward()` de `transformers`, y recomienda activar o desactivar autocast si aparece. Ademas, si se usa `transformers < 4.37.0` debe cargarse el modelo con `trust_remote_code=True`; la integracion nativa en `transformers` esta disponible a partir de la version 4.37.0.

## Capacidades

- Generacion de texto en ingles con formatos especificos: QA (`Instruct: ... Output:`), chat (dialogos tipo `Alice:` / `Bob:`) y codigo (completado a partir de comentarios o firmas de funcion).
- Razonamiento logico y sentido comun: la model card declara rendimiento cercano al estado del arte en modelos de menos de 13B en pruebas de sentido comun, comprension del lenguaje y razonamiento logico.
- Generacion y completado de codigo (por ejemplo, funciones de Python a partir de docstrings).
- Respuesta a preguntas en formato QA.
- Conversacion multi-turno en formato de dialogo.
- No se documenta soporte de tool calling, function calling, agentes, modo de razonamiento explicito (etiquetas think), vision ni audio en la informacion disponible.
- Multilingue: no; el modelo esta etiquetado solo para ingles (`en`).

## Casos de uso

- Completado de codigo en editores: el modelo acepta firmas de funcion y comentarios como prefijo y genera el cuerpo de la funcion (la model card muestra un ejemplo de `print_prime(n)` en Python), lo que permite usarlo como asistente de autocompletado local.
- Generacion de borradores de respuestas en formato QA: con el formato `Instruct: <pregunta> Output:` se obtienen respuestas concisas para formularios, documentacion tecnica o FAQs internas.
- Prototipado de chatbots de dialogo: el formato `Alice:` / `Bob:` permite construir conversaciones multi-turno para demos y pruebas de concepto de sistemas conversacionales.
- Investigacion sobre seguridad en IA: el modelo se publico explicitamente como base no restringida para estudiar reduccion de toxicidad, sesgos sociales y controlabilidad; encaja en estudios academicos que necesitan un modelo pequeno y reproducible.
- Evaluacion de tecnicas de cuantizacion y despliegue: con 2.7B parametros y pesos en safetensors de 5.6 GB, sirve como banco de pruebas para medir latencia y consumo de memoria en GPUs de consumo.
- Generacion de codigo como punto de partida en pipelines internos: la model card recomienda tratar las salidas como sugerencias, por lo que encaja en flujos con revision humana obligatoria (por ejemplo, generacion de tests o scripts auxiliares).
- Educacion y generacion de analogias explicativas: la model card incluye ejemplos de analogias (matematicas y un faro) que ilustran su uso para material didactico en ingles.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card solo afirma cualitativamente que Phi-2 muestra un rendimiento cercano al estado del arte entre modelos de menos de 13B parametros en pruebas de sentido comun, comprension del lenguaje y razonamiento logico, sin cifras verificables en este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia de tamano, el repositorio ocupa 5.6 GB en safetensors con pesos de 2.7B parametros; el calculo exacto segun cuantizacion no aparece en los datos.
- GPUs recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible (no se especifican requisitos).
- Opciones de despliegue: integracion nativa en `transformers >= 4.37.0` (con `trust_remote_code=True` en versiones anteriores). No se documentan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponible.
- Nota tecnica: la model card advierte de un problema de attention overflow en FP16 en `PhiAttention.forward()`, que puede afectar al despliegue en precision media.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ExclusiveMoviesOfficial/phi-2 (esta ficha) | 2.7B | no disponible | declaracion cualitativa: cercano al SOTA en <13B (sin cifras) | metadatos: `proprietary-exclusive-movies-ltd`; model card: `mit` | Hugging Face, 537 descargas |
| microsoft/phi-2 (fuente) | 2.7B | no disponible | mismo modelo, identico byte a byte segun la model card | `mit` segun la model card del origen | Hugging Face, repositorio oficial |
| Phi-1.5 | no disponible | no disponible | no disponible | no disponible | Hugging Face, citado como fuente de datos de entrenamiento |

No hay datos de benchmarks ni de contexto en la informacion proporcionada para comparar cifras con alternativas de la misma categoria.

## Limitaciones y advertencias

- Discrepancia de licencia: los metadatos del Hub marcan `proprietary-exclusive-movies-ltd`, mientras que la model card declara `mit` como licencia del modelo fuente. Antes de un uso comercial debe aclararse cual aplica.
- El repositorio es una copia sin modificaciones: no ha sido entrenado, ajustado ni evaluado por ExclusiveMoviesOfficial; las afirmaciones de rendimiento son del autor original (Microsoft) y no de esta organizacion.
- Generacion de codigo y hechos inexactos: la model card advierte de que el modelo puede producir fragmentos de codigo y afirmaciones incorrectas; deben tratarse como sugerencias.
- Uso en produccion: la model card indica explicitamente que la adopcion directa en tareas de produccion sin evaluacion queda fuera del alcance del proyecto y que el modelo no se ha probado para aplicaciones de nivel productivo.
- Solo ingles: el modelo esta etiquetado unicamente para `en`, por lo que no se recomienda para tareas en castellano u otros idiomas.
- Riesgo de alucinacion: no se documenta una tasa concreta, pero la advertencia sobre hechos inexactos implica riesgo en tareas factuales.
- Sesgos: el modelo se publico precisamente para estudiar sesgos sociales y toxicidad, lo que implica que no se ha mitigado de forma especifica.
- Problema tecnico conocido: attention overflow en FP16 en `PhiAttention.forward()`.
- Compatibilidad: requiere `transformers >= 4.37.0` o `trust_remote_code=True` en versiones anteriores.
- Sin ajuste con RLHF: no se aplico aprendizaje por refuerzo con retroalimentacion humana, lo que puede afectar a la utilidad y al alineamiento de las respuestas.
- No hay datos de longitud de contexto en la informacion disponible, por lo que no puede garantizarse el manejo de prompts largos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/phi-2
- Modelo fuente: https://huggingface.co/microsoft/phi-2
- Phi-1.5: https://huggingface.co/microsoft/phi-1.5
- Licencia del modelo fuente: https://huggingface.co/microsoft/phi-2/resolve/main/LICENSE
- Informe de procedencia archivo por archivo: https://huggingface.co/ExclusiveMoviesOfficial/phi-2/blob/main/MODEL_CARD_EXCLUSIVE_MOVIES.md
- Codigo de `PhiAttention.forward()` en transformers: https://github.com/huggingface/transformers/blob/main/src/transformers/models/phi/modeling_phi.py#L306
