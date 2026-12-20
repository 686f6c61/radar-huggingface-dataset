# dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fob

## Resumen

`semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fob` es un modelo de lenguaje de investigación desarrollado por el usuario de Hugging Face `dimitarpg13` dentro de la familia **SemSimula** (Semantic Simulation). No es un transformer: se trata de un modelo de lenguaje conservativo (*conservative language model*) basado en un potencial escalar y en mecánica lagrangiana, con inferencia de memoria constante y sin mecanismo de atención. Este checkpoint concreto es la variante de **primer orden verdadero** (denominada FO-b) de la arquitectura SR2, entrenada sobre TinyStories como flujo de gradiente de primer orden puro, sin dinámica de velocidad ni inercia.

El modelo forma parte de un estudio pre-registrado de ablación de mecanismos (*ladder study*) que compara pares de modelos de primer y segundo orden entrenados con el mismo presupuesto de tokens y el mismo calendario de aprendizaje. Su relevancia es metodológica: permite aislar si la dinámica de segundo orden (velocidad e inercia) aporta ganancias reales en un núcleo conservativo. En este caso, el modelo de primer orden obtiene una perplejidad de validación de 5,28 frente a 5,16 de su pareja de segundo orden (SO-TS), es decir, un 2,3 % peor, lo que confirma la hipótesis de que el segundo orden gana también sin pozos en TinyStories.

El checkpoint tiene una dimensión de modelo de 384, se distribuye en formato PyTorch con un tamaño de repositorio de 0,3 GB, está entrenado con 315,4 millones de tokens y solo soporta inglés. Su licencia es CC-BY-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SemSimula SR2, modelo de lenguaje conservativo no transformer, sin atención, con potencial escalar y mecánica lagrangiana (flujo de gradiente de primer orden en esta variante) |
| Parametros totales | no disponible (dimensión de modelo d=384; el número exacto de parámetros no se declara) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (las evaluaciones se realizan con bloque de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería `pytorch`; no se declara safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo pertenece a la generación 3 de la familia SemSimula y se describe como un *conservative language model* con potencial escalar, formulado mediante mecánica lagrangiana y geometría riemanniana (geodésicas riemannianas, métrica de Jacobi, potencial gaussiano anisotrópico). La arquitectura es explícitamente **no transformer** y **attention-free**, con inferencia de memoria constante. En esta variante concreta, el entrenamiento se realiza como un **flujo de gradiente de primer orden verdadero** (FO-b): los modos rígidos se relajan de forma exacta y no existe ninguna variable de velocidad. El nombre del checkpoint indica d=384, L=2 capas, sin pozos (*none*) y sin componente de rotación (*norc*), con configuración SR2.

El entrenamiento se realizó en una sola sesión sobre **315.392.000 tokens** de TinyStories (19.250 pasos × 32 × 512), con el calendario WSD de la escalera durante 16.250 pasos y 3.000 pasos adicionales a la tasa de aprendizaje mínima, partiendo del paso 0 con semilla 0. El calendario de aprendizaje es idéntico al de sus modelos pareja SO-TS y FO-TS, lo que permite una comparación emparejada por paso. La evaluación se hace sobre los primeros 2 millones de tokens del split de validación de TinyStories con bloque de 512.

## Capacidades

- Generación de texto en inglés, orientada a historias cortas y texto narrativo sencillo (dominio TinyStories).
- Modelado de lenguaje autorregresivo con perplejidad de validación de 5,28 en bloque de 512.
- Inferencia con memoria constante gracias a la ausencia de mecanismo de atención.
- No se declara soporte de tool calling ni de function calling.
- No se declara soporte de agentes ni de razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés.
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido (*thinking mode*).

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: el modelo sirve como punto de comparación controlado para estudiar si la dinámica de segundo orden es necesaria en modelos conservativos, gracias a su emparejamiento exacto de tokens y calendario con SO-TS y FO-TS.
- Ablación de mecanismos pre-registrada: permite reproducir el resultado TS1 del estudio de escalera (FO-b-TS frente a SO-TS) y verificar la hipótesis declarada antes del entrenamiento.
- Generación de texto narrativo simple en inglés: adecuado para experimentos de generación de historias cortas con vocabulario y sintaxis acotados, el dominio de TinyStories.
- Estudio de eficiencia de memoria en inferencia: al ser attention-free y de memoria constante, es útil para medir el coste de memoria frente a transformers de tamaño comparable en secuencias largas.
- Base para experimentos de física informada en NLP: la formulación lagrangiana y riemanniana permite probar variantes del potencial (por ejemplo, pozos de modo Poisson) y medir su efecto en perplejidad.
- Referencia negativa en comparativas de orden dinámico: al ser la variante de primer orden, sirve para cuantificar la penalización de eliminar la inercia (+2,3 % en TinyStories, +9,2 % en código Python).
- Docencia y divulgación: modelo pequeño (0,3 GB de repositorio) y de licencia abierta que ilustra conceptos de modelos basados en energía y flujos de gradiente.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| TinyStories (validation, bloque 512) | Perplejidad de validación estabilizada (media de las tres evaluaciones de 500 pasos en bloque 512) | 5,2767 |

Contexto comparativo declarado por el autor en la model card:

| Pareja | Corpus, tokens | Segundo orden | Primer orden | Primer orden frente a segundo |
|---|---|---|---|---|
| OpenWebText, sin pozos | 532,5 M | SR2: 58,32 | FO-b-OWT: 61,16 | +4,9 % |
| TinyStories, primer orden entre capas (FO-a), sin pozos | 315 M | SO-TS: 5,16 | FO-TS: 5,13 | −0,6 % |
| TinyStories, primer orden verdadero (FO-b), sin pozos | 315 M | SO-TS: 5,16 | FO-b-TS: 5,28 | +2,3 % |
| TinyStories, con 2 pozos de modo Poisson | 315 M | PM2-TS: 4,99 | FO-b-PM2-TS: 4,96 | −0,5 % |
| Código Python, primer orden verdadero (FO-b), sin pozos | 315 M | SO-CODE: 6,00 | FO-b-CODE: 6,55 | +9,2 % |
| Código Python, con 2 pozos de modo Poisson | 315 M | PM2-CODE: 5,71 | FO-b-PM2-CODE: 5,62 | −1,6 % |

Notas del autor: el valor estabilizado de este modelo es 5,28 (media de las evaluaciones en los pasos 18.000, 18.500 y 19.000: 5,35, 5,23 y 5,25); el mejor valor es 5,10 en el paso 16.500. Las evaluaciones en TinyStories tienen una fluctuación de aproximadamente ±0,06. Frente a un GPT-2 emparejado en los mismos tokens y calendario (que se estabiliza en 4,47), este modelo queda un 18,0 % por detrás.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,3 GB, por lo que el checkpoint en precisión nativa cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no disponibles; por tamaño del repositorio, cualquier GPU con al menos unos pocos GB de VRAM debería poder cargarlo, pero el autor no publica requisitos.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.), dado el tamaño del repositorio de 0,3 GB; no confirmado por el autor.
- Opciones de despliegue: la librería declarada es `pytorch`; no se declara soporte de vLLM, llama.cpp, Ollama ni TGI, y al ser una arquitectura no transformer es improbable que funcionen sin adaptación.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Perplejidad TinyStories (bloque 512) | Licencia |
|---|---|---|---|---|---|
| Este modelo (FO-b-TS) | SemSimula SR2, primer orden, sin atención | no disponible (d=384) | no disponible | 5,28 (estabilizada) | CC-BY-4.0 |
| SO-TS (`semsimula-ladder-live-ts-d384-l2-none-norc-sr2`) | SemSimula SR2, segundo orden | no disponible (d=384) | no disponible | 5,16 | no disponible en la información |
| FO-TS (`...-sr2-fo`) | SemSimula SR2, primer orden entre capas (FO-a) | no disponible (d=384) | no disponible | 5,13 | no disponible en la información |
| GPT-2 emparejado (`semsimula-ladder-ts-d384-gpt2-matched`) | Transformer GPT-2 | no disponible | no disponible | 4,47 | no disponible en la información |

