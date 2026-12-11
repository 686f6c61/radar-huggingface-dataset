# HyperionGrayAI/qwennifer-flash-fused

## Resumen

Qwennifer Flash Fused es un adaptador PEFT de tipo LoRA de rango 56 aplicado exclusivamente sobre la cabeza de salida (`lm_head`) del modelo base HyperionGrayAI/qwennifer-flash-bf16 (v0.1). Lo desarrolla HyperionGrayAI dentro de su familia Cybermodels, y su funcion es fusionar de forma exacta los 14 especialistas de seguridad defensiva y sistemas entrenados sin GPU (3 de la version v0.1 y 11 adaptadores nuevos SOQOL v0.2) en un unico adaptador combinado mediante concatenacion de rangos con pesos iguales. El resultado es que la actualizacion lineal fusionada equivale a la suma exacta de las 14 actualizaciones individuales, con un error maximo absoluto de 5,96e-08 en float32, segun el fichero `fusion-check.json` del propio repositorio.

El modelo resuelve un problema de despliegue: en lugar de cargar 14 adaptadores separados y enrutar entre ellos, permite servir un unico adaptador que cubre todas las especialidades, acompanado de un indice de referencia offline en SQLite FTS5 con 411 pasajes. Ademas, el repositorio conserva cada adaptador individual bajo `adapters/<member>/` y las bases de referencia por especialista, de modo que se puede elegir entre el super-adaptador fusionado o un especialista concreto. Esta pensado para tareas de retrieval-augmented generation (RAG) sobre documentacion de seguridad ofensiva y defensiva, revision de codigo, hardening y analisis de bajo nivel.

