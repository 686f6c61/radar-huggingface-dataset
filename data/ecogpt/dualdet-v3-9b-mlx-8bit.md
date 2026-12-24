# ecogpt/dualdet-v3-9b-MLX-8bit

## Resumen

EcoSlop-9B (MLX 8-bit) es la variante nativa para Apple Silicon, empaquetada con MLX, del detector de texto generado por IA `ecogpt/dualdet-v3-9b`. Lo desarrollan Karsten Palmer (@karsten-ml) y EcoGPT sobre el backbone denso Qwen/Qwen3.5-9B-Base. No es un modelo generativo: es un clasificador de texto con tres cabezas de clasificación que, en un único forward pass, devuelve tres señales calibradas: la probabilidad de que un documento pase como humano ante GPTZero 5.0b, la probabilidad de que pase como humano ante Pangram 4.1 y una softmax de tres clases sobre `{human, raw_ai, humanized_ai}`.

La relevancia de esta publicación concreta es de despliegue: permite ejecutar el detector en GPU Metal de Macs con Apple Silicon (M1 a M5) sin dependencias de PyTorch ni CUDA. La cuantización utiliza protección selectiva de capas al estilo Unsloth-Dynamic-2.0 (group_size=64, 10,29 bpw efectivos), manteniendo en BF16/FP32 las capas frontera, las compuertas de control de GatedDeltaNet, `embed_tokens`, `MultiScalePool` y las tres cabezas de clasificación.