## Limitaciones y advertencias

- Sesgos conocidos: no se declaran; al entrenarse solo con TinyStories, el modelo refleja la distribución de ese corpus sintético de historias infantiles.
- Riesgo de alucinación: alto fuera del dominio TinyStories; el modelo está entrenado con 315 millones de tokens de un corpus muy restringido y no se han evaluado capacidades de conocimiento factual.
- Limitaciones de contexto e idioma: solo inglés; la longitud de contexto no está declarada y las evaluaciones usan bloques de 512 tokens.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución, pero el modelo es un artefacto de investigación sin garantías de calidad para producción.
- Caveats para producción: la perplejidad declarada en el `model-index` está marcada como `verified: false`; las evaluaciones en TinyStories fluctúan ±0,06; el emparejamiento por paso con SO-TS es débil a partir del paso 15.000 porque SO-TS se reanudó desde una sesión de extensión; el modelo queda un 18,0 % por detrás de un GPT-2 emparejado; no se declara formato de pesos estándar (safetensors/GGUF) ni soporte en motores de inferencia habituales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fob
- Pareja de segundo orden SO-TS: https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2
- Variante FO-a (primer orden entre capas): https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fo
- Variante FO-b-OWT (OpenWebText): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-fob
- Variante SR2 en OpenWebText: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- Variante con 2 pozos de modo Poisson (PM2-TS): https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-pm2-pmx16-sr2
- Variante FO-b con 2 pozos (FO-b-PM2-TS): https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-pm2-pmx16-sr2-fob
- Variante SO-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2
- Variante FO-b-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-fob
- Variante PM2-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2
- Variante FO-b-PM2-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2-fob
- GPT-2 emparejado: https://huggingface.co/dimitarpg13/semsimula-ladder-ts-d384-gpt2-matched
- Colección primer vs segundo orden: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Notas del estudio pre-registrado: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/First_vs_Second_Order_Series.md
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
