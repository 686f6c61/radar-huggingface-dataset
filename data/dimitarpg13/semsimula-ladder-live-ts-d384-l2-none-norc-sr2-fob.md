# dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fob

## Resumen

`semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fob` es un modelo de lenguaje experimental desarrollado por el usuario dimitarpg13 dentro de la familia SemSimula, un proyecto de investigación sobre modelos de lenguaje "conservativos" basados en mecánica lagrangiana y potenciales escalares en lugar de la arquitectura transformer con atención. Este ejemplar concreto (FO-b-TS) es la variante de primer orden de un estudio comparativo emparejado que entrena la misma arquitectura con dinámica de segundo orden (con velocidad e inercia) y con dinámica de primer orden (flujo de gradiente puro), manteniendo constante el resto de factores.

El modelo se entrena sobre TinyStories (315.392.000 tokens) con 384 dimensiones de oculto y 2 capas, y alcanza una perplejidad de validación de 5,2767 en bloques de 512 tokens. Su relevancia es puramente científica: forma parte de un experimento preregistrado que estudia si la dinámica de segundo orden aporta ventajas frente a la de primer orden en modelos fuera de la familia transformer, sin bloques de atención.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer, sin bloque de atencion; modelo de lenguaje conservativo con potencial gaussiano anisotropo (SemSimula, espacio de Fock, geometria riemanniana con metrica de Jacobi) |
| Parametros totales | no disponible (ancho d384, 2 capas) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (bloque de evaluacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | cc-by-4.0 |
| Formato de pesos | pytorch (repo de 0,3 GB) |

## Arquitectura y entrenamiento

El modelo pertenece a la tercera generación (Gen 3) del proyecto SemSimula y se describe como un "conservative language model": sustituye la atención por una dinámica regida por un potencial escalar, con un potencial gaussiano anisotrópico, integración mediante esquemas BAOAB/CFC y una formulación en espacio de Fock. Este ejemplar concreto es la variante FO-b, es decir, un flujo de gradiente de primer orden verdadero en el que los modos rígidos se relajan de forma exacta y no existe variable de velocidad en ninguna parte del modelo. Combina dos tecnologías propuestas por el autor: PARFLM y flujo de gradiente conservativo completo.

El entrenamiento usa exactamente 315.392.000 tokens de TinyStories (19.250 pasos con lote de 32 y bloque de 512), con el calendario de tasa de aprendizaje WSD de la escalera de ablación sobre 16.250 pasos y 3.000 pasos adicionales a la tasa mínima, iniciando desde el paso 0 con semilla 0. Se empareja por pasos con la variante de segundo orden SO-TS, que usa la misma curva de aprendizaje.

## Capacidades

- Generacion de texto en ingles sobre el dominio de TinyStories (narrativas infantiles sencillas).
- Modelado autoregresivo de secuencias en bloques de hasta 512 tokens.
- Capacidad de investigacion: sirve como punto de comparacion emparejado frente a la variante de segundo orden (SO-TS) y frente a la variante de primer orden entre capas (FO-TS).
- No dispone de soporte conocido de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Estudio de ablacion de mecanismos: comparar directamente este modelo FO-b con SO-TS (5,16 frente a 5,28 de perplejidad) para cuantificar el coste de eliminar la dinamica de segundo orden, manteniendo constante arquitectura y presupuesto de tokens.
- Investigacion en modelos de lenguaje no transformer: usar el checkpoint como referencia reproducible (semilla 0, 315.392.000 tokens exactos) para validar implementaciones de flujos conservativos.
- Experimentos de fisica computacional aplicada a IA: el modelo implementa integracion BAOAB con potencial gaussiano anisotropo y metrica de Jacobi, lo que permite estudiar la relacion entre dinamica hamiltoniana y aprendizaje de secuencias.
- Generacion de narrativas infantiles sinteticas en ingles para dataset augmentation de bajo coste, dado el dominio de entrenamiento (TinyStories) y la ventana de 512 tokens.
- Reproduccion de resultados preregistrados: sirve para verificar la tabla comparativa del estudio (por ejemplo, la ventaja del 2,3 % a favor de segundo orden sin pozos en TinyStories).
- Prototipado educativo: con 0,3 GB de repositorio y 2 capas, es viable para demostraciones docentes sobre modelos de lenguaje no convencionales.
- Extension del estudio con pozos de modo Poisson: comparar este modelo con la variante PM2-TS (4,99) para analizar el efecto de los pozos en el rendimiento.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en la model card:

| Metrica | Dataset | Valor |
|---|---|---|
| Perplejidad de validacion (bloque 512, media de las ultimas tres evaluaciones de 500 pasos) | TinyStories (validation, primeros 2M tokens) | 5,2767 |

Comparativas declaradas en el estudio para la misma arquitectura:

| Par | Corpus, tokens | Segundo orden | Primer orden | Primer orden frente a segundo |
|---|---|---|---|---|
| OpenWebText, sin pozos | 532,5M | SR2: 58,32 | FO-b-OWT: 61,16 | +4,9 % |
| TinyStories, primer orden entre capas (FO-a) | 315M | SO-TS: 5,16 | FO-TS: 5,13 | -0,6 % |
| TinyStories, primer orden verdadero (FO-b) | 315M | SO-TS: 5,16 | FO-b-TS: 5,28 | +2,3 % |
| TinyStories, 2 pozos de modo Poisson | 315M | PM2-TS: 4,99 | FO-b-PM2-TS: 4,96 | -0,5 % |
| Codigo Python, primer orden verdadero | 315M | SO-CODE: 6,00 | FO-b-CODE: 6,55 | +9,2 % |
| Codigo Python, 2 pozos de modo Poisson | 315M | PM2-CODE: 5,71 | FO-b-PM2-CODE: 5,62 | -1,6 % |
| OpenWebText, 4x tokens | 2,13B | SR2-2B: 48,59 | FO-b-2B: 49,84 | +2,6 % |
| OpenWebText, 16 pozos, 4x tokens | 2,13B | PMX-K16-2B: 43,34 | FO-b-PMX-K16-2B: 45,73 | +5,5 % |

Detalles adicionales: el mejor valor registrado para este modelo es 5,10 en el paso 16.500; la media estable de 5,28 proviene de las evaluaciones en los pasos 18.000, 18.500 y 19.000 (5,35, 5,23 y 5,25). Las evaluaciones de TinyStories oscilan aproximadamente ±0,06.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en detalle, pero con un repo de 0,3 GB en PyTorch y 2 capas de ancho 384, el modelo cabe con holgura en cualquier GPU consumer con 4-8 GB de VRAM.
- GPU recomendadas: no especificadas; por tamano es ejecutable en RTX 3060, RTX 4090, T4, A100 o H100 sin restricciones.
- Cabe en GPU consumer: si, dado que el peso total del repositorio es de 0,3 GB.
- Opciones de despliegue: la libreria declarada es pytorch, por lo que la inferencia requiere cargar el checkpoint con el codigo del proyecto SemSimula; no consta soporte en vLLM, llama.cpp, Ollama ni TGI. Pipeline declarado: text-generation.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tokens de entrenamiento | Perplejidad TinyStories | Licencia |
|---|---|---|---|---|
| Este modelo (FO-b-TS) | SemSimula, primer orden (FO-b), 2 capas, d384 | 315M | 5,28 | cc-by-4.0 |
| SO-TS | SemSimula, segundo orden, 2 capas, d384 | 315M | 5,16 | cc-by-4.0 |
| FO-TS | SemSimula, primer orden entre capas (FO-a) | 315M | 5,13 | cc-by-4.0 |
| PM2-TS | SemSimula, segundo orden con 2 pozos Poisson | 315M | 4,99 | cc-by-4.0 |

Los cuatro modelos pertenecen al mismo autor y comparan exclusivamente variantes de dinámica de la misma arquitectura; no hay comparacion publicada con modelos transformer de tamano equivalente.

## Limitaciones y advertencias

- Modelo de investigacion: entrenado solo sobre TinyStories (narrativa infantil en ingles), por lo que su calidad fuera de ese dominio es esperablemente muy baja.
- Ventana de contexto de 512 tokens en evaluacion; sin mecanismos conocidos para secuencias mas largas.
- Perplejidad declarada como no verificada por la plataforma (verified: false) y con jitter de aproximadamente ±0,06 entre evaluaciones.
- La comparacion emparejada con SO-TS es debil a partir del paso 15.000, porque las evaluaciones de SO-TS proceden de una sesion extendida (+1,4 %, dispersion 1,6 %).
- No hay soporte documentado de idiomas distintos del ingles, ni benchmark de otras tareas (codigo, matematicas, razonamiento).
- Riesgo de alucinacion y sesgos: no se han publicado analisis especificos.
- Licencia CC-BY-4.0: permite uso comercial y modificacion con atribucion, sin restricciones adicionales conocidas, pero la naturaleza experimental del modelo desaconseja su uso en produccion.
- El proyecto depende de codigo propio del autor (PARFLM, integracion BAOAB, metricas riemannianas); no se garantiza compatibilidad con librerias estandar de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fob
- Variante de segundo orden SO-TS: https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2
- Variante FO-TS: https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fo
- Variante con pozos PM2-TS: https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-pm2-pmx16-sr2
- Variante emparejada en OpenWebText: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-fob
- Coleccion first-vs-second-order: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
