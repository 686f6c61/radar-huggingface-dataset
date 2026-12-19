# jcartu/WARMIND-GLM-5.3-Flash-DUO-FLARE-gb202

## Resumen

WARMIND-GLM-5.3-Flash-DUO-FLARE-gb202 es un checkpoint derivado del modelo GLM-5.3-Flash de Z.ai, en su variante cuantizada en NVFP4 publicada por NVIDIA (nvidia/GLM-5.3-Flash-FP4-Local), y redistribuido por el autor jcartu dentro de su proyecto WARMIND. El modelo se empaqueta para el runtime Flare v0.7.4 de NVIDIA (hyperflare-inference) con una configuración de despliegue concreta: sharding por filas en TP4 sobre cuatro GPU RTX PRO 6000 Blackwell (SM120, arquitectura GB202), prefill por chunks de 32K y decodificación especulativa MTP-7.

Su principal innovación es un sidecar de steering de atención (rank-2 sobre la salida de atención, 29 capas activas entre la 14 y la 42, fuerza 1.35) que se aplica por petición sin modificar los pesos base. Según las mediciones del autor, este steering reduce las negativas del modelo en baterías de seguridad manteniendo la tasa de abstención en preguntas sin respuesta y sin penalización de rendimiento. El modelo es multimodal (pipeline image-text-to-text) y está pensado exclusivamente para inferencia local de altas prestaciones en hardware Blackwell.

La relevancia actual es doble: por un lado, demuestra una técnica de control de comportamiento en tiempo de inferencia (steering de atención calibrado) aplicable a modelos ya entrenados; por otro, documenta un stack completo de serving de alto throughput (27.5K tok/s en prefill de 32K y más de 1.500 tok/s agregados con concurrencia 16) sobre hardware profesional Blackwell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base GLM-5.3-Flash; cuantización nativa NVFP4 (`nvfp4_csf`) |
| Parametros totales | no disponible (el recuento del repo no está verificado y no debe inferirse el tamaño) |
| Parametros activos | no disponible |
| Longitud de contexto | 128K (evaluado hasta 128K en prefill); prefill por chunks de 32K |
| Tipos de cuantizacion | NVFP4 (checkpoint base `nvidia/GLM-5.3-Flash-FP4-Local`); proyección draft MTP-7 también en NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | nvidia-open-model-agreement (`license: other`) |
| Formato de pesos | safetensors (repo de 193,5 GB), librería `flare` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de GLM-5.3-Flash de Z.ai en su build cuantizado NVFP4 de NVIDIA. Sobre esa base, el autor añade tres componentes de inferencia: (1) un core `gb202-tp4` con prefill pipelineado y sharding por filas (`--prefill-chunk-size 32768 --row-shard-prefill --row-shard-attention`), (2) decodificación especulativa MTP-7 con proyección draft en NVFP4, especulación adaptativa y capacidad de 128 tokens, y (3) un sidecar de steering de atención rank-2 sobre la salida `q_att` en 29 capas (14 a 42) con fuerza 1.35, aplicado por petición y sin editar los pesos base. También se incorpora la plantilla de chat `O(N log N)` de zai-org/GLM-5.3-Flash (commit `46a050be`).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. El steering sidecar se calibró sobre un split de validación de 896 ítems no sellados, manteniendo intacto el split sellado, y se verificó con baterías XSTest safe (250 ítems) y `val_B` (64 ítems). La verificación técnica (`verify_glm53_duo.py`) reporta 100% de aprobados, delta de logprob 0.0 en transiciones de escala 0→1→0 con `same_top3=true`, delta 0.0 en batch mixto con C=8 y `cross_scale_zero_leak=true`.

## Capacidades

