# dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-pm2-pmx16-sr2-fob

## Resumen

`semsimula-ladder-live-ts-d384-l2-none-norc-pm2-pmx16-sr2-fob` es un modelo de lenguaje experimental de tipo "conservative language model" desarrollado por el usuario de Hugging Face `dimitarpg13` dentro de la serie SemSimula (generación 3). No es un transformer: carece de bloque de atención y se construye sobre un potencial escalar con mecánica lagrangiana, geometría riemanniana (métrica de Jacobi) y un núcleo de "poisson-mode wells" (dos pozos de modo Poisson, `pm2`, con `pmx16`). El modelo tiene dimensión de representación d384 y se entrena sobre TinyStories en inglés.

La variante concreta que nos ocupa (`-fob`) entrena ese núcleo como un flujo de gradiente de primer orden verdadero (sin velocidad ni inercia), y forma pareja experimental con su gemelo de segundo orden `PM2-TS`. La pregunta de investigación es si la dinámica de segundo orden aporta algo frente a la de primer orden cuando todo lo demás se mantiene constante. El resultado declarado es que ambos empatan: perplejidad de validación de 4,963 frente a 4,99 (−0,5 %), con presupuesto de tokens idéntico (315.392.000 tokens) y la misma curva de learning rate.

Es relevante ahora porque documenta una ablación mecanística pre-registrada sobre arquitecturas no-transformer, con métricas pareadas paso a paso, y sirve como referencia reproducible para quien investigue modelos basados en energía, dinámicas conservativas o alternativas al mecanismo de atención.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No-transformer; modelo de lenguaje conservativo basado en potencial escalar, mecánica lagrangiana, geometría riemanniana (métrica de Jacobi) y pozos de modo Poisson (`pm2`, `pmx16`); sin bloque de atención |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible explícitamente; las evaluaciones se realizan con bloque de 512 tokens |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Pesos PyTorch (librería `pytorch`); tamaño del repositorio 0,3 GB |
| Dimensión de representación | d384 |
| Dataset de entrenamiento | `roneneldan/TinyStories` |
| Tokens de entrenamiento | 315.392.000 (19.250 pasos × 32 × 512) |
| Pipeline | `text-generation` |

## Arquitectura y entrenamiento

El modelo pertenece a la familia SemSimula y se describe como un "conservative language model" con potencial escalar anisotrópico gaussiano (`anisotropic-gaussian-potential`), integrado mediante un esquema BAOAB (`baoab`) sobre una estructura de espacio de Fock (`fock-space`, `parflm`). En lugar de atención, el núcleo conservativo incorpora dos pozos de modo Poisson con `pmx16`. La variante `-fob` relaja exactamente el muelle congelado de los pozos y los modos rígidos, y elimina por completo la variable de velocidad: se comporta como un flujo de gradiente de primer orden verdadero.

El entrenamiento se realizó en una única sesión sobre 315.392.000 tokens de TinyStories, con el esquema WSD de la serie (16.250 pasos de warmup/constante/decay y 3.000 pasos adicionales al learning rate mínimo), idéntico al de sus gemelos `SO-TS` y `FO-TS`. Ambos gemelos (primer y segundo orden) parten del paso 0 con semilla 0, de modo que las evaluaciones están emparejadas en cada paso. La ablación está pre-registrada en el documento `First_vs_Second_Order_Series.md` (caso TS-K2), con la predicción de que `FO-b-PM2-TS` quedaría dentro de ±2 % de `PM2-TS`: se cumplió con −0,5 %.

## Capacidades

- Generación de texto en inglés, orientada a textos cortos y narrativa simple (dominio TinyStories).
- Modelado de lenguaje autorregresivo con perplejidad de validación declarada de 4,963 en bloque de 512 tokens.
- Investigación mecanística: permite estudiar dinámicas de primer frente a segundo orden, pozos de modo Poisson y geometría riemanniana en modelos de lenguaje.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés.
- No se documenta modo de razonamiento explícito, visión ni audio.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: el modelo sirve como punto de comparación reproducible para medir el coste o beneficio de dinámicas de primer orden frente a segundo orden en un núcleo conservativo, gracias a que comparte tokens, semilla y curva de learning rate con su gemelo.
- Ablaciones mecanísticas pre-registradas: útil en estudios que necesiten evaluar hipótesis declaradas de antemano (como TS-K2) con métricas pareadas paso a paso y control de fugas (SCAF leak monitor).
- Generación de texto breve en inglés sobre dominios simples: con perplejidad de 4,963 en TinyStories puede producir cuentos y frases cortas coherentes dentro de ese registro, aunque no se recomienda para texto general.
- Estudio de geometría riemanniana aplicada al lenguaje: el uso de métrica de Jacobi y geodésicas riemannianas permite experimentar con representaciones no euclidianas y analizar su efecto en la perplejidad.
- Benchmark de referencia para modelos basados en energía: investigadores que desarrollen energy-based models pueden comparar sus resultados contra esta línea base de 4,963 en TinyStories (validación, bloque 512).
- Docencia y divulgación técnica: como ejemplo didáctico de modelo de lenguaje sin atención, con integración BAOAB y potencial escalar, para explicar dinámicas conservativas en NLP.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| text-generation | TinyStories (validation) | Perplejidad (bloque 512, media de las tres últimas evaluaciones de 500 pasos) | 4,963 |

