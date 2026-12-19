# latentport/LPCombine-Qwen3.8-27b

## Resumen

LPCombine-Qwen3.8-27b es un artefacto de pesos publicado por LatentPort (Simon P. Villani) que implementa una operación de combinación de estados de caché KV sobre el checkpoint base Qwen/Qwen3.8-27B. No es un modelo de lenguaje completo: el repositorio contiene únicamente los pesos del "readout" entrenado (un tensor FP32 con su sesgo) que permite fusionar dos snapshots de contexto —uno izquierdo y otro derecho— y devolver un estado resumible que conserva el contexto de ambos, en orden izquierda seguido de derecha.

La operación resuelve un problema concreto de gestión de contexto en inferencia: reutilizar y componer cachés KV sin volver a prefillar los tokens originales. Con LatentPort 0.4.11, los snapshots almacenan activaciones de embedding de entrada, de modo que la combinación cache-only empareja esas activaciones contra la tabla de embeddings del modelo activo y reproduce el contexto derecho recuperado.

Es relevante ahora porque propone una primitiva de memoria de contexto (combinar estados, no solo concatenar prompts) compatible con tres backends —BF16, NF4 y GGUF— y con una validación publicada de recuperación exacta de tokens. El tamaño del checkpoint base es de 27B parámetros según el nombre del modelo; los metadatos del Hub informan de 10.490.880 parámetros en los pesos del repositorio, que corresponden al readout, no al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Readout sobre transformer Qwen3.8-27B (operación de combinación de estados KV); arquitectura del base no detallada en la información disponible |
| Parametros totales | 10.490.880 en el artefacto del Hub (readout); modelo base Qwen3.8-27B de 27B según denominación |
| Parametros activos | no disponible (no se indica que el base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, NF4 y GGUF (compatibilidad declarada en tags y tabla de la model card) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (readout y runtime); el checkpoint base Qwen y los GGUF externos se rigen por sus términos upstream |
| Formato de pesos | safetensors (`model.safetensors`, FP32 con peso y sesgo del readout); GGUF mediante runtime nativo de LatentPort |

## Arquitectura y entrenamiento

El artefacto no entrena un modelo nuevo, sino un readout que se aplica sobre las activaciones de un Qwen3.8-27B congelado. La operación `combine` toma dos estados listos para contexto (izquierdo y derecho) que comparten modelo, pesos, tokenizador, backend, ABI de estado y política de posición, y produce un nuevo estado resumible. El orden es izquierdo seguido de derecho y ambos snapshots de entrada permanecen disponibles. Con la versión 0.4.11 del runtime, los snapshots nuevos guardan activaciones de embedding de entrada, lo que habilita la combinación cache-only: el runtime empareja esas activaciones contra la tabla de embeddings del modelo activo y reproduce el contexto derecho recuperado. Capturar el estado derecho con `model.live()` permite omitir los tokens de replay retenidos.

El readout se ajustó sobre 18.432 tokens sintéticos de entrenamiento con Qwen congelado en NF4 sobre una NVIDIA L40S. No se documenta en la información disponible el uso de RLHF, DPO ni datos adicionales. La innovación técnica destacable es la recuperación de tokens a partir de activaciones almacenadas: cada activación almacenada debe mapear a un token único en el checkpoint activo, y el runtime liberado usa un único readout y rechaza cualquier token que no pueda verificar.

## Capacidades

- Combinación de dos estados de caché KV en un estado resumible, con orden izquierdo-derecho y preservación de ambos snapshots de entrada.
- Reutilización de contexto y recuperación de tokens mediante emparejamiento de activaciones de embedding contra la tabla del modelo activo.
- Combinación cache-only con recuperación exacta de tokens, validada en el conjunto de pruebas del autor.
- Compatibilidad con tres backends de inferencia: BF16, NF4 y GGUF (este último con runtime nativo de LatentPort y un archivo GGUF local compatible).
- Gestión de contexto multi-turno: la model card reporta 72 de 72 aciertos en pruebas de recuerdo a dos turnos.
- Intervenciones de tres vías: 122 de 128 coincidencias con append exacto en el verificador de investigación en NF4.
- Ejecución de tareas de código y matemáticas heredadas del modelo base Qwen3.8-27B (6 de 8 en HumanEval y 3 de 8 en GSM8K en la comparación publicada).
- Capacidades de tool calling, agentes, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Gestión de memoria de contexto en agentes multi-turno: el modelo permite capturar el estado de una conversación o de un documento y combinarlo con un estado nuevo sin repetir el prefill de los tokens ya procesados, lo que reduce el coste de contexto en sesiones largas.
- Reutilización de contexto entre ramas de razonamiento: en un flujo de árbol de búsqueda o de múltiples hipótesis, se captura un estado izquierdo común y se combina con distintos estados derechos, manteniendo ambos snapshots disponibles para comparar o revertir.
- Servidores de inferencia con caché compartida: un servicio puede almacenar snapshots de system prompts o de documentación fija y combinarlos con el estado del usuario en cada petición, evitando recalcular el prefijo.
- Recuperación de contexto tras compactación: cuando un contexto se resume o se trunca, el estado derecho capturado con `model.live()` permite recomponer el contexto original sin retener los tokens de replay.
- Evaluación de fidelidad de contexto: los experimentos de recuperación exacta de tokens (9.504 tokens derechos recuperados en el suite de join en NF4) sirven para validar pipelines de memoria antes de desplegarlos en producción.
- Integración en pipelines de código y matemáticas: al heredar el base Qwen3.8-27B, el estado combinado puede alimentar tareas de generación de código o resolución de problemas aritméticos con el contexto ya compuesto.
- Investigación sobre estados latentes: el artefacto permite reproducir los experimentos del autor sobre combinación de estados y comparar el verificador de investigación (búsqueda amplia para tokens raros) con el runtime liberado (un solo readout y rechazo de tokens no verificables).

## Benchmarks y rendimiento

| Prueba | Resultado | Contexto |
|---|---|---|
| Recuperación de tokens derechos (suite de join, NF4) | 9.504 de 9.504 tokens recuperados | Verificador de investigación en NF4 |
| Intervenciones de tres vías | 122 de 128 coincidencias con append exacto | Verificador de investigación en NF4 |
| Recuerdo a dos turnos | 72 de 72 | Verificador de investigación en NF4 |
| Recuperación de tokens derechos (código y matemáticas) | 1.302 de 1.302 tokens | Puente de investigación |
| Coincidencia con finalización nativa | 16 de 16 ensayos de salida concisa | Puente de investigación |
| HumanEval | 6 de 8 casos superados | Comparación corta de código y matemáticas |
| GSM8K | 3 de 8 casos correctos | Comparación corta de código y matemáticas |

Nota: la model card indica que una generación de HumanEval alcanzó el límite de salida y que el verificador de investigación usó una búsqueda más amplia para tokens raros, mientras que el runtime liberado usa un único readout y rechaza tokens no verificables. No se han publicado resultados de benchmarks estándar (MMLU, etc.) del modelo base en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Depende del checkpoint base Qwen3.8-27B y del backend elegido (BF16, NF4 o GGUF Q4_K_M).
- GPU recomendadas: el ajuste del readout se realizó con Qwen congelado en NF4 sobre una NVIDIA L40S; el runtime GGUF requiere una instalación de PyTorch con CUDA para la ejecución en GPU.
- Cabe en GPU de consumo: no disponible. El release smoke test usó el archivo GGUF Q4_K_M de Bartowski, pero no se especifica el hardware de esa prueba.
- Opciones de despliegue: runtime LatentPort (`pip install "latentport[nf4]>=0.4.11"`, `latentport[bf16]`, `latentport[gguf]` con `latentport install-native`); CLI `latentport combine`; GGUF con runtime nativo de LatentPort y archivo local compatible. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han identificado en la información proporcionada modelos comparables de la misma categoría (readouts de combinación de estados KV). La comparación más cercana es con el checkpoint base y con el runtime de LatentPort:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LPCombine-Qwen3.8-27b | 10.490.880 (readout) sobre base 27B | no disponible | Recuperación exacta de 9.504 tokens; 122/128 en intervenciones de tres vías | Apache-2.0 (readout y runtime) | Hugging Face, 206 descargas, 1 like |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | No disponible en la información | Términos upstream de Qwen | Hugging Face |
| Qwen3.8-27B-Q4_K_M (Bartowski, GGUF) | 27B cuantizado | no disponible | Usado en el smoke test del release | Términos upstream | Hugging Face |

## Limitaciones y advertencias

- La operación reproduce el contexto derecho: cada activación almacenada debe mapear a un token único en el checkpoint activo; si no hay correspondencia, el runtime rechaza el token.
- Los snapshots antiguos deben recapturarse para obtener la caché de embeddings; los snapshots previos a 0.4.11 no disponen de esa funcionalidad.
- Ambos estados de entrada deben ser context-ready y compartir modelo, pesos, tokenizador, backend, ABI de estado y política de posición; cualquier discrepancia invalida la combinación.
- Para estados guardados hay que igualar los ajustes de posición y capacidad usados en la captura.
- El runtime liberado es más conservador que el verificador de investigación: usa un único readout y rechaza tokens no verificables, por lo que la recuperación puede ser menor que la reportada en los experimentos.
- Cualquier separador deseado debe insertarse antes de la captura.
- El artefacto del Hub no contiene los pesos del modelo base: el runtime carga los pesos fijados de Qwen por separado.
- La licencia Apache-2.0 cubre el readout y el runtime, pero el checkpoint base Qwen y los GGUF externos están sujetos a sus términos upstream, que deben revisarse para uso comercial.
- No se dispone de información sobre sesgos, riesgo de alucinación, idiomas soportados ni longitud de contexto en la documentación proporcionada.
- El repositorio tiene 0.0 GB de tamaño y 206 descargas, lo que sugiere un artefacto pequeño y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/latentport/LPCombine-Qwen3.8-27b
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/tree/37561816e66b5b9153b1b64c10968c18c1e6f4a0
- Repositorio fuente: https://github.com/LatentPort/latentport
- Paquete PyPI: https://pypi.org/project/latentport/
- Sitio del proyecto: https://latentport.com
- Perfil del autor: https://au.linkedin.com/in/simon-villani
- GGUF de referencia (Bartowski Q4_K_M): https://huggingface.co/bartowski/Qwen3.8-27B-GGUF/blob/87410e7b9a5c21e6ca70c0c9cc5237de909fe621/Qwen3.8-27B-Q4_K_M.gguf
- Validación cache-only: cache-only-validation.json (en el repositorio del modelo)
- Validación del runtime: runtime-validation.json (en el repositorio del modelo)
- Detalles de evaluación: evaluation.json (en el repositorio del modelo)
