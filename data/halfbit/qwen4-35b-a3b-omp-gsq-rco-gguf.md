# halfbit/Qwen4-35B-A3B-omp-GSQ-RCO-GGUF

## Resumen

halfbit/Qwen4-35B-A3B-omp-GSQ-RCO-GGUF es una construccion cuantizada en GGUF del modelo Qwen4-35B-A3B, un transformer de tipo Mixture of Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token segun la nomenclatura del identificador. Sobre la base cuantizada IQ3_XXS publicada por ISTA-DASLab, el autor ha fusionado la LoRA omp-v3 de wolfiesch, entrenada especificamente para agentes de programacion (coding agents).

El resultado es un unico paquete de pesos que no requiere cargar ni aplicar la LoRA por separado, por lo que funciona en aplicaciones sin soporte de LoRA. El compromiso principal es que el modelo produce respuestas mas cortas (un 36 % menos de tokens de salida en HumanEval+ y un 17 % menos en MBPP+), lo que reduce el tiempo por respuesta un 41 % en HumanEval+ y un 13 % en MBPP+, a costa de perder precision en tareas con especificaciones estrictas.

La relevancia actual radica en que combina un MoE de 3.000 millones de parametros activos con cuantizacion IQ3_XXS (16,09 GB), lo que lo hace desplegable en hardware consumer de gama alta y en Mac mediante decodificacion especulativa con la capa MTP del propio modelo. El repositorio tiene 3.209 descargas y 5 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), con capa MTP para decodificacion especulativa |
| Parametros totales | 35.000 millones (35B, segun identificador) |
| Parametros activos | 3.000 millones (3B, segun identificador A3B) |
| Longitud de contexto | Hasta 128K tokens (segun comandos de ejemplo del autor con `--max-context 128K`) |
| Tipos de cuantizacion | IQ3_XXS para los pesos (16,09 GB); tabla n-gram en Q8_0 (21,8 GB) o IQ4_NL (11,52 GB); la base recomienda tabla BF16 (41 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo partido en dos: pesos + tabla n-gram) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE de 35.000 millones de parametros totales con 3.000 millones activos por token. La construccion concreta de este repositorio combina dos piezas: la cuantizacion IQ3_XXS y el esquema GSQ-RCO (con tabla n-gram externa) de ISTA-DASLab, y la LoRA omp-v3 de wolfiesch, entrenada para agentes de programacion y fusionada en los pesos mediante merge. El formato se divide en dos archivos: el principal (`-00001-of-00002.gguf`, 16,09 GB) y la tabla n-gram (`-00002-of-00002.gguf`), que es identica para cualquier build GSQ-RCO y puede reutilizarse desde el repositorio de ISTA-DASLab.

La arquitectura incluye una capa MTP (multi-token prediction) que se aprovecha en llama.cpp para decodificacion especulativa con `--spec-type draft-mtp --spec-draft-n-max 3`. El proceso de entrenamiento de la LoRA original no detalla numero de tokens, composicion del dataset ni si hubo RLHF o DPO; estos datos no estan disponibles en la informacion proporcionada. La KLD entre esta build y la base es de 0,051 en WikiText-2 y 0,075 en el codigo fuente de llama.cpp (24 x 512 tokens cada uno), con coincidencia del token top del 91,3 % y 93,6 % respectivamente.

## Capacidades

