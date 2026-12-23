# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-pm16-pmx16-sr2

## Resumen

`semsimula-ladder-live-owt-d384-l2-none-norc-nophi-pm16-pmx16-sr2` es un modelo de lenguaje de investigación desarrollado por el usuario de Hugging Face `dimitarpg13` dentro del proyecto SemSimula. No es un transformer: se trata de un modelo de lenguaje conservativo basado en mecánica lagrangiana, con un potencial escalar y 16 pozos de modo Poisson (Poisson-mode wells) integrados de forma exacta mediante un integrador de segundo orden (BAOAB con gradientes vivos, "live gradients"). El objetivo del proyecto es estudiar si una arquitectura sin bloque de atención puede competir en perplejidad con transformers clásicos bajo un presupuesto de tokens idéntico.

Este checkpoint concreto es la variante de tercera generación entrenada **sin fuerza de pares** (no pair force, sin red de score ni enrutado top-k): los tokens solo interactúan entre sí a través de cinco canales de contexto con enrutado por contenido (ξ). Tiene 76.440.514 parámetros entrenables y una longitud de contexto de bloque de 512 tokens. Su relevancia es metodológica: forma parte de un estudio pre-registrado en escalera (ladder study) que compara de forma emparejada orden de integración (primero vs. segundo) y presencia de fuerza de pares, con presupuesto de entrenamiento fijo de 532,48 millones de tokens sobre OpenWebText.

El resultado declarado es una perplejidad de validación de 54,21, prácticamente idéntica a la de su gemelo con fuerza de pares (54,24) y un 8,8 % por encima de un brazo emparejado a GPT-2 (49,81). Es, por tanto, un artefacto de investigación sobre ablaciones de mecanismos, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer: modelo de lenguaje conservativo con potencial escalar lagrangiano, integrador de segundo orden (BAOAB), 16 pozos de modo Poisson, 5 canales de contexto con enrutado por contenido (ξ), geometría riemanniana (métrica de Jacobi) |
| Parametros totales | 76.440.514 entrenables |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (bloque de entrenamiento y evaluación) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | cc-by-4.0 |
| Formato de pesos | PyTorch (librería `pytorch`); tamaño del repo 0,9 GB |

## Arquitectura y entrenamiento

El modelo pertenece a la familia SemSimula de "conservative language models": en lugar de un bloque de atención, la dinámica de los tokens se define mediante un potencial escalar conservativo y se integra numéricamente en el tiempo con un esquema de segundo orden (BAOAB) con gradientes vivos. Incorpora 16 pozos de modo Poisson integrados de forma exacta, una métrica riemanniana derivada de la métrica de Jacobi para los geodésicos, y cinco canales de contexto (ξ) que enrutan contenido entre tokens. Esta variante (PMX-K16-NP) elimina por completo la fuerza de pares V_φ: no hay red de score, ni enrutado top-k, ni potencial de pares, lo que reduce el modelo en 137.803 parámetros respecto a su gemelo PMX-K16.

El entrenamiento se realizó desde cero sobre OpenWebText (`Skylion007/openwebtext`) con un presupuesto exacto de 532.480.000 tokens (32.500 pasos × 32 × 512), idéntico corpus, tokenizador, lotes y semilla que el resto de la escalera, lo que permite comparaciones emparejadas. No se menciona RLHF ni DPO. El autor reporta salud de entrenamiento limpia: ningún paso saltado, ningún disparo de watchdog o de picos, y norma de gradiente global superior a 1,0 en 33 de 650 pasos registrados (máximo 2,44 en el paso 6.300, ninguno después del paso 22.200). El experimento estaba pre-registrado el 2026-11-24 antes del entrenamiento.

## Capacidades

- Generación de texto autorregresiva en inglés (pipeline `text-generation`).
- Modelado de lenguaje a nivel de token con contexto de bloque de 512 tokens.
- Capacidad de investigación: ablación controlada de mecanismos (orden de integración y fuerza de pares) bajo presupuesto de tokens emparejado.
- No dispone de soporte declarado de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Multilingüe: no; solo inglés.
- No hay indicación de capacidades de instrucción, chat ni alineación.

## Casos de uso

