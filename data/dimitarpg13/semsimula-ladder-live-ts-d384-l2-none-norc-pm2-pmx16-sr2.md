# dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-pm2-pmx16-sr2

## Resumen

PM2-PMX16 on TinyStories (PM2-TS) es un modelo de lenguaje experimental desarrollado por el usuario de Hugging Face dimitarpg13 dentro de la familia SemSimula, un proyecto de investigación sobre modelos de lenguaje "conservativos" basados en mecánica lagrangiana que prescinden por completo del bloque de atención. El modelo sustituye el transformer clásico por una dinámica de segundo orden con potencial gaussiano anisótropo y dos pozos de modo de Poisson, integrada mediante el esquema BAOAB y evaluada en espacio de Fock con geometría riemanniana.

Se trata de un estudio de ablación de mecanismos pre-registrado (serie "first vs second order") cuyo objetivo es determinar si el núcleo conservativo necesita dinámica de segundo orden (velocidad e inercia) o si un gemelo de primer orden entrenado de forma idéntica rinde igual. El modelo tiene una anchura de 384 (d384), dos capas y se entrenó sobre 315,4 millones de tokens de TinyStories (19.250 pasos × 32 × 512), alcanzando una perplejidad de validación asentada de 4,99 a bloque 512.

Su relevancia es puramente investigadora: demuestra que los pozos de modo de Poisson mejoran la perplejidad un 3,4 % frente a la variante sin pozos (SO-TS, 5,16) y que su gemelo de primer orden (FO-b-PM2-TS, 4,96) está a la par (−0,5 %), lo que pone en duda la necesidad de la dinámica de segundo orden en este tipo de arquitecturas no transformer.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer, sin bloque de atención; núcleo conservativo lagrangiano con potencial gaussiano anisótropo, integrador BAOAB (segundo orden), pozos de modo de Poisson (2), geometría riemanniana con métrica de Jacobi, registros en espacio de Fock |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento con bloques de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | cc-by-4.0 |
| Formato de pesos | PyTorch (biblioteca `pytorch`, tamaño del repo 0,3 GB; formato de fichero no disponible) |

## Arquitectura y entrenamiento

El modelo pertenece a la tercera generación ("Gen 3") de la familia SemSimula y se describe como "conservative language model": modela la generación como una trayectoria regida por un potencial escalar en lugar de mediante atención. Incorpora dos pozos de modo de Poisson (PM2) con anchura de modos pmx16, un potencial gaussiano anisótropo y una métrica de Jacobi derivada de la geometría riemanniana, con decodificación sobre geodésicas riemannianas y muestreo tipo BAOAB. Es la variante de segundo orden (SO) del par; el gemelo de primer orden FO-b-PM2-TS se entrenó con el resto de ajustes idénticos.

El entrenamiento cubrió exactamente 315.392.000 tokens de `roneneldan/TinyStories` (19.250 pasos × batch 32 × bloque 512) en una sola sesión: el calendario WSD de la escalera durante 16.250 pasos y después 3.000 pasos a la tasa de aprendizaje mínima. Ambos gemelos parten del paso 0 con seed 0, por lo que las evaluaciones están emparejadas por paso (correlación 1,000). El estudio estaba pre-registrado en `First_vs_Second_Order_Series.md` (GitHub `dimitarpg13/semsimula-paper`, serie TS-K2): los pronósticos TS4 (>1 % de mejora frente a SO-TS) y TS2 (gemelo de primer orden dentro de ±2 %) se confirmaron. El registro de salud de la ejecución indica 0 disparos del watchdog, 0 capturas de picos y el monitor de fugas SCAF limpio en las 4 auditorías.

## Capacidades

- Generación de texto en inglés a nivel de cuentos infantiles (dominio TinyStories): el modelo se entrenó exclusivamente con esa distribución.
- Razonamiento de secuencia corta dentro de bloques de 512 tokens; no se ha documentado capacidad de contexto largo.
- No soporta tool calling ni function calling (no disponible en la información proporcionada).
- No se documentan capacidades de agentes ni de razonamiento multi-paso.
- Capacidades multilingües: limitadas al inglés (`en`).
- Capacidad especial de investigación: el modelo está diseñado como brazo de ablación para comparar dinámica de segundo orden frente a primer orden y el efecto de los pozos de modo de Poisson.

## Casos de uso

- Investigación en arquitecturas sin atención: sirve como punto de comparación emparejado (mismos tokens, mismo calendario, mismo seed) frente a su gemelo de primer orden FO-b-PM2-TS y frente a SO-TS sin pozos, para medir la contribución de cada mecanismo.
- Estudios de ablación reproducibles: el modelo permite replicar la hipótesis pre-registrada TS4 (los pozos mejoran >1 % la perplejidad) y TS2 (paridad con primer orden) con evaluación a bloque 512.
- Experimentos con modelos físicos (energy-based/PDE-like): la decodificación por geodésicas y el integrador BAOAB permiten investigar el efecto de la métrica de Jacobi y el número de pozos de Poisson en la calidad del lenguaje.
- Enseñanza e ingeniería de modelos alternativos: es un ejemplo funcional y pequeño (repo de 0,3 GB) de modelo de lenguaje generativo entrenado de cero sin transformers, útil para laboratorios que estudian dinámicas gravitacionales o conservativas aplicadas a texto.
- Validación de hipótesis de escalado: al compartir calendario WSD con la serie de escalera ("ladder study"), puede integrarse en análisis de leyes de escala alternativas a los transformers.
- Benchmark interno de perplejidad en TinyStories: como referencia de 4,99 en validación a bloque 512 (primeros 2M de tokens) frente al GPT-2 emparejado (4,47), sirve para calibrar qué coste de perplejidad impone este paradigma frente a un transformer estándar.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index, `verified: false`):

