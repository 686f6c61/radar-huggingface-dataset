# halt95/Muse-Glimmer-1.5-30B-W4A16-Merlin

## Resumen
Muse-Glimmer-1.5-30B-W4A16-Merlin es una cuantización INT4 (W4A16) del modelo multimodal denso Muse-Glimmer-1.5-30B de Meta, publicada por el usuario halt95. El modelo base es un transformer denso de 30.000 millones de parámetros con torre de visión y una ventana de contexto de 1.048.576 tokens (1M); esta versión reduce el peso en disco de 55,5 GiB (BF16) a 18,8 GiB y está pensada para servirse en dos o cuatro GPU de 24 GB (RTX 3090, arquitectura Ampere sm86) con el motor Merlin 3.0.3.4 y decodificación especulativa DFlash2. El checkpoint emplea GPTQ sobre las proyecciones de atención (52 capas: 39 de ventana deslizante y 13 completas), las capas feed-forward y `lm_head`, en una base rotada por Hadamard que solo entiende el motor Merlin, con caché KV en FP8 E4M3 y activaciones de 8 bits en feed-forward, atención y cabeza de salida. Es relevante porque permite ejecutar un modelo multimodal de 30B con el contexto completo de 1M en hardware de consumo Ampere, algo impracticable con el original en BF16.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (texto + visión + vídeo); 52 capas, 39 de atención de ventana deslizante y 13 de atención completa |
| Parametros totales | 30B (según nombre del modelo base; el recuento de la etiqueta de parámetros no está verificado) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | W4A16: pesos INT4 grupo 128 simétrico (GPTQ) en una base rotada por Hadamard; activaciones 8 bits en feed-forward, atención y cabeza de salida, 16 bits en el resto; caché KV FP8 E4M3; embeddings, normas y torre de visión en BF16 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), librería vllm; el motor recomienda Merlin 3.0.3.4 |

## Arquitectura y entrenamiento
El modelo base es un transformer denso de 30B con capacidad de visión (pipeline image-text-to-text) y atención mixta: 39 capas de ventana deslizante y 13 de atención completa, lo que explica la ventana de 1M tokens. Esta versión cuantizada no reentrena el modelo, sino que lo comprime a INT4 en las capas feed-forward, las proyecciones de atención y `lm_head`, manteniendo en BF16 los embeddings, las normas y la torre de visión. Las matrices cuantizadas se almacenan en una base rotada por Hadamard específica del motor Merlin, por lo que el checkpoint no es consumible por vLLM, llama.cpp o TGI estándar. La calibración se hizo con 256 filas de texto (934.088 tokens, 55 con llamadas a herramientas) extraídas de datasets públicos de chat, código, tool calling, matemáticas, salida JSON y resúmenes de noticias; la última respuesta de cada fila fue generada por Qwen4-35B-A3B en BF16 y aplicada con la plantilla de chat de Muse Glimmer, sin imágenes. La decodificación especulativa se apoya en el drafter DFlash2 de Meta (`meta-models/Muse-Glimmer-1.5-30B-assistant`, 5,5 GB, BF16) en un repositorio aparte.

## Capacidades
- Generación de texto y razonamiento conversacional con contexto de hasta 1M tokens.
- Comprensión de imagen y texto (image-text-to-text); las imágenes se escalan a un máximo de 4.096 tokens (unos 3,2 megapíxeles).
- Comprensión de vídeo: un clip por petición, leído como hasta 16 imágenes, sin audio.
- Modo de razonamiento explícito ("thinking") con niveles de esfuerzo configurables (el benchmark usa esfuerzo medio).
- Soporte de tool calling / function calling en el entrenamiento de calibración (55 filas seleccionadas con llamadas a herramientas).
- Salida estructurada (JSON) trabajada en la calibración.
- Capacidades multilingües: solo inglés declarado; no se anuncia soporte para otros idiomas.

## Casos de uso
- Análisis de documentos largos en inglés: el modelo procesa hasta 1M tokens de contexto, lo que permite resumir, preguntar o extraer información de libros, expedientes o logs completos sin truncar.
- Revisión de código y generación asistida: con soporte de tool calling y salida JSON puede integrarse en pipelines de CI/CD para explicar diffs o generar informes estructurados.
- Atención al cliente con historial extenso: la ventana de 1M permite mantener conversaciones multi-turno con el historial completo de la sesión y documentación de referencia adjunta.
- Análisis de imágenes en lote: la torre de visión permite clasificar o describir capturas, gráficos y documentos escaneados, escalando cada imagen a un máximo de 4.096 tokens.
- Inspección de clips cortos de vídeo: útil para resumir o etiquetar escenas de hasta 16 fotogramas (por ejemplo, vigilancia o control de calidad visual).
- Servicio local con privacidad de datos: al caber en 2 o 4 RTX 3090, permite desplegar un asistente multimodal en infraestructura propia sin enviar datos a la nube.
- Evaluación comparativa y experimentación con cuantización: el checkpoint documenta métricas de fidelidad frente al BF16 (KLD ≥ 0,0305, 94,0 % de coincidencia en el token superior), lo que lo hace útil para estudiar el impacto de GPTQ a gran escala.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas de inferencia y de fidelidad de la cuantización:

