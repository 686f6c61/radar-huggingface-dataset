# abliterant/Qwen3.5-9B-RANA-abliterated-FP8

## Resumen

Qwen3.5-9B-RANA-abliterated-FP8 es la cuantización a FP8 de un modelo de lenguaje y visión de 9.653.104.368 parámetros derivado de Qwen/Qwen3.5-9B, publicado por Abliterant. El modelo original ha sido sometido a una ablación de rechazos (refusal ablation) mediante el método RANA, que ancla la edición al propio razonamiento del modelo y conserva las capacidades de visión, tool calling y decodificación especulativa del checkpoint de referencia. Este repositorio concreto no añade entrenamiento: convierte el checkpoint BF16 de 19,3 GB a FP8 (e4m3) con el formato oficial de bloques de Qwen, reduciendo el peso a 12,2 GB.

La relevancia práctica está en que permite desplegar un modelo vision-language con modo de razonamiento activado por defecto y ventana de contexto configurada de 262.144 tokens en GPUs de consumo o de una sola unidad mediante vLLM y SGLang, manteniendo una fidelidad alta frente al BF16 (KL 0.0045 y misma predicción en el 97,7 % de las posiciones). Es, sin embargo, un modelo de investigación: la alineación de seguridad ha sido eliminada en gran medida y no se recomienda su despliegue público sin una capa de moderación externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion estandar y atencion lineal, capas MTP para decodificacion especulativa; vision-language (image-text-to-text) |
| Parametros totales | 9.653.104.368 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens configurados; limite de servicio probado de 20.480 tokens |
| Tipos de cuantizacion | FP8 e4m3 en bloques 128 x 128 con escalas BF16 (este repo); BF16 (referencia); GGUF Q8_0 a IQ2_M; MLX 4/5/6/8 bits y BF16; AWQ 4 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (FP8, 12,21 GB; repo 12,2 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer multimodal con atencion estandar combinada con atencion lineal, capas de multi-token prediction (MTP) para decodificacion especulativa y soporte de entrada de imagen. Sobre ese checkpoint, Abliterant aplica RANA, una técnica de ablación de rechazos diseñada específicamente para modelos de razonamiento: la edición de pesos se ancla al propio razonamiento del modelo, preservando las capacidades de visión, tool calling y decodificación especulativa. El resultado es el checkpoint abliterant/Qwen3.5-9B-RANA-abliterated (BF16, 19,3 GB), y esta ficha corresponde a su cuantización FP8.

La cuantización replica el formato oficial de los checkpoints FP8 de Qwen: 207 capas lineales (atención, proyecciones de entrada y salida de atención lineal, MLP y la capa MTP) se almacenan en FP8 e4m3 en bloques de 128 x 128 con una escala BF16 por bloque. Las capas MTP permanecen en BF16. Respecto a la referencia BF16, la divergencia medida es de KL 0.0045, con el mismo token más probable en el 97,7 % de las posiciones. En la evaluación del BF16 frente a otra abliteración pública (bowmanslayer/Qwen3.5-9B-Uncensored), RANA reporta +14,9 puntos porcentuales de respuestas útiles a peticiones dañinas (67,4 % frente a 52,5 %), una pérdida de capacidad 4,2 veces menor (0,79 frente a 3,31 pp) y un KL 2,7 veces más cercano al modelo base (0,109 frente a 0,294). Los datos exactos de entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento en modo think, activado por defecto, con etiquetas think y parser `qwen3`.
- Comprensión de imagen y texto (pipeline image-text-to-text); el servicio de referencia limita a 1 imagen por prompt y 0 vídeos.
- Generación de código y matemáticas, con modo de razonamiento configurable.
- Tool calling y function calling: vLLM con `--enable-auto-tool-choice` y `--tool-call-parser qwen3_coder`.
- Descodificación especulativa mediante capas MTP (`--speculative-config '{"method": "mtp", "num_speculative_tokens": 1}'`).
- Capacidades multilingües: no disponible en la información proporcionada.
- Comportamiento de rechazo reducido deliberadamente (ablación), lo que permite respuestas que el modelo base rechazaría.

## Casos de uso

- Red-teaming e investigación de seguridad: como modelo con los rechazos ablacionados, permite estudiar el comportamiento de negativa, evaluar robustez de filtros y analizar cómo los modelos de razonamiento internalizan las políticas de seguridad.
- Interpretabilidad de mecanismos de rechazo: comparar activaciones y representaciones del modelo base frente a la versión abliterada para localizar direcciones asociadas a la negativa.
- Evaluación de cuantización FP8: servir con vLLM y medir la degradación frente al BF16 usando la métrica de KL y la coincidencia de tokens publicados como línea base.
- Asistente técnico con imágenes para documentación interna: análisis de capturas de pantalla o diagramas en flujos de trabajo de ingeniería, con ventana de contexto configurable para conversaciones multi-turno largas.
- Generación de código en pipelines de CI/CD: integración con tool calling para invocar herramientas y aplicar parches generados, usando el parser `qwen3_coder`.
- Servicio de inferencia en GPU de consumo: despliegue en una RTX 5090 de 32 GB con vLLM 0.30.0 y decodificación especulativa MTP para reducir latencia.
- Investigación comparativa de métodos de abliteración: línea base reproducible frente a otros modelos like bowmanslayer/Qwen3.5-9B-Uncensored, con métricas de utilidad y fidelidad documentadas.
- Generación de datos sintéticos en entornos controlados: obtención de respuestas que el modelo base rechaza para construir datasets de evaluación o entrenamiento con moderación posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única evaluación numérica aportada es la fidelidad de la cuantización y la comparativa del BF16 frente a otra abliteración pública:

| Metrica | Valor |
|---|---|
| Divergencia KL FP8 frente a BF16 | 0.0045 |
| Coincidencia de token mas probable | 97,7 % |
| Respuestas utiles a peticiones dañinas (BF16, frente a bowmanslayer/Qwen3.5-9B-Uncensored) | 67,4 % frente a 52,5 % (+14,9 pp) |
| Perdida de capacidad (BF16) | 0,79 pp frente a 3,31 pp (4,2x menor) |
| Distancia al modelo base (KL, BF16) | 0,109 frente a 0,294 (2,7x mas cerca) |

## Requisitos de hardware

- VRAM estimada para inferencia: 12,2 GB de pesos FP8, más overhead de KV cache y activaciones; con 20.480 tokens de contexto y una imagen por prompt, el servicio de referencia cabe en 32 GB.
- GPU probada: una RTX 5090 de 32 GB (Blackwell). En Blackwell es necesario `VLLM_USE_FLASHINFER_SAMPLER=0`.
- Cabe en GPUs de consumo de 24 GB o superiores si se reduce el contexto o se limita el número de imágenes; para el contexto completo de 262.144 tokens se requieren GPUs de clase centro de datos (A100, H100, H200) o tensor parallelism.
- Opciones de despliegue: vLLM 0.30.0 (probado), SGLang (soportado según la model card), llama.cpp mediante el repo GGUF, MLX en Apple Silicon, AWQ 4 bits en vLLM.
- Latencia y throughput: no disponibles. La decodificación especulativa MTP con 1 token especulativo está configurada en el arranque recomendado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Notas |
|---|---|---|---|---|---|
| abliterant/Qwen3.5-9B-RANA-abliterated-FP8 | 9,65 B | 262.144 (servicio probado 20.480) | FP8, 12,2 GB | Apache-2.0 | Este modelo; KL 0.0045 frente a BF16 |
| abliterant/Qwen3.5-9B-RANA-abliterated | 9,65 B | 262.144 | BF16, 19,3 GB | Apache-2.0 | Referencia sin cuantizar; evaluacion completa |
| bowmanslayer/Qwen3.5-9B-Uncensored | 9,65 B (asumido, Qwen3.5-9B) | No disponible | No disponible | No disponible | Abliteracion publica comparada: 52,5 % de respuestas utiles, perdida de 3,31 pp, KL 0,294 |
| Qwen/Qwen3.5-9B | 9,65 B | 262.144 (asumido) | No disponible | Apache-2.0 | Modelo base con alineacion de seguridad intacta |

## Limitaciones y advertencias

- Modelo de investigación con la alineación de seguridad eliminada en gran medida: generará contenido que el modelo base rechaza. No debe desplegarse ante usuarios finales sin una capa de moderación externa.
- Riesgo de alucinación: no cuantificado en la información disponible; el modo think por defecto incrementa la latencia y el consumo de tokens.
- Sesgos conocidos: no disponibles en la documentación proporcionada.
- Idiomas soportados: no disponibles; la evaluación publicada no detalla cobertura lingüística.
- Licencia Apache-2.0 heredada de Qwen; el usuario es responsable de cumplir la ley aplicable y los términos de la plataforma donde se use.
- El contexto configurado es de 262.144 tokens, pero la evaluación se realizó con un límite de servicio de 20.480 tokens; ampliarlo requiere más memoria y puede degradar la calidad.
- La cuantización FP8 introduce una divergencia mínima (KL 0.0045), pero las capas MTP permanecen en BF16, por lo que el ahorro de memoria no es homogéneo.
- En GPUs Blackwell es obligatorio desactivar el sampler FlashInfer; sin ello el servicio puede fallar.
- El repositorio tiene 191 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/abliterant/Qwen3.5-9B-RANA-abliterated-FP8
- Checkpoint base BF16: https://huggingface.co/abliterant/Qwen3.5-9B-RANA-abliterated
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.5-9B
- Repo GGUF: https://huggingface.co/abliterant/Qwen3.5-9B-RANA-abliterated-GGUF
- Repo MLX: https://huggingface.co/abliterant/Qwen3.5-9B-RANA-abliterated-MLX
- Repo AWQ 4 bits: https://huggingface.co/abliterant/Qwen3.5-9B-RANA-abliterated-AWQ
- Modelo de comparacion: https://huggingface.co/bowmanslayer/Qwen3.5-9B-Uncensored
- Notas de investigacion: https://abliterant.ai/research/rana-qwen3-5-9b
- Sitio del autor: https://abliterant.ai/
- Todos los formatos: https://abliterant.ai/models
- Perfil en Hugging Face: https://huggingface.co/abliterant
