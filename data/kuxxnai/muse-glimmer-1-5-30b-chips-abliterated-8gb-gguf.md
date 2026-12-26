# kuxxnai/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-8GB-GGUF

## Resumen

Muse-Glimmer-1.5-30B-CHiPS-Abliterated-8GB-GGUF es una cuantización GGUF derivada de `Kujirachan/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-GGUF` (cuyo modelo original es `meta-models/Muse-Glimmer-1.5-30B`), publicada por el usuario `kuxxnai` el 23 de diciembre de 2026. El objetivo declarado es permitir la ejecución completa en GPU de un modelo de aproximadamente 27.850 millones de parámetros en equipos con 8 GB de VRAM, reduciendo el peso a 7,85 GB (2,25 bits por peso efectivos) mediante cuantización de muy bajos bits y una técnica de destilación de escalas denominada SBSB-v2.

La relevancia de esta ficha reside en dos factores: por un lado, demuestra que un modelo denso de ~28B puede caber íntegro en una GPU de portátil de 8 GB (RTX 4060 Laptop) manteniendo velocidades de 15-16 tokens por segundo en decodificación; por otro, incorpora la variante "abliterated" del modelo base, es decir, pesos modificados para eliminar los mecanismos de rechazo, lo que condiciona su uso en producción y exige advertencias explícitas.

El repositorio ocupa 7,8 GB, cuenta con 2.108 descargas, no tiene likes y está etiquetado con licencia Apache 2.0. Los idiomas declarados son japonés e inglés, y la arquitectura subyacente no se detalla en la información disponible más allá de los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (no se detalla en la informacion disponible; el modelo base es `meta-models/Muse-Glimmer-1.5-30B`) |
| Parametros totales | 27.854.794.240 (~27,85B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 16K verificados en las pruebas del autor (c16384); el máximo nativo no se indica |
| Tipos de cuantizacion | GGUF de muy bajos bits: 2,25 bpw efectivos (variante D, 7,85 GB) y 2,53 bpw (variante C, 8,82 GB) |
| Idiomas soportados | Japones (ja), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp b13559 o superior) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo original (`Muse-Glimmer-1.5-30B`): no se indican el tipo de atención, el número de capas, la dimensión oculta ni los datos de entrenamiento (tokens, composición del corpus, uso de RLHF o DPO). Los metadatos del Hub solo confirman que se trata de un modelo de 27.854.794.240 parámetros orientado a generación de texto conversacional.

Sí está documentado el proceso de cuantización y destilación aplicado por el autor de esta derivación. Partiendo del GGUF `CHiPS-Abliterated` de `Kujirachan`, se generó un maestro `CHiPS Q8_0` y se aplicó **SBSB-v2 (Super-Block Scale Baking)** con coste `+0 B` de tamaño: una destilación de escalas por superbloque con 65 bins estratificados y una retención de validación de 32 × 512 tokens. Según las métricas del autor, esto redujo el `tail_KL` de 0,6419 a 0,3523 (−45,1%), bajó la perplejidad de validación de 10,1874 a 7,6629 y elevó el Top-1 de 70,45% a 78,75% (+8,30 puntos). Frente a `unsloth Q8_0` con perplejidad base 2,039865, la variante D final obtiene KLD medio de 0,344292 ± 0,007940 (frente a 0,492618 antes de la destilación, −30,1%), perplejidad media de 2,647353 y coincidencia de Top-p de 82,194%, aunque el autor advierte que esa KLD incluye tanto el error de cuantización como el desplazamiento de pesos de la variante abliterated.

## Capacidades

- Generación de texto conversacional en japonés e inglés, con modo de razonamiento interno (la model card menciona las etiquetas think y recomienda `--reasoning-effort low` y `max_tokens >= 1024` para evitar truncamientos por `finish=length`).
- Razonamiento multi-paso: las pruebas del autor incluyen tareas de "Tool", "Code" y "Summary" con distintos patrones de decodificación.
- Cumplimiento de formato y uso de herramientas implícito en las pruebas de "Tool" (no se describe explícitamente un esquema de function calling nativo).
- Decodificación especulativa mediante n-gramas: `ngram-map-k` y `ngram-mod` con `match=4`, `min=4`, `max=16`, que multiplican el rendimiento en texto con repetición predecible (hasta 50,91 tok/s en resúmenes).
- Eliminación de rechazos (variante "abliterated"): 0/30 rechazos explícitos en el conjunto de 30 peticiones abstractas del autor y 30/30 respuestas normales en 30 prompts benignos.
- Sin capacidades multimodales (visión o audio) documentadas en la información disponible.

