# dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fo

## Resumen

El modelo `semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fo` es un modelo de lenguaje de investigación desarrollado por dimitarpg13 dentro del proyecto SemSimula, una línea de trabajo que explora modelos de lenguaje conservativos basados en mecánica lagrangiana y potenciales escalares en lugar de la atención transformer convencional. Se trata de un modelo de tercena generación (Gen 3) entrenado sobre el corpus TinyStories, diseñado específicamente como la variante de primer orden (FO-a) del par experimental que compara dinámicas de primer orden frente a segundo orden. La arquitectura es no-transformer, sin atención, con inferencia de memoria constante, y utiliza un potencial gaussiano anisotrópico junto con integradores tipo BAOAB y formulaciones en espacio de Fock.

El modelo tiene 384 dimensiones de representación (d384), 2 capas (l2), sin compuertas de normalización de rango (norc) y con reinicio de velocidad en cada frontera de capa (sr2-fo). Su relevancia es fundamentalmente metodológica: forma parte de un estudio pre-registrado de ablación de mecanismos en el que cada par de modelos se entrena con presupuesto de tokens idéntico (315.392.000 tokens en este caso) para aislar el efecto de la dinámica de segundo orden frente a la de primer orden. El resultado principal es que esta variante de primer orden iguala prácticamente a su gemelo de segundo orden (perplejidad 5,13 frente a 5,16, una diferencia del −0,6%), lo que cuestiona la necesidad de dinámicas con inercia en el núcleo conservativo del sistema.

El modelo está pensado para la comunidad investigadora interesada en arquitecturas alternativas a los transformers, modelos basados en energía y simulación física de la computación. No es un modelo de producción: su vocabulario y capacidades están acotados por el corpus TinyStories, orientado a narrativas infantiles simples en inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No-transformer, sin atención, modelo de lenguaje conservativo (scalar potential, lagrangian mechanics, energy-based), espacio de Fock, potencial gaussiano anisotrópico, integrador BAOAB, primer orden con reinicio de velocidad por capa |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrenado con bloques de 512 tokens) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (pytorch); safetensors no confirmado |

## Arquitectura y entrenamiento

La arquitectura se aparta del transformer estándar: no emplea atención y se basa en un núcleo conservativo con un potencial escalar, dinámica lagrangiana y geometría riemanniana (geodésicas riemannianas, métrica de Jacobi). El modelo incorpora un potencial gaussiano anisotrópico y utiliza el integrador BAOAB (propio de dinámica molecular) para la evolución del estado. La variante `fo` aplica un reinicio de velocidad en cada frontera de capa, conservando la rotación de los modos rígidos dentro de cada capa; esto la distingue de la variante de primer orden "verdadera" (FO-b), que elimina también esa rotación. La inferencia tiene memoria constante, una propiedad atractiva frente al crecimiento cuadrático de la atención con la longitud de secuencia.

El entrenamiento se realizó sobre TinyStories con exactamente 315.392.000 tokens (19.250 pasos × 32 × 512), con las primeras 16.250 iteraciones bajo el schedule WSD del ladder y las últimas 3.000 al learning rate mínimo. El estudio es pre-registrado y forma parte de una comparación por pares con presupuesto de tokens idéntico entre las variantes de primer y segundo orden. La perplejidad de validación reportada es 5,13 (media de las tres últimas evaluaciones de 500 pasos a bloque 512; mejor valor 5,10 en el paso 18.000). No se documentan en la información disponible detalles sobre RLHF, DPO ni composición exacta del dataset más allá de TinyStories.

## Capacidades

- Generación de texto en inglés, limitada al dominio de TinyStories (narrativas infantiles simples).
- Modelo de lenguaje autorregresivo con pipeline `text-generation`.
- Inferencia con memoria constante gracias a la ausencia de atención.
- Forma parte de un conjunto de ablación de mecanismos con pares controlados (primer vs. segundo orden, con y sin pozos de modo Poisson).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidad multilingüe: únicamente inglés.
- Capacidad especial: modelo basado en energía con dinámica física, útil como banco de pruebas para investigación en arquitecturas alternativas.

## Casos de uso