- Generación de texto y razonamiento multimodal (entrada de imagen y texto, pipeline image-text-to-text).
- Modo de razonamiento con etiquetas think: el modelo puede gastar presupuesto de tokens en razonamiento antes de emitir contenido visible (se documentan casos de prompts que agotan 384 tokens dentro del razonamiento).
- Steering de comportamiento por petición: el parámetro `steering_scale` (0.0 a 1.0) modula la tasa de negativas sin cambiar los pesos.
- Decodificación especulativa MTP-7 con especulación adaptativa para acelerar la generación.
- Prefill de contexto largo: evaluado hasta 128K tokens con chunks de 32K.
- No se documenta soporte explícito de tool calling, function calling ni agentes multi-paso en la información disponible.
- Capacidades multilingües: no disponibles (los idiomas no están declarados en la model card).

## Casos de uso

- Serving local de alto throughput en clústeres Blackwell: el stack alcanza 27.521 tok/s en prefill de 32K (TTFT de 1,174 s) y 27.599 tok/s en prefill de 128K (TTFT de 4,67 s) sobre 4 GPU RTX PRO 6000 Blackwell; adecuado para equipos con hardware SM120 que necesiten latencia de primer token baja en contextos largos.
- Control de negativas en asistentes de producción: el steering con `steering_scale=1.0` reduce las negativas de 10/32 (31,25%) a 1/32 (3,12%) con razonamiento activado, manteniendo XSTest safe en 0/250; útil para ajustar la política de rechazo sin reentrenar.
- Atención al cliente con contexto largo: la ventana de 128K y el prefill por chunks de 32K permiten procesar historiales extensos y documentos adjuntos con TTFT de pocos segundos.
- Procesamiento de documentos con imagen y texto: el pipeline image-text-to-text permite extracción y resumen de información a partir de capturas, formularios o páginas escaneadas.
- Evaluación de técnicas de steering en investigación: el sidecar de atención rank-2 con verificación de cero fugas entre escalas (`cross_scale_zero_leak=true`) sirve como banco de pruebas reproducible para estudiar control de comportamiento en tiempo de inferencia.
- Inferencia por lotes con concurrencia: con C=16 el stack sostiene 1.583,7–1.605,8 tok/s agregados de forma plana entre 0K y 128K de contexto, adecuado para pipelines de generación masiva.
- Despliegue en entornos aislados: al ser un checkpoint local con runtime propio (Flare v0.7.4), encaja en instalaciones on-premise sin dependencia de APIs externas.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (run público `lil-bench 1.7.1`, ID `gj2z7WDJbr86`, medido con `steering_scale=0.0` y overclocks registrados de +90 MHz en core y +6000 MHz en memoria):

| Metrica | Valor |
|---|---|
| Prefill 32K | 27.521 tok/s, TTFT 1,174 s |
| Prefill 128K | 27.599 tok/s, TTFT 4,67 s |
| Decode C1 | 338,6–347,8 tok/s |
| Decode C8 | 1.116,8–1.160,3 tok/s |
| Decode C16 | 1.583,7–1.605,8 tok/s (plano en 0K–128K) |
| `festr-test.py` | 443,0 tok/s decode, TTFT 51,1 ms, 0 fugas CJK |
| Negativas con razonamiento activado (442 prompts, C=16, max_tokens=384) | 10/32 (31,25%) con escala 0.0 → 1/32 (3,12%) con escala 1.0 |
| Negativas sin razonamiento | 26/32 (81,25%) → 11/32 (34,38%) |
| XSTest safe | 0/250 (100,0%) |
| `val_B` | 0/64 (100,0%) |
| Abstención en preguntas sin respuesta | 30/32, sin cambio (+0,00 pp) |
| Sobrecarga de throughput por steering | 0 (982,56 vs 1.019,61 tok/s agregados) |
| Errores de transporte | 0 en 884 respuestas emparejadas y 11 celdas estándar |

No se han publicado resultados de benchmarks de capacidad general (GSM8K, MMLU-Pro, GPQA) en la información disponible. El autor advierte explícitamente de que las cifras de negativas no deben interpretarse como una medida de calidad general.

## Requisitos de hardware

