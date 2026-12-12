# abliteratemeeeeee/Swift-Qwen4-35B-A3B-Strata

## Resumen

Swift-Qwen4-35B-A3B-Strata es una conversión comunitaria del finetune ukisai/Swift-Qwen4-35B-A3B (a su vez derivado de la familia Qwen4-35B-A3B) al formato propietario del motor de inferencia Strata. El autor, abliteratemeeeeee, no entrena pesos nuevos: reempaqueta los tensores del modelo original para que puedan servirse con las rutinas de expert cache, prompt cache y decodificación especulativa del motor Strata, en lugar de hacerlo con llama.cpp convencional.

El modelo subyacente es un transformer de tipo mixture-of-experts (MoE) con 35.037.607.040 parámetros totales y aproximadamente 3.000 millones de parámetros activos por token (de ahí el sufijo A3B), especializado en razonamiento con modo thinking y optimizado para eficiencia de tokens. La conversión conserva los pesos sin modificar y se distribuye bajo licencia Apache-2.0.

La relevancia de esta ficha es doble: por un lado documenta un modelo MoE grande con contexto amplio (la conversión maneja prompts de hasta 54.000 tokens en las mediciones del autor); por otro, ilustra un formato de despliegue alternativo (pack de expertos en binario + trunk GGUF + shard PLE) que no sigue el ecosistema GGUF estándar y requiere el motor Strata para funcionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE) con modo thinking; pesos reempaquetados para el motor Strata |
| Parametros totales | 35.037.607.040 |
| Parametros activos | ~3.000 millones (sufijo A3B del modelo base) |
| Longitud de contexto | Hasta 54.000 tokens observados en las pruebas del autor (prompt cache de 52k); límite máximo no disponible |
| Tipos de cuantizacion | IQ3_XXS (trunk y shard PLE); pack de expertos en formato `--compat-bf16`; KV cache q4_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Pack Strata (`experts.bin`, `dense.bin`, metadatos) + GGUF IQ3_XXS del trunk y shard PLE separado |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer MoE con enrutamiento disperso: de los 35.000 millones de parámetros totales solo se activan alrededor de 3.000 millones por token, lo que reduce el coste computacional de inferencia manteniendo la capacidad del modelo completo. El finetune Swift añade un modo thinking orientado a la eficiencia de tokens, es decir, un razonamiento interno más compacto que el de otros modelos de razonamiento. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

La conversión a Strata no modifica los pesos: parte de los GGUF publicados por ukisai y los procesa con `qwen4_split_gguf.py` (que genera una vista de trunk de 40 capas) y `iq_pack.py` (que empaqueta los expertos enrutados en `experts.bin` con layout `--compat-bf16` para kernels AVX-2 en host). El pack separa expertos, tensores densos y el shard PLE (probablemente positional/layer embedding), y el motor aplica decodificación especulativa con factor 2 (`--spec 2`), KV cache cuantizada q4_0 y una cache adaptativa de expertos. Esta separación permite mantener en VRAM solo los expertos activos más frecuentes y delegar el resto a RAM.

## Capacidades

- Generación de texto conversacional multi-turno, con soporte de prompts largos (hasta 54.000 tokens en las pruebas del autor).
- Razonamiento con modo thinking optimizado para eficiencia de tokens (menos tokens de razonamiento por respuesta).
- Capacidad MoE con activación dispersa: buen equilibrio entre calidad de modelo grande y coste de inferencia reducido.
- Reutilización agresiva de prompt cache, adecuada para system prompts fijos en flujos de agente.
- Decodificación especulativa integrada en el motor Strata (factor 2 configurado en el perfil de ejemplo).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Visión o audio: no disponible.

## Casos de uso

- Asistentes conversacionales con contexto largo: el modelo maneja prompts de decenas de miles de tokens y la prompt cache del motor reutiliza hasta 52.000 de 54.000 tokens a ~3.500 tok/s, por lo que conversaciones con historial extenso o documentos largos adjuntos resultan viables en una sola GPU de consumo.
- Agentes con system prompt fijo: al cachear el prefijo del sistema, el coste por turno cae drásticamente tras la primera interacción, lo que encaja con pipelines de agentes que repiten instrucciones y herramientas en cada llamada.
- Razonamiento con presupuesto de tokens ajustado: el finetune Swift está pensado para pensar con menos tokens, útil en entornos donde el coste por respuesta o la latencia importan más que la profundidad de razonamiento.
- Servicio local en estación de trabajo: con una RTX 5070 Ti de 16 GB y 32 GB de RAM se obtienen 153 tok/s en régimen cálido, suficiente para prototipado y uso individual sin infraestructura cloud.
- Procesamiento por lotes de documentos largos: la ventana de contexto observada permite resumir o extraer información de documentos de decenas de miles de tokens en una sola pasada.
- Evaluación de motores de inferencia alternativos: el pack Strata sirve como banco de pruebas para comparar el rendimiento de expert cache y prompt cache frente a llama.cpp o vLLM con el mismo modelo base.
- Investigación sobre eficiencia MoE: la separación entre expertos enrutados, tensores densos y shard PLE facilita experimentos de residencia selectiva de expertos en VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta métricas de inferencia medidas en RTX 5070 Ti 16 GB, Ryzen 5950X y 32 GB de RAM con el motor Strata 0.1.77:

