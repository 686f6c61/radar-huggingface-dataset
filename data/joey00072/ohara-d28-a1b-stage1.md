# joey00072/ohara-d28-a1b-stage1

## Resumen

ohara-d28-a1b-stage1 es un checkpoint de preentrenamiento (etapa 1, contexto de 4k) del modelo ohara, un encoder-decoder causal hibrido desarrollado por el usuario joey00072. Se trata de un modelo base sin ajuste de instrucciones, pensado como pieza de un pipeline de preentrenamiento propio y no como un asistente listo para usar. Su interes tecnico esta en la combinacion poco habitual de mecanismos: atencion hibrida con sliding window attention (SWA), atencion global puenteada por KV, atencion token-sparse, residuales mHC, memoria de n-gramas y una capa MoE de 256 expertos con top-8 mas un experto compartido.

El modelo tiene 23.846.942.486 parametros totales segun los pesos en safetensors, de los cuales aproximadamente 1.02B estan activos por token gracias a la arquitectura MoE. Usa el tokenizador de Qwen3 y se ha entrenado sobre unos 300.000 millones de tokens (299.996.282.880), con una perdida de entrenamiento de 1.6137 nats en el paso 42.385, marcado como hito del 100 por ciento de la etapa 1.

Es relevante ahora porque documenta una receta de arquitectura hibrida y MoE de grano muy fino (256 expertos) en un modelo de escala media, con el codigo de entrenamiento publicado en GitHub y el estado de reanudacion disponible. Aun asi, al ser un checkpoint de preentrenamiento con contexto de 4k y sin licencia declarada, su utilidad practica inmediata es limitada y su valor es principalmente de investigacion y reproduccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder causal hibrido (ohara_hybrid): SWA + atencion global puenteada por KV + atencion token-sparse, residuales mHC, memoria de n-gramas, MoE top-8 con experto compartido |
| Parametros totales | 23.846.942.486 |
| Parametros activos | ~1.02B (MoE, 256 expertos, top-8 + experto compartido) |
| Longitud de contexto | 4096 tokens (etapa 1) |
| Tipos de cuantizacion | no disponible (solo safetensors en el repo) |
| Idiomas soportados | no disponible (tokenizador Qwen3, sin lista declarada) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tokenizador | Qwen3 |
| Tokens de entrenamiento | 299.996.282.880 |
| Paso de entrenamiento | 42.385 |
| Perdida de entrenamiento | 1.6137 nats |
| Tamano del repositorio | 213.2 GB |

## Arquitectura y entrenamiento

El modelo es un encoder-decoder causal hibrido etiquetado como `ohara_hybrid`. Combina varias formas de atencion: sliding window attention para el contexto local, atencion global puenteada por KV para propagar informacion a larga distancia sin coste cuadratico completo, y atencion token-sparse para reducir el computo en tokens poco relevantes. A esto se suman residuales mHC y un modulo de memoria de n-gramas, que introduce informacion de secuencias repetidas directamente en el calculo. La capa de mezcla de expertos usa 256 expertos con enrutamiento top-8 mas un experto compartido, lo que explica la gran diferencia entre parametros totales (23.4B) y activos (~1.02B).

El entrenamiento corresponde a la etapa 1 de preentrenamiento, con contexto de 4k y unos 300.000 millones de tokens procesados hasta el paso 42.385, con perdida de 1.6137 nats. No se documenta en la informacion disponible la composicion del dataset, ni si hubo fases de RLHF o DPO; al ser un checkpoint base de preentrenamiento, es esperable que no las haya. El autor publica el estado de reanudacion del entrenamiento en un repositorio separado y una ejecucion publica de W&B, lo que facilita la reproducibilidad. El codigo de carga y entrenamiento esta en el repositorio de GitHub `joey00072/ohara`, con un modulo `ohara.pretrain.export.load_hf` para cargar los pesos.

## Capacidades

