# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-pm16-pmx16-sr2-fob

## Resumen

El modelo `semsimula-ladder-live-owt-d384-l2-none-norc-nophi-pm16-pmx16-sr2-fob` es un modelo de lenguaje experimental desarrollado por el investigador dimitarpg13 dentro de su programa de investigación SemSimula, que explora arquitecturas alternativas a los transformers basadas en mecánica lagrangiana y modelos de energía. Este modelo concreto pertenece a la generación 3 del programa y es la variante entrenada sin la "fuerza de pares" (pair force) enrutada, un mecanismo de interacción entre tokens que el autor elimina para comprobar si el modelo conservativo puro es suficiente.

El modelo es un transformer-free y attention-free: no utiliza mecanismo de atención en ningún punto de la arquitectura. En su lugar, modela la generación de tokens como un flujo de gradiente de primer orden sobre un potencial escalar, con 16 pozos de modo Poisson (Poisson-mode wells) y cinco canales de contexto enrutados por contenido. Tiene 76.440.514 parámetros entrenables, una dimensión oculta de 384 y dos capas, y se entrenó desde cero sobre OpenWebText con un presupuesto de 532,48 millones de tokens.

La relevancia de este modelo es fundamentalmente investigadora: forma parte de un estudio de ablación pre-registrado (ladder study) en el que el autor formula predicciones falsables antes de entrenar y las contrasta después. El resultado principal es que eliminar la fuerza de pares mejora la perplejidad de validación de 53,73 a 53,39 (−0,63 %), lo que sugiere que el mecanismo no aporta valor en el régimen de primer orden. No está pensado para uso en producción, sino como evidencia empírica sobre arquitecturas conservativas alternativas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No transformer, sin atención; modelo de lenguaje conservativo basado en potencial escalar y mecánica lagrangiana, flujo de gradiente de primer orden con integrador exacto (BAOAB, cfc) y 16 pozos de modo Poisson |
| Parámetros totales | 76.440.514 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con bloques de 512 tokens) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería pytorch; repo de 0,9 GB) |
| Dimensión oculta | 384 |
| Capas | 2 |
| Tokens de entrenamiento | 532.480.000 (32.500 pasos × 32 × 512) |
| Dataset | Skylion007/openwebtext |
| Tokenizer | no disponible (compartido con el resto de la escalera SemSimula) |

## Arquitectura y entrenamiento

La arquitectura abandona por completo el mecanismo de atención. Cada token se modela como una partícula en un espacio de estados cuyo movimiento sigue un flujo de gradiente de primer orden sobre un potencial escalar V_θ: no hay velocidad en ningún punto del modelo. El potencial incorpora 16 pozos de modo Poisson (poisson-mode registers) con un potencial gaussiano anisotrópico, y los pozos junto con los modos rígidos de V_θ se relajan de forma exacta mediante un integrador (BAOAB con formulación cfc). La interacción entre tokens no se realiza mediante atención ni mediante la fuerza de pares V_φ eliminada en esta variante, sino a través de cinco canales de contexto ξ enrutados por contenido, de modo que cada token solo recibe información de otros tokens a través de esos canales. El modelo es totalmente conservativo y la geometría subyacente se describe como riemanniana, con geodésicas y métrica de Jacobi.

El entrenamiento se realizó desde cero sobre OpenWebText con el mismo calendario, lotes, semilla y presupuesto que su modelo padre FO-b-PMX-K16, lo que permite una comparación pareada. Se utilizaron 32.500 pasos con lotes de 32 secuencias de 512 tokens, es decir, 532,48 millones de tokens vistos. No se documenta en la información disponible el uso de RLHF, DPO ni ajuste por instrucciones; el modelo es un modelo base de generación de texto. El entrenamiento consumió 0,974 s por paso, con un pico de memoria de 17,5 GB (24,6 GB con evaluación), sin pasos omitidos ni disparadores de watchdog. La norma global del gradiente superó 1,0 en 15 de los 650 pasos registrados, 11 de ellos durante el calentamiento. La innovación metodológica destacable es el diseño pre-registrado: las predicciones sobre el resultado se formularon el 22 de noviembre de 2026, antes de entrenar, con una tolerancia fijada antes del lanzamiento.

## Capacidades

- Generación de texto autorregresiva en inglés, con perplejidad de validación de 53,39 en bloques de 512 tokens sobre OpenWebText.
- Modelado de lenguaje base: no se documenta ajuste por instrucciones ni formato de chat.
- Razonamiento multi-paso: no disponible; no hay evidencia publicada de capacidades de razonamiento, código o matemáticas.
- Tool calling / function calling: no soportado según la información disponible.
- Capacidades de agente: no disponibles.
- Multilingüismo: únicamente inglés; el resto de idiomas no está cubierto.
- Capacidades especiales: ninguna documentada (sin visión, audio ni modo de pensamiento).
- El modelo es un artefacto de investigación para estudiar dinámicas conservativas, no un asistente conversacional.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: sirve como punto de comparación controlado para estudiar si los mecanismos de interacción entre tokens (atención, fuerza de pares) aportan valor en modelos conservativos de primer orden. Su valor está en el par de ablación con FO-b-PMX-K16.
- Reproducción de estudios de ablación pre-registrados: el modelo permite replicar el protocolo del autor (predicciones falsables antes del entrenamiento, tolerancias fijadas de antemano) y verificar el resultado de −0,63 % frente al padre.
- Experimentos de modelado de lenguaje de bajo presupuesto: con 76 millones de parámetros y 532 millones de tokens, es viable entrenarlo o afinarlo en una sola GPU de gama alta, lo que lo hace útil para docencia e investigación con recursos limitados.
- Estudio de integradores físicos en aprendizaje profundo: el uso de BAOAB, cfc y relajación exacta de modos rígidos permite investigar estabilidad numérica y coste computacional de integradores simplécticos en modelos de lenguaje.
- Análisis de eficiencia sin atención: al ser attention-free, es un banco de pruebas para medir el coste de memoria y el throughput de alternativas a la atención cuadrática en secuencias de 512 tokens.
- Generación de texto de dominio general en inglés para evaluación comparativa: útil como línea base de perplejidad en OpenWebText frente a modelos del mismo tamaño, no como generador de contenido para usuarios finales.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Modelo | Orden | Fuerza de pares | Parámetros | Perplejidad asentada | Frente a este modelo | Frente a GPT-2 |
|---|---|---:|---:|---:|---:|---:|
| Este modelo (FO-b-PMX-K16-NP) | primero | ninguna | 76.440.514 | 53,39 | — | 1,072× |
| FO-b-PMX-K16 | primero | entrenada | 76.578.318 | 53,73 | −0,63 % | 1,079× |
| PMX-K16 | segundo | entrenada | 76.578.318 | 54,24 | −1,57 % | 1,089× |
| SR2-NP (sin pozos) | segundo | ninguna | 76.434.307 | 58,51 | −8,75 % | 1,175× |
| gpt2-matched | — | — | no disponible | 49,81 | +7,19 % | 1,000× |

