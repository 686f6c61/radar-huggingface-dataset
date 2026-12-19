# Efe2898/CABA-3.81B-MoE

## Resumen

CABA-3.81B-MoE es un checkpoint de investigación publicado por el usuario Efe2898 en Hugging Face, consistente en una arquitectura MoE (mixture of experts) personalizada obtenida mediante "upcycling" del modelo base Qwen/Qwen3-1.7B-Base. El modelo resultante tiene aproximadamente 3.835B parámetros totales con 1.721B parámetros activos, distribuidos en 3 expertos con enrutamiento Top-1. El entrenamiento se interrumpió por el usuario en el paso global 139, por lo que se trata de un estado parcial y no de un modelo finalizado.

El modelo está orientado a generación de texto en turco, con soporte declarado para razonamiento y conversación, y se entrenó sobre datasets turcos de razonamiento y SFT (dolphin-r1-turkish, turkish-reasoning-distilled-sft, Bilge-Turkish-CoT-50K y Marul-SFT-TR). Su relevancia es limitada: no es un modelo listo para producción, sino un experimento arquitectónico que requiere instanciar primero la arquitectura CABA MoE personalizada para poder cargar los pesos, ya que no es compatible directamente con `AutoModelForCausalLM.from_pretrained`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (upcycling de Qwen3-1.7B-Base), 3 expertos, enrutamiento Top-1 |
| Parametros totales | ~3.835B |
| Parametros activos | ~1.721B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Turco (declarado en tags); no disponible detalle adicional |
| Licencia | no disponible |
| Formato de pesos | safetensors (repositorio de 16.6 GB, librería transformers) |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE personalizado construido mediante upcycling del modelo Qwen/Qwen3-1.7B-Base. Se ha expandido a 3 expertos con enrutamiento Top-1, lo que da lugar a ~3.835B parámetros totales pero solo ~1.721B activos por token. Esta configuración busca aumentar la capacidad del modelo sin incrementar proporcionalmente el coste computacional por inferencia, aunque con solo 3 expertos y Top-1 el beneficio de eficiencia frente a un modelo denso es moderado.

El entrenamiento se realizó sobre cuatro datasets en turco: WiroAI/dolphin-r1-turkish, barandinho/turkish-reasoning-distilled-sft, bugrabilge/Bilge-Turkish-CoT-50K y MarulAI/Marul-SFT-TR, orientados a razonamiento y ajuste supervisado. El proceso se interrumpió por el usuario en el paso global 139, por lo que no hay información sobre número total de tokens, composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en turco, orientada a conversación y razonamiento según los tags del repositorio.
- Razonamiento de cadena de pensamiento (CoT) implícito por el entrenamiento con datasets de tipo CoT.
- Capacidad conversacional multi-turno (tag "conversational").
- Compatibilidad con text-generation-inference y endpoints_compatible según los tags.
- No se declara soporte de tool calling, function calling, agentes, visión, audio ni modo thinking explícito.
- Capacidades multilingües: solo turco declarado; no hay evidencia de otros idiomas.

## Casos de uso

