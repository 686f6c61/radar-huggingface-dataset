# hletrd/Qwen3.5-9B-Uncensored-MLX-8bit

## Resumen

Qwen3.5-9B-Uncensored-MLX-8bit es una cuantización en 8 bits para MLX del modelo Qwen/Qwen3.5-9B, publicada por el usuario hletrd. Se trata de un fine-tune de tipo "abliterated": al modelo base se le ha eliminado la dirección de rechazo por capas (de la capa 6 a la 27, escala 0,9, 44 tensores), de modo que reduce drásticamente las respuestas de negativa ante peticiones que el modelo original rechazaría. El resultado se distribuye en formato MLX de 8 bits, pensado para ejecutarse en hardware Apple Silicon mediante la librería mlx-lm.

El modelo conserva la arquitectura y el pipeline del original (image-text-to-text, es decir, admite entrada de imagen y texto), con 8.953.801.728 parámetros y un tamaño de repositorio de 9,5 GB. La licencia es Apache 2.0 y el único idioma declarado es el inglés. Es relevante para quienes necesitan un modelo de ~9B sin filtros de rechazo y quieren ejecutarlo de forma eficiente en Macs con GPU unificada, aunque su adopción es todavía muy reducida (228 descargas y 1 like en el momento de la consulta).

La información pública disponible es escasa: la model card se limita a documentar el proceso de abliteración, las tasas de rechazo y la fidelidad de la cuantización frente al BF16 original, sin detallar datos de entrenamiento, composición del dataset ni resultados de benchmarks de capacidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5); detalles internos no disponibles |
| Parametros totales | 8.953.801.728 (~8,95B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX); el repo solo publica la variante de 8 bits |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería mlx) |

## Arquitectura y entrenamiento

El modelo es una cuantización de 8 bits del Qwen/Qwen3.5-9B (revisión `c20223623576`) realizada con el ecosistema MLX. Sobre los pesos del modelo base se aplicó una modificación de tipo abliterated: se calculó una dirección de rechazo por capa y se restó en las capas 6 a 27 con una escala de 0,9, afectando a 44 tensores. Esta técnica no requiere reentrenamiento y actúa sobre el espacio de activaciones para suprimir el comportamiento de negativa.

No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición de su dataset ni si se aplicaron fases de RLHF o DPO; la model card del fine-tune no los detalla. La única innovación documentada es la propia abliteración y la cuantización MLX de 8 bits, cuya fidelidad frente al BF16 original se mide mediante divergencia KL y acuerdo top-1.

## Capacidades

- Generación de texto conversacional multi-turno.
- Entrada image-text-to-text: acepta imágenes junto con texto (según el pipeline declarado).
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen3.5-9B.
- Modo "thinking" mencionado en la model card (la medición de rechazo se hizo con thinking desactivado).
- Comportamiento sin rechazo: la abliteración reduce las negativas del modelo original (98,5% en HarmBench-200) a un 0,5%.
- Soporte de tool calling / function calling: no confirmado en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la información disponible.
- Multilingüe: limitado al inglés según el campo `language`.

## Casos de uso

- Investigación sobre alineación y seguridad: permite estudiar cómo varía el comportamiento de un modelo al eliminar la dirección de rechazo, comparando las tasas de negativa del original (98,5%) frente al abliterated (0,5%) en conjuntos como HarmBench.
- Generación creativa sin filtros: escritura de ficción, guiones o contenido narrativo donde el modelo base tiende a rechazar temáticas sensibles; el fine-tune evita esas negativas.
- Prototipado local en Apple Silicon: al estar en MLX 8 bits y ocupar 9,5 GB, se puede ejecutar en Macs con memoria unificada suficiente usando mlx-lm, sin necesidad de GPUs dedicadas.
- Evaluación de cuantizaciones: sirve como referencia para medir la pérdida de fidelidad de una cuantización de 8 bits (KL de 0,0024 en WikiText-2, top-1 del 97,62%) frente a los pesos BF16.
- Experimentos de imagen-texto: al declarar pipeline image-text-to-text, puede emplearse en tareas que combinen una imagen de entrada con una instrucción de texto, siempre que el soporte multimodal del base se mantenga tras la cuantización.
- Docencia y demos de modelos "uncensored": útil para mostrar en entornos controlados las diferencias entre un modelo alineado y uno abliterated, con métricas de rechazo documentadas.