La perplejidad "asentada" es la media de las tres últimas evaluaciones cada 500 pasos en bloque de 512 (53,37, 53,55 y 53,26). El mejor valor puntual fue 51,53 en el paso 31.000 (el padre registró 51,82 en el mismo paso). En 16 ventanas de validación de 512 tokens, este modelo obtiene 54,39 frente a 54,76 del padre (−0,68 %). El modelo queda un 7,19 % por encima de la perplejidad del modelo de referencia emparejado con GPT-2 (49,81).

## Requisitos de hardware

- VRAM estimada para inferencia: con 76,4 millones de parámetros, los pesos en fp32 ocupan aproximadamente 0,31 GB; en fp16, unos 0,15 GB. La memoria adicional depende del estado del integrador y de los canales de contexto, no cuantificados en la información disponible.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente para inferencia en fp32; una RTX 3060, RTX 4060 o superior es holgada. Para entrenamiento, el pico documentado es de 17,5 GB (24,6 GB con evaluación), lo que requiere una RTX 4090 (24 GB), A100 (40/80 GB) o H100.
- Cabe en GPU de consumo: sí, en la mayoría de GPU modernas para inferencia; para entrenamiento completo se necesita una GPU de 24 GB o más.
- Opciones de despliegue: al ser un modelo PyTorch con arquitectura no estándar, no es compatible con vLLM, TGI, llama.cpp ni Ollama sin implementación propia del integrador y del potencial. El despliegue requiere cargar los pesos con PyTorch y ejecutar el código de inferencia del autor.
- Latencia y throughput: no disponibles. El coste por paso de entrenamiento fue de 0,974 s con lotes de 32 × 512 en el hardware del autor (no especificado).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad (OWT, bloque 512) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Este modelo (FO-b-PMX-K16-NP) | 76,44 M | 512 (entrenamiento) | 53,39 | CC-BY-4.0 | Hugging Face |
| FO-b-PMX-K16 | 76,58 M | 512 (entrenamiento) | 53,73 | CC-BY-4.0 | Hugging Face |
| PMX-K16 | 76,58 M | 512 (entrenamiento) | 54,24 | CC-BY-4.0 | Hugging Face |
| GPT-2 (referencia emparejada) | ~124 M | 1.024 | 49,81 | MIT | Hugging Face |

La comparación relevante es interna a la escalera SemSimula: este modelo es la mejor variante conservativa de dos capas sin canal inverso ni ruta de registros en su presupuesto, por delante de FO-b-PMX-K16 y FO-b-PM2-PMX16 (53,81). Frente a GPT-2, la brecha de perplejidad es del 7,19 %, aunque con un presupuesto de entrenamiento y una arquitectura muy distintos, por lo que la comparación no es directamente equivalente.

## Limitaciones y advertencias

- Modelo exclusivamente de investigación: no ha pasado por ajuste por instrucciones, RLHF ni DPO, por lo que no es adecuado como asistente conversacional ni para uso con usuarios finales.
- Solo inglés: no hay soporte documentado para otros idiomas.
- Riesgo de alucinación: al ser un modelo base de 76 millones de parámetros entrenado con 532 millones de tokens, la coherencia y fidelidad factual son limitadas; no se han publicado evaluaciones de sesgo o toxicidad.
- Sesgos conocidos: no documentados en la información disponible, pero hereda los sesgos de OpenWebText.
- Contexto limitado: el entrenamiento usa bloques de 512 tokens y no se documenta una ventana de contexto mayor.
- Compatibilidad: al no ser un transformer estándar, no funciona con las herramientas habituales de inferencia (vLLM, llama.cpp, Ollama, TGI) sin implementación a medida.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo no está validado para producción.
- Resultados no verificados: las métricas del model-index están marcadas como `verified: false` y proceden del propio autor.
- Sin cuantizaciones publicadas: no hay GGUF ni otros formatos optimizados disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-pm16-pmx16-sr2-fob
- Modelo padre FO-b-PMX-K16: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2-fob
- Modelo de segundo orden PMX-K16: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2
- Variante sin pozos SR2-NP: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2
- Modelo de referencia gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Colección Gen 3 (escalera de gradientes en vivo): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Colección primer vs segundo orden: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Nota metodológica del estadio 3e (GitHub): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/productization/Stage3e_FO_b_PMX_K16_Without_Pair_Force.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
