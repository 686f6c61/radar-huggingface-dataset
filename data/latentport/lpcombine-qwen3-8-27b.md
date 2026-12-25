# latentport/LPCombine-Qwen3.8-27b

## Resumen

LPCombine-Qwen3.8-27b es un artefacto de pesos publicado por LatentPort (Simon P. Villani) que implementa una operación de combinación de estados de caché KV para el modelo base Qwen/Qwen3.8-27B. No es un modelo de lenguaje completo: el repositorio contiene únicamente los pesos del "readout" entrenado (matriz FP32 de peso y sesgo) que permite concatenar dos contextos precalculados —izquierdo y derecho— y devolver un nuevo estado reanudable, preservando ambos snapshots de entrada.

La operación resuelve un problema concreto de gestión de contexto en inferencia: fusionar dos cachés KV sin re-procesar el contexto derecho. La versión 0.4.11 de LatentPort almacena activaciones de embedding de entrada en los snapshots nuevos, de modo que la combinación cache-only recupera el contexto derecho emparejando esas activaciones contra la tabla de embeddings del modelo activo y lo reproduce. El readout se entrenó sobre 18.432 tokens sintéticos con Qwen congelado en NF4 sobre una NVIDIA L40S.

Es relevante ahora porque ofrece una primitiva de reutilización de contexto compatible con tres backends (BF16, NF4 y GGUF) bajo licencia Apache-2.0, lo que permite integrar memoria de contexto persistente y reutilizable en pipelines de inferencia sin modificar los pesos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Readout de combinación de estados sobre caché KV de Qwen3.8-27B (modelo base transformer; arquitectura interna del base no detallada en la información disponible) |
| Parametros totales | 10.490.880 parámetros en los pesos del artefacto (según metadatos del Hub; corresponde al readout, no al modelo base) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.8-27B) |
| Tipos de cuantizacion | BF16, NF4 y GGUF (compatibilidad declarada con los tres backends) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (readout y runtime); el checkpoint base Qwen y los GGUF externos se rigen por sus términos upstream |
| Formato de pesos | safetensors (model.safetensors, FP32) |

## Arquitectura y entrenamiento

LPCombine no es un transformer entrenado desde cero, sino un readout lineal supervisado que opera sobre estados de caché KV. Su función es tomar dos estados "context-ready" —izquierdo y derecho, en ese orden— que compartan modelo, pesos, tokenizador, backend, ABI de estado y política de posición, y producir un estado combinado reanudable. El snapshot resultante mantiene disponibles ambos snapshots de entrada.

El entrenamiento del readout se realizó sobre 18.432 tokens sintéticos con el modelo Qwen congelado en cuantización NF4 sobre una NVIDIA L40S. No se menciona RLHF, DPO ni ajuste por preferencias. La innovación técnica principal es el mecanismo de recuperación cache-only introducido en LatentPort 0.4.11: los snapshots nuevos guardan activaciones de embedding de entrada, y la combinación las empareja contra la tabla de embeddings del modelo activo para reproducir el contexto derecho; el modo `model.live()` omite los tokens de replay retenidos. Cada activación almacenada debe mapear a un token único del checkpoint activo, y el runtime liberado usa un único readout que rechaza todo token que no pueda verificar.

## Capacidades

- Combinación de dos estados de caché KV en un único estado reanudable, con orden izquierda-derecha fijado.
- Recuperación exacta de tokens del contexto derecho en modo cache-only, incluyendo metadatos de token y texto eliminados.
- Reutilización y gestión de contexto entre sesiones de inferencia sin re-procesar el contexto derecho.
- Compatibilidad con tres backends de cuantización: BF16, NF4 y GGUF.
- Integración mediante API Python (`lp.load_model`, `model.prefill`, `cache.snapshot`, `state.combine`, `model.session`) y CLI (`latentport combine`).
- Soporte de sesiones multi-turno sobre el estado combinado (`session.ask`).
- Las capacidades de generación de texto, razonamiento, código, matemáticas o tool calling dependen íntegramente del modelo base Qwen3.8-27B y no se detallan en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Memoria de contexto persistente entre sesiones: capturar el estado de una conversación o documento y combinarlo con un contexto nuevo para reanudar sin re-procesar el histórico completo, gracias a la recuperación exacta del contexto derecho.
- Atención al cliente multi-turno: mantener el estado de la ficha del cliente (izquierdo) y combinar el estado de la conversación en curso (derecho) en cada turno, con `session.combine` instalando el estado en la sesión activa.
- Pipelines RAG con contexto reutilizable: precalcular el estado del corpus recuperado y combinarlo con la consulta del usuario en lugar de reconstruir la ventana de contexto en cada petición.
- Agentica multi-paso: conservar el estado de la trayectoria del agente como snapshot izquierdo y añadir el resultado de cada herramienta como snapshot derecho, manteniendo trazabilidad de ambos estados.
- Evaluación y depuración de intervenciones de contexto: los datos publicados muestran 122 de 128 coincidencias con append exacto en intervenciones a tres bandas, lo que permite usar la combinación para comparar contrafactuales de contexto.
- Edición de contexto sin re-prefill: combinar un estado base con un fragmento corregido o actualizado (separador insertado antes de la captura) para sustituir información obsoleta en la ventana activa.
- Despliegue sobre GGUF en local: con `latentport[gguf]` y el runtime nativo (`latentport install-native`), usar la combinación sobre un archivo Qwen3.8-27B-Q4_K_M.gguf en equipos con GPU CUDA y PyTorch.
- Recuperación de tokens en contextos truncados: el verificador NF4 recuperó los 9.504 tokens derechos en la suite de join en held-out, lo que habilita escenarios de reconstrucción de contexto parcial.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a pruebas del verificador de investigación en NF4 y a la validación del runtime, no a benchmarks generales del modelo base.