La relevancia actual del modelo es acotada: se publica con licencia Apache 2.0, sin descargas ni likes en el momento de la consulta, y su valor reside en la tecnica de fusion exacta de adaptadores LoRA sobre la cabeza de salida y en el corpus de referencia de seguridad que lo acompana, no en un rendimiento generalista. No se dispone de datos sobre el tamano del modelo base ni sobre su ventana de contexto en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre la cabeza de salida (`lm_head`) de un modelo transformer causal; el adaptador es una actualizacion lineal de rango 56 |
| Parametros totales | no disponible (el adaptador toca 1719 filas del vocabulario; el tamano del modelo base no se especifica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base se referencia en bf16) |
| Idiomas soportados | no disponible (la model card no declara idiomas; los tags no incluyen lista de lenguas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el modelo base en bf16 |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 56 que actua unicamente sobre la capa `lm_head`, es decir, sobre la proyeccion final que mapea el estado oculto al vocabulario. No modifica las capas internas del transformer base. Los 14 especialistas que lo componen tienen cada uno rango 4 (3 de la version v0.1 y 11 de la version v0.2), y la fusion se realiza por concatenacion exacta de rangos con pesos iguales, de forma que la matriz resultante de rango 56 reproduce la suma de las 14 actualizaciones individuales. El repositorio incluye hashes SHA-256 de los pesos de cada miembro y un fichero de verificacion de la fusion con el error maximo absoluto citado.

El entrenamiento se describe como "GPUless", es decir, sin GPU, sobre los especialistas SOQOL v0.2 de seguridad defensiva y sistemas. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Como innovacion destacable, el paquete incorpora un indice de referencia offline en SQLite FTS5 con 411 pasajes (`references.sqlite`) y conserva las bases de referencia individuales de cada especialista, lo que permite ejecutar RAG completamente offline junto al adaptador. Tambien se menciona un repositorio hermano con una variante calibrada TIES-SVD (`qwennifer-flash-hax`) que reporta ganancias de NLL en 11 de 11 conjuntos de validacion, pero esa variante es distinta de este modelo.

## Capacidades

- Generacion de texto especializada en seguridad defensiva y sistemas: reconocimiento de red, protocolos, triaje, hardening, revision de codigo, fuzzing y analisis de bajo nivel.
- RAG offline sobre un corpus de 411 pasajes de referencia en SQLite FTS5, consultable mediante el script `ask.py` incluido.
- Carga selectiva de especialistas individuales desde el mismo repositorio mediante el parametro `subfolder`, sin necesidad de descargar adaptadores separados.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; la model card no declara idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Verificacion de mitigaciones en binarios ELF: el modelo puede responder a preguntas concretas como comprobar Full RELRO, PIE y NX en un binario x86-64, apoyandose en el indice de referencia de seguridad para citar los pasos correctos.
- Revision de codigo con foco en seguridad: el especialista `soqol-flash-sec-codereview` integrado en el adaptador fusionado permite analizar fragmentos de codigo en busca de patrones inseguros dentro de un pipeline de revision.
- Triaje de alertas de red: los especialistas `soqol-flash-net-recon`, `net-protocols` y `net-triage` cubren la interpretacion de trafico y la clasificacion inicial de incidentes, adecuados para asistentes de operaciones de seguridad.
- Hardening de sistemas: el especialista `soqol-flash-sec-hardening` sirve para generar y validar listas de comprobacion de configuracion segura en entornos Linux y Windows.
- Fuzzing y analisis de bajo nivel: los especialistas `sec-fuzzing` y `sec-lowlevel` permiten redactar harnesses de fuzzing y explicar comportamiento de bajo nivel, utiles en laboratorios de investigacion.
- Despliegue offline en entornos aislados: al incluir el indice FTS5 y ejecutarse con `ask.py`, el paquete puede operar sin conexion en redes air-gapped donde no se permite consultar servicios externos.
- Formacion y documentacion interna: el corpus de 411 pasajes y los adaptadores por especialista permiten construir un asistente de consulta tecnica para equipos de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo de validacion es el error maximo absoluto de la fusion (`max_abs_error = 5.96e-08` en `fusion-check.json`), que mide la fidelidad de la concatenacion de rangos, no la calidad del modelo. El repositorio hermano `qwennifer-flash-hax` reporta ganancias de NLL en 11 de 11 conjuntos de validacion para su variante TIES-SVD, pero ese resultado no corresponde a este adaptador.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base `qwennifer-flash-bf16`, cuyo tamano no se especifica. El adaptador en si ocupa 0,1 GB en el repositorio.
- GPU recomendadas: no disponibles; al ser un adaptador sobre la cabeza de salida, los requisitos vienen determinados por el modelo base.
- Cabe en GPU de consumo: no disponible, condicionado al tamano del modelo base.
- Opciones de despliegue: carga mediante `peft` y `transformers` con `PeftModel.from_pretrained` sobre el modelo base en bf16; ejecucion por CLI con `ask.py` para RAG offline. No se documentan opciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HyperionGrayAI/qwennifer-flash-fused | LoRA rango 56 sobre `lm_head`, fusion de 14 especialistas | no disponible (adaptador de 0,1 GB) | no disponible | Apache 2.0 | Hugging Face, 0 descargas |
| HyperionGrayAI/qwennifer-flash-hax | Adaptador TIES-SVD calibrado, 11 especialistas SOQOL | no disponible | no disponible | no disponible | Hugging Face |
| HyperionGrayAI/soqol-security-qwens | Mini Qwen3-8B, enjambre de especialistas de seguridad | 8B (modelo base) | no disponible | no disponible | Hugging Face |

No se dispone de datos suficientes para comparar rendimiento, contexto o calidad con alternativas de la misma categoria fuera de la familia Cybermodels.

## Limitaciones y advertencias

- El adaptador modifica unicamente la cabeza de salida (`lm_head`); no altera las capas internas del transformer, por lo que su efecto se limita al sesgo del vocabulario hacia terminologia de seguridad y no a un conocimiento profundo nuevo.
- La especializacion es muy estrecha (seguridad defensiva y sistemas); el rendimiento en tareas generales no esta documentado y podria degradarse respecto al modelo base.
- No se declaran idiomas soportados; se desconoce el comportamiento en castellano u otras lenguas distintas del ingles.
- Riesgo de alucinacion en respuestas tecnicas de seguridad: el corpus de referencia tiene solo 411 pasajes y no cubre todos los dominios posibles.
- No hay datos publicados de benchmarks, evaluaciones de sesgo ni pruebas de robustez; no se recomienda su uso en produccion sin evaluacion propia.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `qwennifer-flash-bf16` puede tener condiciones propias que deben verificarse por separado.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- La fecha de creacion indicada (2026-12-10) es posterior a la fecha habitual de publicacion; conviene verificar la integridad y procedencia del repositorio antes de desplegarlo.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/HyperionGrayAI/qwennifer-flash-fused
- Modelo base: https://huggingface.co/HyperionGrayAI/qwennifer-flash-bf16
- Variante TIES-SVD calibrada: https://huggingface.co/HyperionGrayAI/qwennifer-flash-hax
- Enjambre de especialistas Mini Qwen3-8B: https://huggingface.co/HyperionGrayAI/soqol-security-qwens
- Dataset de entrenamiento y evaluacion: https://huggingface.co/HyperionGrayAI/cybermodels-v0.2
