# dendriteholdings/Ingot-VII-27B-MLX-2bit

## Resumen

Ingot-VII-27B-MLX-2bit es una cuantización ternaria de 2 bits del modelo Prism ML Ternary Bonsai 2 27B, empaquetada para Apple Silicon mediante la librería MLX. El modelo procede de Ingot, un subnet de Bittensor en el que distintos mineros compiten por producir la copia cuantizada que más se aproxima al modelo profesor original en BF16; la variante que aquí se documenta fue la ganadora de esa competición y se publica como espejo público. El resultado es un modelo de 27.359.638.768 parámetros (unos 27,36 mil millones) que ocupa 8,6 GB en disco gracias a un esquema de 2,25 bits por peso.

La relevancia de esta ficha es doble. Por un lado, demuestra que es viable ejecutar un modelo de clase 27B en hardware de consumo Apple con un consumo de memoria muy contenido. Por otro lado, ilustra una metodología de cuantización competitiva y verificable: el validador mide la divergencia KL y la distancia de estados ocultos frente al profesor, de modo que la calidad de la cuantización no es una promesa del autor sino una métrica reproducible. El modelo base pertenece a la familia Qwen3.5 (según la referencia interna `prism_hadamard_qwen35`) y conserva la torre de visión, el tokenizador y los vectores de signo Hadamard del paquete original de Prism ML.

La información pública es escasa en varios frentes: no se declara licencia, no se especifican idiomas soportados y no hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). Esta ficha refleja fielmente esa ausencia de datos en lugar de rellenarla con estimaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, layout `prism_hadamard_qwen35`), con torre de visión |
| Parametros totales | 27.359.638.768 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria de 2 bits (códigos ternarios + escala fp16 y sesgo por bloque de 128 pesos), 2,25 bits por peso efectivos |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX affine 2-bit), 8,60 GB en un único `model.safetensors` |

## Arquitectura y entrenamiento

El modelo es un transformer denso de aproximadamente 27,36 mil millones de parámetros, derivado de Prism ML Ternary Bonsai 2 27B, que a su vez se apoya en la familia Qwen3.5. La innovación central no está en la arquitectura sino en el esquema de cuantización: cada bloque de 128 pesos conserva sus códigos ternarios y una escala en fp16, de modo que cada peso decodifica exactamente al mismo valor que emplea el kernel GGUF del modelo gemelo. El empaquetado MLX traduce esos bloques a valores affine de 2 bits con escala `d` y sesgo `−d`, sin pérdida respecto al original.

El proceso de entrenamiento relevante aquí es el ajuste fino de cuantización realizado por el minero ganador (hotkey `5HKne1BL4xabTsbdSyMDK3Q17W8VeuN4CNUbjozffniU11sT`, uid 187): mantiene los códigos ternarios y reajusta las escalas por bloque y los pesos de normalización para acercar la salida al profesor Qwen3.8-27B en BF16. No se documentan datos de preentrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO. La torre de visión, la configuración, el tokenizador y los vectores de signo Hadamard provienen del paquete original de Prism ML y no se modifican en la competición.

## Capacidades

- Generación de texto y conversación multi-turno, según el pipeline declarado (`text-generation`, `conversational`).
- Razonamiento y conocimiento general heredados del modelo profesor Qwen3.8-27B, aunque degradados por la cuantización ternaria.
- Procesamiento de imágenes: el paquete conserva la torre de visión de Prism ML, por lo que se espera soporte multimodal, si bien la model card no detalla su comportamiento.
- Generación de código: la model card menciona explícitamente prompts de código en sus mediciones de velocidad, lo que sugiere uso previsto en este dominio.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte explícito de agentes o razonamiento multi-paso.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- No se menciona modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Inferencia local en Mac con memoria unificada: con 8,6 GB de pesos, el modelo cabe holgadamente en equipos Apple Silicon de 16 GB o más, lo que permite desplegar un 27B en un portátil sin GPU dedicada. Es el escenario natural del paquete MLX.
- Servicio de API compatible con OpenAI en estaciones de trabajo Apple: mediante `mtplx serve`, el modelo se expone como endpoint HTTP, lo que facilita integrarlo en herramientas existentes que ya consumen la API de OpenAI sin reescribir clientes.
- Prototipado de asistentes conversacionales: la ventana de contexto no está documentada, pero la naturaleza del modelo base (Qwen3.5) sugiere conversaciones multi-turno; conviene validar empíricamente el límite antes de producción.
- Generación de código asistida en local: la model card mide velocidad con prompts de código y el modelo alcanza unos 90 tok/s con el drafter especulativo, lo que lo hace utilizable en asistentes de autocompletado o revisión de código en el propio equipo.
- Evaluación de técnicas de cuantización: al publicarse métricas KL y de distancia de estados ocultos frente al profesor, el modelo sirve como referencia reproducible para investigadores que estudian el impacto de la cuantización ternaria en la calidad.
- Experimentación con decodificación especulativa: junto con el drafter `Ingot-27B-DFlash2-MLX`, permite medir el rendimiento de esquemas de verificación especulativa en hardware Apple.
- Investigación sobre incentivos en subnets de Bittensor: el modelo es un artefacto verificable de un mecanismo de competición, útil para estudiar cómo se seleccionan y validan cuantizaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card solo aporta métricas de fidelidad frente al profesor y de velocidad.