| Prueba | Resultado |
|---|---|
| Recuperación de tokens derechos (NF4, suite de join held-out) | 9.504 de 9.504 tokens |
| Intervenciones a tres bandas frente a append exacto | 122 de 128 coincidencias |
| Pruebas de recuerdo a dos turnos | 72 de 72 |
| Recuperación de tokens derechos (comparación corta de código y matemáticas, puente de investigación) | 1.302 de 1.302 tokens |
| Coincidencia con la finalización nativa (16 pruebas de salida concisa) | 16 de 16 |
| HumanEval | 6 de 8 casos correctos (una generación alcanzó el límite de salida) |
| GSM8K | 3 de 8 casos correctos |

No se han publicado resultados de benchmarks generales del modelo base en la información disponible. La validación cache-only de 0.4.11 comprueba recuperación exacta y logits nativos de siguiente token tras restaurar un snapshot derecho sin metadatos de token y texto.

## Requisitos de hardware

- El artefacto del Hub contiene solo los pesos del readout (10.490.880 parámetros, FP32, ~0,0 GB en el repo), por lo que la VRAM necesaria la determina el modelo base Qwen3.8-27B y su cuantización.
- Backend NF4: requiere `pip install "latentport[nf4]>=0.4.11"` y una instalación de PyTorch con CUDA para el runtime de GPU. La magnitud exacta de VRAM no está disponible en la información proporcionada.
- Backend BF16: requiere `latentport[bf16]` y cargar los pesos Qwen fijados por separado; el consumo de VRAM no está cuantificado en la información disponible.
- Backend GGUF: requiere `latentport[gguf]`, `latentport install-native` y un archivo local compatible; la prueba de humo oficial usó Bartowski Q4_K_M de Qwen3.8-27B.
- El readout se entrenó en una NVIDIA L40S en NF4; no se publican cifras de latencia ni throughput.
- Cabeza en GPU consumista: no disponible (no se especifican requisitos mínimos por tarjeta).
- Opciones de despliegue: runtime nativo de LatentPort vía Python o CLI; la integración con vLLM, llama.cpp, Ollama o TGI no está documentada en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LPCombine-Qwen3.8-27b | 10.490.880 (readout) sobre Qwen3.8-27B | No disponible (hereda del base) | 122/128 intervenciones frente a append exacto; HumanEval 6/8; GSM8K 3/8 | Apache-2.0 (readout y runtime) | Hugging Face, 207 descargas, 1 like |
| Qwen/Qwen3.8-27B (base) | 27B (según el nombre del checkpoint) | No disponible | No disponible | Términos upstream de Qwen | Hugging Face |
| Bartowski Qwen3.8-27B-GGUF (Q4_K_M) | No disponible | No disponible | No disponible | Términos upstream | Hugging Face |

No se dispone de alternativas comparables de combinación de estados de caché KV en la información proporcionada.

## Limitaciones y advertencias

- La operación reproduce el contexto derecho; no es una fusión semántica ni un mecanismo de razonamiento.
- Cada activación almacenada debe mapear a un token único en el checkpoint activo; los tokens raros o ambiguos pueden provocar rechazo del token por parte del readout del runtime.
- Los snapshots antiguos deben recapturarse para obtener la caché de embeddings introducida en 0.4.11.
- Ambos estados de entrada deben compartir modelo, pesos, tokenizador, backend, ABI de estado y política de posición; cualquier desalineación invalida la operación.
- Para estados guardados, hay que ajustar los parámetros de posición y capacidad usados en la captura.
- Cualquier separador deseado debe insertarse antes de la captura; no se añade automáticamente.
- El verificador de investigación usó una búsqueda más amplia para tokens raros; el runtime publicado usa un único readout y rechaza lo que no puede verificar, por lo que sus resultados pueden ser inferiores a los de las cifras de investigación.
- La licencia Apache-2.0 cubre solo el readout y el runtime; el checkpoint base Qwen y los GGUF externos están sujetos a sus propios términos, que deben revisarse antes de uso comercial.
- No hay información sobre sesgos, alucinación ni cobertura idiomática del modelo base en la documentación proporcionada.
- Se requiere `latentport>=0.4.11` y, para el backend GGUF, un runtime nativo instalado aparte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/latentport/LPCombine-Qwen3.8-27b
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B/tree/37561816e66b5b9153b1b64c10968c18c1e6f4a0
- GGUF usado en la prueba de humo (Bartowski, Q4_K_M): https://huggingface.co/bartowski/Qwen3.8-27B-GGUF/blob/87410e7b9a5c21e6ca70c0c9cc5237de909fe621/Qwen3.8-27B-Q4_K_M.gguf
- Web de LatentPort: https://latentport.com
- Repositorio en GitHub: https://github.com/LatentPort/latentport
- Paquete en PyPI: https://pypi.org/project/latentport/
- Perfil del autor: https://au.linkedin.com/in/simon-villani
- Contacto: simon@latentport.com
- Artefactos de evaluación referenciados en la model card: `cache-only-validation.json`, `runtime-validation.json`, `evaluation.json`, `config.json` (en el repositorio del modelo)
