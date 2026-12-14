# ai-ecoverse/Dexter-1-0.8B-ONNX

## Resumen

Dexter-1 0.8B es un modelo vision-language-action (VLA) desarrollado por Steelman Labs que traduce una instruccion corta en lenguaje natural, junto con capturas de pantalla, en acciones concretas del cursor del raton. Este repositorio concreto, publicado por ai-ecoverse, contiene una exportacion a ONNX del modelo base SteelmanLabs/Dexter-1-0.8B (revision `96ffac4`) disenada para ejecutarse directamente en una pestana de navegador mediante onnxruntime-web sobre WebGPU, sin necesidad de servidor ni del cliente oficial de los autores.

El modelo opera en pasos sin estado: cada paso consume una secuencia de aproximadamente 1.100 tokens que incluye el prompt con la instruccion, un par temporal de capturas de pantalla (la mas reciente y otra de al menos 200 ms antes), un recorte de fovea de 224 px alrededor del cursor reescalado a 672 px, 60 estados previos del cursor (2 segundos a 30 Hz) y 4 tokens de cabeza aprendidos. La salida son coordenadas del puntero, un estado de tarea (en progreso, completada, imposible), un gesto (mover, mantener, clic, doble clic, clic derecho, scroll arriba, scroll abajo) y un mapa de calor.

Es relevante porque demuestra que un agente de control de interfaz grafica puede desplegarse integramente en el cliente, en un navegador, con pesos cuantizados a Q8 y un decodificador de 24 capas. La exportacion incluye dos variantes (fp16 de 1.202 MB y q8 de 734 MB) y una ruta WebGPU independiente en JavaScript puro, lo que abre la puerta a automatizacion de escritorio ligera sin infraestructura de servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder de 24 capas con atencion lineal (LinearAttention), CausalConvWithState, GatedRMSNorm, RotaryEmbedding y SkipSimplifiedLayerNormalization; vision encoder con reescalado y parcheado en GPU; m-RoPE para posiciones visuales |
| Parametros totales | 0,8B (segun nombre del modelo; no se detalla desglose exacto) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como ventana fija; cada paso procesa secuencias de ~1.100 tokens |
| Tipos de cuantizacion | fp16 (vision y step), q8 (step), ruta WebGPU Q8; q4 no se ofrece por perdida de precision en gestos |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (vision_fp16.onnx, step_fp16.onnx, step_q8.onnx), binario de embeddings fp16, indice webgpu.json con .onnx_data |

## Arquitectura y entrenamiento

El modelo es un transformer decoder de 24 capas con innovaciones orientadas a eficiencia en inferencia: usa atencion lineal (LinearAttention y LinearAttentionGate), convoluciones causales con estado (CausalConvWithState), normalizacion GatedRMSNorm y SkipSimplifiedLayerNormalization. La parte visual no es un encoder ViT clasico en el grafo exportado: `vision_fp16.onnx` realiza en la GPU el reescalado bilineal antialias, el recorte de fovea, la normalizacion y el parcheado, emitiendo directamente `frame_tokens` y `fovea_tokens` de dimension 1024. Las posiciones visuales usan m-RoPE con tablas rotatorias propias.

La secuencia se ensambla mediante un `gather_index` sobre un banco de embeddings que concatena texto (256 filas), estado (60 filas), fovea, cabeza (4 filas), frame y relleno. El decodificador consume `position_ids` de forma `[3, 1, L]`, `image_positions`, `image_sizes`, `crop_mask` y `prompt_mask`, y produce tres cabezas: `pointer_xy`, `status_logits` (3 clases) y `gesture_logits` (7 clases), mas un `heatmap`. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO; la model card del repositorio exportado no los detalla.

## Capacidades