El modelo ocupa 10,49 GB en disco y alcanza un pico de 11,0 GB de memoria unificada Metal. Según el autor, el build MLX es más de 500 veces más rápido en Apple Silicon que el fallback no acelerado de PyTorch para GatedDeltaNet de Qwen3.5, con unos 66 ms por documento en un Apple M5 Pro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Qwen3.5 con GatedDeltaNet (arquitectura del backbone `qwen3_5_text`), con pooling multi-escala (`MultiScalePool`) y 3 cabezas de clasificación (`head_gz5`, `head_pg41`, `head_origin`) |
| Parametros totales | 9B (según nombre del modelo y backbone declarado; recuento sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX 8-bit con protección selectiva de capas (group_size=64, 10,29 bpw efectivos); capas `{0, 1, 30, 31}`, `.in_proj_a`, `.in_proj_b`, `embed_tokens`, `A_log`, `MultiScalePool` y cabezas de clasificación en BF16/FP32 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | EcoGPT Attribution License (`ecogpt-attribution`); el backbone Qwen/Qwen3.5-9B-Base subyacente mantiene Apache 2.0 |
| Formato de pesos | safetensors (MLX), repositorio de 10,5 GB |
| Pipeline | text-classification |
| Libreria | mlx (requiere `mlx >= 0.33.0` y `mlx-lm >= 0.32.2`) |
| Modelo base | Qwen/Qwen3.5-9B-Base y ecogpt/dualdet-v3-9b |
| Fecha de creacion | 2026-12-24 |

## Arquitectura y entrenamiento

El modelo hereda el backbone denso de 9B de Qwen3.5, basado en bloques con atención GatedDeltaNet, y le añade una cabecera de clasificación por pooling multi-escala seguida de tres cabezas independientes: `head_gz5` (probabilidad calibrada de pasar GPTZero 5.0b como humano), `head_pg41` (probabilidad calibrada de pasar Pangram 4.1 con >= 80% humano y sin marcas de "humanized") y `head_origin` (softmax de tres clases: human, raw_ai, humanized_ai). Las tres cabezas se mantienen en FP32 durante la cuantización, igual que el módulo de pooling.

El autor declara que el modelo padre `ecogpt/dualdet-v3-9b` fue evaluado con protocolo de zero-leakage (evaluación en datos retenidos y generadores no vistos). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO; al ser un modelo de clasificación, esos métodos no son el mecanismo estándar de ajuste. La cuantización MLX 8-bit se aplicó con protección selectiva de capas al estilo Unsloth-Dynamic-2.0, verificando paridad con la referencia BF16: 8/8 coincidencias de veredicto, `mean |Δgz5| = 0,019` y `max |Δp_human| = 0,006`. Los estados ocultos BF16 en MLX coinciden con PyTorch CPU BF16 (std 1,99160 frente a 1,99158).

## Capacidades

- Clasificación de texto en tres señales simultáneas: probabilidad de pasar GPTZero 5.0b como humano, probabilidad de pasar Pangram 4.1 y clasificación de tres clases (human, raw_ai, humanized_ai).
- Detección de texto generado por IA y de texto "humanizado" (reescrito para evadir detectores).
- Calibración explícita de probabilidades orientada a los criterios de dos detectores comerciales concretos.
- Inferencia local en Apple Silicon mediante Metal, sin CUDA ni PyTorch.
- Ejecución por CLI (texto, fichero o stdin con salida JSON) y por API Python a través del script incluido `ecoslop_mlx.py`.
- Procesamiento por lotes (batch 1 a 4 medido en el benchmark del autor).
- Soporte exclusivo de inglés; no se declaran capacidades multilingües.
- No dispone de generación de texto, tool calling, razonamiento multi-paso ni capacidades de visión o audio: es un modelo discriminativo.

## Casos de uso

- Moderación de contenido en plataformas de publicación: clasificar envíos en search de `origin_probs` para marcar posibles `raw_ai` o `humanized_ai` antes de revisión humana, aprovechando la salida de tres clases en un solo forward pass.
- Verificación de trabajos académicos en entornos locales: docentes que quieran puntuar redacciones en inglés sin enviar el texto a servicios en la nube, ejecutando el modelo en un Mac con 16-24 GB de memoria unificada.
- Triaje editorial en redacciones: puntuar borradores recibidos por correo y priorizar la revisión editorial de los marcados como `humanized_ai`, dado que el modelo devuelve señal específica para texto reescrito.
- Auditoría de datasets para entrenamiento: filtrar corpus en inglés para detectar documentos generados sintéticamente antes de incorporarlos a pipelines de entrenamiento, usando `origin_probs` como filtro.
- Integración en pipelines de gestión documental: procesar lotes de memorandos o informes con la CLI en modo `--json` y almacenar las tres probabilidades por documento para trazabilidad, con unos 15-17 documentos por segundo en M5 Pro.
- Evaluación de sistemas de "humanización" de texto: medir la eficacia de herramientas de reescritura comparando `p_gz5_human` y `p_pg41_human` antes y después del proceso, con paridad de veredicto verificada frente a BF16.
- Punto de control en flujos generativos (combinado con un humanizador del mismo autor): validar si una salida reescrita supera el umbral de los detectores antes de publicarla.

## Benchmarks y rendimiento

La información disponible incluye métricas de evaluación del modelo padre `ecogpt/dualdet-v3-9b` y mediciones de velocidad del propio build MLX.

| Metrica | Valor | Ambito |
|---|---|---|
| GZ5 held-out AUC | 0,9501 | Modelo padre, evaluación zero-leakage |
| GZ5 unseen-generator AUC | 0,9522 | Modelo padre, generadores no vistos |
| Classroom 500v500 AUC | 0,9987 | Modelo padre |
| Classroom AI recall @ 1% FPR | 99,2% | Modelo padre |
| Paridad de veredicto vs BF16 | 8/8 (100%) | Build MLX 8-bit |
| Mean \|Δgz5\| / Max \|Δp_human\| | 0,019 / 0,006 | Build MLX 8-bit |
| Velocidad M5 Pro (batch 1) | 12,4 docs/s (81 ms/doc) | Build MLX 4-bit |
| Velocidad M5 Pro (batch 4) | 18,2 docs/s | Build MLX 4-bit |
| Velocidad M5 Pro (batch 1) | 15,3 docs/s (66 ms/doc) | Build MLX 8-bit |
| Velocidad M5 Pro (batch 4) | 16,8 docs/s | Build MLX 8-bit |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros): no aplican a un clasificador de esta naturaleza.

## Requisitos de hardware

