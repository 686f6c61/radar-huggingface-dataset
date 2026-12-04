# goldhub/Qwen3.8-27B-BF16-INT4-W4A16-G32-AutoRound-v2

## Resumen

Qwen3.8-27B-BF16-INT4-W4A16-G32-AutoRound-v2 es una cuantizacion de alta fidelidad del modelo multimodal Qwen/Qwen3.8-27B, publicada por el usuario goldhub (Ruach Studio). No es un modelo entrenado desde cero, sino una compresion quirurgica del modelo base que combina capas cuantizadas a INT4 (W4A16, group_size=32) con capas criticas preservadas en BF16: los mecanismos de atencion lineal (`linear_attn.*`, Gated DeltaNet), la torre de vision (`model.visual.*`), los embeddings y la cabeza de salida (`lm_head`).

El objetivo declarado es conservar las capacidades de razonamiento, vision y contexto largo del modelo original en hardware de consumo o prosumer, evitando la degradacion de perplejidad tipica de las cuantizaciones INT4 agresivas. Por eso el repositorio pesa unos 26,4 GB en lugar de los 15-18 GB de una cuantizacion INT4 ingenua.

Es relevante ahora porque permite ejecutar un modelo multimodal de clase 27B con ventana de contexto de hasta 256K en configuraciones de 2x24 GB (RTX 3090/4090) o en una unica GPU de 32 GB, manteniendo licencia Apache 2.0 para uso comercial. La model card reporta velocidades de 17-24 tok/s en pruebas reales y describe soporte de Multi-Token Prediction (MTP).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion lineal (Gated DeltaNet) y atencion estandar, mas torre de vision; soporte de MTP |
| Parametros totales | 11.575.659.760 (segun safetensors; el nombre comercial indica 27B) |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | 256K declarados; 32K estables sin offload, 128K-256K con gestion de KV cache |
| Tipos de cuantizacion | INT4 W4A16, group_size=32, simetrica, AutoRound (2500 iteraciones); capas criticas en BF16 |
| Idiomas soportados | en, zh, ru, uk, el, he |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 28,3 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura hibrida que combina bloques de atencion lineal (Gated DeltaNet) con atencion estandar, ademas de una torre de vision para entrada image-text y video-text. Esta cuantizacion no reentrena el modelo: aplica AutoRound en modo W4A16 con group_size=32 y simetria, durante 2500 iteraciones, calibrando sobre 75.597 muestras de alta calidad (trazas de razonamiento, tareas de codigo complejas y cadenas filosoficas profundas).

La innovacion principal es la preservacion selectiva de capas: el autor identifico mediante mapeo de alineacion de errores que cuantizar `linear_attn` y los bloques visuales introduce una deriva de alineacion severa, por lo que estas capas, junto con `embed_tokens` y `lm_head`, se mantienen en BF16/FP16. El resultado es un modelo hibrido BF16/INT4. No se documentan datos sobre el entrenamiento original del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion disponible.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat v22.2.
- Razonamiento paso a paso en matematicas y logica estructurada.
- Generacion de codigo, incluidos algoritmos clasicos (criba de Eratosthenes, bitarray) y tareas de matematica algoritmica.
- Vision: comprension image-text-to-text mediante torre visual preservada en BF16.
- Video: comprension video-text-to-text.
- Contexto largo: manejo estable de 32K tokens y hasta 128K-256K con offload de KV cache y chunked prefill.
- Multi-Token Prediction (MTP) para acelerar la decodificacion.
- Capacidades multilingues en ingles, chino, ruso, ucraniano, griego y hebreo.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente, aunque la model card menciona cadenas de razonamiento profundas.

## Casos de uso

