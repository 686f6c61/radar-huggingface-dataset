# HadrianLabs/DeepSeek-V4.1-Flash-1214-Aether

## Resumen

DeepSeek-V4.1-Flash-1214-Aether es una compilación cuantizada en formato Aether del modelo DeepSeek-V4.1-Flash-1214, desarrollada por Hadrian Labs, un laboratorio de IA con sede en Nueva Zelanda. El objetivo declarado del proyecto es hacer viable la ejecución de un modelo MoE de gran tamaño sobre hardware Blackwell de consumo sin degradar en exceso la calidad respecto al checkpoint original en BF16.

El modelo conserva la arquitectura Mixture-of-Experts del original (40 capas MoE con 15.360 expertos enrutados), una tabla Engram nativa en MXFP4 de 768 millones de filas, un drafter DSpark de tres etapas con 128 expertos para decodificación especulativa, una torre de visión `deepseek41v` y un contexto de hasta 1.048.576 tokens. Todo ello se empaqueta en un único fichero `.aether` de 225,46 GiB que incluye pesos, drafter, torre de visión y tokenizador.

La relevancia de esta ficha radica en que el modelo no es un checkpoint original de DeepSeek, sino una derivación cuantizada de terceros con metodología propia (`STQ-PAIR1` V2), publicada bajo licencia MIT y orientada al motor de inferencia abierto Hadrian Aether. Esto lo convierte en una opción interesante para experimentación en hardware limitado, aunque con las cautelas propias de un proyecto pequeño y con benchmarks no verificados por terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con 40 capas de expertos enrutados, torre de visión `deepseek41v`, drafter DSpark y tabla Engram MXFP4 |
| Parametros totales | No disponible (el repo ocupa 242,1 GB; el fichero `.aether` pesa 225,46 GiB) |
| Parametros activos | No disponible |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | STQ-PAIR1 V2 (asignación variable de bits, mínimo 1,5 bpw en expertos enrutados, media 1,7500 bpw), MXFP4 nativo para la tabla Engram, Q8_0/BF16/F32 en el tronco denso |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | `.aether` (formato propietario del motor Hadrian Aether) |
| Vocabulario | 129.280 tokens |
| Tamaño del fichero | 225,46 GiB en un único `.aether` |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE del DeepSeek-V4.1-Flash-1214 original: 40 capas de expertos enrutados con 15.360 expertos en total. Hadrian Labs no reentrena el modelo, sino que re-cuantiza el checkpoint original en BF16 mediante su método `STQ-PAIR1` V2, que aplica asignación variable de bits (con un mínimo de 1,5 bpw en los expertos enrutados), retroalimentación de error Block-16 LDLQ, rotación Dual Row-RMS, contracción de Hessiano por Empirical Bayes (`k = 256`) y codificación Viterbi exacta ponderada por curvatura. Las capas más profundas (`L18–L39`) reciben una asignación superior (`1,822 bpw`) que las superficiales (`L00–L17`, `1,662 bpw`) para mitigar la acumulación de error.

El paquete incluye además la tabla Engram nativa en MXFP4 (768.022.850 filas, con similitud coseno media de 0,993846 frente a la versión FP8 nativa), que se transmite desde NVMe mediante `--ple-io direct` en lugar de residir en RAM del sistema. También incorpora el drafter DSpark nativo de tres etapas y 128 expertos para decodificación especulativa, la torre de visión `deepseek41v` (298 tensores) y el tronco denso en Q8_0, BF16 y F32 (922 tensores). No se mezclaron pesos de otros modelos ni checkpoints.

## Capacidades

- Generación de texto en inglés y chino con contexto de hasta 1.048.576 tokens.
- Razonamiento de múltiples pasos y cadenas de pensamiento largas (el drafter DSpark reporta tasas de aceptación del 84–97% en código, matemáticas, tool calling, razonamiento CoT largo y JSON estructurado).
- Generación de código y matemáticas, con mejoras específicas de fidelidad en Rust y matemáticas según las métricas del autor.
- Capacidades de visión integradas mediante la torre `deepseek41v`, aunque desactivadas por defecto (`images=off`, se activan con `--vision dynamic`).
- Decodificación especulativa nativa mediante el drafter DSpark de tres etapas.
- Soporte de tool calling y JSON estructurado (inferido de las tasas de aceptación del drafter en esos dominios).
- Memoria de trabajo y seguimiento de valores actuales, evaluados en el WorkBench del autor.
- No se menciona explícitamente soporte de audio ni de agentes autónomos multi-paso más allá del razonamiento CoT.

## Casos de uso

- **Asistencia de código en local sobre hardware Blackwell de consumo**: con 24–58 tokens/s sostenidos en un sistema de tres RTX 5060 Ti y sin lecturas de SSD en los workloads probados, el modelo es viable para autocompletado y generación de código en estaciones de trabajo con GPUs de gama media-alta.
- **Razonamiento matemático y CoT largo**: el drafter DSpark mantiene tasas de aceptación del 84–97% en matemáticas y razonamiento CoT largo, lo que reduce la latencia en tareas de razonamiento extendido.
- **Procesamiento de documentos largos en inglés o chino**: el contexto de 1.048.576 tokens permite analizar contratos, informes o bases de código completas sin troceado, siempre que la memoria disponible soporte el coste de atención.
- **Generación de JSON estructurado para pipelines de datos**: el drafter reporta 84–97% de aceptación en JSON estructurado, lo que lo hace adecuado para extracción de entidades y generación de salidas parseables en ETL.
- **Evaluación de cuantización y fidelidad logit**: el modelo publica métricas de divergencia KL (0,1535 nats) y acuerdo top-1 (87,5%) frente a BF16, útil como referencia para investigadores que comparan métodos de cuantización.
- **Investigación en decodificación especulativa**: al incluir el drafter DSpark nativo y publicar tasas de aceptación por dominio, sirve como banco de pruebas para estudiar decodificación especulativa en MoE.
- **Prototipado multimodal con activación dinámica de visión**: con `--vision dynamic` se puede habilitar la torre `deepseek41v` para tareas image-text-to-text, aunque el autor no incluyó inferencia de imágenes en su suite de benchmarks.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados por terceros):