| Metrica | Este modelo | El "king" al que supero |
|---|---|---|
| KL(profesor ‖ modelo) por token de respuesta | 0,10548 | 0,10738 |
| Distancia de estados ocultos \|h − h_teacher\| / \|h_teacher\| (media cada 8 capas) | 0,3297 | 0,3349 |

Velocidad de decodificación (batch 1, Mac Studio M3 Ultra, GPU de 80 núcleos, 512 GB):

| Motor | Modo | tok/s |
|---|---|---|
| Servidor MTPLX 2.12 (mlx 0.32) | plano | 55,3 |
| mlx-lm 0.31 con kernels ternarios de MTPLX, en proceso | plano | 59,9 |
| Con drafter DFlash 2 (MLX) | especulativo, greedy | ~73 (hasta ~90 en código) |
| Gemelo GGUF en fork de llama.cpp de Dendrite | plano | 56,4 |
| Gemelo GGUF en RTX PRO 6000 | plano | 137 |

## Requisitos de hardware

- VRAM/memoria unificada: 8,6 GB solo para los pesos; con overhead de contexto y activaciones, un mínimo realista de 12-16 GB de memoria unificada.
- Cabe en GPUs de consumo Apple Silicon: cualquier Mac con 16 GB o más de memoria unificada debería poder cargarlo; el rendimiento medido se ha obtenido en un M3 Ultra.
- GPU dedicadas: el paquete MLX está pensado para Apple Silicon; para NVIDIA existe el gemelo GGUF `Ingot-VII-27B-Q2`, que alcanza 137 tok/s en una RTX PRO 6000.
- Despliegue: MTPLX (`pip install mtplx`, servidor compatible con OpenAI); también es posible cargarlo en proceso con mlx-lm 0.31 usando los kernels ternarios de MTPLX. mlx-lm estándar no carga el layout `prism_hadamard_qwen35`.
- Decodificación especulativa: opcional con `dendriteholdings/Ingot-27B-DFlash2-MLX`, que eleva la decodificación de 59 a unos 73 tok/s en el M3 Ultra.
- Latencia y throughput: ~55-60 tok/s en decodificación plana en M3 Ultra; ~73-90 tok/s con drafter. No se dispone de datos de prefill ni de throughput con batch mayor que 1.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Ingot-VII-27B-MLX-2bit | 27,36 B | Ternaria 2 bits (2,25 bpw) | no disponible | no disponible | Apple Silicon (MLX) |
| Ingot-VII-27B-Q2 (gemelo GGUF) | 27,36 B | Ternaria 2 bits | no disponible | no disponible | llama.cpp (fork Dendrite), NVIDIA y CPU |
| Prism ML Ternary Bonsai 2 27B | 27,36 B | Ternaria 2 bits | no disponible | no disponible | GGUF y MLX |
| Qwen3.8-27B (profesor) | ~27 B | BF16 | no disponible | no disponible | GPU de centro de datos |

La comparación más informativa es contra el propio profesor en BF16: la cuantización ternaria introduce una divergencia medible (KL de 0,105 por token) pero mantiene una fidelidad razonable. Frente al gemelo GGUF, el paquete MLX ofrece velocidad similar en Apple Silicon (55-60 frente a 56 tok/s), mientras que el GGUF escala mucho mejor en NVIDIA.

## Limitaciones y advertencias

- La cuantización ternaria de 2 bits degrada la calidad respecto al profesor BF16; la KL de 0,105 por token es una divergencia no trivial que puede manifestarse en tareas sensibles a matices.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad ni de calibración; al ser una cuantización agresiva, la degradación puede ser mayor en razonamiento de varios pasos.
- Licencia no declarada: no hay garantía explícita de uso comercial. Conviene contactar con el autor o con Prism ML antes de desplegarlo en producción.
- Idiomas no declarados: no se puede asumir un rendimiento multilingüe homogéneo.
- Longitud de contexto no disponible: hay que determinarla empíricamente antes de diseñar aplicaciones que dependan de ventanas largas.
- Dependencia de herramientas específicas: mlx-lm estándar no carga el layout; es necesario MTPLX o los kernels ternarios correspondientes, lo que limita la portabilidad.
- Sin cabecera MTP en este repositorio: la decodificación es de un token por paso salvo que se añada el drafter DFlash 2.
- Procedencia comunitaria: es un ajuste fino de cuantización producido por un minero de Bittensor, no un modelo entrenado desde cero; la responsabilidad sobre sesgos y datos subyacentes recae en el modelo base.
- Trazabilidad limitada: la model card no documenta el dataset de ajuste ni el procedimiento exacto de reajuste de escalas.

## Enlaces

- [Hugging Face: dendriteholdings/Ingot-VII-27B-MLX-2bit](https://huggingface.co/dendriteholdings/Ingot-VII-27B-MLX-2bit)
- [Gemelo GGUF: dendriteholdings/Ingot-VII-27B-Q2](https://huggingface.co/dendriteholdings/Ingot-VII-27B-Q2)
- [Modelo base: prism-ml/Ternary-Bonsai-2-27B-mlx-2bit](https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-mlx-2bit)
- [Modelo base en GGUF: prism-ml/Ternary-Bonsai-2-27B-gguf](https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf)
- [Drafter especulativo: dendriteholdings/Ingot-27B-DFlash2-MLX](https://huggingface.co/dendriteholdings/Ingot-27B-DFlash2-MLX)
- [MTPLX (servidor MLX compatible con OpenAI)](https://github.com/youssofal/mtplx)
- [Fork de llama.cpp de Dendrite](https://github.com/DendriteLabs/llama.cpp)