| Metrica | Valor |
|---|---|
| Decode, un stream (4K / 1M), 4× RTX 3090 | 354 / 268 tok/s |
| Decode, un stream (4K / 1M), 2× RTX 3090 | 308 / 220 tok/s |
| Decode, 8 streams simultáneos, 4× RTX 3090 | 990 tok/s |
| Decode, 8 streams simultáneos, 2× RTX 3090 | 873 tok/s |
| Prefill en frío (prompt de 32K), 4× RTX 3090 | 6.117 tok/s |
| Prefill en frío (prompt de 32K), 2× RTX 3090 | 3.543 tok/s |
| Pool KV máximo, 4× RTX 3090 | 7.860.528 tokens |
| Pool KV máximo, 2× RTX 3090 | 2.360.018 tokens |
| Fidelidad frente a BF16 (24 textos, 87.132 tokens) | KLD ≥ 0,0305 (cota inferior con top-20) y 94,0 % de coincidencia en el token superior |

Las cifras se obtuvieron con thinking activado y esfuerzo medio, con el drafter DFlash2 y diseños 2× TP2 o 4× TP2×PP2.

## Requisitos de hardware
- VRAM: el checkpoint ocupa 18,8 GiB en disco y se distribuye entre dos o cuatro GPU de 24 GB; el drafter añade 5,2 GiB en disco y 5,5 GB de descarga. No hay perfil para una sola tarjeta de 24 GB.
- GPU recomendadas: 2× RTX 3090 (24 GB) o 4× RTX 3090 con P2P verificado (`nvidia-smi topo -p2p r` en `OK`); sin P2P se arranca un perfil más lento y no probado. La matriz de hardware del motor cubre otras tarjetas.
- Consumer GPU: sí, en RTX 3090 (Ampere, sm86) en configuraciones de 2 o 4 tarjetas.
- RAM del sistema: 18,4 GiB con dos tarjetas y 28,3 GiB con cuatro (medido), más un caché KV opcional en RAM.
- Despliegue: motor Merlin 3.0.3.4 (servidor compatible con la API de OpenAI en `127.0.0.1:8000`). No es compatible con vLLM, llama.cpp, Ollama ni TGI estándar debido a la rotación Hadamard.
- Latencia y throughput: ver la tabla de benchmarks (308-354 tok/s por stream y 873-990 tok/s con 8 streams; prefill de 3.543-6.117 tok/s).

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-W4A16-Merlin | 30B denso | 1M | INT4 W4A16 (GPTQ, base rotada) | Apache-2.0 | Hugging Face, requiere Merlin 3.0.3.4 |
| Muse-Glimmer-1.5-30B (BF16) | 30B denso | 1M | BF16 (55,5 GiB) | Apache-2.0 | Hugging Face, motor estándar |
| Muse-Glimmer-1.5-30B-assistant (DFlash2) | no disponible | no disponible | BF16 (5,5 GB) | no disponible | Hugging Face, drafter de Meta |

No se dispone de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias
- Solo inglés declarado; el rendimiento en castellano no está evaluado ni documentado.
- La cuantización introduce pérdida medible: KLD de al menos 0,0305 y 94,0 % de coincidencia en el token superior frente al BF16 en 24 textos de prueba.
- El checkpoint solo funciona con el motor Merlin; las herramientas estándar (vLLM, llama.cpp, TGI, Ollama) no leen la base rotada.
- Requiere P2P entre GPU; sin él, el perfil es más lento y no ha sido probado. No existe perfil para una sola GPU de 24 GB.
- Licencia Apache-2.0, pero el modelo base de Meta incluye una política de uso (USAGE_POLICY.md) que indica que no está destinado a menores de 18 años.
- La calibración no incluyó imágenes, por lo que el efecto de la cuantización sobre la torre de visión o tareas visuales no está documentado.
- Vídeo: un único clip por petición, máximo 16 fotogramas y sin audio.
- Como todo LLM, existe riesgo de alucinación; el autor no publica evaluaciones de seguridad ni de sesgos.

## Enlaces
- Checkpoint en Hugging Face: https://huggingface.co/halt95/Muse-Glimmer-1.5-30B-W4A16-Merlin
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter DFlash2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Motor Merlin: https://github.com/halt95/merlin-engine
- Bench card: https://github.com/halt95/merlin-engine/blob/merlin-v3.0.3.4/benchmarks/2026-12-30/Muse-Glimmer-1.5-30B-BENCH-CARD.md
- Changelog del motor: https://github.com/halt95/merlin-engine/blob/merlin-v3.0.3.4/docs/CHANGELOG.md
- Matriz de hardware: https://github.com/halt95/merlin-engine/blob/merlin-v3.0.3.4/docs/merlin/hardware-matrix.md
- Licencia: https://huggingface.co/halt95/Muse-Glimmer-1.5-30B-W4A16-Merlin/blob/main/LICENSE
- NOTICE: https://huggingface.co/halt95/Muse-Glimmer-1.5-30B-W4A16-Merlin/blob/main/NOTICE
- Política de uso de Muse Glimmer: https://huggingface.co/halt95/Muse-Glimmer-1.5-30B-W4A16-Merlin/blob/main/USAGE_POLICY.md