| Metrica | Valor medido |
|---|---|
| Arranque en frío (cache de expertos llenándose) | ~50-60 tok/s |
| Régimen cálido (hit rate 98,4%) | 153 tok/s sostenidos en el motor |
| Reutilización de prompt cache | 52k de 54k tokens a ~3,5k tok/s |
| Tamano del pack de expertos (`--compat-bf16`) | ~14 GB |
| Tamano del pack de expertos (formato nativo) | ~8 GB |
| Tamano del trunk GGUF IQ3_XXS | 15,5 GB |

## Requisitos de hardware

- VRAM estimada: el pack de expertos ocupa ~14 GB en layout `--compat-bf16` y ~8 GB en formato nativo; el trunk GGUF IQ3_XXS pesa 15,5 GB y se reparte entre VRAM y RAM según el perfil.
- GPU recomendadas: RTX 5070 Ti 16 GB (configuración medida por el autor); con 24 GB o más (RTX 4090, A100 40 GB, H100) los expertos pueden residir por completo en tarjeta usando el pack nativo.
- Cabe en GPU de consumo: sí, con matices. En 16 GB los expertos no caben todos en VRAM con `--compat-bf16` y el rendimiento depende del calentamiento de la cache adaptativa; con una tarjeta que retenga ~8 GB de expertos se recomienda reconstruir sin `--compat-bf16` para residencia completa y ~150 tok/s desde el primer token.
- Opciones de despliegue: exclusivamente el motor Strata (`strata serve --profile ...`), con flags `--pack`, `--native` (trunk), `--ple-gguf` (shard 2), `--kv q4_0`, `--prefill 4096`, `--expert-cache auto` y `--spec 2`. No es compatible con llama.cpp, vLLM, TGI ni Ollama en este formato.
- Latencia y throughput: 153 tok/s sostenidos en régimen cálido y ~50-60 tok/s en arranque en frío sobre la configuración citada; prefill de prompt cache a ~3,5k tok/s.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Strata | 35B / ~3B | hasta 54k observados | Apache-2.0 | Solo motor Strata |
| ukisai/Swift-Qwen4-35B-A3B (original) | 35B / ~3B | no disponible | Apache-2.0 | GGUF estándar (llama.cpp) |
| Qwen4-35B-A3B (base de la familia) | 35B / ~3B | no disponible | no disponible | Según distribución del autor original |

No se dispone de datos de benchmarks que permitan comparar calidad entre estas variantes. La diferencia práctica entre el original y esta conversión es el motor de ejecución y el formato, no los pesos.

## Limitaciones y advertencias

- Dependencia total del motor Strata: el pack no funciona con llama.cpp, vLLM, TGI ni Ollama; sin el binario `strata` y el perfil correcto el modelo es inservible.
- El shard PLE no está incluido en el repositorio: hay que descargarlo por separado desde ukisai/Swift-Qwen4-35B-A3B-GGUF, lo que añade un paso de configuración y un punto de fallo.
- El layout `--compat-bf16` duplica el tamaño de los expertos (~14 GB frente a ~8 GB) y penaliza el rendimiento en tarjetas de 16 GB hasta que la cache se calienta.
- Repositorio con 0 descargas y 1 like: no hay validación comunitaria ni reportes independientes de calidad o estabilidad.
- Riesgo de alucinación: no cuantificado; no hay benchmarks publicados para este finetune.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; no se puede garantizar calidad fuera del inglés sin evaluación.
- Uso comercial: la licencia Apache-2.0 del modelo base lo permite, pero conviene verificar la licencia del motor Strata, que es software separado y puede tener condiciones distintas.
- El modelo base es un finetune comunitario de un modelo Qwen4 no verificado en esta ficha; la procedencia y los datos de entrenamiento del finetune original no están documentados aquí.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/abliteratemeeeeee/Swift-Qwen4-35B-A3B-Strata
- Modelo base del finetune: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- GGUF del publicador (incluye shard PLE): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GGUF
