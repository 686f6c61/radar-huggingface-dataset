# dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2

## Resumen

`semsimula-ladder-live-code-d384-l2-none-norc-sr2` es un modelo de lenguaje de investigación desarrollado por dimitarpg13 dentro del programa Semantic Simulation (SemSimula), una línea de trabajo que explora modelos de lenguaje conservativos basados en mecánica lagrangiana en lugar de la atención transformer convencional. El modelo se entrena sobre código Python (CodeParrot clean) y forma parte de un estudio experimental pre-registrado que compara dinámicas de segundo orden (con velocidad e inercia) frente a dinámicas de primer orden, manteniendo el resto de condiciones idénticas. Es la mitad de segundo orden del par de código y sirve como referencia en otras ablaciones del autor (pozos de potencial muertos, profundidad en código).

La relevancia de este modelo es fundamentalmente metodológica: no compite en rendimiento absoluto con modelos de producción, sino que aporta evidencia controlada sobre una cuestión arquitectónica concreta. Con 315,4 millones de tokens de entrenamiento y una perplejidad de validación asentada de 5,9951 (bloque 512), el modelo supera a su gemelo de primer orden en un 9,2%, el mayor margen observado en cualquier corpus del estudio. Su arquitectura es no-transformer y libre de atención, con inferencia de memoria constante.