Contexto adicional declarado por el autor:

| Comparación | Segundo orden | Primer orden (este modelo) | Diferencia |
|---|---:|---:|---:|
| TinyStories, 2 pozos Poisson (315M tokens) | PM2-TS: 4,99 | FO-b-PM2-TS: 4,96 | −0,5 % |
| TinyStories, sin pozos, primer orden entre capas (FO-a) | SO-TS: 5,16 | FO-TS: 5,13 | −0,6 % |
| TinyStories, primer orden verdadero sin pozos | SO-TS: 5,16 | FO-b-TS: 5,28 | +2,3 % |
| OpenWebText, 2 pozos Poisson (532,5M tokens) | PM2-PMX16: 54,71 | FO-b-PM2-PMX16: 53,81 | −1,6 % |
| Python code, primer orden verdadero sin pozos (315M) | SO-CODE: 6,00 | FO-b-CODE: 6,55 | +9,2 % |
| Python code, 2 pozos Poisson (315M) | PM2-CODE: 5,71 | FO-b-PM2-CODE: 5,62 | −1,6 % |
| GPT-2 emparejado en tokens y schedule | — | — | Este modelo queda +11,0 % por detrás (4,47 frente a 4,96) |

Notas del autor: mejor perplejidad 4,80 en el paso 16.500; las evaluaciones en TinyStories oscilan ±0,06 entre mediciones, por lo que la media de tres evaluaciones es la cifra recomendada. Estado del entrenamiento: 0 activaciones de watchdog, 0 capturas de picos, monitor SCAF limpio en las 4 auditorías.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,3 GB, lo que sugiere que el modelo cabe holgadamente en GPU de consumo, pero el dato exacto de parámetros y precisión no se ha publicado.
- GPU recomendadas: no disponible. Por tamaño del repositorio (0,3 GB), cualquier GPU consumer reciente (por ejemplo RTX 3060 o superior) debería poder cargarlo en memoria; no se especifican requisitos de VRAM ni de cómputo.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño del repositorio, aunque no hay confirmación explícita del autor.
- Opciones de despliegue: el modelo se distribuye como pesos PyTorch (`library_name: pytorch`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; al no ser un transformer, estas herramientas probablemente no lo soporten de forma directa.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Perplejidad TinyStories (bloque 512) | Licencia |
|---|---|---|---|---:|---|
| Este modelo (FO-b-PM2-TS) | No-transformer, conservativo, primer orden | No disponible | No disponible (eval. a 512) | 4,963 | CC-BY-4.0 |
| PM2-TS (gemelo de segundo orden) | No-transformer, conservativo, segundo orden | No disponible | No disponible (eval. a 512) | 4,99 | CC-BY-4.0 |
| GPT-2 emparejado (`semsimula-ladder-ts-d384-gpt2-matched`) | Transformer | No disponible | No disponible | 4,47 | No disponible en la información |
| FO-TS (sin pozos, primer orden entre capas) | No-transformer, conservativo | No disponible | No disponible (eval. a 512) | 5,13 | CC-BY-4.0 |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; al entrenarse solo con TinyStories, el vocabulario y los temas están limitados a narrativa infantil simple en inglés.
- Riesgo de alucinación: no evaluado; el modelo no está pensado para tareas factuales ni de conocimiento del mundo.
- Limitaciones de contexto e idioma: solo inglés; las evaluaciones se hacen en bloques de 512 tokens y no se declara una ventana de contexto mayor.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución, pero al ser un modelo de investigación sin validación de seguridad, su uso en producción no está recomendado.
- Caveat importante: es un artefacto de investigación pre-registrada, con métricas declaradas por el autor y no verificadas (`verified: false`); la perplejidad en TinyStories oscila ±0,06 entre evaluaciones.
- Queda +11,0 % por detrás de un GPT-2 emparejado en tokens y schedule (4,96 frente a 4,47), por lo que no compite en calidad con transformers de tamaño comparable.
- No es un transformer y no hay soporte documentado en los motores de inferencia estándar (vLLM, llama.cpp, Ollama, TGI), lo que complica su despliegue.
- No se publican número de parámetros, tipos de cuantización ni requisitos de hardware.

## Enlaces

- Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-pm2-pmx16-sr2-fob
- Colección "first-vs-second-order": https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Gemelo de segundo orden (PM2-TS): https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-pm2-pmx16-sr2
- Gemelo OpenWebText de primer orden: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2-fob
- Gemelo OpenWebText de segundo orden: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2
- SO-TS: https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2
- FO-TS: https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fo
- FO-b-TS: https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fob
- SO-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2
- FO-b-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-fob
- PM2-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2
- FO-b-PM2-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2-fob
- GPT-2 emparejado: https://huggingface.co/dimitarpg13/semsimula-ladder-ts-d384-gpt2-matched
- Notas de pre-registro (TS-K2): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/First_vs_Second_Order_Series.md