- Generacion de texto autoregresiva como modelo base de preentrenamiento, sin ajuste de instrucciones.
- Razonamiento y codigo solo en la medida en que emergen del preentrenamiento; no hay evaluaciones publicadas que lo confirmen.
- Soporte de tool calling / function calling: no disponible (modelo base, sin post-entrenamiento).
- Soporte de agentes y razonamiento multi-paso: no disponible por la misma razon.
- Capacidades multilingues: no declaradas; el tokenizador Qwen3 cubre varios idiomas, pero no hay lista oficial ni evaluacion.
- Capacidades especiales: arquitectura con memoria de n-gramas y atencion hibrida, orientada a eficiencia computacional mas que a capacidades de producto.
- No se menciona vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion en arquitecturas hibridas: el modelo sirve como referencia reproducible para estudiar la combinacion de SWA, atencion global puenteada por KV y atencion token-sparse en un transformer causal.
- Estudio de MoE de grano fino: con 256 expertos y top-8, permite analizar el equilibrio de carga, el enrutamiento y el coste real de activacion en modelos de escala media.
- Reproduccion de preentrenamiento: el estado de reanudacion y la ejecucion publica de W&B permiten continuar el entrenamiento o replicar la receta desde el paso 42.385.
- Fine-tuning posterior como base: al ser un checkpoint base, puede servir de punto de partida para ajuste supervisado en tareas concretas, aunque el contexto de 4k limita los casos que requieran ventanas largas.
- Evaluacion de memoria de n-gramas: util para medir como afecta este modulo a la perplejidad en dominios con secuencias repetitivas (codigo, logs, tablas).
- Benchmarking de eficiencia: comparar throughput y latencia de un MoE con 1.02B activos frente a modelos densos de tamano similar en GPUs de consumo y de centro de datos.
- Docencia y experimentacion: como ejemplo practico de encoder-decoder causal con tokenizador de terceros (Qwen3) y exportacion a safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida de entrenamiento (1.6137 nats) en el paso 42.385, que no es comparable directamente con MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (bf16/fp16): aproximadamente 48 GB solo para pesos (23.85B parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica, por encima de 50-60 GB.
- VRAM estimada en cuantizacion de 8 bits: unos 24 GB; en 4 bits: unos 12-14 GB, aunque no se han publicado pesos cuantizados oficiales.
- GPU recomendadas: A100 80 GB o H100 para precision completa; A100 40 GB o RTX 4090 24 GB solo con cuantizacion agresiva.
- Cabe en GPU de consumo (RTX 4090, 24 GB) unicamente con cuantizacion de 4-8 bits, y aun asi con margen ajustado por la cache KV y el enrutamiento de 256 expertos.
- Opciones de despliegue: la libreria oficial `ohara` con `load_hf`; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles. El coste por token deberia ser bajo en terminos de FLOPs por los ~1.02B parametros activos, pero el enrutamiento top-8 sobre 256 expertos y la atencion hibrida introducen overhead no medido publicamente.

## Comparativa con modelos similares

No hay datos de benchmarks ni de rendimiento que permitan una comparacion rigurosa. A nivel estructural, se puede situar frente a otras arquitecturas MoE de escala similar, pero sin cifras de calidad:

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ohara-d28-a1b-stage1 | 23.85B | ~1.02B | 4k | no disponible | Hugging Face (checkpoint base) |
| Alternativas MoE de escala similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para comparar con modelos concretos de la misma categoria.

## Limitaciones y advertencias

- Es un checkpoint de preentrenamiento (etapa 1) sin ajuste de instrucciones: no responde de forma fiable a instrucciones y no debe usarse como asistente sin post-entrenamiento.
- Contexto limitado a 4096 tokens, insuficiente para casos de ventana larga.
- Licencia no declarada: no se puede asumir uso comercial permitido; hay que contactar con el autor antes de cualquier despliegue productivo.
- Idiomas soportados no declarados; el rendimiento fuera del ingles es incierto pese al tokenizador Qwen3.
- Riesgo de alucinacion y de sesgos presente, como en cualquier modelo base entrenado sobre datos web no filtrados de forma documentada.
- No hay pesos cuantizados oficiales ni integracion con runners populares (llama.cpp, vLLM), lo que complica el despliegue.
- El repositorio ocupa 213.2 GB y solo conserva los tres checkpoints mas recientes como ramas `step-NNNNNN`; los antiguos se eliminan, lo que puede romper reproducciones que dependan de pasos concretos.
- La perdida de 1.6137 nats no es interpretable como calidad final sin evaluaciones downstream.
- El ecosistema es muy joven (libreria `ohara` propia), con riesgo de cambios de API y menor soporte comunitario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joey00072/ohara-d28-a1b-stage1
- Estado de reanudacion del entrenamiento: https://huggingface.co/joey00072/ohara-d28-a1b-stage1-state
- Ejecucion publica de W&B: https://forge.coreweave.com/wandb/joey00072/ohara-pretrain/runs/stage1-d28
- Repositorio de codigo: https://github.com/joey00072/ohara