- Investigación arquitectónica sobre upcycling MoE: el modelo sirve como referencia para estudiar cómo expandir un modelo denso de 1.7B a un MoE de 3 expertos y comparar curvas de entrenamiento, aunque el checkpoint está interrumpido en el paso 139.
- Experimentos de razonamiento en turco: permite evaluar el efecto de datasets CoT turcos sobre un backbone Qwen3 pequeño en tareas de razonamiento elemental.
- Prototipado de asistentes conversacionales en turco: puede usarse en entornos de laboratorio para probar pipelines de generación conversacional antes de pasar a modelos turcos consolidados.
- Estudio de eficiencia de enrutamiento Top-1: con 1.721B parámetros activos sobre 3.835B totales, es útil para medir latencia y throughput reales frente a un denso equivalente.
- Base para futuros fine-tunes: al ser un checkpoint intermedio, puede retomarse el entrenamiento o aplicarse SFT adicional sobre dominios turcos específicos.
- Evaluación de compatibilidad con TGI y endpoints compatibles con la API de OpenAI, gracias a los tags declarados, para validar despliegues de modelos MoE personalizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: ~7.7 GB solo para pesos (3.835B × 2 bytes), más overhead de activaciones y KV cache; en la práctica, se recomienda al menos 10-12 GB para contexto moderado.
- En cuantización de 8 bits: ~4 GB de pesos; en 4 bits: ~2 GB, aunque no se documentan formatos de cuantización soportados para esta arquitectura personalizada.
- GPU recomendadas: RTX 4090 (24 GB) o A100/H100 para fp16 sin cuantizar; RTX 3090/4080 también serían suficientes en fp16 para contexto corto.
- Cabe en GPU consumer (RTX 4090, 3090, 4080) en fp16 y con holgura en cuantización 8/4 bits.
- Opciones de despliegue: transformers con instanciación previa de la arquitectura CABA MoE (según el autor, no carga con `AutoModelForCausalLM.from_pretrained` directo); text-generation-inference y endpoints compatibles según tags. No se documenta soporte para llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CABA-3.81B-MoE | ~3.835B | ~1.721B | no disponible | no disponible | Hugging Face (checkpoint de investigacion) |
| Qwen3-1.7B-Base | ~1.7B | denso | no disponible en esta ficha | Apache 2.0 (Qwen) | Hugging Face |
| Qwen3-4B | ~4B | denso | no disponible en esta ficha | Apache 2.0 (Qwen) | Hugging Face |
| Modelos MoE turcos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación más directa es con Qwen3-1.7B-Base (su base) y con un denso de tamaño similar como Qwen3-4B. CABA-3.81B-MoE aporta mayor capacidad total que su base pero con un checkpoint interrumpido y sin benchmarks publicados, por lo que no es comparable en rendimiento con modelos consolidados.

## Limitaciones y advertencias

- Checkpoint de investigación interrumpido en el paso 139: no está finalizado y su calidad es incierta.
- No es directamente cargable con `AutoModelForCausalLM.from_pretrained`; requiere instanciar la arquitectura CABA MoE personalizada (ver notebook de entrenamiento del autor).
- Licencia no disponible: no se puede asumir uso comercial sin verificar con el autor.
- Los datasets de entrenamiento tienen licencias propias que deben verificarse antes de uso o redistribución, según advierte el propio autor.
- Solo turco declarado; no hay evidencia de capacidades multilingües.
- Sin benchmarks publicados: no hay datos objetivos de MMLU, HumanEval, GSM8K ni similares.
- Riesgo de alucinación no evaluado; al ser un modelo pequeño con entrenamiento parcial, es esperable un rendimiento limitado en razonamiento complejo.
- Longitud de contexto no documentada; no se puede planificar su uso en tareas de contexto largo.
- Repositorio de 16.6 GB para un modelo de 3.835B parámetros sugiere posibles pesos duplicados o checkpoints intermedios incluidos; revisar antes de descargar.
- Sin soporte documentado de tool calling, agentes ni visión.

## Enlaces

- Hugging Face: https://huggingface.co/Efe2898/CABA-3.81B-MoE
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Dataset WiroAI/dolphin-r1-turkish: https://huggingface.co/datasets/WiroAI/dolphin-r1-turkish
- Dataset barandinho/turkish-reasoning-distilled-sft: https://huggingface.co/datasets/barandinho/turkish-reasoning-distilled-sft
- Dataset bugrabilge/Bilge-Turkish-CoT-50K: https://huggingface.co/datasets/bugrabilge/Bilge-Turkish-CoT-50K
- Dataset MarulAI/Marul-SFT-TR: https://huggingface.co/datasets/MarulAI/Marul-SFT-TR