- Generacion de texto y codigo, orientada a agentes de programacion por el entrenamiento de la LoRA omp-v3.
- Razonamiento matematico y de programacion segun los benchmarks reportados (HumanEval+, MBPP+ y tareas de especificacion estricta).
- Soporte de agentes y razonamiento multi-paso por la etiqueta `coding-agent` y la naturaleza de la LoRA.
- Soporte de decodificacion especulativa mediante la capa MTP interna o un modelo draft externo (DFlash2 en Splash).
- Compatibilidad con servidores OpenAI API a traves de llama-server (`--jinja`) y de Splash.
- Capacidad de contexto largo, hasta 128K tokens en configuracion de ejemplo.
- Adaptador de harness (`harness-adapter` segun etiquetas), orientado a flujos de agente de programacion.
- Soporte de tool calling y function calling: no disponible explicitamente en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de codigo en pipelines de CI/CD: el modelo puede integrarse via llama-server o Splash exponiendo la API OpenAI en local, lo que permite generar parches y completar tests dentro de flujos automatizados sin exponer codigo a un servicio externo.
- Agentes de programacion asistida: la LoRA omp-v3 esta entrenada para coding agents, con capacidad de razonamiento multi-paso y contexto hasta 128K, adecuada para asistentes que consultan repositorios completos.
- Autocompletado de codigo en IDE local: con 16,09 GB en IQ3_XXS y decodificacion especulativa, el modelo puede servirse en una workstation para autocompletado y generacion de funciones en tiempo real (169 tokens/s en Mac con Splash, 83 con llama.cpp).
- Generacion de funciones cortas y completado de tests: en HumanEval+ obtiene 86,6 % de pass rate en la version base y 91,5 % en esta build, lo que lo hace apto para synthesise de funciones unitarias.
- Prototipado de herramientas de calculo y procesamiento de JSON: aunque el modelo falla con mas frecuencia en parsing de duraciones, glob matching y rutas JSON en entradas malformadas, sigue siendo util para entornos de prototipado donde el coste de un fallo es bajo.
- Despliegue en portatiles Mac: mediante Splash y el draft model DFlash2, el modelo es ejecutable en Apple Silicon con throughput de 169 tokens/s segun el autor.
- Evaluacion offline de especificaciones de tambien llamadas: el modelo sirve como base para investigar trade-offs de fusion de LoRA y cuantizacion enfrentando las 96 tareas strict-spec.

## Benchmarks y rendimiento

Los datos aportados por el autor comparan esta build con la base IQ3_XXS de ISTA-DASLab y con una variante abliterated + omp:

| Build | Tamano | HumanEval+ | MBPP+ | Strict tasks | Segundos/respuesta (HumanEval+ / MBPP+) |
|---|---:|---:|---:|---:|---:|
| Base, ISTA-DASLab | 15,54 GB | 86,6 % | 72,0 % | 80/96 | 5,8 / 6,4 |
| omp (este repositorio) | 16,09 GB | 91,5 % | 69,3 % | 69/96 | 3,4 / 5,6 |
| abliterated + omp | 16,09 GB | 88,4 % | 70,1 % | 73/96 | 4,1 / 5,2 |

Diferencia contra la base: HumanEval+ sube 4,9 puntos y MBPP+ baja 2,6 puntos (McNemar p = 0,10 y 0,18 respectivamente, por lo que las diferencias pueden deberse al azar). En tokens de salida: HumanEval+ pasa de 1.160 a 741 (-36 %), MBPP+ de 1.348 a 1.122 (-17 %), strict tasks con 30 % menos tokens. La velocidad de emision de tokens es similar a la base, de modo que la reduccion de tiempo por respuesta se debe a la menor longitud.