El modelo tiene un tamaño de repositorio de 0,3 GB y se distribuye bajo licencia CC-BY-4.0. Está pensado para investigadores que estudian alternativas a la atención, modelos basados en energía y dinámicas físicas aplicadas al modelado de lenguaje, no para despliegues de producción en atención al cliente o generación de código comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo (SemSimula), no-transformer, libre de atención, con potencial escalar y dinámica lagrangiana de segundo orden; integrador BAOAB, potencial gaussiano anisotrópico, geometría riemanniana con métrica de Jacobi |
| Parametros totales | no disponible (dimensión d384, 2 capas según el identificador del modelo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (evaluación a bloque 512) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (pytorch), safetensors no confirmado |

## Arquitectura y entrenamiento

El modelo pertenece a la familia SemSimula, que sustituye la atención por un núcleo conservativo: un potencial escalar V_θ y una dinámica de segundo orden integrada mediante el esquema BAOAB (integración de Langevin/termostato), con potencial gaussiano anisotrópico y formulación en geometría riemanniana mediante geodésicas y métrica de Jacobi. La inferencia es de memoria constante, una propiedad derivada de la ausencia de atención sobre el historial completo. El identificador indica d384 (dimensión 384) y l2 (2 capas), con la variante "none" y "norc" (sin canales de contexto adicionales) y "sr2" (segundo orden).

El entrenamiento usó exactamente 315.392.000 tokens (19.250 pasos × 32 × 512) en una sola sesión: el schedule WSD de la escalera durante 16.250 pasos y después 3.000 pasos a la tasa de aprendizaje suelo, con la curva de TinyStories. Los datos son código Python de CodeParrot clean, con cada nivel de indentación de cuatro espacios escrito como un tabulador. El par de primer orden (FO-b-CODE) se entrena con los mismos lotes desde el paso 0 y semilla 0, lo que permite una comparación emparejada por paso. El modelo forma parte de un estudio pre-registrado ("ladder study") con presupuesto de tokens emparejado.

## Capacidades

- Generación de texto y código Python: modelado de lenguaje autorregresivo sobre código, con perplejidad de validación de 5,9951 en CodeParrot clean.
- Modelado de identificadores y dependencias de largo alcance: el estudio señala que la ventaja de segundo orden se concentra en identificadores, y crece cuanto más atrás está su ocurrencia previa.
- Inferencia de memoria constante: al no usar atención, el coste de memoria no crece con la longitud de contexto de la misma forma que en un transformer.
- Capacidad de investigación en ablaciones: sirve como base para estudios de pozos de potencial (dead wells), profundidad (L4, L8) y canales de contexto (XI6).
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües: solo inglés declarado; el corpus es código Python, por lo que el sesgo hacia inglés técnico es fuerte.

## Casos de uso

- Investigación en arquitecturas alternativas a la atención: el modelo permite reproducir el experimento de primer vs segundo orden sobre código con presupuesto de tokens y semilla controlados, y comparar perplejidades emparejadas por paso.
- Estudio de modelos basados en energía y mecánica lagrangiana: sirve como punto de partida para analizar cómo el potencial escalar V_θ y el integrador BAOAB afectan al modelado de secuencias.
- Ablaciones de profundidad: al existir variantes L4 y L8 del mismo modelo, se puede medir el efecto de dividir la integración en más capas a igual tiempo de integración (5,48 y 5,35 de perplejidad respectivamente).
- Análisis de pozos de potencial muertos: el modelo es la línea base de la colección "dead wells", útil para estudiar por qué un sexto canal de contexto degrada la perplejidad a 8,55 y cómo la tasa de aprendizaje de V_θ lo corrige.
- Docencia y divulgación: ejemplo reproducible de modelo no-transformer con dinámica física, adecuado para cursos de arquitecturas de modelos de lenguaje.
- Evaluación de eficiencia en memoria: útil para medir latencia y consumo de memoria en inferencia de memoria constante frente a transformers de tamaño comparable en tareas de código.

## Benchmarks y rendimiento

| Modelo | Corpus | Tokens | Perplejidad (bloque 512) | Diferencia frente a primer orden |
|---|---|---:|---:|---:|
| SR2 (este modelo, SO-CODE) | Python code | 315M | 5,9951 (asentado; mejor 5,87 en paso 18.000) | +9,2% mejor |
| FO-b-CODE (gemelo primer orden) | Python code | 315M | 6,55 | referencia |
| SO-TS | TinyStories | 315M | 5,16 | +2,3% mejor |
| FO-b-TS | TinyStories | 315M | 5,28 | referencia |
| SR2 (OWT) | OpenWebText | 532,5M | 58,32 | +4,9% mejor |
| FO-b-OWT | OpenWebText | 532,5M | 61,16 | referencia |
| PM2-CODE (con 2 pozos Poisson) | Python code | 315M | 5,71 | −1,6% (peor que primer orden 5,62) |
| L4-CODE (4 capas) | Python code | 315M | 5,48 | −8,5% frente a este modelo |
| L8-CODE (8 capas) | Python code | 315M | 5,35 | −10,7% frente a este modelo |

La perplejidad asentada de 5,9951 es la media de las evaluaciones en los pasos 18.000, 18.500 y 19.000 (5,87, 6,02 y 6,10). La comparación emparejada por paso da una ventaja de +9,1% a +9,5% en las últimas siete evaluaciones (pasos 16.000–19.000), con correlación de 0,996 entre brazos, y FO-b-CODE es peor en el 98% de 512 ventanas de validación. Los resultados están declarados por el autor y no verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 0,3 GB, lo que sugiere que el modelo completo cabe holgadamente en GPUs de consumo, pero no se publican cifras de VRAM.
- GPU recomendadas: no disponible; por tamaño (d384, 2 capas) es probable que quepa en GPUs de consumo como RTX 3060 o superiores, aunque no está confirmado por el autor.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del repositorio, pero sin confirmación oficial.
- Opciones de despliegue: al ser un modelo PyTorch no-transformer con integrador propio, no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI; requiere el código de inferencia del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad (código) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (SO-CODE) | d384, 2 capas (total no disponible) | no disponible (eval. 512) | 5,9951 | CC-BY-4.0 | Hugging Face |
| FO-b-CODE (gemelo primer orden) | idéntico | idéntico | 6,55 | CC-BY-4.0 | Hugging Face |
| PM2-CODE (con pozos Poisson) | idéntico | idéntico | 5,71 | CC-BY-4.0 | Hugging Face |
| L8-CODE (8 capas) | idéntico | idéntico | 5,35 | CC-BY-4.0 | Hugging Face |

No se dispone de comparación con modelos transformer de propósito general (por ejemplo, GPT-2 small o CodeParrot) en la información proporcionada; la comparación relevante es interna al programa SemSimula, donde la variable es la dinámica (primer vs segundo orden), la profundidad o la presencia de pozos de potencial.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para uso en producción ni para generación de código fiable; su métrica es perplejidad, no corrección funcional.
- Entrenado solo con 315M tokens y sobre código Python con indentación transformada a tabuladores; el dominio y el formato son muy estrechos.
- Solo idioma inglés declarado; no hay evidencia de capacidades multilingües.
- Riesgo alto de alucinación y de generar código sintácticamente plausible pero incorrecto; no se han publicado evaluaciones de Pass@k ni HumanEval.
- La ventaja de segundo orden desaparece o se invierte con dos pozos de potencial Poisson en código (−1,6%), lo que indica que el resultado es sensible a la configuración.
- Resultados no verificados de forma independiente (`verified: false` en el model-index); proceden del propio autor.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero la ausencia de soporte en frameworks estándar (vLLM, llama.cpp) limita su explotación práctica.
- No hay información sobre sesgos, robustez ni comportamiento fuera de distribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2
- Gemelo de primer orden (FO-b-CODE): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-fob
- Variante L4-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l4-none-norc-sr2
- Variante L8-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l8-none-norc-sr2
- Variante PM2-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2
- Colección primer vs segundo orden: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Colección dead wells: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-dead-wells-in-the-v-bank-6ae5275768c02fe9f540c5a3
- Colección depth-on-code: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-depth-on-code-6ae76925374cab20b1cb7d5e
- Nota técnica sobre pozos muertos: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Dead_Wells_in_the_Joint_V_theta_Bank.md
- Repositorio del paper: https://github.com/dimitarpg13/semsimula-paper
