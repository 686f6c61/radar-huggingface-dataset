# DylpickleResearch/Agent-Venus-35BA3B-W4A16-AutoRound

## Resumen
Agent-Venus-35BA3B-W4A16-AutoRound es una cuantizacion de 4 bits del modelo inclusionAI/Agent-Venus-35BA3B, un fine-tune orientado a tareas de agente construido sobre Qwen/Qwen4-35B-A3B (arquitectura MoE de 35.000 millones de parametros totales y 3.000 millones activos, con capacidad de imagen-a-texto). La cuantizacion la publica el usuario DylpickleResearch y emplea AutoRound con pesos int4 simetricos (grupo de 128) y empaquetado `auto_round:auto_gptq`, con calibracion especifica para GPU Intel Arc Battlemage (Arc Pro B60, B65 y B70).

El checkpoint reduce el almacenamiento a 32,94 GiB (35,37 GB) y usa un diseno hibrido: los expertos enrutados y las capas MTP van en int4 g128, la tabla PLE de n-gramas en int4 g32, y el tronco y el codificador visual se conservan en BF16 sin perdida. Segun el autor, AutoRound reduce el error cuadratico medio de cuantizacion un 75,98% de media frente a RTN en las 41 capas, lo que hace viable ejecutar el modelo en una unica Arc Pro B60 de 24 GB con 64 GB de RAM del sistema.

