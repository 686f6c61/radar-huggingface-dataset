# halt95/Qwen4-35B-A3B-W4A16-Merlin

## Resumen

Qwen4-35B-A3B-W4A16-Merlin es una cuantizacion de 4 bits publicada por el usuario halt95 sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de 35B parametros con 3B activos por token y capacidad de vision. El checkpoint reduce los expertos enrutados a INT4 con receta Intel AutoRound, mantiene en BF16 el resto de componentes (torre de vision, routers, expertos compartidos, embeddings y capa MTP) y anade una tabla de embeddings n-gram de 20B parametros en FP8 E4M3 que reside en RAM de host. El resultado pesa 42,3 GiB y permite servir el contexto completo de 1.048.576 tokens en dos o cuatro RTX 3090 de 24 GB.

La relevancia de esta ficha esta en su orientacion a hardware consumer Ampere (sm86): frente a las alternativas que exigen A100/H100, este checkpoint esta pensado para ejecutarse con el motor propietario Merlin 3.0.2.5, que incorpora decodificacion especulativa con el drafter DFlash2, cache KV en FP8 con escalas calibradas y soporte de P2P entre GPUs. El dato de parametros reales en safetensors es de 56.823.261.843, superior a los 35B nominales del nombre por la inclusion de la tabla n-gram.

Es un artefacto de inferencia, no un modelo entrenado desde cero: no aporta datos nuevos de entrenamiento y su calidad depende integramente del modelo base. Su interes practico es demostrar que un MoE multimodal de esta escala puede desplegarse con contexto de un millon de tokens en GPUs de 24 GB, a costa de depender de un runtime no estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: Gated DeltaNet en 30 capas y atencion completa en 10 capas, con torre de vision y capa MTP |
| Parametros totales | 56.823.261.843 (safetensors); 35B nominales en el nombre, 3B activos por token |
| Parametros activos | 3B por token (256 expertos enrutados por capa, 40 capas) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | W4A16: expertos enrutados INT4 g128 simetrico (AutoRound); tabla n-gram PLE en FP8 E4M3; resto en BF16; cache KV en FP8 con escalas calibradas |
| Idiomas soportados | en (segun model card y metadatos) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), libreria vllm |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con una hibridacion poco habitual: 30 de sus 40 capas usan Gated DeltaNet, un mecanismo de atencion lineal recurrente, mientras que solo 10 capas mantienen atencion completa. Esta combinacion es la que hace viable el contexto de 1M tokens, ya que reduce el coste cuadratico de la atencion en la mayor parte de la profundidad. Cada capa enruta entre 256 expertos y activa aproximadamente 3B parametros por token. Incluye torre de vision, lo que habilita la pipeline image-text-to-text, y una capa MTP (multi-token prediction) que sirve como cabecera para decodificacion especulativa.

Esta publicacion concreta no entrena el modelo: aplica cuantizacion post-entrenamiento. Los expertos enrutados pasan a INT4 con granularidad de grupo 128 y simetria, siguiendo la receta Intel AutoRound; la tabla de embeddings n-gram PLE (20B parametros) se guarda en FP8 E4M3 con una unica escala global y se mantiene en RAM de host durante el servicio, lo que explica que el repo ocupe 86,4 GB frente a los 42,3 GiB de pesos en GPU. La capa MTP se conserva en BF16, incluidos sus expertos, para no degradar la especulacion. La cache KV se cuantiza a FP8 con escalas calibradas en `qsa_kv_scales.json`. No se dispone de informacion sobre el volumen de tokens de entrenamiento del modelo base, la composicion del dataset ni las fases de RLHF o DPO aplicadas.

## Capacidades

- Generacion de texto y razonamiento con modo thinking y esfuerzo configurable (los benchmarks se tomaron con thinking activado y esfuerzo alto).
- Procesamiento de imagen y texto de entrada (pipeline image-text-to-text) mediante torre de vision en BF16.
- Razonamiento multi-paso y cadenas largas de pensamiento, apoyado en el contexto de 1M tokens.
- Decodificacion especulativa mediante capa MTP y drafter DFlash2 del motor Merlin.
- Soporte de contexto extremadamente largo: pool de cache KV de 4.893.354 tokens en 4 GPU y 1.596.516 en 2 GPU.
- Servidor compatible con la API de OpenAI a traves de Merlin.
- Capacidades multilingues: la model card solo declara ingles; no hay evidencia de rendimiento en castellano.
- Tool calling y function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de repositorios completos: con 1M tokens de contexto se puede cargar un arbol de codigo extenso y hacer preguntas transversales sin troceado, aprovechando las capas Gated DeltaNet para mantener coste de atencion contenido.
- Procesamiento de documentos largos con imagenes: informes financieros, contratos escaneados o manuales tecnicos con figuras, usando la pipeline image-text-to-text para extraer y razonar sobre tablas y diagramas en una sola pasada.
- Asistentes de investigacion sobre corpus masivos: indexacion semantica sobre lotes de papers o expedientes donde la ventana de 1M evita pipelines RAG complejos y reduce perdida de contexto entre fragmentos.
- Despliegue on-premise con GPUs de consumo: laboratorios o pequenos equipos que ya disponen de 2 o 4 RTX 3090 pueden servir el modelo con P2P sin adquirir A100/H100, con 275-281 tok/s en un solo stream.
- Servicio multiusuario de baja concurrencia: con 8 streams simultaneos a 1.097-1.182 tok/s agregados, encaja en un backend interno de chat o asistencia a desarrolladores con SLA moderado.
- Prellenado de prompts largos en pipelines batch: los 9.004-15.040 tok/s de prefill en frio sobre 32K permiten procesar lotes de documentos largos en horas, no dias, en hardware consumer.
- Evaluacion de modelos multimodales y de contexto largo: util como banco de pruebas para investigadores que necesitan reproducir experimentos de long-context sin acceso a clústeres.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos publicados son de rendimiento de inferencia con el motor Merlin 3.0.2.5, thinking activado y esfuerzo alto:

