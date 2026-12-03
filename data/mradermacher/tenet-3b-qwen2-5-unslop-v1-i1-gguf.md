# mradermacher/Tenet-3B-Qwen2.5-Unslop-v1-i1-GGUF

## Resumen

Tenet-3B-Qwen2.5-Unslop-v1-i1-GGUF es la distribucion en formato GGUF, con cuantizaciones ponderadas mediante imatrix, del modelo Tenet-3B-Qwen2.5-Unslop-v1 desarrollado por mr-andrey-isachenko. El modelo base parte de Qwen2.5-3B y ha sido afinado con tecnicas de RL (GRPO) sobre datasets propios orientados a reducir el "slop" (verbosidad y relleno generico), mejorar el uso de herramientas y el comportamiento agentico, y eliminar el sesgo de rechazo mediante abliteration. El resultado es un modelo de 3.085.938.688 parametros (aproximadamente 3,09 mil millones) con licencia Apache 2.0.

Esta ficha cubre especificamente la variante cuantizada publicada por mradermacher, que ofrece un espectro amplio de cuantizaciones (desde IQ1_S de 0,9 GB hasta Q6_K de 2,6 GB) generadas con ficheros imatrix. Esto permite ejecutar el modelo en hardware muy modesto, desde GPUs de gama baja hasta CPU, manteniendo en las cuantizaciones altas un comportamiento cercano al del modelo original en precision completa.

La relevancia de esta publicacion radica en que combina un modelo pequeno (3B) con capacidades declaradas de tool-use, coding y razonamiento agentico, y lo distribuye en formatos ligeros y desplegables localmente con llama.cpp u Ollama. La informacion disponible no incluye detalles sobre la longitud de contexto efectiva ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2.5-3B) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K; tambien existen cuantizaciones estaticas en el repo hermano |
| Idiomas soportados | en, zh, ru (segun la model card del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base original en safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only derivado de Qwen2.5-3B, con 3.085.938.688 parametros. Sobre esa base, el autor aplico un proceso de afinado que, segun las etiquetas y los datasets referenciados en la model card, incluye GRPO (Group Relative Policy Optimization) y tecnicas de abliteration para eliminar el comportamiento de rechazo. Los datasets empleados son Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, lo que sugiere un entrenamiento orientado a contraste de preferencias, evaluacion tipo arena para reducir verbosidad y tareas de SQL/razonamiento verificable con RLVR (Reinforcement Learning with Verifiable Rewards).

La variante aqui descrita es una cuantizacion GGUF realizada por mradermacher con ficheros imatrix (importancia matrix), lo que mejora la calidad de las cuantizaciones de baja precision respecto a las estaticas. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni hiperparametros del RL, por lo que esos datos no estan disponibles.

## Capacidades

- Generacion de texto conversacional en ingles, chino y ruso.
- Razonamiento y resolucion de problemas, reforzado mediante entrenamiento con RL.
- Generacion de codigo, con etiqueta explicita de "coding".
- Tool calling y function calling (etiqueta "tool-use").
- Comportamiento agentico y razonamiento multi-paso (etiqueta "agentic").
- Modo "uncensored" / abliterated: menor tendencia a rechazar peticiones.
- Reduccion de "slop": respuestas menos verbosas y con menos relleno generico.
- Capacidad de SQL y razonamiento verificable (dataset Tenet-Incident-SQL-RLVR).
- Compatible con endpoints y despliegue via vLLM (etiquetas "vllm", "endpoints_compatible").

## Casos de uso

- Asistente de codigo local: con cuantizaciones Q4_K_M o Q5_K_M (2,0-2,3 GB) puede ejecutarse en portatiles con GPU integrada o CPU para autocompletado, explicacion de fragmentos y generacion de tests, sin depender de la nube.
- Agente con tool calling en entornos con recursos limitados: su soporte declarado de function calling y comportamiento agentico permite integrarlo en pipelines de automatizacion (consulta de APIs, ejecucion de comandos) donde no es viable un modelo de 70B.
- Generacion y depuracion de SQL: el entrenamiento con el dataset Tenet-Incident-SQL-RLVR lo hace adecuado para tareas de escritura de consultas, analisis de incidentes y razonamiento sobre esquemas de bases de datos.
- Atencion al cliente multilingue: cubre ingles, chino y ruso, por lo que sirve para bots de soporte en esos idiomas; conviene validar la longitud de contexto real antes de desplegarlo con historiales largos.
- Prototipado rapido y experimentacion en investigacion: al ser un 3B con licencia Apache 2.0 y multiples cuantizaciones, es idoneo para ablaciones, evaluacion de tecnicas de RL y pruebas de alineacion en hardware de consumo.
- Despliegue en el borde (edge): las cuantizaciones IQ2/IQ3 (1,0-1,8 GB) permiten ejecucion en dispositivos con poca memoria, como mini-PC o Raspberry Pi con suficiente RAM, para tareas de clasificacion, extraccion y resumen.
- Moderacion y reescritura de contenido: su naturaleza abliterated y su reduccion de slop lo hacen util para reescritura directa de textos sin rodeos, aunque requiere supervision por los riesgos asociados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): IQ1_S ~0,9 GB; IQ2_M ~1,2 GB; IQ3_M ~1,6 GB; IQ4_XS ~1,8 GB; Q4_K_M ~2,0 GB; Q5_K_M ~2,3 GB; Q6_K ~2,6 GB. Anadir margen para KV cache segun contexto.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM para cuantizaciones Q4/Q5; RTX 3060, RTX 4060, RTX 4090, A100 y H100 pueden ejecutar el modelo en precision completa o cuantizaciones altas con amplio margen.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas con 4-8 GB de VRAM; las cuantizaciones IQ2/IQ3 caben incluso en GPUs integradas con memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y vLLM para el modelo base en safetensors; los GGUF son compatibles con los runners habituales de llama.cpp.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-3B-Qwen2.5-Unslop-v1 (esta ficha) | 3,09B | no disponible | Apache 2.0 | GGUF (multiples quants) | Afinado con GRPO, abliterated, tool-use |
| Qwen2.5-3B (base) | 3,09B | no disponible en esta ficha | Apache 2.0 | safetensors, GGUF | Modelo original sin el afinado Tenet |
| Llama 3.2 3B | 3,2B | no disponible en esta ficha | Llama 3.2 Community License | safetensors, GGUF | Alternativa de tamano similar; licencia mas restrictiva |
| Phi-3.5-mini | 3,8B | no disponible en esta ficha | MIT | safetensors, GGUF | Ligeramente mayor; orientado a razonamiento |

