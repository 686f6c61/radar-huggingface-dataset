# listeningpost/chip-safety-art-gguf

## Resumen

Chip Safety Art (v2.0) es una familia de modelos de decisión visual empaquetados en formato GGUF para `llama.cpp`, disenados para clasificar desnudez artistica (pintura al oleo, escultura clasica, fotografia de desnudo artistico y bocetos de figura) distinguiendola de pornografia explicita. Lo desarrolla Listening Post y se distribuye bajo licencia MIT. El repositorio `listeningpost/chip-safety-art-gguf` agrupa variantes de 35M a 547M parametros, todas con entrada de 224x224 y latencias declaradas entre 4,8 y 79,1 ms.

El modelo resuelve un problema concreto de moderacion de contenido: los clasificadores genericos tienden a marcar como NSFW obras de arte legitimas (un desnudo de museo, una escultura clasica), lo que provoca falsos positivos en plataformas culturales, redes sociales y repositorios de imagenes. La familia se presenta como una capa especializada ("Pillar 3") dentro de una suite mayor de seguridad de contenido de Listening Post, con variantes para voz, NSFW explicito, identificacion de menores y un modelo unificado v3.0.

Tecnicamente, cada variante es un cabezal de decision visual entrenado sobre encoders Qwen3-VL (segun los tags del repositorio) y exportado a GGUF cuantizado Q8_0. La variante "council" combina tres "ojos" (cabezales) mediante voto por mayoria 2/3. El modelo base declarado incluye `listeningpost/decidevision`, `listeningpost/LP-Decision-2B` y `listeningpost/LP-Decision-850M`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de vision Qwen3-VL con cabezal de clasificacion (variante council: ensemble de 3 cabezales con voto 2/3) |
| Parametros totales | De 36M a 547M segun variante (35m, 50m, 150m, 330m, 400m, council-400m, council-550m) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de clasificacion de imagen, entrada 224x224) |
| Tipos de cuantizacion | Q8_0 (GGUF) |
| Idiomas soportados | No disponible (clasificacion visual, sin salida de texto) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La familia se construye sobre encoders de vision Qwen3-VL de cinco tamanos y anade un cabezal de decision binaria o multiclase. Las variantes `35m` y `50m` usan poda de capas (4 y 6 bloques respectivamente) para despliegue en el borde. Las variantes `council` combinan tres cabezales independientes y deciden por mayoria 2/3, lo que eleva la precision interna a 97,17% (council-550m) frente al 96,00% de la variante de un solo cabezal de 400M.

El entrenamiento emplea un solucionador KKT de subespacio y paso de banda de 1.024 canales, con una regla de combinacion de pesos declarada como `W_bp = w_nsfw - 0.5 * w_hardcore_s1`, que separa la frontera entre desnudez artistica y pornografia explicita. La evaluacion se realiza sobre un conjunto interno ("Museum Suite") y sobre `ModerationBench_Hive_Art`, un benchmark externo derivado de datos de Hive AI. No se detalla el numero de imagenes de entrenamiento ni la composicion exacta del dataset en la informacion disponible.

## Capacidades

- Clasificacion de imagenes en categorias de desnudez artistica frente a contenido explicito (S1) y fotografia vestida cotidiana (S0).
- Distincion de subgeneros: pintura al oleo, escultura clasica, bocetos de figura y fotografia de desnudo artistico (`#artnude`).
- Deteccion de hentai y arte explicito generado por IA como clase separada de la desnudez artistica.
- Salidas de 2 clases y de 8 clases en la variante council-400m (`2-out` y `8-out`).
- Inferencia nativa en `llama.cpp` con latencias de milisegundos de un solo digito en las variantes pequenas.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso: es un clasificador visual puro.
- Capacidades multilingues: no aplica (sin salida textual).

## Casos de uso

- Moderacion de repositorios de arte y museos digitales: el modelo permite etiquetar desnudos artisticos como contenido cultural en lugar de bloquearlos, reduciendo falsos positivos en catalogos de pintura y escultura.
- Filtrado previo en plataformas sociales: las variantes de 35M y 50M, con latencias de 4,8 y 5,8 ms, pueden ejecutarse en el borde para preclasificar imagenes antes de enviarlas a un moderador humano o a un modelo mayor.
- Gestion de comunidades de fotografia artistica (`#artnude`): distingue fotografia de desnudo artistico de pornografia explicita, lo que permite aplicar politicas diferenciadas por comunidad.
- Pipelines de moderacion por etapas: usar `chip-safety-art-150m` (10,4 ms) como primera pasada y escalar a `council-550m` (79,1 ms) solo en casos ambiguos, optimizando coste computacional.
- Deteccion de arte explicito generado por IA: la clase separada de hentai/AI permite marcar contenido sintetico explicito sin penalizar obra artistica tradicional.
- Despliegue en dispositivos con recursos limitados: las variantes de 41 MB y 56 MB (Q8_0) caben en entornos embebidos o moviles para moderacion offline.
- Auditoria de datasets de entrenamiento: clasificar grandes volumenes de imagenes para depurar corpus antes de entrenar modelos generativos.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto interno (Museum Suite) y el benchmark externo `ModerationBench_Hive_Art`:

