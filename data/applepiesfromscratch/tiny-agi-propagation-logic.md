# ApplePiesFromScratch/tiny-agi-propagation-logic

## Resumen

MechanismBase (P / G → Q) es un transformer decoder de 14,35 millones de parametros segun los metadatos del Hub (la model card declara 10,5M) desarrollado por ApplePiesFromScratch, un autor individual vinculado al marco teorico Propagation Logic de James Pugmire. En lugar de entrenarse sobre lenguaje natural, el modelo se entrena sobre trazas de derivacion: secuencias que muestran analisis de cerradura (closure), deteccion de puntos fijos, identificacion de estructura de ciclos y derivacion de condiciones de frontera forzadas.

El objetivo declarado es que, dado un portador V y una familia de gradientes Gamma, el modelo derive que sistema logico implica el portador, que puntos fijos existen y que estructura de ciclo queda forzada. Es un experimento de "mechanism-first" que propone sustituir las metricas habituales (MMLU, BLiMP) por una propia, DTA (Derivation Trace Accuracy), definida en el dataset ApplePiesFromScratch/dta-benchmark.

Su relevancia es acotada pero interesante para investigacion: demuestra que un modelo de ~10M de parametros entrenado con ~1M de tokens sinteticos de trazas puede superar a GPT-3.5-turbo en la metrica DTA declarada por el autor (77,5% frente a 55,0%), aunque con un conjunto de evaluacion muy reducido y sin validacion independiente. El modelo solo maneja ingles y esta publicado con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (custom, "mechanism-aligned") |
| Parametros totales | 14.352.000 (metadatos Hub); la model card declara 10,5M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (tamano del repo: 0,1 GB) |

## Arquitectura y entrenamiento

La model card describe un transformer decoder de arquitectura propia denominada "mechanism-aligned", con una clase `MechanismBase` y una configuracion `SmallConfig` en el repositorio de GitHub. No se detallan numero de capas, dimensiones de atencion, cabezas ni mecanismos de atencion especificos; el dato de contexto no esta publicado. El tokenizador es un BPE entrenado sobre el propio corpus de trazas (`mechanism_tokenizer/tokenizer.json`).

El entrenamiento se realizo sobre aproximadamente 1 millon de tokens de trazas de derivacion generadas sinteticamente con el script `generate_data.py`, durante 5 epocas, en unos 30 minutos sobre una RTX 4060 Ti. No se menciona RLHF, DPO ni ajuste por preferencias: el proceso es puramente de preentrenamiento supervisado sobre el corpus generado. La innovacion tecnica reivindicada no es arquitectonica sino de representacion: la traza explicita de la derivacion como unidad de aprendizaje, con el operador primitivo `P / G → Q` (un patron cargado P se propaga por un campo de gradientes G en contexto C para producir un patron actualizado Q). Segun la model card, las logicas clasica y difusa, la aritmetica, el calculo y la gramatica emergen de distintas elecciones de (V, Gamma).

## Capacidades