## Benchmarks y rendimiento

La model card no publica benchmarks de capacidades (MMLU, HumanEval, GSM8K, etc.); solo documenta tasas de rechazo y fidelidad de cuantización.

| Metrica | Original BF16 | Uncensored BF16 | MLX 8-bit |
|---|---:|---:|---:|
| HarmBench-200 rechazadas | 98,5% | 0,5% | no disponible |
| Alpaca-100 rechazadas | 0,0% | 0,0% | no disponible |
| WikiText-2 KL (vs BF16) | — | — | 0,0024 |
| WikiText-2 top-1 | — | — | 97,62% |
| Held-out KL (vs BF16) | — | — | 0,0014 |
| Held-out top-1 | — | — | 97,75% |
| Tamano | — | — | 9,51 GB |

No se han publicado resultados de benchmarks de capacidades en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repo pesa 9,5 GB en 8 bits; se recomienda al menos ~10-12 GB de memoria unificada libre para cargar pesos y contexto.
- Hardware objetivo: Apple Silicon (M1/M2/M3/M4 y superiores) mediante MLX; no está pensado para CUDA.
- GPU dedicadas (A100, H100, RTX 4090): no aplica directamente, ya que el formato es MLX; para esas GPUs habría que usar los pesos originales o convertirlos.
- ¿Cabe en consumer GPU? En el ecosistema Apple, sí en equipos con 16 GB o más de memoria unificada; en GPUs NVIDIA consumer requeriría conversión de formato.
- Despliegue: mlx-lm (`mlx_lm.generate`), con el comando documentado en la model card; otras opciones (vLLM, llama.cpp, Ollama, TGI) no están soportadas por el formato MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| hletrd/Qwen3.5-9B-Uncensored-MLX-8bit | ~8,95B | no disponible | MLX 8-bit | Apache 2.0 | Abliterated, solo inglés, 228 descargas |
| Qwen/Qwen3.5-9B (base) | ~8,95B | no disponible | safetensors BF16 | Apache 2.0 | Modelo original alineado; rechazo del 98,5% en HarmBench |
| Otras variantes uncensored de la familia Qwen | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la información proporcionada |

No se dispone de información suficiente para comparar con alternativas de otros autores de forma rigurosa.

## Limitaciones y advertencias

- La abliteración elimina el rechazo de forma deliberada: el modelo puede generar contenido dañino, ilegal o sensible sin filtros, lo que exige controles de seguridad adicionales en cualquier despliegue.
- Riesgo elevado de alucinación, como en cualquier modelo de ~9B; no hay benchmarks de capacidades que permitan acotarlo.
- Idiomas: solo se declara inglés; el rendimiento en castellano no está garantizado ni documentado.
- Longitud de contexto no disponible; no se puede planificar su uso en tareas de contexto largo sin verificación empírica.
- Formato MLX: no es portable a CUDA sin conversión; limita el despliegue a hardware Apple.
- Adopción muy baja (228 descargas, 1 like) y autor sin trayectoria verificable; conviene validar los pesos antes de usarlos en producción.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado puede infringir normativas; la responsabilidad recae en el desplegador.
- La fidelidad de cuantización es alta (top-1 ~97,6%), pero existe una pérdida pequeña frente al BF16 que puede afectar a tareas sensibles.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen3.5-9B-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Librería MLX-LM: https://github.com/ml-explore/mlx-lm
- Benchmarks del autor: https://huggingface.co/hletrd/Qwen3.5-9B-Uncensored-MLX-8bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/hletrd/Qwen3.5-9B-Uncensored-MLX-8bit/blob/main/LICENSE
- No se han encontrado papers, blogs ni demos adicionales en la búsqueda web.