- Investigación en arquitecturas no-transformer: sirve como punto de comparación controlado para estudiar si la dinámica de segundo orden aporta ventajas frente a la de primer orden en modelos conservativos, gracias a su diseño pre-registrado y presupuesto de tokens idéntico.
- Estudio de eficiencia de memoria en inferencia: su memoria constante permite experimentar con secuencias largas sin el coste cuadrático de la atención, adecuado para prototipos de investigación.
- Ablación de mecanismos: el modelo forma parte de una colección de pares que permite aislar el efecto de componentes concretos (reinicio de velocidad, pozos de modo Poisson) sobre la perplejidad.
- Generación de narrativas simples en inglés: puede producir cuentos cortos al estilo TinyStories, útil para demostraciones y validación cualitativa del comportamiento del modelo.
- Reproducción de experimentos: al estar pre-registrado y documentado, permite a otros grupos reproducir los resultados y verificar las hipótesis del estudio.
- Docencia y divulgación: ilustra cómo se aplican conceptos de mecánica lagrangiana y geometría riemanniana al diseño de modelos de lenguaje, útil en cursos avanzados de machine learning.
- Base para extensiones: al ser un modelo pequeño (repo de 0,6 GB) y de licencia abierta, puede servir de punto de partida para experimentos con nuevos potenciales o integradores.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre TinyStories, split de validación, perplejidad a bloque 512:

| Modelo | Corpus, tokens | Perplejidad | Diferencia frente a segundo orden |
|---|---|---|---|
| SO-TS (segundo orden) | 315M | 5,16 | referencia |
| FO-TS (este modelo, primer orden FO-a) | 315M | 5,13 | −0,6% |
| FO-b-TS (primer orden verdadero) | 315M | 5,28 | +2,3% |
| PM2-TS (con 2 pozos Poisson) | 315M | 4,99 | — |
| FO-b-PM2-TS | 315M | 4,96 | −0,5% |
| SR2 (OpenWebText, segundo orden) | 532,5M | 58,32 | referencia |
| FO-b-OWT (OpenWebText, primer orden) | 532,5M | 61,16 | +4,9% |
| SO-CODE (Python, segundo orden) | 315M | 6,00 | referencia |
| FO-b-CODE (Python, primer orden) | 315M | 6,55 | +9,2% |

Este modelo concreto: perplejidad asentada de 5,13 (media de 5,10, 5,13 y 5,17; mejor 5,10 en el paso 18.000). No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 0,6 GB, por lo que en FP32 cabría holgadamente en GPUs de consumo con 4-8 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente dado el tamaño reducido del repositorio; para entrenamiento o barridos de ablación se recomiendan A100 o H100.
- Cabe en GPU de consumo: sí, con amplio margen.
- Opciones de despliegue: al ser un modelo PyTorch no estándar (sin atención, con integrador BAOAB), no es compatible directamente con vLLM, llama.cpp, Ollama o TGI; requiere el código del proyecto SemSimula para la inferencia.
- Latencia y throughput estimados: no disponibles; la memoria constante en inferencia es una ventaja teórica, pero no se reportan cifras.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Perplejidad (TinyStories) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (FO-TS) | Conservativa, primer orden, sin atención | 512 (entrenamiento) | 5,13 | CC-BY-4.0 | Hugging Face |
| SO-TS (gemelo segundo orden) | Conservativa, segundo orden, sin atención | 512 (entrenamiento) | 5,16 | CC-BY-4.0 | Hugging Face |
| FO-b-TS (primer orden verdadero) | Conservativa, primer orden sin rotación | 512 (entrenamiento) | 5,28 | CC-BY-4.0 | Hugging Face |
| PM2-TS (con pozos Poisson) | Conservativa con pozos de modo | 512 (entrenamiento) | 4,99 | CC-BY-4.0 | Hugging Face |

No se dispone de comparación con transformers convencionales de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para uso en producción ni para tareas generales.
- Dominio muy restringido: entrenado solo con TinyStories (narrativas infantiles simples en inglés); su vocabulario y capacidad de generalización son limitados.
- Solo inglés: no soporta otros idiomas.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se documentan evaluaciones específicas de factualidad.
- Sesgos: no se documentan análisis de sesgos; el corpus TinyStories puede introducir sesgos de dominio y estilo.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo no es adecuado para aplicaciones comerciales reales por su alcance limitado.
- Compatibilidad: al no ser un transformer estándar, no funciona con las herramientas habituales de despliegue (vLLM, llama.cpp, Ollama, TGI).
- Resultados no verificados: las métricas del model-index están marcadas como `verified: false`.
- Contexto limitado a bloques de 512 tokens en entrenamiento; no se documenta la longitud máxima efectiva en inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fo
- Gemelo de segundo orden (SO-TS): https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2
- Variante de primer orden verdadero (FO-b-TS): https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fob
- Colección First vs Second Order: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Colección Gen 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Notas pre-registradas (GitHub): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/First_vs_Second_Order_Series.md
- Modelo SR2 en OpenWebText: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- Modelo FO-b en OpenWebText: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-fob
- Modelo PMX en OpenWebText: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm64-pmx16-sr2
- Modelo SO-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
