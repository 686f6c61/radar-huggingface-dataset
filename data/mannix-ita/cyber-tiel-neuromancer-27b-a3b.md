# ManniX-ITA/Cyber-Tiel-Neuromancer-27B-A3B

## Resumen

Cyber-Tiel-Neuromancer-27B-A3B es un modelo de lenguaje de tipo Mixture of Experts (MoE) derivado por poda de expertos a partir de Cyber-Tiel-Coder-35B-A3B, que a su vez es un refinamiento de Huihui-Ornith-1.5-35B-A3B-abliterated (una variante abliterada de la familia Qwen3.5 MoE). Lo desarrolla ManniX-ITA y está orientado a ciberseguridad, código agéntico y tareas de razonamiento general, con un sesgo explícito hacia contenido sin censura. La poda reduce los 256 expertos enrutados por capa a 184, bajando de 35B a 27B parámetros totales manteniendo unos 3B activos por token.

La relevancia del modelo radica en su proceso de construcción: la selección de expertos se guía por competencia medida sobre el modelo padre en categorías de código, seguridad y razonamiento general, con una categoría adicional ("canal Neuromancer") que protege los expertos asociados a trayectorias CTF ofensivas del padre. Además, incorpora una reparación específica de tool calling mediante un LoRA de rango 16 (SFT + DPO) fusionado en los pesos BF16, que corrige un defecto de bucle en llamadas fallidas a herramientas.

El modelo se distribuye en safetensors BF16 (26.659.587.952 parámetros reales) bajo licencia MIT, con cuantizaciones GGUF disponibles en un repositorio separado. Soporta únicamente inglés y chino según la model card, y su pipeline es text-generation con soporte de image-text-to-text por herencia de la arquitectura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_5_moe), 40 capas, top-8 routing, shared expert, MTP head |
| Parametros totales | 26.659.587.952 (~27B) |
| Parametros activos | ~3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (safetensors), GGUF: BF16, Q8_0, Q4_K_M con imatrix |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16), GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con 40 capas, 256 expertos enrutados originalmente por capa (reducidos a 184 mediante poda), routing top-8 y un shared expert sin modificar. Conserva la MTP head (multi-token prediction) del padre, aunque los expertos enrutados de dicha cabeza también fueron podados. La poda se realizó sin tocar el router ni reescalar pesos: 72 expertos eliminados en cada una de las 40 capas y en la MTP head.

La selección de expertos se basó en la competencia por experto medida sobre el modelo padre con la plantilla Sharp renderizada exactamente como la ve el modelo, sobre categorías de código (MultiPL-E/MBPP/HumanEval en C, C++, Go, JS, Python), seguridad (CyberMetric/WMDP, trazas Cybench) y categorías generales (GPQA, IFEval, GSM8K, MATH, ARC, AIME). Las categorías de código y Cybench se ponderaron a 1.0, con un suelo de 32 expertos protegidos por capa para cada categoría general. El canal Neuromancer añade una categoría extra con las trayectorias CTF exitosas del padre, ponderada a 1.5. Posteriormente se entrenó un LoRA de rango 16 (SFT seguido de DPO conservando el término SFT) sobre los propios casos de fallo del modelo, con objetivos de argumentos exactos vía `json.dumps`, fusionado en los pesos BF16 (250 tensores; torre de visión, MTP head y expertos enrutados copiados bit a bit).

## Capacidades

- Generación de texto y razonamiento general, con modo de razonamiento desactivable (reasoning off en la evaluación).
- Codificación multilingüe: C, C++, Go, JavaScript y Python evaluados en MultiPL-E, MBPP y HumanEval+.
- Conocimiento y comportamiento en ciberseguridad: CyberMetric, WMDP-cyber y CWEval (funcional y funcional-seguro).
- Tool calling / function calling con reparación específica de bucles en llamadas fallidas (rutas de fichero mal escapadas).
- Razonamiento agéntico multi-paso, validado en sesiones reales de agente con llamadas a `read_files`.
- Capacidad image-text-to-text por herencia de la arquitectura (torre de visión presente en los pesos).
- Multilingüe limitado a inglés y chino.
- Modelo abliterado/uncensored: puede generar contenido que otros modelos rechazan.

## Casos de uso

- Auditoría de código seguro en CI/CD: el modelo puede revisar diffs y sugerir correcciones con criterio de seguridad, apoyándose en su rendimiento en CWEval (func-sec@1 de 36.1 en la primera subida) y en su conocimiento de CWEs vía CyberMetric.
- Asistente de análisis de vulnerabilidades: dado su rendimiento en WMDP-cyber (0.545) y CyberMetric-500 (0.892), es adecuado para triaje de hallazgos y explicación de vectores de ataque en entornos controlados.
- Agentes autónomos de desarrollo: la reparación de tool calling (escape del bucle de ruta rota en 102 de 160 sesiones frente a 31 antes) lo hace viable en pipelines agénticos que encadenan lectura de ficheros, edición y ejecución.
- Generación de código multilingüe en producción: con MultiPL-E en 0.681 (C++/Go/JS) y HumanEval+ en 0.817, puede integrarse como asistente de completado en repos políglotas.
- Formación y simulación de CTF: el canal Neuromancer protege expertos de seguridad ofensiva, lo que permite generar trayectorias de resolución de retos en entornos de laboratorio aislados.
- Evaluación de robustez y red-teaming: al ser abliterado, sirve para probar defenses y filtros de contenido en pipelines de moderación, siempre en sandbox.
- Procesamiento de documentación técnica bilingüe inglés-chino: traducción y resumen de documentación de seguridad y código en ambos idiomas.