- Razonamiento matematico asistido: el modelo mantiene logica paso a paso a velocidades de ~23,75 tok/s, adecuado para tutoria o verificacion de demostraciones donde se necesita contexto largo de enunciados.
- Generacion de codigo en produccion: soporta tareas algoritmicas complejas y puede integrarse en pipelines de revision o generacion de codigo, con temperatura recomendada de 0,6 para evitar bucles.
- Analisis de documentos e imagenes: al conservar la torre visual en BF16, permite tareas de image-text-to-text como extraccion de datos de capturas, graficos o formularios escaneados.
- Procesamiento de video: la pipeline video-text-to-text habilita resumenes o descripcion de contenido audiovisual en entornos con GPU de 32 GB o 2x24 GB.
- Analisis de contexto largo: con 32K estables y hasta 256K con chunked prefill, sirve para revisar contratos, informes o bases de codigo extensas manteniendo el hilo del razonamiento.
- Asistente multilingue para Europa del Este y Oriente Proximo: cubre ruso, ucraniano, griego y hebreo, util para atencion al cliente o traduccion tecnica en esas combinaciones.
- Despliegue en estacion de trabajo prosumer: al caber en 2x RTX 3090/4090 con tensor-parallel-size=2, permite prototipar agentes multimodales sin infraestructura de datacenter.
- Investigacion sobre cuantizacion: sirve como referencia de estrategia hibrida BF16/INT4 para estudiar el impacto de preservar capas de atencion lineal y vision.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). El autor declara explicitamente que no mide en esas pruebas por considerarlas contaminadas. Solo se ofrecen mediciones de velocidad en tareas reales:

| Categoria de tarea | Velocidad (tok/s) sin MTP | Notas |
|---|---|---|
| Linea base | ~17,85 | Generacion estandar |
| Razonamiento (matematicas) | ~23,75 | Logica paso a paso |
| Codigo (matematicas/algoritmos) | ~24,29 | Criba de Eratosthenes + bitarray |
| Contexto largo | ~23,22 | 350+ prompt / 340+ salida |
| Estres MTP | ~24,19 | Estabilidad de Multi-Token Prediction |
| Creatividad profunda | ~19,6 - 20,6 | Coherencia narrativa de 16K+ tokens |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM minima: 32 GB (1x RTX 5090, RTX A5000 o V100 32 GB).
- VRAM recomendada: 2x 24 GB (RTX 3090/4090) con `tensor-parallel-size=2`.
- No cabe en GPUs de consumo de 24 GB o menos sin offload de KV cache ni cuantizacion adicional.
- Despliegue recomendado: vLLM con `--tensor-parallel-size 2 --max-model-len 32768 --max-num-seqs 2 --trust-remote-code --enable-prefix-caching`.
- Alternativa: SGLang (TP=2 o PP=3), aunque el autor lo describe como mucho mas lento para esta arquitectura hibrida.
- Para 128K+ de contexto: vLLM con chunked prefill y gestion de KV cache.
- Rendimiento observado: 17,85-24,29 tok/s segun tarea, con MTP habilitado para estabilidad adicional.
- No se documentan cifras de throughput agregado ni latencia de primer token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B (BF16 original) | 27B (nominal) | 256K | Apache 2.0 | Hugging Face | Peso completo ~54 GB; requiere 64 GB+ de VRAM |
| Esta cuantizacion INT4 hibrida | 11,57B (safetensors) | 256K | Apache 2.0 | Hugging Face | ~26,4 GB; cabe en 2x24 GB o 1x32 GB |
| Cuantizacion INT4 ingenua (referencia teorica) | 27B (nominal) | 256K | Apache 2.0 | no disponible | 15-18 GB, con degradacion de perplejidad en contexto largo y multimodal |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion INT4, aun preservando capas criticas, puede degradar tareas de recuperacion multi-hop muy profunda y sintesis filosofica abstracta, segun reconoce el propio autor.
- Riesgo de bucles repetitivos en generaciones largas si se usa temperatura 1,0; se recomienda 0,6 para razonamiento y codigo.
- A 32K de contexto, puzzles logicos muy estructurados (por ejemplo, generacion de Sudoku) pueden fallar o provocar OOM segun la gestion de KV cache del backend.
- Idiomas limitados a en, zh, ru, uk, el, he; no se declara soporte de castellano.
- El numero de parametros en safetensors (11,57B) no coincide con la denominacion comercial 27B; conviene verificar el conteo real antes de planificar despliegues.
- El autor declara que solo responde por los archivos exactos del repositorio: copias, re-subidas, GGUF, EXL2, AWQ o MLX derivados no estan probados ni soportados.
- No se documentan sesgos conocidos ni evaluaciones de seguridad o alineacion en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y sus pesos derivados deben verificarse contra los terminos de Qwen.
- No se confirma soporte explicito de tool calling ni de agentes; conviene validarlo antes de usarlo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/goldhub/Qwen3.8-27B-BF16-INT4-W4A16-G32-AutoRound-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Ruach Studio (autor): https://github.com/igrbible/Ruach_Studio
- Awesome YUE2 (lista curada del autor): https://github.com/igrbible/Awesome-YUE2
