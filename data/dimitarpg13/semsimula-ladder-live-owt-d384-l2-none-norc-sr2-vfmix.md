# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-vfmix

## Resumen
`semsimula-ladder-live-owt-d384-l2-none-norc-sr2-vfmix` es un modelo de lenguaje experimental de tipo "conservative language model" desarrollado por dimitarpg13 dentro del proyecto de investigación semsimula. No es un transformer: no contiene bloques de atención, sino que modela la generación de texto como un sistema físico mediante mecánica lagrangiana, potenciales escalares y geometría riemanniana con fuerzas de par en espacio de Fock.

Se trata de la tercera generación ("Gen 3") de la escalera experimental del autor y su variante concreta introduce una "mixture pair force" sin router: en lugar de seleccionar los 16 tokens anteriores más relevantes con un cabezal de puntuación, calcula una mezcla de tres gaussianas sobre todos los tokens previos mediante 256 características aleatorias fijas (random Fourier features) en tiempo lineal. Con 76.585.590 parámetros, se entrenó con 532.480.000 tokens de OpenWebText y alcanza una perplejidad de validación de 58,08 en bloques de 512 tokens.

Su relevancia es fundamentalmente científica: sirve para ablaciones de mecanismo pre-registradas que comparan la presencia, ausencia y variantes de la fuerza de par bajo presupuestos de cómputo idénticos, y demuestra empíricamente que un modelo puramente conservativo sin atención puede generar texto en inglés compitiendo con su propia familia de variantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer, sin bloque de atencion; modelo de lenguaje conservativo (energy-based / mecanica lagrangiana, potencial escalar, espacio de Fock, metricas de Riemann-Jacobi) |
| Parametros totales | 76.585.590 |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible (entrenamiento y evaluacion en bloques de 512 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (repo de 0,6 GB; no se indica safetensors ni GGUF) |

## Arquitectura y entrenamiento
El modelo sustituye la atención de los transformers por una formulación física: cada token se representa mediante "type codes" y las interacciones entre tokens se modelan con un potencial de par. En esta variante, la fuerza de par es una mezcla de tres términos gaussianos anisotrópicos evaluados sobre la distancia entre todos los tokens anteriores, calculada con 256 características aleatorias fijas (random Fourier features) en tiempo lineal, sin red de puntuación ni enrutado top-16. El modelo conserva el flujo amortiguado de modos rígidos exacto y el esquema de integración tipo BAOAB/CFC asociado a la familia semsimula, junto con una métrica de Jacobi sobre geometría riemanniana y geodésicas. La cabecera del router (score head y red de distancias de las cabezas) permanece en el modelo pero no se utiliza.

El entrenamiento usó exactamente 532.480.000 tokens (32.500 pasos × 32 × 512) del dataset Skylion007/openwebtext, con el mismo calendario WSD (warmup-stable-decay), lotes y semilla que las variantes SR2 y SR2-NP de la escalera. Se ejecutó en dos sesiones: la primera se interrumpió en el paso 22.800 por desconexión de la sesión de Colab y la segunda retomó desde el checkpoint del paso 22.500 con modelo, optimizador y sampler restaurados. La velocidad medida fue de 0,71 s por paso (mediana sobre 410 intervalos de 50 pasos sin evaluación) en una A100 de Colab y 0,77 s en otra A100 de 40 GB, con pico de memoria registrado de 18,4 GB. No hubo pasos saltados ni disparos de watchdog, y ningún paso registrado de los 650 rastreados superó norma de gradiente 1,0.

## Capacidades
- Generacion de texto autoregresiva en ingles (pipeline `text-generation`).
- Modelado de lenguaje no supervisado y calculo de perplejidad sobre corpus en ingles.
- Modelado fisico conservativo: el modelo encarna una hipotesis de investigacion (fuerza de par en mezcla de gaussianas en espacio de Fock), no capacidades de proposito general.
- No hay soporte declarado de tool calling, function calling, agentes, razonamiento multi-paso explicito ni modo de pensamiento.
- No hay soporte multilingue mas alla del ingles.
- No hay capacidades de vision, audio ni multimodalidad.
- No hay cuantizaciones publicadas ni formatos GGUF/Ollama declarados.

## Casos de uso
- Investigacion sobre modelos no transformer: reproduccion de la ablacion de fuerza de par (routed frente a mixture frente a ninguna) bajo presupuestos de tokens y semilla identicos para estudiar el efecto de cada mecanismo en perplejidad.
- Estudio de modelos de lenguaje basados en energia: analisis de la relacion entre formulaciones conservativas (potenciales escalares, integradores BAOAB) y calidad de modelado de lenguaje en bloques de 512 tokens.
- Evaluacion de random Fourier features en interacciones de pares: comparacion de coste y precision frente a enrutado top-16 sobre OpenWebText con la misma receta de entrenamiento.
- Experimentos de reproducibilidad pre-registrada: la model card documenta predicciones y mediciones (SM1), util como caso de estudio metodologico en trabajos de ciencias de la computacion experimental.
- Generacion de texto en ingles para demos internas de laboratorio: el checkpoint puede cargarse en PyTorch para muestreo cualitativo, aunque sin cuantizaciones ni motores de despliegue estandar.
- Base para futuras generaciones de la escalera semsimula: punto de partida para ablaciones de arquitectura (eliminar componentes del router, cambiar potenciales) con presupuestos de tokens fijos.

## Benchmarks y rendimiento

Los datos siguientes son los declarados por el autor en el `model-index` y la model card (no verificados por terceros).

| Modelo | Fuerza de par | Parametros | Perplejidad asentada (OpenWebText, bloque 512) | Diferencia frente a este modelo |
|---|---|---:|---:|---:|
| **Este modelo (SR2-mix / vfmix)** | Mezcla de tres gaussianas sobre todos los tokens previos (256 random Fourier features) | 76.585.590 | **58,08** | — |
| SR2 | Enrutada: 16 tokens anteriores elegidos por un score head | 76.572.110 | 58,32 | −0,41 % |
| SR2-NP | Ninguna | 76.434.307 | 58,51 | −0,73 % |
| gpt2-matched (transformer, L = 8) | — | No disponible | 49,81 | +16,60 % |

Notas del autor: "asentada" es la media de las tres ultimas evaluaciones (58,08, 58,08, 58,09) en los pasos 31.500, 32.000 y 32.500; la mejor perplejidad fue 56,23 en el paso 31.000, un punto aislado por debajo de sus vecinos. La prediccion pre-registrada SM1 (perplejidad entre 57,93 y 59,10) se cumplio. Con una sola semilla por ejecucion, las diferencias de 0,4 % y 0,7 % quedan por debajo de la resolucion de una semilla. Este modelo adelanta a SR2 en las 55 evaluaciones desde el paso 5.500 y a SR2-NP en las 45 disponibles hasta el paso 27.500. El transformer de referencia gpt2-matched obtiene una perplejidad un 16,60 % mejor.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento registro un pico de 18,4 GB en A100 (con optimizador y estados). El repositorio ocupa 0,6 GB en pesos.
- GPU usadas por el autor: A100 de Colab y A100 40 GB, con 0,71-0,77 s por paso de entrenamiento (lote 32 × 512 tokens).
- Cabe en GPU de consumidor: no se declara; el pico de entrenamiento de 18,4 GB sugiere que la inferencia en fp32/bf16 podria requerir del orden de 0,3-1 GB de pesos mas activaciones, pero no hay medicion publicada.
- Opciones de despliegue: solo PyTorch (libreria declarada). No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, ni pesos en GGUF.
- Latencia y throughput de inferencia: no disponibles (solo se documenta velocidad de entrenamiento).

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Perplejidad OpenWebText (bloque 512) | Licencia | Disponibilidad |
|---|---|---:|---|---:|---|---|
| Este modelo (SR2-mix) | Conservativa, sin atencion, fuerza de par en mezcla | 76.585.590 | No disponible (evaluado a 512) | 58,08 | CC-BY-4.0 | Hugging Face (dimitarpg13) |
| SR2 | Conservativa, sin atencion, fuerza de par enrutada top-16 | 76.572.110 | No disponible | 58,32 | No disponible | Hugging Face (dimitarpg13) |
| SR2-NP | Conservativa, sin atencion, sin fuerza de par | 76.434.307 | No disponible | 58,51 | No disponible | Hugging Face (dimitarpg13) |
| gpt2-matched | Transformer, L = 8 | No disponible | No disponible | 49,81 | No disponible | Hugging Face (dimitarpg13) |

## Limitaciones y advertencias
- Modelo de investigacion: no es un modelo listo para produccion; la model card lo presenta como una ablacion pre-registrada, no como un asistente general.
- Perplejidad muy superior a la de un transformer de escala comparable (58,08 frente a 49,81 del gpt2-matched, +16,60 %), lo que limita su utilidad para generacion de texto de calidad.
- Sesgos conocidos: no disponibles; entrenado solo con OpenWebText, con los sesgos y dominios de esa coleccion de enlaces de Reddit en ingles.
- Riesgo de alucinacion: alto y no cuantificado; no hay evaluaciones de veracidad ni de seguimiento de instrucciones.
- Solo ingles; no hay soporte multilingue declarado.
- Sin modo de pensamiento, herramientas ni agentes; sin cuantizaciones publicadas.
- Resultados no verificados (`verified: false` en el model-index) y obtenidos con una sola semilla por ejecucion; las diferencias de 0,4 % y 0,7 % no son estadisticamente resolubles.
- Sin comparativa de velocidad de inferencia publicada; el flujo de integracion de la dinamica lagrangiana puede implicar varios pasos de integrador por token.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero el modelo se distribuye sin garantias y con documentacion experimental.

## Enlaces
- Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-vfmix
- Modelo SR2 (referencia): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- Modelo SR2-NP (sin fuerza de par): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2
- Brazo gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Coleccion Gen 3 mean-field pair force: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-mean-field-pair-force-6b27f6814f572e3dc39e9e0e
- Notas de la ablacion (GitHub): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/mean_field/The_Mixture_Pair_Force_Arm.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