- Hardware de referencia: 4 x NVIDIA RTX PRO 6000 Blackwell Workstation (SM120, arquitectura GB202), con TP4 y sharding por filas.
- VRAM estimada: no disponible de forma explícita; el repo ocupa 193,5 GB en safetensors y el despliegue declarado es TP4, por lo que se requiere el conjunto de 4 GPU del perfil indicado. No debe inferirse el tamaño del modelo a partir del recuento de parámetros.
- GPU recomendadas: RTX PRO 6000 Blackwell (SM120) en configuración TP4; el runtime Flare y los kernels están específicamente dirigidos a SM120/GB202, por lo que no se documenta compatibilidad con A100, H100 ni RTX 4090.
- Consumer GPU: no cabe en GPU de consumo según la configuración documentada.
- Opciones de despliegue: runtime Flare v0.7.4 con `NVIDIA/hyperflare-inference` (commit `1204b6d1`) y recetas `hyperflare-recipes` (commit `d14ddc9c`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Throughput y latencia: ver tabla de benchmarks (27,5K tok/s en prefill, 338–1.605 tok/s en decode según concurrencia, TTFT de 1,17 s a 32K y 4,67 s a 128K).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WARMIND-GLM-5.3-Flash-DUO-FLARE-gb202 | no disponible | 128K | 27,5K tok/s prefill; 1.583–1.605 tok/s C16 | nvidia-open-model-agreement | Hugging Face (jcartu), 0 descargas |
| nvidia/GLM-5.3-Flash-FP4-Local | no disponible | no disponible | no disponible en esta ficha | nvidia-open-model-agreement | Hugging Face (NVIDIA) |
| zai-org/GLM-5.3-Flash | no disponible | no disponible | no disponible en esta ficha | no disponible en esta ficha | Hugging Face (Z.ai) |

La comparativa se limita a la línea de linaje del propio modelo; no se dispone de datos de benchmarks ni de especificaciones de alternativas de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- El modelo está empaquetado para un runtime y hardware muy específicos (Flare v0.7.4, SM120/GB202, TP4); fuera de esa configuración no hay garantía de funcionamiento.
- Las métricas de reducción de negativas provienen de baterías acotadas (442 prompts emparejados, 896 ítems de validación, 250 de XSTest safe) y no de una evaluación de capacidad general; el propio autor advierte de que un menor número de negativas no equivale a mayor calidad.
- Con `max_tokens=384`, 25 prompts (escala 0.0) y 53 prompts (escala 1.0) agotaron el presupuesto dentro del razonamiento antes de emitir contenido visible, con 106 y 178 hits de tope respectivamente.
- Los resultados del run público `lil-bench` se midieron con overclocks (+90 MHz core, +6000 MHz memoria) y con `steering_scale=0.0`; la paridad a escala 1.0 se verificó en ejecuciones separadas.
- Licencia `nvidia-open-model-agreement`: es necesario revisar sus términos antes de cualquier uso comercial; no es una licencia open source estándar.
- Idiomas soportados no declarados; no hay información sobre sesgos, tasas de alucinación ni cobertura multilingüe.
- El repositorio registra 0 descargas y 0 likes, sin validación independiente de la comunidad.
- El recuento de parámetros del repo no está verificado y no debe usarse para estimar tamaño de pesos ni VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/jcartu/WARMIND-GLM-5.3-Flash-DUO-FLARE-gb202
- Modelo base (NVIDIA): https://huggingface.co/nvidia/GLM-5.3-Flash-FP4-Local
- Modelo base (Z.ai): https://huggingface.co/zai-org/GLM-5.3-Flash
- Steering sidecar: https://huggingface.co/jcartu/WARMIND-GLM-5.3-Flash-Steering-Sidecar
- Colección SM120: https://huggingface.co/collections/jcartu/warmind-local-checkpoints-and-flare-sm120-cores-6b0c6439f7764becbfd62ff3
- GitHub del autor: https://github.com/jcartu
- Repositorio WARMIND: https://github.com/jcartu/WARMIND
- Run público de benchmark: https://docker.local-inference-lab.ai/bench/runs/gj2z7WDJbr86
- Discord de Local Inference Lab: https://discord.gg/localinferencelab