| GPUs | Decode, un stream (4K / 1M) | 8 simultaneos | Prefill en frio (32K) | Contexto maximo |
|---|---|---|---|---|
| 4x RTX 3090 | 281 / ~272 tok/s | 1.182 tok/s | 15.040 tok/s | 1M |
| 2x RTX 3090 | 275 / ~270 tok/s | 1.097 tok/s | 9.004 tok/s | 1M |

Los 8 simultaneos corresponden a ocho streams con prompt de 4K. El prefill en frio se mide con prompt de 32K. Existe una bench card enlazada en el repositorio del motor con la metodologia completa.

## Requisitos de hardware

- VRAM: el checkpoint ocupa 42,3 GiB en total; una sola RTX 3090 de 24 GB no es suficiente.
- Configuraciones probadas: 2x RTX 3090 (24 GB) con P2P y pool KV de 1.596.516 tokens; 4x RTX 3090 con P2P y pool KV de 4.893.354 tokens.
- Requisito critico: P2P funcional entre tarjetas (`nvidia-smi topo -p2p r` debe mostrar `OK`); sin P2P el despliegue no esta soportado segun la model card.
- RAM de host: 69 GiB disponibles, de los cuales unos 20 GiB son para la tabla n-gram y el embedding de tokens.
- Disco: 42,3 GiB para el checkpoint, mas el motor y las caches.
- GPUs recomendadas: RTX 3090 (Ampere, sm86) es el objetivo declarado; existe una matriz de hardware en el repositorio de Merlin para otras tarjetas.
- Motor de despliegue: Merlin 3.0.2.5 (rama `merlin-v3.0.2.5`), con servidor compatible OpenAI en `127.0.0.1:8000`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI pese a la etiqueta de libreria `vllm`.
- Latencia y throughput: 275-281 tok/s en decodificacion de un stream; 1.097-1.182 tok/s con 8 streams; 9.004-15.040 tok/s de prefill en frio.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-W4A16-Merlin | 56,8B (35B nominales) | 3B | 1M | Apache-2.0 | 2-4x RTX 3090 | Cuantizado INT4, motor Merlin propietario |
| Qwen/Qwen4-35B-A3B (base) | 35B nominales | 3B | no disponible en esta ficha | Apache-2.0 | Multi-GPU de datacenter | Pesos originales, sin cuantizar; referencia de calidad |
| Alternativas de misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables de otros MoE comparables en la informacion proporcionada |

La comparacion de rendimiento con el modelo base no puede establecerse porque no hay benchmarks de calidad publicados para esta cuantizacion. Cualquier afirmacion sobre perdida de precision por INT4 requeriria evaluaciones que no constan.

## Limitaciones y advertencias

- Dependencia de un runtime no estandar: el checkpoint esta disenado para Merlin 3.0.2.5; la etiqueta `vllm` no implica compatibilidad directa con vLLM estandar.
- Requiere P2P entre GPUs; configuraciones sin P2P o con una sola tarjeta no estan soportadas.
- Consumo de RAM de host elevado (69 GiB) por la tabla n-gram en FP8; en la rama `ple-bf16` la tabla va en BF16 y el requisito de memoria aumenta.
- La cuantizacion INT4 de los expertos puede degradar la precision frente al modelo base; no hay evaluaciones publicadas que lo cuantifiquen.
- Idiomas: solo se declara ingles; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Riesgo de alucinacion: inherente a los modelos generativos; el contexto de 1M no elimina el problema y puede aumentar la confianza en recuperaciones erroneas dentro de ventanas muy largas.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad para esta cuantizacion.
- Tool calling y function calling no estan documentados; verificar antes de integrar en agentes.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y el motor Merlin tienen sus propias condiciones; revisar el LICENSE del repositorio y del motor.
- El checkpoint se publico en diciembre de 2026 y tiene 480 descargas y 6 likes: comunidad pequena, poca validacion externa.
- No se dispone de informacion sobre el dataset de entrenamiento del base, lo que limita la evaluacion de riesgos de contaminacion o sesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/halt95/Qwen4-35B-A3B-W4A16-Merlin
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Merlin: https://github.com/halt95/merlin-engine
- Bench card: https://github.com/halt95/merlin-engine/blob/merlin-v3.0.2.5/benchmarks/2026-12-06/Qwen4-35B-A3B-BENCH-CARD.md
- Changelog del motor: https://github.com/halt95/merlin-engine/blob/merlin-v3.0.2.5/docs/CHANGELOG.md
- Matriz de hardware: https://github.com/halt95/merlin-engine/blob/merlin-v3.0.2.5/docs/merlin/hardware-matrix.md
- Licencia: https://huggingface.co/halt95/Qwen4-35B-A3B-W4A16-Merlin/blob/main/LICENSE
