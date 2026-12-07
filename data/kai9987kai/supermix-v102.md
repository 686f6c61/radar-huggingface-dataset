# Kai9987kai/supermix-v102

## Resumen

Supermix v102 es un checkpoint de lenguaje de tipo base publicado por el usuario Kai9987kai dentro de su proyecto Supermix, una arquitectura experimental de investigación que combina ideas de mezcla de expertos, conectómica artificial, conexiones residuales hiperbólicas y razonamiento neuro-simbólico. El modelo se presenta como una evolución del checkpoint v101, del que hereda vocabulario (9.460 tokens) y pesos iniciales, y se entrena con un optimizador híbrido basado en Muon. Con 36,6 millones de parámetros totales y 9,16 millones activos, es un modelo de escala muy reducida, orientado a experimentación más que a producción.

La relevancia del release no está en su tamaño ni en su rendimiento bruto, sino en el conjunto de mecanismos arquitectónicos que activa: proyección de mezcla residual sobre el politopo de Birkhoff mediante Sinkhorn, compuertas dendríticas apicales sobre un núcleo conectómico y sincronía temporal por pares en un núcleo de razonamiento recursivo. El autor acompaña el checkpoint con motores de diagnóstico (búsqueda híbrida RRF, auditor de falsación, atlas de interacción de portadores) y un solver simbólico exacto que evita ejecutar `eval` sobre expresiones.

