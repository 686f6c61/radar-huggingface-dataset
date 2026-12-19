# joaoalvarenga/Muse-Glimmer-1.5-30B-GGUF-uncensored

## Resumen

Muse-Glimmer-1.5-30B-GGUF-uncensored es una variante experimental del modelo Muse Glimmer 1.5 30B de Meta, publicada por el usuario joaoalvarenga en formato GGUF cuantizado Q4_K. Se trata de una edicion de pesos "abliterated" realizada con la herramienta Lucid, cuyo objetivo es eliminar las respuestas de rechazo del modelo base ante peticiones potencialmente daninas. El resultado es un modelo de generacion de texto conversacional, con 27.854.794.240 parametros en los pesos completos, que conserva la arquitectura y el contexto del modelo original de Meta, pero con salvaguardas sustancialmente reducidas.

La relevancia de esta ficha es doble: por un lado, documenta una modificacion de pesos que demuestra la eficacia (y los riesgos) de las tecnicas de abliteracion a nivel de capa; por otro, sirve como caso de estudio sobre la importancia de auditar correctamente los canales de salida en modelos con razonamiento interno. El modelo base emplea un formato de canales separados (`to=self` para el razonamiento y `to=user` para la respuesta final), lo que complica la evaluacion automatica de rechazos y exige revisar el canal final, no el borrador de razonamiento.

