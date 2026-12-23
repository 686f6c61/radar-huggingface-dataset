# mecha-ml/Qareen-v0.1

## Resumen

Qareen v0.1 es un modelo de lenguaje compacto de 4.000 millones de parámetros, bilingüe (árabe e inglés), desarrollado por MechaML (fundador: Amr Tweg) y orientado a razonamiento, generación de código y matemáticas. Su rasgo diferencial es la compresión a 2,11 GB mediante la cuantización propietaria MechaML LQ-15 de 4 bits (reducción de 8,04 GB a 2,11 GB, factor 3,8×), lo que permite ejecutarlo en local sobre CPU sin depender de PyTorch.

El modelo se distribuye con el runtime nativo en C++20 `mechaml` (formato de pesos `.qrn`) y ofrece un modo de razonamiento profundo conmutable (etiquetas think activadas o desactivadas) junto con un Multi-Script Guard dinámico que garantiza pureza de escritura del 100 % en árabe e inglés. La librería `mechaml` se instala vía `pip install mechaml` y expone una API en Python con streaming.

Su relevancia actual reside en el nicho de IA en el borde (edge AI) para entornos con recursos limitados, especialmente para usuarios arabófonos que necesitan un modelo local, ligero y con licencia MIT permisiva para uso comercial. La versión v0.1 es una release preliminar con evaluación rápida (n=194) y no dispone de benchmarks estandarizados definitivos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla variante concreta); runtime nativo C++20 `mechaml` |
| Parámetros totales | 4B (4.000 millones) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | LQ-15 4-bit (cuantización propietaria de MechaML); formato `.qrn` |
| Idiomas soportados | Árabe e inglés (bilingüe, con Multi-Script Guard) |
| Licencia | MIT |
| Formato de pesos | `.qrn` (runtime `mechaml`); tamaño del repositorio 2,3 GB |

## Arquitectura y entrenamiento

Qareen v0.1 emplea una arquitectura transformer de 4B parámetros comprimida mediante la cuantización propietaria MechaML LQ-15 a 4 bits, pasando de 8,04 GB en precisión original a 2,11 GB. El modelo se ejecuta a través del motor nativo `mechaml` escrito en C++20, sin dependencias de PyTorch, lo que reduce el coste de despliegue y permite inferencia en CPU.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de alineación como RLHF o DPO. Sí se documentan dos mecanismos diferenciadores: un modo de razonamiento profundo conmutable (etiquetas think activadas o desactivadas según la tarea) y un Multi-Script Guard dinámico que fuerza pureza de escritura del 100 % en árabe e inglés, evitando mezclas de alfabetos o transliteraciones no deseadas en las respuestas.

## Capacidades

- Generación de texto bilingüe árabe-inglés con pureza de escritura garantizada por el Multi-Script Guard.
- Razonamiento matemático, con modo de razonamiento profundo conmutable (etiquetas think on/off).
- Generación de código Python (evaluado en HumanEval y MBPP).
- Razonamiento de sentido común y conocimiento general (ARC-Challenge, MMLU).
- Control de profundidad de razonamiento: activar thinking para problemas complejos de matemáticas y código, o desactivar para respuestas rápidas.
- Ejecución local en CPU mediante el runtime nativo C++20 `mechaml`, sin PyTorch.
- API Python con streaming que devuelve tokens por segundo y latencia de prefill.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Asistencia en árabe para entornos sin GPU: el modelo se ejecuta en CPU vía `mechaml` con solo 2,11 GB de pesos, lo que permite desplegar un asistente bilingüe árabe-inglés en portátiles, mini-PCs o servidores sin acelerador.
- Generación de código en local para desarrolladores: con un 83,3 % de Pass@1 en HumanEval (n=12) y modo thinking activado, puede usarse como autocompletado o generador de funciones Python en entornos sin conexión.
- Resolución de problemas matemáticos paso a paso: el modo de razonamiento profundo permite activar cadenas de pensamiento para ejercicios de competición y problemas de GSM8K en aplicaciones educativas.
- Aplicaciones educativas bilingües: el Multi-Script Guard asegura respuestas íntegramente en árabe o inglés, evitando mezclas de alfabetos que degradan la experiencia en tutorías o ejercicios de idiomas.
- Procesamiento de documentos y formularios en árabe: con 47 % en Arabic-MMLU (n=100), puede emplearse en tareas de clasificación, resumen o extracción asistida en flujos donde no se requiere precisión de frontera y se prioriza el coste cero de infraestructura.
- Prototipado rápido y demos: la instalación vía `pip install mechaml` y la API de streaming permiten montar demos interactivas en minutos, como la Space pública del autor.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia MIT facilita la integración en productos comerciales cerrados sin obligaciones de atribución copyleft.