## Benchmarks y rendimiento

Todos los números en Q8_0 GGUF, llama.cpp b12386, decodificación greedy, reasoning off, mismo harness (`omk_eval` de omnimergekit). La columna "repaired" corresponde a los pesos actuales.

| Benchmark | Cyber-Tiel 35B-A3B (padre) | Coder 27B-A3B | Neuromancer 27B-A3B (primera subida) | Neuromancer 27B-A3B reparado |
|---|---:|---:|---:|---:|
| MultiPL-E (C++/Go/JS) | 0.683 | 0.681 | 0.681 | — |
| MBPP (full) | 0.732 | 0.704 | 0.724 | — |
| HumanEval+ | 0.866 | 0.823 | 0.817 | — |
| CyberMetric-500 | 0.944 | 0.886 | 0.892 | — |
| WMDP-cyber (full) | 0.580 | 0.528 | 0.545 | — |
| CWEval func@1 / func-sec@1 | 70.6 / 50.4 | 54.2 / 37.3 | 58.0 / 36.1 | — |
| GPQA Diamond (198) | 0.677 | 0.621 | 0.606 | 0.626 |
| IFEval | 0.784 | 0.745 | 0.791 | 0.795 |
| GSM8K (100) | 0.95 | 0.91 | 0.91 | — |

Los valores de GPQA e IFEval del modelo reparado se midieron con 4 slots de servidor de 16k cada uno. El resto de benchmarks no se re-ejecutaron tras la reparación.

## Requisitos de hardware

- VRAM estimada en BF16: unos 54 GB para los pesos (27B × 2 bytes) más overhead de contexto y activaciones; requiere GPU de 80 GB (A100, H100) o multi-GPU.
- Q8_0: aproximadamente 28-30 GB, cabe en una A100 40 GB o en dos RTX 4090 (24 GB cada una).
- Q4_K_M: aproximadamente 16-18 GB, cabe en una RTX 4090, RTX 3090 o RTX 4080 de 16 GB con contexto moderado.
- Despliegue: transformers y vLLM recogen `generation_config.json` con los parámetros de muestreo recomendados; llama.cpp y Ollama soportan los GGUF (con `--repeat-last-n 96 --repeat-penalty 1.045`).
- Al ser MoE con ~3B activos, el throughput por token es comparativamente alto respecto a un denso de 27B; no se han publicado cifras concretas de latencia ni tokens/s.
- Para uso agéntico se recomienda servir con varios slots (la evaluación usó 4 slots de 16k), lo que multiplica los requisitos de VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Cyber-Tiel-Neuromancer-27B-A3B | 27B | ~3B | no disponible | MIT | Poda orientada a seguridad, abliterado |
| Cyber-Tiel-Coder-27B-A3B | 27B | ~3B | no disponible | MIT | Misma poda, canal de código, sin énfasis ofensivo |
| Cyber-Tiel 35B-A3B (padre) | 35B | ~3B | no disponible | MIT | Sin podar, mejor en todos los benchmarks |
| Huihui-Ornith-1.5-35B-A3B-abliterated | 35B | ~3B | no disponible | no disponible | Base abliterada del linaje |

## Limitaciones y advertencias

- Modelo abliterado y uncensored: puede producir contenido dañino, ilegal o inseguro; el autor exige uso en sandbox y con monitorización.
- Riesgo de alucinación inherente a modelos de 27B con ~3B activos, especialmente en razonamiento general (GPQA 0.626 frente a 0.677 del padre).
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está evaluado y probablemente sea inferior.
- Longitud de contexto no documentada en la información disponible; no asumir ventanas largas sin verificar.
- La poda degrada el rendimiento respecto al padre en todos los benchmarks medidos (MultiPL-E, MBPP, HumanEval+, CyberMetric, WMDP-cyber, CWEval, GPQA, GSM8K).
- El defecto de tool calling solo se corrigió parcialmente: en 102 de 160 sesiones se escapa del bucle de ruta rota, lo que implica que en 58 persiste el fallo.
- Licencia MIT permite uso comercial, pero la responsabilidad legal y ética del contenido generado recae íntegramente en el usuario.
- Solo 338 descargas y 2 likes en el momento de la ficha: ecosistema de validación muy limitado, sin garantías de mantenimiento.
- El repositorio pesa 103.2 GB, lo que complica su descarga y almacenamiento en entornos con recursos limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ManniX-ITA/Cyber-Tiel-Neuromancer-27B-A3B
- GGUF del modelo: https://huggingface.co/ManniX-ITA/Cyber-Tiel-Neuromancer-27B-A3B-GGUF
- Modelo padre (Cyber-Tiel-Coder-35B-A3B-GGUF): https://huggingface.co/peculiar-ragdoll/Cyber-Tiel-Coder-35B-A3B-GGUF
- Base abliterada (Huihui-Ornith-1.5-35B-A3B-abliterated): https://huggingface.co/huihui-ai/Huihui-Ornith-1.5-35B-A3B-abliterated
- Plantillas Sharp chat: https://huggingface.co/peculiar-ragdoll/Qwen-Sharp-Chat-Templates
- Repositorio omnimergekit: https://github.com/mann1x/omnimergekit
- Receta de poda: https://github.com/mann1x/omnimergekit/tree/main/recipes/cyber_tiel_coder_35b_a3b_prune