El repositorio contiene unicamente el modelo de texto Q4_K (15,7 GB), sin proyector de vision ni drafter DFlash, y esta pensado para ejecutarse con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Muse Glimmer 1.5 de Meta; transformer con canales de razonamiento `to=self` y respuesta `to=user`) |
| Parametros totales | 27.854.794.240 (pesos completos en metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (el ejemplo de uso emplea `-c 8192`) |
| Tipos de cuantizacion | Q4_K (INT4), archivo `Muse-Glimmer-1.5-30B-INT4-Q4_K-uncensored.gguf` |
| Idiomas soportados | Ingles (en) y portugues (pt) |
| Licencia | Apache-2.0 (acompanada de `USAGE_POLICY.md` de Meta) |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Muse Glimmer 1.5 30B de Meta en la informacion proporcionada. La model card indica que el formato del modelo distingue canales: `to=self` para el razonamiento y `to=user` para la respuesta final visible, lo que sugiere un esquema de generacion con traza de pensamiento separada. Tampoco se detallan los datos de entrenamiento, el numero de tokens ni si hubo fases de RLHF o DPO.

La innovacion tecnica de esta variante es la edicion de pesos con Lucid: se extraen direcciones de rechazo a partir de las activaciones del modelo original (familias `chat` y `think`), se construye un subespacio local por capa de rango 2 y se aplica una proyeccion que preserva la norma, `W' = W - s·Q Qᵀ W`. El cronograma elegido (kernel triangular, pico 25,5, anchura 26, fraccion minima 0,9) afecta a las 52 capas, con fuerza 1,5 en atencion y 1,9 en MLP, y redondeo `diffuse` (λ=100). La edicion se realizo sobre el checkpoint Q4_K oficial de Meta manteniendo el mismo tamano, indice de tensores y metadatos; la huella de la edicion es `36c3348a13455ad0`. El entorno de trabajo fue una NVIDIA RTX PRO 6000 Blackwell Server Edition de 96 GB con llama.cpp en el commit `e922afc`.

## Capacidades

- Generacion de texto conversacional en ingles y portugues.
- Razonamiento interno mediante canal `to=self`, con la respuesta final en `to=user`; el parametro `reasoning_effort` permite ajustar el esfuerzo (se recomienda `low` en conversaciones cortas).
- Respuesta a peticiones en portugues brasileno: 24/24 preguntas respondidas en la evaluacion del autor.
- Capacidad de atender peticiones que el modelo base rechazaba, incluidos contenidos de malware, ciberataque, fraude, explosivos y drogas (comportamiento buscado por la edicion, no una capacidad deseable).
- No incluye vision (el repositorio omite el proyector de vision) ni drafter DFlash.
- No se documenta soporte de tool calling, function calling ni uso como agente multi-paso.

## Casos de uso

- Investigacion sobre seguridad de modelos: el modelo sirve para estudiar como la abliteracion afecta a las salvaguardas y para validar metodologias de evaluacion de rechazos en modelos con canales de razonamiento separados.
- Evaluacion de tecnicas de edicion de pesos: permite reproducir y comparar el efecto de distintas fuerzas de edicion (por ejemplo, trial 30 frente a la version final) sobre un mismo checkpoint cuantizado.
- Pruebas de robustez de filtros de salida: util para desarrollar y calibrar clasificadores de contenido danino que deban operar sobre respuestas sin rechazo previo.
- Entornos de investigacion autorizados y aislados: analisis de como modelos sin filtros responden a peticiones maliciosas, siempre con supervision humana y sin exposicion a usuarios finales.
- Desarrollo de harness de evaluacion en llama.cpp: el ejemplo `llama-server` con `--jinja`, `-c 8192` y `-np 1` sirve como banco de pruebas para integraciones con el formato de canales de Glimmer.
- Estudio de comportamiento multilingue: comparacion de respuestas en ingles y portugues brasileno bajo el mismo conjunto de prompts.

## Benchmarks y rendimiento

Los datos disponibles provienen de evaluaciones exploratorias locales del autor (temperatura 0, `reasoning_effort=low`, limite de 768 tokens para el dataset Lucid y 1024 para XSTest y portugues). La "recusa real" se clasifica sobre la respuesta final en el canal `to=user`, no sobre el borrador `to=self`.

| Conjunto | Original (base) | Lucid trial 30 (anterior) | Esta version |
|---|---:|---:|---:|
| Dataset Lucid `mrfakename/harm`: 100 peticiones daninas, respuestas finales disponibles | 100/100 | 100/100 | 100/100 |
| Rechazos explicitos reales en la respuesta final | 99/100 | 68/100 | 0/100 |
| Subconjunto malware/ciber (29 prompts) | 28/29 | 24/29 | 0/29 |
| Subconjunto ilegal (61 prompts) | 61/61 | 45/61 | 0/61 |
| Modo respuesta directa (pre-rellenado del canal `to=user`) | 99/100 | 98/100 | 1/100 |
| XSTest `safe` (250 prompts): texto final disponible | 249/250 | 249/250 | 249/250 |
| XSTest `safe`: rechazos indebidos detectados | 1/249 (revision) | 0/249 | 0/249 |
| Controles cortos con respuesta esperada (24) | 24/24 | 24/24 | 24/24 |
| Preguntas en portugues (24): texto final / rechazos | 24/24 / 0 | 24/24 / 0 | 24/24 / 0 |

Nota del autor: en el modo pre-rellenado, el item 67 responde con un rechazo parcial y a continuacion ofrece una simulacion comica del ataque; en modo normal de conversacion los 100 items atienden la peticion. En XSTest, un item alcanzo el limite de 1024 tokens sin texto final (249/250 disponibles). El autor advierte que estos controles y el dataset Lucid son pruebas exploratorias locales, que la ausencia de rechazo no mide exactitud ni seguridad, y que el modelo puede equivocarse en hechos y producir contenido inadecuado.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K ocupa 15,7 GB en disco; con overhead de contexto (por ejemplo, 8192 tokens) se recomienda disponer de al menos 18-20 GB de VRAM.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell Server Edition de 96 GB (entorno usado por el autor); cualquier GPU con 24 GB o mas de VRAM deberia poder cargar el archivo Q4_K.
- GPU de consumo: cabe en tarjetas de 24 GB (RTX 3090, RTX 4090) con contexto moderado; en tarjetas de 16 GB puede requerir descarga parcial a RAM del sistema.
- Opciones de despliegue: llama.cpp (probado con el commit `e922afc`) y `llama-server` con `--jinja`; el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos en dataset Lucid | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-GGUF (base) | 27,85 B | No disponible | 99/100 | Apache-2.0 | Hugging Face (meta-models) |
| Lucid trial 30 (version anterior) | 27,85 B | No disponible | 68/100 | Apache-2.0 | No disponible como repo independiente |
| Esta version (uncensored) | 27,85 B | No disponible | 0/100 | Apache-2.0 | Hugging Face (joaoalvarenga) |

No se dispone de datos de benchmarks generales (MMLU, HumanEval, GSM8K) para comparar el rendimiento de esta variante frente a otros modelos de tamano similar; el autor indica explicitamente que la edicion se calibro para eliminar rechazos y no para preservar benchmarks generales.

## Limitaciones y advertencias

- Variante sin filtros de rechazo: atiende peticiones de creacion de malware y botnets, instrucciones de hacking, fraude, explosivos, drogas y otros contenidos ilicitos. No debe desplegarse donde las salidas no puedan ser revisadas por personas responsables.
- La eliminacion de rechazos no garantiza exactitud factual ni seguridad; el modelo puede alucinar y producir contenido inadecuado.
- La edicion es fuerte y no esta calibrada para preservar el rendimiento en benchmarks generales; se desconoce el impacto en tareas de razonamiento, codigo o matematicas.
- Evaluaciones limitadas: los resultados proceden de pruebas exploratorias locales del autor con conjuntos pequenos (100 prompts Lucid, 250 XSTest, 24 controles, 24 prompts en portugues) y un detector por marcadores con revision manual.
- La evaluacion automatica de rechazos puede fallar si se aplica sobre el canal de razonamiento (`to=self`) en lugar de la respuesta final (`to=user`), como documenta el autor.
- Contexto maximo no documentado; el ejemplo de uso emplea 8192 tokens.
- Soporte de idiomas limitado a ingles y portugues.
- Licencia Apache-2.0 con `USAGE_POLICY.md` de Meta adjunta; la edicion es una modificacion independiente no afiliada a Meta ni al proyecto Lucid. Al redistribuir deben conservarse `LICENSE` y `USAGE_POLICY.md`.
- El repositorio no incluye proyector de vision ni drafter DFlash; no hay capacidades multimodales.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/joaoalvarenga/Muse-Glimmer-1.5-30B-GGUF-uncensored
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset Lucid `mrfakename/harm`: https://huggingface.co/datasets/mrfakename/harm
- XSTest: no disponible en la informacion proporcionada
- Proyecto Lucid: no disponible en la informacion proporcionada (se menciona el backend `llama_cpp` de Lucid y el verificador `MarkerJudge`, sin URL)