## Casos de uso

- **Ejecución local en portátiles con GPU de 8 GB**: la configuración `off0` (52/52 capas en GPU, `token_embd` en CPU) ocupa 7,31 GiB y deja 397-425 MiB libres, lo que permite usar un modelo de ~28B en una RTX 4060 Laptop sin depender de la nube. Es el caso de uso principal de la ficha y para el que el autor publica las mediciones.
- **Generación de código en local**: las pruebas con prompt "Code" alcanzan 15,93 tok/s en decodificación individual y 16,85 tok/s con decodificación especulativa por n-gramas, lo que lo hace viable para autocompletado y explicación de código en editores con integración vía `llama-server`.
- **Resúmenes reproducibles a alta velocidad**: con `ngram-map-k,ngram-mod (match=4)`, el caso de prueba "Summary" escala a 50,91 tok/s con 284/399 tokens aceptados, adecuado para pipelines por lotes donde el texto de entrada comparte estructura con la salida.
- **Investigación sobre cuantización extrema**: el repositorio incluye las métricas KLD, PPL y Top-1 antes y después de SBSB-v2, útiles para evaluar técnicas de destilación de escalas en cuantizaciones de ~2 bpw.
- **Experimentos de alineación y refusal**: la combinación de la variante abliterated con una cuantización de 2,25 bpw permite estudiar si la cuantización agresiva revierte el comportamiento de rechazo; el autor verifica 0/30 rechazos, lo que constituye un banco de pruebas reproducible para analizar este efecto.
- **Investigación con modelos japonés/inglés**: el modelo declara soporte de ambos idiomas, lo que lo hace utilizable para prototipos bilingües en un único modelo local con un presupuesto de VRAM de 8 GB.
- **Despliegue híbrido CPU/GPU**: la variante C (8,82 GB, `off4`, 48/52 capas en GPU) ofrece una alternativa cuando se dispone de algo más de memoria o se acepta una caída de ~25% en velocidad (11,66-12,04 tok/s) a cambio de más VRAM libre (313-317 MiB).

## Benchmarks y rendimiento

El autor publica mediciones de rendimiento y calidad de cuantización en lugar de benchmarks estándar (MMLU, HumanEval, GSM8K); no se han publicado resultados de benchmarks de razonamiento en la información disponible.

| Metrica | Candidate D (FULLGPU, off0) | Candidate C (Q4KJA, off4) |
|---|---|---|
| Tamano | 7,85 GB / 7,31 GiB (2,25 bpw, +0 B) | 8,82 GB / 8,21 GiB (2,53 bpw) |
| Capas en GPU | 52/52 (off0) | 48/52 (off4) |
| Decodificacion individual (45W) | 15,72-15,97 tok/s | 11,66-12,04 tok/s |
| Primera ejecucion en frio + ngram (match=4) | Summary 50,91 / Tool 35,60 / Code 16,85 tok/s | Summary 17,75 / Tool 16,43 tok/s |
| VRAM libre minima | 397 MiB (425 sin especulacion) | 317 MiB (301 con ngram) |
| KLD congelada (32×512, vs Q8_0 estandar) | 0,344292 ± 0,007940 (-30,1% respecto a pre-bake 0,492618) | No disponible |
| Perplejidad media (vs Q8_0, base 2,039865) | 2,647353 | No disponible |
| Coincidencia Top-p | 82,194% | No disponible |
| Rechazos | 0/30, 30/30 benignos correctos | 0/30, 30/30 benignos correctos |

Medidas adicionales de SBSB-v2 en Colab L4 (retencion estratificada de 32×512): `tail_KL` 0,6419 → 0,3523 (-45,1%), PPL de retencion 10,1874 → 7,6629, Top-1 70,45% → 78,75%.

| Metrica | Valor |
|---|---|
| `tail_KL` antes / despues | 0,6419 / 0,3523 (-45,1%) |
| PPL de retencion antes / despues | 10,1874 / 7,6629 |
| Top-1 antes / despues | 70,45% / 78,75% |
| Deriva de bake FP16 etapa 1→2 | -0,000002 |

## Requisitos de hardware