- Generacion de trazas de derivacion a partir de una traza parcial: el ejemplo de uso parte de un bloque con `DOMAIN`, `CARRIER`, `GRADIENTS` y `THETA` y pide al modelo que continuye la derivacion.
- Analisis de cerradura (closure analysis) sobre un portador y una familia de gradientes.
- Deteccion de puntos fijos.
- Identificacion de estructura de ciclos e involuciones.
- Derivacion de condiciones de frontera forzadas.
- Generacion de texto autoregresiva estandar con muestreo por temperatura (el ejemplo usa `temperature=0.3`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada; las trazas implican pasos encadenados, pero no hay soporte de agentes.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: modo de razonamiento explicito mediante trazas (derivation traces); sin vision, audio ni thinking mode declarado.

## Casos de uso

- Investigacion sobre razonamiento simbolico: uso del modelo como sujeto de estudio para medir si una representacion basada en trazas de derivacion generaliza a portadores nuevos, evaluando con el dataset DTA.
- Generacion sintetica de trazas de derivacion: a partir de una cabecera de dominio, el modelo completa trazas que pueden usarse como material de entrenamiento o como puntos de partida para revision humana.
- Docencia de logica y algebra abstracta: dado un portador pequeño (por ejemplo, un conjunto finito con operaciones de complemento e identidad), el modelo genera una derivacion comentada de cierre y puntos fijos.
- Preprocesamiento en pipelines de verificacion formal: el modelo propone condiciones de frontera que luego se comprueban con un motor simbolico o con el formalizador PL-LEAN del propio autor, actuando como generador de candidatos.
- Clasificacion de estructuras algebraicas en corpus pequenos: para portadores y familias de gradientes bien tipificados, el modelo puede predecir si la estructura forzada es un ciclo, una involucion o un punto fijo, integrandose en scripts de analisis exploratorio.
- Prototipado rapido de modelos de dominio cerrado: el flujo completo (generar datos, entrenar tokenizador, entrenar modelo) tarda menos de una hora en una GPU de consumo, sirviendo de plantilla para experimentos con otros formatos de traza.

## Benchmarks y rendimiento

El autor publica la metrica DTA (Derivation Trace Accuracy) sobre el dataset `ApplePiesFromScratch/dta-benchmark`. Los resultados de la model card son:

| Modelo | DTA-Overall | DTA-Closure | DTA-FixedPts | DTA-Involution | DTA-Cycle |
|---|---|---|---|---|---|
| MechanismBase (10M) | 77,5% | 80,0% | 90,0% | 100,0% | 40,0% |
| GPT-3.5-turbo (175B) | 55,0% | 70,0% | 10,0% | 50,0% | 90,0% |
| GPT-4 (1,8T) | 87,5% | 100,0% | 70,0% | 90,0% | 90,0% |
| Baseline aleatorio | 25,0% | 50,0% | 25,0% | 50,0% | 25,0% |
| Engine (oracle) | 100,0% | 100,0% | 100,0% | 100,0% | 100,0% |

Advertencia: estos datos proceden unicamente de la model card y del repositorio del autor; no hay evaluacion independiente y el conjunto de evaluacion parece muy pequeno. No se publican resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar porque el modelo no esta orientado a esas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision de 16 bits para 14,35M de parametros (unos 29 MB de pesos mas activaciones y cache de clave-valor); el repo completo ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU minimalista es suficiente; el autor entrenó en una RTX 4060 Ti durante unos 30 minutos. No se recomienda ni se menciona A100 ni H100 por sobredimensionados.
- Cabida en GPU de consumo: si, en practicamente cualquier GPU consumer con mas de 2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: el codigo de referencia es PyTorch puro (`MechanismBase` + `SmallConfig` + tokenizador BPE de la libreria `tokenizers`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, y no hay pesos GGUF publicados.
- Latencia y throughput estimados: no disponible. El ejemplo de la model card genera hasta 200 tokens nuevos con `temperature=0.3`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MechanismBase (P / G → Q) | 14,35M (Hub) / 10,5M (card) | no disponible | DTA-Overall 77,5% | MIT | Hugging Face + GitHub |
| GPT-3.5-turbo | 175B (segun la card) | no disponible | DTA-Overall 55,0% | propietaria | API |
| GPT-4 | 1,8T (segun la card) | no disponible | DTA-Overall 87,5% | propietaria | API |
| Engine (oracle) | no disponible | no disponible | DTA-Overall 100,0% | no disponible | interno del autor |

No se dispone de comparativas con modelos open source de tamano similar (por ejemplo, transformers de ~10M-20M orientados a tareas simbolicas) en la informacion proporcionada; el propio autor sostiene que MMLU y BLiMP no son benchmarks adecuados para este modelo.

## Limitaciones y advertencias

- Conjunto de evaluacion no independiente: los resultados DTA provienen del autor, sobre un benchmark propio y de tamaño no publicado; el 77,5% por encima de GPT-3.5-turbo debe leerse con cautela.
- Diferencia entre metadatos y model card: el Hub reporta 14.352.000 parametros y la model card declara 10,5M; conviene verificar al cargar los pesos.
- El modelo no es un modelo de lenguaje general: no se ha entrenado sobre lenguaje natural y no cabe esperar calidad conversacional, redaccion ni cobertura de tareas genericas.
- Idioma: solo ingles, y limitado a trazas estructuradas.
- Contexto: no se publica la longitud de contexto soportada, lo que impide dimensionar trazas largas.
- Dependencia del codigo del autor: la carga requiere el repositorio GitHub `ApplePiesFromScratch/propagation-logic` y la libreria `pl/`; no hay integracion con frameworks estandar de inferencia.
- Sesgos: no disponibles; no hay estudios de sesgo ni de alucinacion en la informacion proporcionada.
- Riesgo de alucinacion: alto en el sentido de que el modelo puede generar derivaciones plausibles pero logicamente invalidas; el propio autor propone el motor oracle como verificador.
- Restricciones de licencia: MIT, sin restriccion conocida para uso comercial, pero el marco teorico subyacente (Propagation Logic, RATE calculus) se atribuye a James Alexander Pugmire y se cita un preprint en SSRN, con formalizacion en PL-LEAN y DOI de Zenodo; conviene revisar la atribucion si se usa en produccion.
- Trazabilidad: el autor incluye notas de historial de redaccion y un aviso de "cut" en la model card; ciertos textos pueden no estar completos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ApplePiesFromScratch/tiny-agi-propagation-logic
- Dataset de evaluacion DTA: https://huggingface.co/datasets/ApplePiesFromScratch/dta-benchmark
- Dataset de ejemplos resueltos: https://huggingface.co/datasets/ApplePiesFromScratch/propagation-logic-worked-examples
- Repositorio GitHub: https://github.com/ApplePiesFromScratch/propagation-logic
- Formalizacion PL-LEAN: https://github.com/ApplePiesFromScratch/PL-LEAN
- Preprint SSRN (Propagation Logic v13, Abstract ID 6439258): no disponible como URL directa
- Zenodo DOI 10.5281/zenodo.25553104: https://zenodo.org/records/25553104
