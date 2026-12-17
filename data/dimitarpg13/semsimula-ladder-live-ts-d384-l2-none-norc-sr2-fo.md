# dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fo

## Resumen

`semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fo` es un modelo de lenguaje de investigación desarrollado por dimitarpg13 dentro de la serie "Semantic Simulation" (SemSimula), un programa experimental que explora modelos de lenguaje conservativos basados en mecánica lagrangiana y potenciales escalares en lugar de la arquitectura transformer con atención. El modelo concreto es la variante de primer orden (FO-a) del brazo SR2, entrenada sobre TinyStories con reinicio de velocidad en cada frontera de capa.

Su relevancia es metodológica: forma parte de un estudio pre-registrado de ablación de mecanismos que compara dinámicas de primer y segundo orden con presupuesto de tokens idéntico (315,4 millones de tokens). El resultado declarado es que la variante de primer orden iguala a su gemela de segundo orden (perplejidad 5,13 frente a 5,16 en validación a bloque 512), lo que cuestiona la necesidad de inercia y velocidad en el núcleo conservativo de esta familia.

No es un modelo de propósito general: es un artefacto de investigación con 384 dimensiones de modelo, entrenado exclusivamente en inglés sobre un corpus sintético de cuentos infantiles, con inferencia de memoria constante y sin mecanismo de atención.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No transformer, sin atención; modelo conservativo de simulación semántica con potencial gaussiano anisotrópico, integrador BAOAB y geometría riemanniana (métrica de Jacobi); variante de primer orden con reinicio de velocidad por capa |
| Parámetros totales | No disponible (el identificador indica dimensión de modelo d384 y 2 capas; el recuento exacto de parámetros no se declara) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (las evaluaciones se realizan a bloque 512) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Pesos PyTorch (librería `pytorch`); tamaño del repositorio 0,6 GB |

## Arquitectura y entrenamiento

El modelo pertenece a la familia SemSimula, un diseño no transformer y sin atención que formula la generación de texto como un sistema dinámico conservativo: un potencial escalar gaussiano anisotrópico define la energía, y la evolución se integra con el esquema BAOAB (dinámica de Langevin) sobre una geometría riemanniana con métrica de Jacobi. La inferencia tiene memoria constante, ya que no existe matriz de atención que crezca con la secuencia.

Esta variante concreta es la rama de primer orden "FO-a": elimina la dinámica de segundo orden (velocidad e inercia) pero conserva la rotación de los modos rígidos dentro de cada capa, reiniciando la velocidad en cada frontera de capa. El entrenamiento se realizó sobre TinyStories con exactamente 315.392.000 tokens (19.250 pasos × 32 × 512), los primeros 16.250 pasos con el calendario WSD de la escalera y los últimos 3.000 al learning rate mínimo, tras fallar la comprobación de convergencia a 16.250 pasos y extenderse ambas ramas del par por igual. El estudio está pre-registrado y utiliza gradientes en vivo.

## Capacidades