Los datos de contexto y rendimiento de los modelos comparados no se han verificado en la informacion disponible; se indican solo a efectos orientativos de categoria y licencia.

## Limitaciones y advertencias

- Modelo "abliterated"/uncensored: la eliminacion del sesgo de rechazo implica que puede generar contenido que otros modelos bloquearian; requiere filtros y supervision en produccion.
- Riesgo de alucinacion: como todo modelo de 3B, su fiabilidad factual es limitada; no debe usarse como fuente de verdad sin verificacion.
- Idiomas: solo se declaran en, zh y ru; el rendimiento en castellano no esta garantizado ni documentado.
- Longitud de contexto: no disponible; conviene medirla empiricamente antes de disenar flujos con historiales largos.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias; revisar los terminos del modelo base Qwen2.5 y de los datasets empleados.
- Las cuantizaciones de muy baja precision (IQ1, IQ2) degradan notablemente la calidad; la propia model card advierte "very low quality" en Q2_K_S y "for the desperate" en IQ1_S.
- No hay benchmarks publicados que respalden las capacidades declaradas; la evaluacion debe hacerse con pruebas propias.
- El repo pesa 36,8 GB por acumular todas las cuantizaciones; descargar solo el fichero necesario.

## Enlaces

- Repositorio GGUF (esta ficha): https://huggingface.co/mradermacher/Tenet-3B-Qwen2.5-Unslop-v1-i1-GGUF
- Modelo base: https://huggingface.co/mr-andrey-isachenko/Tenet-3B-Qwen2.5-Unslop-v1
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Tenet-3B-Qwen2.5-Unslop-v1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Tenet-3B-Qwen2.5-Unslop-v1-i1-GGUF
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI de referencia: https://doi.org/10.5281/zenodo.24705758