- Estudio de ablaciones de arquitectura: usar el checkpoint como brazo "segundo orden sin fuerza de pares" en una comparación emparejada frente a PMX-K16 y las variantes de primer orden, manteniendo el mismo corpus y presupuesto de tokens.
- Investigación en modelos de energía y física informada: reproducir la dinámica conservativa con integrador BAOAB y pozos de Poisson para analizar cómo se distribuye la información entre canales ξ sin interacción de pares.
- Benchmark de perplejidad en OpenWebText: evaluar el modelo en la partición de validación con bloques de 512 tokens para obtener la métrica de referencia (54,21 en la media de las tres últimas evaluaciones de 500 pasos).
- Docencia y divulgación sobre alternativas a la atención: ilustrar con un caso reproducible (76,4 M de parámetros, 532,48 M de tokens) qué se gana y se pierde al prescindir del bloque de atención.
- Análisis de dependencia de mecanismos: comparar el rendimiento al desactivar la fuerza de pares en un modelo entrenado con ella frente a entrenar directamente sin ella (el autor reporta +1,71 % de coste al desactivarla en PMX-K16 y ninguna pérdida al entrenar sin ella).
- Validación de infraestructura de entrenamiento: usar el registro de salud del run (norma de gradiente, pasos sin saltos) como referencia para depurar integradores de segundo orden en PyTorch.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false`):

| Modelo | Orden | Fuerza de pares | Parámetros | PPL asentada (OpenWebText val, bloque 512) | Frente a GPT-2 |
|---|---|---:|---:|---:|---:|
| **Este modelo (PMX-K16-NP)** | 2.º | ninguna | 76.440.514 | **54,21** | 1,088× |
| PMX-K16 | 2.º | entrenada | 76.578.318 | 54,24 | 1,089× |
| FO-b-PMX-K16-NP | 1.º | ninguna | 76.440.514 | 53,39 | 1,072× |
| FO-b-PMX-K16 | 1.º | entrenada | 76.578.318 | 53,73 | 1,079× |
| SR2-NP (sin pozos) | 2.º | ninguna | 76.434.307 | 58,51 | 1,175× |
| Brazo emparejado a GPT-2 | — | — | no disponible | 49,81 | 1,000× |

Notas del autor: "asentada" es la media de las tres últimas evaluaciones (54,19; 54,31; 54,12); el mejor valor fue 52,26 en el paso 31.000. El modelo ve exactamente 532.480.000 tokens de entrenamiento. La tabla dos por dos de orden y fuerza de pares muestra que, sin fuerza de pares, el segundo orden queda un 0,06 % por debajo de PMX-K16, mientras que el primer orden queda un 0,63 % por debajo de FO-b-PMX-K16; el primer orden sigue por delante (FO-b-PMX-K16-NP es un 1,5 % mejor que este modelo).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 76,4 M de parámetros en precisión completa (fp32) los pesos ocupan aproximadamente 0,3 GB; en fp16/bf16, unos 0,15 GB, sin contar estados del integrador ni buffers de los canales ξ.
- GPU recomendadas: no disponible. Por tamaño, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) debería poder alojar los pesos; no hay datos de throughput ni latencia publicados.
- Cabe en GPU consumer: sí, por tamaño de parámetros (76,4 M), aunque no hay mediciones oficiales.
- Opciones de despliegue: no disponible. El repo declara únicamente `library_name: pytorch`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y al no ser un transformer es improbable que funcionen sin adaptación.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | PPL OpenWebText (bloque 512) | Licencia |
|---|---|---:|---:|---:|---|
| Este modelo (PMX-K16-NP) | Conservativa, 2.º orden, sin pares | 76.440.514 | 512 | 54,21 | CC-BY-4.0 |
| PMX-K16 | Conservativa, 2.º orden, con pares | 76.578.318 | 512 | 54,24 | CC-BY-4.0 |
| FO-b-PMX-K16-NP | Conservativa, 1.º orden, sin pares | 76.440.514 | 512 | 53,39 | CC-BY-4.0 |
| SR2-NP | Conservativa, 2.º orden, sin pozos | 76.434.307 | 512 | 58,51 | CC-BY-4.0 |
| Brazo emparejado a GPT-2 | Transformer (referencia del estudio) | no disponible | no disponible | 49,81 | no disponible |

No se dispone de comparación con modelos de lenguaje de propósito general de tamaño similar fuera de la escalera SemSimula; los datos de la tabla son los únicos publicados por el autor.

## Limitaciones y advertencias

- Modelo exclusivamente de investigación: no está ajustado para instrucciones, chat ni uso en producción.
- Solo inglés; no hay soporte multilingüe declarado.
- Contexto limitado a 512 tokens, insuficiente para tareas de contexto largo.
- Perplejidad un 8,8 % peor que el brazo emparejado a GPT-2 del propio estudio (54,21 frente a 49,81).
- Métrica declarada por el autor con `verified: false`; no hay verificación independiente.
- Riesgo de alucinación: no evaluado ni documentado en la información disponible.
- Sesgos: no documentados; el corpus (OpenWebText) arrastra los sesgos habituales de texto web en inglés.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero al ser un artefacto de investigación sin garantías de calidad, su uso en producción no está recomendado por el propio encuadre del proyecto.
- Despliegue: al no ser un transformer, las herramientas estándar de inferencia (vLLM, llama.cpp, Ollama, TGI) no son compatibles sin adaptación; no se documenta ningún runtime de inferencia.
- El resultado principal es una conclusión negativa sobre la fuerza de pares en segundo orden; no debe interpretarse como una mejora de capacidad del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-pm16-pmx16-sr2
- Modelo padre PMX-K16: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2
- Variante de primer orden sin pares: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-pm16-pmx16-sr2-fob
- Variante de primer orden con pares: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2-fob
- Variante sin pozos SR2-NP: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2
- Brazo emparejado a GPT-2: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Colección Gen 3 (escalera de gradientes vivos): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Colección primer vs. segundo orden: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Nota de etapa 3f (setup y puntuación): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/productization/Stage3f_PMX_K16_Without_Pair_Force.md
- Repositorio del paper: https://github.com/dimitarpg13/semsimula-paper
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