Metricas derivadas: KLD frente a la base de 0,051 en WikiText-2 y 0,075 en el codigo de llama.cpp; coincidencia del token top del 91,3 % y 93,6 %. Velocidad: 169 tokens/s en Mac con Splash y 83 con llama.cpp, ambas con decodificacion especulativa. No se han publicado resultados de benchmarks adicionales (MMLU, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16,09 GB en IQ3_XXS para los pesos, mas la tabla n-gram asociada. Con Q8_0 (21,8 GB) el total ronda los 38 GB; con IQ4_NL (11,52 GB) la suma es de unos 28 GB.
- Cabe en GPU consumer de gama alta: 24 GB (por ejemplo RTX 4090 o 3090) con tabla IQ4_NL o Q8_0 parcialmente en memoria; 16 GB no es suficiente para cargar todo el archivo IQ3_XXS mas tabla.
- Recomendacion del autor para tablas: BF16 (41 GB) segun ISTA-DASLab, aunque el autor reporta resultados equivalentes con Q8_0.
- GPU recomendadas: A100 40 GB, H100 80 GB, RTX 4090 24 GB con tabla reducida; no hay datos de rendimiento en A100/H100 en la informacion proporcionada.
- Mac: viable en Apple Silicon mediante Splash con el modelo draft DFlash2; 169 tokens/s segun el autor.
- Opciones de despliegue: llama.cpp (build con soporte Qwen4, PR #33626), Splash (macOS, servidor OpenAI en `http://localhost:8000/v1`), Strata (NVIDIA/AMD/Intel, 1,2-1,5x mas rapido que llama.cpp en pruebas de la comunidad), LM Studio (requiere ambos archivos bajo los nombres de symlink), llama-server (servidor OpenAI en `http://localhost:8080/v1`).
- Latencia y throughput: 169 tokens/s en Mac con Splash, 83 con llama.cpp; 3,4 s por respuesta en HumanEval+ y 5,6 s en MBPP+ segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval+ | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B IQ3_XXS (base ISTA-DASLab) | 35B (3B activos) | no disponible | 86,6 % | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-omp (este repositorio) | 35B (3B activos) | hasta 128K | 91,5 % | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-abliterated-omp | 35B (3B activos) | no disponible | 88,4 % | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-omp-v3-lora (solo LoRA) | 35B (3B activos) | no disponible | no disponible | Apache 2.0 | Hugging Face |

No se dispone de comparativas con otros modelos de la misma categoria y tamano fuera del ecosistema Qwen4 en la informacion proporcionada.

## Limitaciones y advertencias

- Peor rendimiento en tareas con especificacion estricta: 69/96 frente a 80/96 en la base (McNemar p = 0,06), con fallos concentrados en glob matching, rutas JSON, calculadora y parsing de duraciones, especialmente ante entradas malformadas.
- Menor tasa de MBPP+ (69,3 % frente al 72,0 % de la base), aunque la diferencia no es estadisticamente significativa.
- Riesgo de alucinacion en codigo: no se han evaluado ni publicado metricas de alucinacion en la informacion disponible.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible; no se garantiza cobertura multilingue mas alla del ingles en benchmarks.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones heredadas de la base ISTA-DASLab y de la LoRA wolfiesch, que tambien figuran con Apache 2.0 en el repositorio.
- Requiere dos archivos en la misma carpeta con los nombres de symlink correctos para funcionar en LM Studio y aplicaciones que no resuelven enlaces simbolicos; en Windows hay que renombrar el segundo archivo en lugar de enlazarlo.
- El codigo cuantizado IQ3_XXS introduce perdida frente al modelo original en BF16; la KLD de 0,051-0,075 mide esa divergencia.
- La fusion de LoRA impide desactivarla en tiempo de ejecucion; si se necesita la base sin LoRA, hay que descargar el repositorio de ISTA-DASLab.
- La tabla n-gram Q8_0 (21,8 GB) y BF16 (41 GB) consumen una cantidad considerable de VRAM adicional; con GPUs de 24 GB conviene usar IQ4_NL.
- El modelo esta disenado para agentes de programacion y puede rendir peor en tareas genericas de texto comparado con checkpoints no especializados.

## Enlaces

- Hugging Face: https://huggingface.co/halfbit/Qwen4-35B-A3B-omp-GSQ-RCO-GGUF
- Modelo base cuantizado (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- LoRA original (wolfiesch): https://huggingface.co/wolfiesch/Qwen4-35B-A3B-omp-v3-lora
- Variante abliterated + omp: https://huggingface.co/halfbit/Qwen4-35B-A3B-abliterated-omp-GSQ-RCO-GGUF
- Tabla n-gram IQ4_NL: https://huggingface.co/halfbit/Qwen4-35B-A3B-ngram-IQ4_NL-GGUF
- Draft model DFlash2: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Splash (runtime macOS): https://github.com/incoai/splash
- PR de llama.cpp para soporte Qwen4: https://github.com/ggml-org/llama.cpp/pull/33626
- Strata (runtime alternativo): https://github.com/Niko1221/Strata
- Paper arXiv 2604.18556: https://arxiv.org/abs/2604.18556
- Paper arXiv 2605.00649: https://arxiv.org/abs/2605.00649