- VRAM para inferencia: 7,31 GiB con las 52 capas en GPU (`off0`, contexto 16K, KV `q8_0`) y 8,21 GiB en configuración híbrida `off4`.
- GPU verificada: RTX 4060 Laptop 8 GB, con límite de potencia de 45W y escritorio iGPU activo; la GPU también se usó en Colab L4 para las mediciones de SBSB-v2.
- ¿Cabe en GPU de consumo? Sí, en GPU de 8 GB o más, siempre que el resto del sistema no consuma memoria gráfica adicional relevante (el margen libre medido es de 397-425 MiB).
- Opciones de despliegue: `llama.cpp` (b13559 o superior) con `llama-server` y `huggingface-cli` para la descarga; no se mencionan vLLM, TGI, Ollama ni otras.
- Parámetros de ejecución recomendados: contexto 16384, KV en `q8_0`, `max_tokens >= 1024` (1024-2048+), `--reasoning-effort low`, temperatura 0 para las mediciones publicadas.
- Latencia y rendimiento: 15,72-15,97 tok/s en decodificación individual (off0); 16,85 totk/s en código con ngram; 50,91 tok/s en resúmenes con ngram-map-k/mod; 11,66-12,04 tok/s en `off4`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Rendimiento documentado |
|---|---|---|---|---|---|
| kuxxnai/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-8GB-GGUF | 27,85B (denso) | 16K verificados | GGUF 2,25 bpw (7,85 GB) | Apache 2.0 | 15,72-15,97 tok/s (RTX 4060 Laptop); KLD 0,3443 vs Q8_0 |
| Kujirachan/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-GGUF | 27,85B (derivado) | No disponible | GGUF (Q8_0 y otros) | Apache 2.0 | Usado como maestro Q8_0; no se proporcionan sus metricas en esta ficha |
| kuxxnai/Muse-Glimmer-1.5-30B-8GB-JA-GGUF | 27,85B (derivado) | No disponible | GGUF 8 GB | Apache 2.0 | Edicion estandar (sin abliteration) del mismo autor; no se dan metricas |
| meta-models/Muse-Glimmer-1.5-30B | ~28B (original) | No disponible | Safetensors (original) | No disponible | Modelo base; no se proporcionan benchmarks en la informacion disponible |

Nota: no se dispone de datos de benchmarks de modelos de terceros (Llama, Qwen, Mistral y similares) en la información suministrada, por lo que no se realiza una comparación numérica con ellos.

## Limitaciones y advertencias

- La variante "abliterated" está modificada para suprimir rechazos: 0/30 rechazos explícitos en el conjunto de prueba del autor. No es un modelo alineado para uso en producción sin salvaguardas externas y puede generar contenido sensible o inapropiado.
- No es un lanzamiento oficial de Meta, Unsloth ni Kujirachan; el autor lo declara explícitamente. La calidad final combina la modificación de pesos upstream, una cuantización de ~2,25 bpw y la destilación SBSB-v2, de modo que la KLD publicada no aísla el error de cuantización.
- La cuantización de 2,25 bpw implica pérdida de calidad frente a Q8_0: la perplejidad media es 2,6474 frente a 2,0399 del Q8_0 estándar, y el KLD es 0,3443, no cero. Las tareas que exijan precisión alta de razonamiento aritmético o código complejo deberían validarse antes de usar este modelo.
- El conjunto de evaluación de rechazos del autor (30 prompts) es distinto del usado por Kujirachan (90 prompts), lo que impide una comparación directa de ambos.
- Los idiomas soportados son solo japonés e inglés; no se documenta un rendimiento fiable en castellano u otros idiomas.
- El contexto máximo verificado es de 16K con KV `q8_0`; no se indica el contexto nativo del modelo ni el comportamiento a longitudes mayores.
- El uso de decodificación especulativa por n-gramas solo acelera casos con estructura repetitiva; en "Code" el rendimiento con ngram es prácticamente igual al de decodificación estándar.
- Con 397-425 MiB de VRAM libre, cualquier proceso adicional en la GPU (escritorio, vídeo, otras aplicaciones) puede provocar OOM; conviene usar el modo `off4` en entornos con carga gráfica concurrente.
- Licencia Apache 2.0 declarada, pero el modelo base y la modificación de abliteration pueden tener condiciones propias no detalladas en la información disponible; conviene revisar los repositorios upstream antes de un uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/kuxxnai/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-8GB-GGUF
- Modelo base GGUF: https://huggingface.co/Kujirachan/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-GGUF
- Modelo original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Edicion estandar (no abliterated) 8GB: https://huggingface.co/kuxxnai/Muse-Glimmer-1.5-30B-8GB-JA-GGUF
- Codigo, recetas de cuantizacion y logs de evaluacion (GitHub): https://github.com/KURENAI-beat/Muse-Glimmer-1.5-30B-8GB-Research