| Benchmark | Metrica | Valor |
|---|---|---|
| Hadrian 8-Domain OOD (1.584 tokens, 0% solapamiento con calibración) | Divergencia KL media vs. BF16 (nats) | 0,1535 |
| Hadrian 8-Domain OOD | Acuerdo top-1 vs. BF16 (%) | 87,50 |
| Hadrian 8-Domain OOD | Ratio de perplejidad vs. BF16 | 1,0931 |
| WorkBench Termination (n=40) | Accuracy | 100,0 |
| WorkBench Crowded Memory Retrieval (n=45, K=10/50/150) | Accuracy | 100,0 |
| WorkBench Says-When-Absent Honesty (n=20) | Accuracy | 100,0 |
| WorkBench Current Value Tracking (n=30) | Accuracy | 90,0 |
| WorkBench Standing Rules Adherence (n=18) | Accuracy | 72,2 |

Datos adicionales del autor: la divergencia KL de 0,1535 nats supone una reducción del 53,7% frente a la build V1 Comfy86G (0,3315 nats); en Rust, matemáticas y texto CJK la KL cae alrededor del 60%; la perplejidad en Rust iguala la referencia BF16 en 1,48. En el sistema de tres RTX 5060 Ti, la decodificación sostenida oscila entre 24 y 58 tokens/s según el workload, con 0,0% de lecturas de SSD en los workloads probados (0,1–0,2% en prompts cortos en frío). Las tasas de aceptación del drafter DSpark son del 84–97% en código, matemáticas, tool calling, CoT largo y JSON estructurado, y del 63–75% en prosa abierta y prompts cortos.

## Requisitos de hardware

- **VRAM estimada**: el paquete completo ocupa 225,46 GiB, pero el autor lo ejecuta en un sistema de tres RTX 5060 Ti (16 GB cada una, 48 GB totales) con perfil de expertos y tiering parcheado del motor Aether, lo que implica que una parte sustancial de los pesos se gestiona fuera de VRAM (streaming desde NVMe para la tabla Engram).
- **GPU recomendadas**: el autor menciona específicamente hardware Blackwell (RTX 5060 Ti en su banco de pruebas). No se publican requisitos para A100, H100 ni RTX 4090.
- **Cabe en consumer GPU**: sí, según el autor, en configuraciones multi-GPU Blackwell de gama media como tres RTX 5060 Ti.
- **Opciones de despliegue**: motor Hadrian Aether (https://github.com/hadrian-labs/aether), con flags `--ple-io direct` para streaming de la tabla Engram desde NVMe y `--vision dynamic` para activar la torre de visión. No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: 24–58 tokens/s sostenidos en el sistema de tres RTX 5060 Ti, según workload; 0,0% de lecturas de SSD en los workloads probados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Aether (Hadrian Labs) | No disponible (repo 242,1 GB) | 1.048.576 | MIT | `.aether` | Cuantización STQ-PAIR1 V2 de terceros; benchmarks propios no verificados |
| DeepSeek-V4.1-Flash-1214 (DeepSeek, base) | No disponible | 1.048.576 | No disponible en la informacion | Checkpoint original (BF16) | Modelo base sobre el que se cuantiza; referencia de fidelidad |
| Build V1 Comfy86G (Hadrian Labs, anterior) | No disponible | No disponible | No disponible | `.aether` | Divergencia KL de 0,3315 nats, frente a 0,1535 de la V2 |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas de otros fabricantes en la misma categoría (mismo tamaño o misma tarea).

## Limitaciones y advertencias

- Los benchmarks publicados son declarados por el autor y figuran con `verified: false`; no hay verificación independiente.
- Los tests de WorkBench se ejecutaron con `depth=quick` y pensamiento desactivado; el propio autor señala debilidades en el manejo de reglas revocadas (1/6) y una adherencia a reglas permanentes del 72,2%.
- La inferencia de imágenes no se incluyó en la suite de benchmarks (`images=off`); las capacidades de visión están presentes pero no evaluadas en esta release.
- Solo se declaran inglés y chino como idiomas soportados; no hay datos sobre otros idiomas.
- El formato `.aether` es propietario del motor Hadrian Aether; no hay soporte declarado en vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad.
- El modelo requiere streaming desde NVMe para la tabla Engram (`--ple-io direct`), lo que implica dependencia de almacenamiento rápido y de un perfil de expertos específico.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el proyecto procede de un laboratorio pequeño; el soporte y la comunidad son limitados.
- La licencia MIT del paquete cuantizado no necesariamente cubre los términos del modelo base original, que no se detallan en la información disponible.
- Al ser una cuantización agresiva (mínimo 1,5 bpw en expertos enrutados), existe degradación medible frente a BF16: acuerdo top-1 del 87,5% y ratio de perplejidad de 1,0931.

## Enlaces

- Hugging Face: https://huggingface.co/HadrianLabs/DeepSeek-V4.1-Flash-1214-Aether
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio del motor Aether: https://github.com/hadrian-labs/aether
- Organización Hadrian Labs en GitHub: https://github.com/hadrian-labs