- Memoria unificada Metal: 11,0 GB de pico para el build 8-bit (10,49 GB en disco), según el benchmark del autor en Apple M5 Pro.
- Mac recomendados: Apple Silicon con 16-24 GB o más para el build 8-bit; Mac de 16 GB si se usa el hermano MLX 4-bit (7,47 GB en disco, 8,1 GB de pico).
- Chips soportados: M1, M2, M3, M4 y M5 (GPU Metal).
- No hay requisitos de CUDA; el despliegue está orientado a entornos Apple Silicon con MLX (`mlx >= 0.33.0`, `mlx-lm >= 0.32.2`).
- Opciones de despliegue: librería MLX con el script incluido `ecoslop_mlx.py` (CLI o API Python); no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, ya que son formatos y runtimes para CUDA/GGUF y no para MLX.
- Latencia y throughput medidos: ~66 ms por documento a batch 1 y 15,3-16,8 documentos por segundo en un Apple M5 Pro con el build 8-bit; el build 4-bit alcanza 12,4-18,2 documentos por segundo.
- Para despliegue en GPU NVIDIA no se proporcionan requisitos en la información disponible; haría falta recurrir al modelo padre en PyTorch/safetensors estándar.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / runtime | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ecogpt/dualdet-v3-9b-MLX-8bit | 9B denso (sin verificar) | MLX 8-bit, safetensors | EcoGPT Attribution | Hugeting Face (0 descargas) | 10,49 GB disco, 11,0 GB pico Metal, 15,3-16,8 docs/s en M5 Pro |
| ecogpt/dualdet-v3-9b-MLX-4bit | 9B denso (sin verificar) | MLX 4-bit, safetensors | EcoGPT Attribution | Hugging Face | 7,47 GB disco, 8,1 GB pico Metal, 12,4-18,2 docs/s en M5 Pro; menor fidelidad (`mean \|Δgz5\| = 0,127`) |
| ecogpt/dualdet-v3-9b (padre) | 9B denso (sin verificar) | PyTorch, safetensors | EcoGPT Attribution | Hugging Face | Referencia BF16 con métricas zero-leakage; no pensado para Apple Silicon |
| Detectores comerciales (GPTZero 5.0b, Pangram 4.1) | No disponible | API en la nube | Propietaria | Solo API | El modelo está calibrado explícitamente frente a estos dos sistemas; no hay equivalencia de pesos ni de arquitectura |

No se disponen datos de benchmarks comparativos con otros detectores de IA de código abierto en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado y evaluado únicamente en inglés; el uso con textos en castellano u otros idiomas no está soportado y los resultados serían poco fiables.
- La calibración está orientada a los criterios de dos detectores comerciales concretos (GPTZero 5.0b y Pangram 4.1); los umbrales pueden desviarse si esos detectores cambian de versión.
- Riesgo de falsos positivos y negativos inherente a la detección de texto IA, incluido sobre textos humanos con estilo muy uniforme.
- La licencia EcoGPT Attribution exige atribución tanto en uso comercial como no comercial; el uso comercial sin cumplir la atribución no está permitido. El backbone Qwen3.5-9B-Base subyacente permanece bajo Apache 2.0.
- Solo funciona en Apple Silicon con MLX; no hay soporte para GPU NVIDIA ni CPU estándar en este repositorio.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica una publicación muy reciente (creada y actualizada el 2026-12-24) sin validación de terceros.
- El recuento de parámetros no está verificado; el tamaño de los pesos no debe inferirse del etiquetado del nombre.
- Las métricas de evaluación publicadas corresponden al modelo padre y no al build MLX; el build MLX solo aporta evidencia de paridad frente a BF16, no evaluación independiente.
- No es un modelo generativo: no debe esperarse generación de texto, tool calling ni razonamiento; usarlo como generador sería un error de aplicación.

## Enlaces

- Hugging Face: https://huggingface.co/ecogpt/dualdet-v3-9b-MLX-8bit
- Modelo padre: https://huggingface.co/ecogpt/dualdet-v3-9b
- Hermano MLX 4-bit: https://huggingface.co/ecogpt/dualdet-v3-9b-MLX-4bit
- Backbone: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Autor: https://huggingface.co/karsten-ml
- Humanizadores emparejados: https://huggingface.co/ecogpt/humanizer-mini-9b-MLX-4bit, https://huggingface.co/ecogpt/humanizer-mini-27b-MLX-4bit, https://huggingface.co/ecogpt/humanizer-mini-27b-MLX-8bit, https://huggingface.co/ecogpt/humanizer-v195b-MLX-3bit
- EcoGPT: https://ecogpt.com/ ; https://ecogpt.com/fr
- Proyecto relacionado: https://www.ecogpt.co/
- Mejora de MLX citada: https://github.com/ml-explore/mlx/pull/5214
- Cobertura en prensa: https://www.wral.com/news/local/eco-gpt-promises-greener-ai-heres-what-we-found-october-2026/