El modelo se publica como experimental, no como predeterminado promocionado: el autor mantiene explícitamente v96 como versión promocionada y sitúa a v102 en la rama de exploración. La licencia es MIT y el repositorio ocupa 0,2 GB, lo que refleja un artefacto ligero pensado para ejecutarse en CPU y en entornos de investigación con recursos limitados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos, conexiones residuales hiperbólicas (manifold-constrained), núcleo conectómico y núcleo de razonamiento recursivo |
| Parámetros totales | 36.628.023 |
| Parámetros activos | 9.161.127 (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (checkpoint en PyTorch nativo, `.pt`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`), sin safetensors ni GGUF publicados |

## Arquitectura y entrenamiento

El modelo parte de un esqueleto transformer con mezcla de expertos y añade tres mecanismos diferenciadores. El primero son las conexiones residuales con restricción de variedad (`use_mhc_residual=True`, `mhc_streams=2`, `mhc_sinkhorn_iters=20`), que proyectan la mezcla del flujo residual sobre el politopo de Birkhoff, garantizando matrices doblemente estocásticas y norma espectral menor o igual a 1. El segundo es una compuerta dendrítica apical activa (`cns_dendritic_apical=True`) aplicada sobre un núcleo conectómico bilateral modelado a partir del sistema nervioso central masculino. El tercero es un mecanismo de sincronía temporal por pares (`thinking_ctm_synchrony=True`) sobre el núcleo de razonamiento recursivo, inspirado en las máquinas de pensamiento continuo.

El entrenamiento se realizó con `MuonHybridOptimizer`, que combina momento de Nesterov ortogonalizado mediante Newton-Schulz quíntico de 5 pasos para matrices ocultas 2D con AdamW desacoplado para embeddings, normalizaciones, sesgos y compuertas. El checkpoint se inicializa desde v101 (`v101_scf_cognitive.pt`) y se entrena sobre un vocabulario de 9.460 tokens. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. El release incluye además seis motores de diagnóstico con recibos SHA-256 y un solver simbólico exacto que cubre sistemas de Gauss-Jordan 3x3, determinantes, exponenciación modular, factorización de primos, función totiente de Euler, PMF binomial, teorema de Bayes, resistencias en paralelo y óptica de lente delgada.

## Capacidades

- Generación de texto autoregresiva con un vocabulario de 9.460 tokens.
- Razonamiento composicional medido en una escalera de generalización con pérdidas separadas para frases vistas y no vistas.
- Mezcla de expertos con 9,16 millones de parámetros activos sobre 36,6 millones totales.
- Decodificación especulativa verificada: el autor reporta coincidencia exacta entre decodificación especulativa y greedy (`speculative_matches_greedy`) en las comprobaciones de generalización.
- Razonamiento neuro-simbólico mediante el solver exacto integrado (álgebra lineal, teoría de números, probabilidad, física elemental).
- Diagnóstico interno con motores de búsqueda híbrida RRF, auditoría de falsación con CVaR y abstención fail-closed, y perfilado FLOP/KV.
- Capacidades multilingües: no disponibles.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes multi-paso: no disponible como funcionalidad declarada.

## Casos de uso

- Investigación en arquitecturas residuales restringidas: el modelo sirve como banco de pruebas para estudiar el efecto de proyectar la mezcla residual sobre el politopo de Birkhoff con Sinkhorn, comparando estabilidad y pérdida frente a variantes sin restricción.
- Estudio de compuertas dendríticas artificiales: permite evaluar si la compuerta apical sobre un núcleo conectómico aporta ganancia en composición de frases no vistas, con métricas separadas por nivel de generalización.
- Experimentación con optimizadores Muon: al estar entrenado con `MuonHybridOptimizer`, es un caso práctico para reproducir la ortogonalización Newton-Schulz quíntica en matrices ocultas y comparar con AdamW puro.
- Verificación formal y solver simbólico: el módulo `nexus_solver` resuelve sistemas y cálculos exactos sin ejecutar `eval`, útil como componente determinista en pipelines de validación de respuestas.
- Auditoría de falsación en investigación: el `CounterformFalsificationAuditor` con CVaR y abstención fail-closed puede integrarse en flujos donde una respuesta no soportada debe rechazarse en lugar de inventarse.
- Docencia y divulgación: el tamaño reducido (0,2 GB, ejecutable en CPU) permite desplegar el modelo en portátiles y aulas para ilustrar mezcla de expertos, conexiones residuales y decodificación especulativa sin infraestructura GPU.
- Servidor de chat local: el script `supermix_chat_server.py` levanta un servidor Flask en el puerto indicado, adecuado para demos internas y pruebas de integración.

## Benchmarks y rendimiento

| Suite de evaluación | Resultado | Recibo |
|---|---:|---|
| Escalera de generalización (v58) | `dev_loss = 0.0181` (`tier1 = 0.0048`, `tier3 = 0.0502`, 5/5 PASS) | `results/generalisation_results.json` |
| Neural standalone, seed 82 (41 tareas) | 35/41 (0,8537) | `results/eval_v102_seed82.json` |
| Neural standalone, seed 83 (82 tareas) | 72/82 (0,8780) | `results/eval_v102_n82_seed83.json` |
| Neural standalone, seed 84 (82 tareas) | 71/82 (0,8659) | `results/eval_v102_n82_seed84.json` |
| Combinado 3 semillas (205 tareas) | 178/205 (86,8%) | Comparado con v96 (180/205), v100 (179/205), v101 (178/205) |
| Híbrido SCF (`bench --seed 82 --neural`) | 41/41 (1,0000) | `results/scf_bench_v102_seed82.json` |

Las métricas de perplejidad reportadas por el autor son `ppl 1.0515` en frases no vistas y `ppl 1.0048` en respuestas vistas, con una relación tier3/tier1 de 1,046x. No se han publicado resultados en benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa dado el tamaño de 36,6 millones de parámetros; el checkpoint ocupa 0,2 GB en disco.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; el autor reporta ejecución en CPU de Windows, por lo que no requiere GPU dedicada.
- Cabe en GPU de consumo: sí, en cualquier RTX o GTX con 2 GB o más, e incluso en iGPU y CPU.
- Opciones de despliegue: PyTorch nativo, servidor Flask incluido (`supermix_chat_server.py`) y ejecución por línea de comandos (`python -m scf frontier --json`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma agregada; las evaluaciones se realizaron en CPU de Windows con `max_new_tokens=96`.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Supermix v102 | 36,6 M / 9,16 M | no disponible | MIT | Hugging Face, PyTorch | Experimental, arquitectura no estándar |
| Supermix v101 | 36,6 M / 9,16 M | no disponible | MIT | Hugging Face | Base directa de v102; 178/205 en el combinado |
| Supermix v96 | no disponible | no disponible | MIT | Hugging Face | Versión promocionada por el autor; 180/205 en el combinado |
| Supermix v100 | no disponible | no disponible | MIT | Hugging Face | 179/205 en el combinado |

No se dispone de comparación con modelos de la misma categoría fuera de la familia Supermix en la información proporcionada.

## Limitaciones y advertencias

- Modelo de escala muy reducida (36,6 M de parámetros): no es competitivo frente a modelos de miles de millones de parámetros en tareas abiertas de lenguaje, código o matemáticas.
- Estado experimental: el propio autor mantiene v96 como versión promocionada y marca v102 como experimental, con `automatic_promotion_enabled=False`.
- Idiomas soportados no declarados; no hay evidencia de capacidades multilingües más allá del vocabulario de 9.460 tokens.
- Longitud de contexto no documentada, lo que impide planificar despliegues con ventanas largas.
- Riesgo de alucinación no cuantificado; el autor incorpora un auditor de falsación con abstención, lo que sugiere conciencia del problema pero no lo resuelve en el modelo base.
- Sesgos desconocidos: no se documenta composición del dataset ni procesos de alineación (RLHF/DPO), por lo que no pueden evaluarse sesgos de forma rigurosa.
- Las métricas reportadas provienen de suites internas del autor (escalera v58, evaluaciones standalone), no de benchmarks estándar de la comunidad, lo que limita la comparabilidad.
- El formato de pesos es `.pt` de PyTorch, sin conversiones a safetensors, GGUF o cuantizaciones publicadas; la integración con ecosistemas de inferencia habituales requiere trabajo adicional.
- Aunque la licencia es MIT y permite uso comercial, la falta de validación externa y el estado experimental desaconsejan su uso en producción sin evaluación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kai9987kai/supermix-v102
- Modelo base v101: https://huggingface.co/Kai9987kai/supermix-v101
- Versión promocionada v96: https://huggingface.co/Kai9987kai/supermix-v96
- Repositorio del proyecto: https://github.com/kai9987kai/Supermix
- Commit de integración del release: https://github.com/kai9987kai/Supermix/commit/7feb8e0e90bcdb8d7d009fd7da12928df6a661de