- Generación de texto en inglés a nivel de cuento infantil sintético (dominio TinyStories).
- Modelado de lenguaje autorregresivo con perplejidad de validación de 5,13 a bloque 512.
- Inferencia con memoria constante, sin coste cuadrático en la longitud de secuencia.
- Capacidad de investigación: sirve como punto de comparación controlado en una ablación de mecanismos (primer orden frente a segundo orden).
- No dispone de soporte documentado de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidades multilingües: no disponibles; solo inglés.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: el modelo permite reproducir la comparación de primer orden frente a segundo orden con presupuesto de tokens idéntico, verificando si la inercia es necesaria en el núcleo conservativo.
- Estudio de modelos sin atención con memoria constante: útil para medir el coste y la calidad de la generación cuando se elimina la matriz de atención en secuencias de hasta 512 tokens.
- Benchmark de perplejidad en TinyStories: referencia reproducible para nuevos diseños de modelos conservativos o basados en energía sobre el mismo corpus y el mismo calendario de entrenamiento.
- Ablación de mecanismos pre-registrada: el artefacto forma parte de un conjunto de pares (FO-a, FO-b, SO) que permite auditar hipótesis declaradas de antemano y sus resultados (aciertos y fallos).
- Experimentos de física informada en NLP: la formulación lagrangiana con potencial gaussiano anisotrópico y métrica de Jacobi puede reutilizarse para probar integradores (BAOAB) y geometrías alternativas.
- Docencia y divulgación: ejemplo didáctico de modelo de lenguaje no transformer con dinámica de Langevin, útil para explicar modelos basados en energía frente a modelos autorregresivos clásicos.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` (no verificados):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| Text generation | TinyStories (validation, bloque 512) | Perplejidad (media de las tres últimas evaluaciones de 500 pasos) | 5,13 |

Comparación declarada dentro de la serie (perplejidad de validación, bloque 512):

| Par | Corpus, tokens | Segundo orden | Primer orden | Primer orden frente a segundo |
|---|---|---|---|---|
| TinyStories, FO-a (este modelo) | 315M | SO-TS: 5,16 | FO-TS: 5,13 | −0,6% |
| TinyStories, FO-b (sin rotación de modos rígidos) | 315M | SO-TS: 5,16 | FO-b-TS: 5,28 | +2,3% |
| TinyStories con 2 pozos de modo Poisson | 315M | PM2-TS: 4,99 | FO-b-PM2-TS: 4,96 | −0,5% |
| OpenWebText | 532,5M | SR2: 58,32 | FO-b-OWT: 61,16 | +4,9% |
| Código Python | 315M | SO-CODE: 6,00 | FO-b-CODE: 6,55 | +9,2% |

Detalles adicionales declarados: mejor perplejidad 5,10 en el paso 18.000; la hipótesis pre-registrada (Delta_TS dentro de ±3%, probabilidad asignada del 55%) se cumplió con −0,6%; la regla de Stage-0 que predecía una brecha por anarmonicidad de los pozos falló (probabilidad asignada del 50%).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,6 GB en pesos PyTorch, por lo que la inferencia en precisión completa debería caber holgadamente en GPU de consumo.
- GPU recomendadas: no se especifican; por tamaño (d384, 2 capas) cualquier GPU moderna con al menos unos pocos GB de VRAM es suficiente.
- GPU de consumo: sí, previsiblemente cabe en tarjetas como RTX 3060, RTX 4060 o superiores; no hay requisitos publicados.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un modelo PyTorch no transformer con integrador BAOAB, requiere código propio de la serie SemSimula.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad TinyStories (bloque 512) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fo (este) | No disponible (d384, L2) | No disponible (eval a 512) | 5,13 | CC-BY-4.0 | Hugging Face |
| semsimula-ladder-live-ts-d384-l2-none-norc-sr2 (SO-TS) | No disponible (d384, L2) | No disponible (eval a 512) | 5,16 | CC-BY-4.0 | Hugging Face |
| semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fob (FO-b-TS) | No disponible (d384, L2) | No disponible (eval a 512) | 5,28 | CC-BY-4.0 | Hugging Face |
| semsimula-ladder-live-ts-d384-l2-none-norc-pm2-pmx16-sr2 (PM2-TS) | No disponible (d384, L2) | No disponible (eval a 512) | 4,99 | CC-BY-4.0 | Hugging Face |

No se dispone de comparación con modelos transformer de propósito general de tamaño equivalente en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para producción ni para tareas fuera de su dominio de entrenamiento.
- Entrenado solo en TinyStories, un corpus sintético de cuentos infantiles; el vocabulario y la estructura de las salidas estarán fuertemente sesgados hacia ese registro.
- Solo inglés; no hay soporte multilingüe.
- Riesgo alto de alucinación y de texto incoherente fuera del dominio TinyStories; no se han publicado evaluaciones en tareas de razonamiento, código o matemáticas.
- La perplejidad de 5,13 está declarada por el autor y marcada como no verificada (`verified: false`).
- Arquitectura no estándar: no es compatible con servidores de inferencia habituales (vLLM, TGI, llama.cpp) sin implementación propia del integrador BAOAB y del potencial.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo no incluye garantías ni soporte.
- El recuento exacto de parámetros y la longitud máxima de contexto no se declaran; la evaluación a bloque 512 no implica que el modelo generalice más allá.
- Los resultados de la serie muestran que la variante de primer orden pierde rendimiento en OpenWebText (+4,9%) y en código Python (+9,2%), por lo que la equivalencia observada en TinyStories no es extrapolable a otros dominios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fo
- Gemela de segundo orden (SO-TS): https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2
- Variante de primer orden FO-b (TS): https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fob
- Colección "First vs Second Order" (Gen 3): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Colección "Gen 3 CFC BAOAB live gradients": https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Notas de la serie (pre-registro, §4): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/First_vs_Second_Order_Series.md
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