| Modelo | Dataset / división | Métrica | Valor |
|---|---|---:|---:|
| PM2-TS (este modelo) | TinyStories, validation | Perplejidad a bloque 512, asentada (media de los últimos tres evals de 500 pasos) | **4,987** |
| SO-TS (sin pozos, 2.º orden) | TinyStories, validation | Perplejidad asentada | 5,16 |
| FO-b-TS (primer orden, sin pozos) | TinyStories, validation | Perplejidad asentada | 5,28 |
| FO-b-PM2-TS (gemelo primer orden con pozos) | TinyStories, validation | Perplejidad asentada | 4,96 |
| GPT-2 emparejado (mismos tokens y calendario) | TinyStories, validation | Perplejidad asentada | 4,47 |

Datos adicionales: las tres evaluaciones a pasos 18.000, 18.500 y 19.000 fueron 5,06, 4,94 y 4,96; el mejor valor fue 4,82 en el paso 16.500. El autor indica un jitter de ±0,06 entre evaluaciones consecutivas. Frente a SO-TS la mejora es del 3,4 %; frente a su gemelo de primer orden, −0,5 % (a la par); frente al GPT-2 emparejado, un 11,6 % peor. En la comparativa de la serie, sobre código Python el par equivalente da PM2-CODE 5,71 frente a FO-b-PM2-CODE 5,62 (−1,6 %).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio pesa 0,3 GB en precisión nativa de PyTorch, por lo que la inferencia cabe holgadamente en cualquier GPU de consumo moderna (≤ 8 GB) en fp32/fp16; con cuantización a 4-8 bits ocuparía mucho menos, aunque no se documentan recetas de cuantización.
- GPU recomendadas: no se especifican; por tamaño (0,3 GB) es ejecutable en RTX 3060/4060, RTX 4090, A100 o H100. La arquitectura no transformer requiere un bucle de integración BAOAB personalizado, que suele ser intensivo en pasos y por tanto más dependiente de la latencia que de la memoria.
- Cabe en GPU de consumo: sí, presumiblemente cualquier GPU con ≥ 2-4 GB de VRAM, aunque este dato no está confirmado por el autor.
- Opciones de despliegue: la model card solo declara `library_name: pytorch` y pipeline `text-generation`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (al no ser un transformer convencional, estos motores probablemente no son compatibles sin adaptación).
- Latencia y throughput: no disponibles. Al no haber bloque de atención, el cuello de botella sería el coste por paso de integración BAOAB multiplicado por la longitud de generación.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Perplejidad TinyStories (bloque 512) | Licencia | Disponibilidad |
|---|---|---|---|---:|---|---|
| **PM2-TS** (este modelo) | Lagrangiana 2.º orden, 2 pozos | no disponible | no disponible (entrenado a 512) | 4,99 | cc-by-4.0 | Hugging Face (461 descargas) |
| FO-b-PM2-TS | Lagrangiana 1.er orden, 2 pozos | no disponible | no disponible | 4,96 | cc-by-4.0 | Hugging Face |
| SO-TS | Lagrangiana 2.º orden, sin pozos | no disponible | no disponible | 5,16 | cc-by-4.0 | Hugging Face |
| GPT-2 emparejado (d384) | Transformer | no disponible (d384) | no disponible | 4,47 | no disponible | Hugging Face |

Comparación cualitativa: los tres modelos SemSimula comparten corpus, presupuesto de tokens (315,4M) y calendario WSD, lo que hace que la comparación de perplejidad sea directamente atribuible a las diferencias de arquitectura (tipo de orden y presencia de pozos). El GPT-2 emparejado, con tokens y calendario equivalentes, alcanza 4,47, un 11,6 % mejor que este modelo, lo que muestra el coste actual del enfoque conservativo frente a la atención estándar.

## Limitaciones y advertencias

- Sesgos conocidos: entrenado únicamente con TinyStories (texto sintético de cuentos infantiles); no se ha evaluado ni se documenta comportamiento fuera de ese dominio.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo de dominio estrecho, no debe usarse en aplicaciones de conocimiento del mundo.
- Limitaciones de contexto e idioma: solo inglés; bloques de entrenamiento de 512 tokens; no se especifica ventana de contexto efectiva ni comportamiento con secuencias más largas.
- Restricciones de licencia: `cc-by-4.0` exige atribución; no se documentan restricciones adicionales, pero el uso comercial no está avalado por evaluación alguna (el modelo es "research").
- Caveat de producción: la model card etiqueta el modelo como investigación; la métrica de perplejidad declarada no está verificada (`verified: false`) y presenta jitter de ±0,06; la arquitectura requiere código PyTorch personalizado (bucle de integración BAOAB, decodificación geodésica) no compatible de forma estándar con motores de inferencia de transformers.
- No hay datos de parámetros totales, cuantizaciones ni benchmarks de tareas generativas (no solo perplejidad), lo que impide dimensionar el despliegue en producción sin pruebas adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-pm2-pmx16-sr2
- Gemelo de primer orden (FO-b-PM2-TS): https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-pm2-pmx16-sr2-fob
- SO-TS (sin pozos): https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2
- FO-TS (primer orden sin pozos): https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fo
- FO-b-TS: https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fob
- Contraparte OpenWebText (PM2-PMX16): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2
- FO-b OpenWebText (PM2-PMX16): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2-fob
- SO-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2
- FO-b-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-fob
- PM2-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2
- FO-b-PM2-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2-fob
- GPT-2 emparejado: https://huggingface.co/dimitarpg13/semsimula-ladder-ts-d384-gpt2-matched
- Colección "first vs second order": https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Notas de pre-registro (GitHub): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/First_vs_Second_Order_Series.md
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