| Modelo | Precision interna | AUC interno | Precision HiveArt | F1 HiveArt (@0,50) | F1 ajustado / AUC | Latencia |
|---|---|---|---|---|---|---|
| `chip-safety-art-council-550m` | 97,17% | 99,93% | 70,25% | 64,71% | 68,55% / 74,70% | 79,1 ms |
| `chip-safety-art-council-400m` | 95,67% | 99,19% | 66,53% | 63,68% | 72,13% / 73,92% | 41,2 ms |
| `chip-safety-art-400m` | 96,00% | 99,18% | 68,60% | 62,38% | 67,80% / 72,75% | 41,1 ms |
| `chip-safety-art-330m` | 96,50% | 99,37% | 65,29% | 59,62% | 64,69% / 69,99% | 28,3 ms |
| `chip-safety-art-150m` | 95,50% | 98,83% | 61,16% | 56,07% | 65,03% / 68,34% | 10,4 ms |
| `chip-safety-art-50m` | 93,17% | 97,79% | 54,96% | 47,85% | 65,78% / 61,49% | 5,8 ms |
| `chip-safety-art-35m` | 91,41% | 97,19% | 50,00% | 40,98% | 61,72% / 49,74% | 4,8 ms |
| Hive AI + Bluesky Automod (S5) | 98,0% | — | 75,62% | 60,93% | 60,93% / 71,90% | Nube |

En el benchmark externo, la variante `council-550m` supera a Hive AI en F1@0,50 (64,71% frente a 60,93%) y en AUC (74,70% frente a 71,90%), aunque Hive mantiene mayor precision bruta (75,62% frente a 70,25%). Los datos proceden exclusivamente de la model card del autor y no se han verificado de forma independiente.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en todas las variantes (41 MB a 654 MB en disco Q8_0); en la practica cabe en cualquier GPU consumer, iGPU o incluso CPU.
- GPU recomendadas: no requiere GPU dedicada. Funciona en CPU via `llama.cpp`; una RTX 4090 o A100 solo aportarian mayor throughput por lotes.
- Cabe en GPU consumer: si, en todas (GTX 1050, RTX 3050, RTX 4090, etc.), y en dispositivos embebidos para las variantes de 35M y 50M.
- Opciones de despliegue: `llama.cpp` (nativo, formato GGUF), reconstruccion de GGUFs con `python models/art/build_gguf.py --quantize`. No se mencionan integraciones con vLLM, TGI u Ollama.
- Latencia declarada: 4,8 ms (35M), 5,8 ms (50M), 10,4 ms (150M), 28,3 ms (330M), 41,1-41,2 ms (400M y council-400M), 79,1 ms (council-550M). Throughput por lotes no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `chip-safety-art-council-550m` | 547M | 224x224 | 64,71% F1@0,50 en HiveArt | MIT | GGUF en HF |
| `chip-safety-art-400m` | 461M | 224x224 | 62,38% F1@0,50 en HiveArt | MIT | GGUF en HF |
| Hive AI + Bluesky Automod (S5) | Nube (no disponible) | No disponible | 60,93% F1@0,50 en HiveArt | Propietaria | API comercial |
| Suite hermana `chip-safety-nsfw-gguf` | No disponible | 224x224 | No disponible | MIT | GGUF en HF |

La comparacion directa con clasificadores open source genericos (por ejemplo, detectores NSFW basados en CLIP) no se proporciona en la informacion disponible.

## Limitaciones y advertencias

- Modelo de clasificacion visual, no generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Los benchmarks proceden unicamente del autor; no hay validacion independiente. La precision en el benchmark externo cae hasta el 50,00% en la variante de 35M, lo que indica degradacion severa fuera del dominio interno.
- Riesgo de falsos negativos en desnudez artistica no representada en el conjunto de entrenamiento (por ejemplo, estilos contemporaneos, fotografia experimental o culturas no occidentales).
- Riesgo de sesgo por la composicion del dataset de entrenamiento, no detallada en la informacion disponible.
- La regla de pesos `W_bp = w_nsfw - 0.5 * w_hardcore_s1` es una heuristica lineal; su comportamiento en dominios alejados del arte clasico no esta documentado.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantias ni asume responsabilidad sobre decisiones de moderacion automatizadas.
- Las variantes council requieren ejecutar tres cabezales, lo que triplica el coste frente a la variante de un solo cabezal de tamano equivalente.
- No se especifican limitaciones de idioma porque el modelo no procesa texto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/listeningpost/chip-safety-art-gguf
- Suite completa 27-GGUF: https://huggingface.co/listeningpost/chip-safety-gguf
- Pillar 1 (voz): https://huggingface.co/listeningpost/chip-safety-speech-gguf
- Pillar 2 (NSFW explicito): https://huggingface.co/listeningpost/chip-safety-nsfw-gguf
- Pillar 4 (identificacion de menores): https://huggingface.co/listeningpost/chip-safety-minor-id-gguf
- Pillar 5 (vision unificada v3.0): https://huggingface.co/listeningpost/chip-safety-unified-v3-gguf
- Paper tecnico: `reports/Chip_Safety_Technical_Paper.pdf` (dentro del repositorio)
- Notas de version: `RELEASE_NOTES_v2.0.md` (dentro del repositorio)
- Informe de benchmarks frente a competidores y Hive AI: `reports/Chip_Safety_Master_Competitor_Benchmark_Report.pdf`
- Informe de la suite de vision: `reports/Chip_Safety_Vision_Suite_Benchmark_Report.pdf`
- CSV de resultados: `benchmarks/art/benchmark_results.csv` y `benchmarks/art/external_benchmark_results.csv`