Es relevante porque demuestra un flujo completo de cuantizacion para modelos MoE agenticos multilingues con vision en GPU de consumo profesional no habitual (Intel Battlemage), un nicho hasta ahora desatendido por los toolchains estandar como vLLM o llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (GDN, QSA), mezcladores HC, modulos MTP y tabla PLE de n-gramas; torre de vision |
| Parametros totales | 35.000 millones (35B-A3B) |
| Parametros activos | 3.000 millones (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | 196.608 tokens (segun ejemplo de arranque con `--context 196608`) |
| Tipos de cuantizacion | Expertos enrutados y MTP: int4 g128 simetrico (`auto_round:auto_gptq`); tabla PLE: int4 g32 con escalas FP16 por grupo; tronco y vision en BF16 sin perdida; KV cache `int8-v4` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (41 ficheros de expertos y MTP, 8 de PLE, 2 de tronco) en disposicion nativa Xenithium / B-Line |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura de Qwen/Qwen4-35B-A3B: Mixture of Experts con diez bloques recurrentes (40 capas, identificadas como L00 a L39 en los ficheros de expertos), gated delta network (GDN), attention con query-sparse (QSA) y mezcladores HC. El checkpoint del autor aade un modulo de prediccion multi-token (MTP) que actua como drafter para decodificacion especulativa (`--mtp self`) y una tabla PLE de n-gramas en int4 g32 con busqueda de recorte sobre escalas FP16. El tronco, el codificador visual, los embeddings, el `lm_head`, los routers y los expertos compartidos permanecen en BF16.

La cuantizacion aplica AutoRound con SignSGD durante 200 iteraciones, decaimiento lineal de learning rate y seguimiento del mejor loss por experto, optimizando desplazamientos de redondeo en [-0,5, 0,5] y recortes por grupo en [0,5, 1,0] con activaciones falsamente cuantizadas a 8 bits (grupo 128 para x, grupo 64 para la proyeccion SwiGLU). La calibracion se alinea con el router. No se documenta en la informacion proporcionada el proceso de post-entrenamiento del base (RLHF, DPO, numero de tokens), aunque se trata de un fine-tune agentico de inclusionAI.

## Capacidades
- Generacion de texto y razonamiento multi-paso orientado a agentes.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`).
- Soporte de decodificacion especulativa mediante capa MTP integrada o drafter externo compatible (Qwen4 DFlash-2 / DBlaze-V4 con `--drafter-feature attention-input`).
- Razonamiento de agente con contexto muy largo (hasta 196.608 tokens).
- Capacidad multilingue: no disponible.
- Tool calling y function calling: no documentado explicitamente en la informacion proporcionada, aunque el modelo base esta orientado a tareas de agente.
- Capacidades de thinking mode: no disponible.

## Casos de uso
- Agentes de automatizacion de escritorio y navegador: el modelo puede gestionar conversaciones de larga duracion y mantener el estado del plan gracias a sus 196.608 tokens de contexto y su soporte de imagen para inspeccionar capturas de pantalla.
- Atencion al cliente multimodal: permite recibir imagenes (capturas, tickets, fotografias de producto) junto con texto y responder en un mismo hilo, con baja huella de VRAM en una sola Arc Pro B60.
- Analisis de documentos extensos con imagenes: escaneo de contratos o informes que combinan paginas escaneadas y texto, aprovechando el contexto largo y el codificador visual conservado en BF16.
- Despliegue en estaciones de trabajo con GPU Intel: equipos con Arc Pro B60/B65/B70 pueden servir el modelo con Xenithium server en local, sin depender de CUDA, con 64 GB de RAM y `--ple-ram 1`.
- Agentes de investigacion con retrieval: el modelo puede actuar como planificador en pipelines RAG, generando busquedas y sintetizando resultados con el contexto amplio.
- Evaluacion e investigacion de cuantizacion: sirve como caso de referencia para estudiar la perdida de precision de AutoRound en MoE agenticos con tablas PLE de n-gramas y decodificacion especulativa.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la mejora de MSE frente a RTN por capa: media de -75,98% en las 41 capas (rango de -72,7% a -85,0%). La tabla completa queda truncada en la model card; las capas L00 a L34 se documentan con valores entre -72,7% y -76,9%.

## Requisitos de hardware
- VRAM para inferencia: 6,19 GiB de tronco y vision en BF16 mas cargas activas reducidas; con el diseño de Xenithium, el modelo cabe en una unica Arc Pro B60 de 24 GB con `--tp 1 --card 0 --slots 1 --context 196608 --kv int8-v4`.
- RAM del sistema: 64 GB recomendados; con `--ple-ram 1`, la tabla PLE (10,73 GiB) se mantiene en RAM del host.
- GPU recomendadas: Intel Arc Pro B60 (24 GB), B65 y B70 (Battlemage), con la pila Xenithium v0.5.0 o superior.
- Cabe en GPU de consumo: si, en Arc Pro B60 (24 GB) y superiores; no hay soporte documentado para GeForce RTX 4090 u otras GPU NVIDIA mediante esta distribucion.
- Opciones de despliegue: binario propio `xenithium-server` (documentado); no se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agent-Venus-35BA3B-W4A16-AutoRound (objeto) | 35B totales / 3B activos | 196.608 tokens | Mejora MSE -75,98% vs RTN; sin benchmarks publicados | Apache 2.0 | Hugging Face |
| inclusionAI/Agent-Venus-35BA3B (base) | 35B / 3B | no disponible | No disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (modelo origen) | 35B / 3B | no disponible | No disponible | no disponible | Hugging Face |

Otros modelos agenticos MoE de tamano comparable: no disponible en la informacion proporcionada.

## Limitaciones y advertencias
- El modelo es una cuantizacion int4 de un modelo agentico: aunque AutoRound minimiza el error de pesos, no se han publicado evaluaciones de calidad generativa posteriores a la cuantizacion.
- Compatibilidad restringida: la disposicion B-Line es nativa de Xenithium y Battlemage; no funciona en CUDA, ROCm ni en llama.cpp sin conversion previa.
- Idiomas soportados no documentados; el rendimiento multilingue no esta verificado.
- Riesgo de alucinacion y sesgos del modelo base: no cuantificado en la informacion proporcionada.
- La tabla PLE y los expertos en int4 requieren gestion explicita de memoria; un arranque sin `--ple-ram 1` puede elevar la VRAM por encima de los 24 GB de una B60.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el proceso de entrenamiento original de Qwen4 deben verificarse por separado.
- La decodificacion especulativa con drafter externo (DFlash-2 / DBlaze-V4) exige un checkpoint adicional y `--drafter-feature attention-input`; no se documenta su calidad.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad, usar con cautela en produccion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/DylpickleResearch/Agent-Venus-35BA3B-W4A16-AutoRound
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Repositorio de Xenithium: no disponible en la informacion proporcionada.
- Paper de AutoRound: no disponible en la informacion proporcionada.