## Benchmarks y rendimiento

Evaluación rápida (Quick Eval, n=194) publicada por el autor. El propio autor advierte que no es un benchmark estandarizado de leaderboard.

| Benchmark | Muestras (n) | Puntuación (%) | Pureza de escritura (%) |
|---|---:|---:|---:|
| Competition MATH | 12 | 100,0 | 100,0 |
| Bilingual Identity & Script Purity | 6 | 100,0 | 100,0 |
| HumanEval (Python Pass@1) | 12 | 83,3 | 100,0 |
| GSM8K (razonamiento matemático) | 12 | 75,0 | 100,0 |
| MBPP (Python Pass@1) | 12 | 75,0 | 100,0 |
| ARC-Challenge | 20 | 75,0 | 100,0 |
| MMLU | 20 | 70,0 | 100,0 |
| Arabic-MMLU | 100 | 47,0 | 100,0 |

No se han publicado resultados de benchmarks comparativos frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: los pesos ocupan 2,11 GB en cuantización LQ-15 4-bit; el consumo total en CPU depende del runtime y del contexto, pero no se publica una cifra exacta.
- GPU recomendadas: no se especifican; el diseño está orientado a CPU (tag `cpu` y `edge-ai`).
- Cabe en GPU de consumo: no disponible; el modelo está pensado para ejecución en CPU.
- Opciones de despliegue: runtime nativo `mechaml` (C++20) con SDK Python (`pip install mechaml`); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: la API de streaming devuelve tokens por segundo y milisegundos de prefill, pero no se publican cifras concretas en la model card.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados frente a modelos de la misma categoría (LLM bilingües árabe-inglés de ~4B parámetros). La información disponible no permite construir una tabla comparativa fiable sin inventar cifras.

| Aspecto | Qareen v0.1 | Alternativas comparables |
|---|---|---|
| Parámetros | 4B | no disponible |
| Contexto | no disponible | no disponible |
| Licencia | MIT | no disponible |
| Runtime | `mechaml` C++20, sin PyTorch | no disponible |
| Benchmarks | Quick Eval n=194 | no disponible |

## Limitaciones y advertencias

- Modelo en versión v0.1 con evaluación preliminar (n=194); los resultados no proceden de un benchmark estandarizado de leaderboard.
- El propio autor advierte de posibles imprecisiones factuales y alucinaciones; se recomienda verificar salidas críticas.
- Rendimiento en árabe notablemente inferior al de inglés: Arabic-MMLU 47,0 % frente a MMLU 70,0 %.
- Tamaños de muestra muy reducidos en la mayoría de benchmarks (n=12 en HumanEval, GSM8K, MBPP y Competition MATH), lo que limita la significancia estadística.
- Longitud de contexto no documentada, lo que impide planificar casos de uso con ventanas largas.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio.
- Ecosistema de despliegue restringido al runtime propietario `mechaml`; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI, lo que puede complicar la integración en infraestructuras estándar.
- Licencia MIT: permisiva para uso comercial, sin restricciones copyleft, pero sin garantías.
- No se detallan sesgos conocidos, composición del dataset ni proceso de alineación, lo que dificulta evaluar riesgos de sesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mecha-ml/Qareen-v0.1
- Demo Space: https://huggingface.co/spaces/amrtweg/Qareen-v0.1
- SDK Python: `pip install mechaml`
- No se han encontrado otros enlaces (papers, blogs, repositorios) en la información disponible.