- Control de cursor a partir de una instruccion corta en lenguaje natural sobre capturas de pantalla.
- Prediccion de coordenadas del puntero en coordenadas unitarias.
- Clasificacion de estado de tarea: en progreso, completada, imposible.
- Clasificacion de gesto entre 7 clases: mover, mantener, clic, doble clic, clic derecho, scroll arriba, scroll abajo.
- Procesamiento temporal: compara la captura mas reciente con otra de al menos 200 ms antes para inferir movimiento.
- Atencion de fovea: recorte de 224 px alrededor del cursor reescalado a 672 px para precision local.
- Historial de 60 estados de cursor (2 s a 30 Hz) con marcas temporales cada cuatro filas.
- Ejecucion en navegador via onnxruntime-web sobre WebGPU, o mediante ruta WebGPU independiente en JavaScript.
- No soporta tool calling ni function calling en el sentido de APIs de LLM; su "accion" es el control del puntero.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Automatizacion de tareas de escritorio en sandbox: el modelo puede ejecutar instrucciones como "abre el menu de ajustes" sobre una pagina aislada o escritorio virtual, leyendo capturas y emitiendo clics y movimientos de cursor. Es adecuado por su bajo coste (734 MB en Q8) y su ejecucion en el cliente.
- Pruebas de interfaz automatizadas: integrado en un pipeline de QA, el modelo puede simular interacciones de usuario reales (doble clic, scroll, clic derecho) sobre builds de aplicaciones web, comparando el estado de tarea devuelto para detectar flujos rotos.
- Demos interactivas en navegador: al ejecutarse con onnxruntime-web sobre WebGPU, permite publicar una demo de agente GUI sin backend, usando peticiones HTTP range para cargar solo las filas de embeddings necesarias.
- Asistentes de accesibilidad: un usuario con movilidad reducida podria dictar una instruccion corta y el modelo traducirla en movimientos precisos del cursor sobre un escritorio virtual, con la fovea mejorando la precision en objetivos pequenos.
- Investigacion en agentes VLA: sirve como banco de pruebas reproducible para estudiar politicas de control de cursor sin estado, con pesos ONNX y un host de referencia en JavaScript.
- Automatizacion de tareas repetitivas en VM: en un entorno virtual aislado, el modelo puede encadenar pasos (mover, clic, scroll) guiado por el estado de tarea, adecuado por su naturaleza sin estado y su bajo requisito de memoria.
- Prototipado de agentes de computer-use en el borde: al no requerir servidor, permite experimentar con control de GUI en dispositivos con GPU integrada y navegador moderno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la variante fp16 ocupa 1.202 MB en disco; la q8, 734 MB. La VRAM en ejecucion depende del backend, pero cabe holgadamente en GPUs de consumo con 4 GB o mas.
- GPU recomendadas: cualquier GPU con soporte WebGPU en navegador (integradas modernas, Apple Silicon, NVIDIA RTX serie 30/40, AMD RDNA 2+). Para la ruta ONNX nativa, GPU con onnxruntime 1.31 o superior.
- Cabe en GPU de consumo: si, en la mayoria de GPUs integradas y dedicadas recientes con WebGPU.
- Opciones de despliegue: onnxruntime-web sobre WebGPU, onnxruntime nativo (web, node o Python) version 1.31+, y la ruta WebGPU independiente `host/webgpu.js`. Requiere HTTPS o loopback con HTTP byte ranges habilitados para la tabla de embeddings.
- Latencia y throughput: no disponibles; el host reproduce cada gesto como 4 filas de cursor separadas 33 ms, lo que sugiere una cadencia de accion de ~132 ms por gesto, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dexter-1 0.8B (esta exportacion) | 0,8B | ~1.100 tokens por paso | VLA para control de cursor, ONNX/WebGPU | apache-2.0 | Hugging Face (ONNX) |
| SteelmanLabs/Dexter-1-0.8B | 0,8B | no disponible | VLA original con servidor y cliente propios | no disponible en esta ficha | Hugging Face |
| Alternativas VLA de proposito general | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- El modelo controla el cursor real: debe ejecutarse solo contra pantallas en las que se acepte que se haga clic (pagina en sandbox, escritorio virtual o VM).
- Sin estado entre pasos: no mantiene memoria interna; toda la historia se reconstruye en cada secuencia de ~1.100 tokens.
- Solo ingles: las instrucciones deben formularse en ingles.
- La cuantizacion q4 no se ofrece porque alteraba decisiones de gesto y desplazaba el puntero varios pixeles en las pantallas de paridad.
- Requiere onnxruntime 1.31 o superior y WebGPU; navegadores sin soporte no podran ejecutarlo.
- El host enmascara clic derecho y ambos scrolls mientras el boton izquierdo esta pulsado, lo que limita combinaciones de gestos.
- Riesgo de alucinacion de acciones: puede emitir clics o movimientos no deseados si la instruccion es ambigua o la captura no refleja el estado real.
- No se detallan sesgos conocidos ni evaluaciones de robustez en la informacion disponible.
- Licencia apache-2.0 permite uso comercial, pero la responsabilidad sobre acciones del cursor en produccion recae en el integrador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ai-ecoverse/Dexter-1-0.8B-ONNX
- Modelo base: https://huggingface.co/SteelmanLabs/Dexter-1-0.8B
- Repositorio GitHub de los autores: https://github.com/Steelman-Labs/dexter
