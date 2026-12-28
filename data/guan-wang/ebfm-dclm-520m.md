# guan-wang/EBFM-DCLM-520M

## Resumen

EBFM-DCLM-520M (etiquetado internamente como EBFM-DCLM-477M y OpenEBFM 477M, variante d20) es un modelo de lenguaje basado en energia (energy-based language model, EBFM) desarrollado por el autor de Hugging Face guan-wang dentro del proyecto OpenEBFM. Se ha entrenado sobre el conjunto de datos DCLM en etapa de preentrenamiento y se distribuye como un export compatible con Hugging Face Transformers mediante codigo remoto propio.

La arquitectura es una implementacion personalizada de OpenEBFM (no un transformer estandar de tipo encoder o decoder convencional), con 20 bloques, dimension de embedding de 1280, 10 cabezas de atencion y una longitud de contexto de 2048 tokens. El checkpoint contiene 477.519.360 parametros en pesos safetensors, aunque la ficha del Hub lo etiqueta como "520M" en el identificador y la model card lo denomina "477M". La tarea declarada en el pipeline es `fill-mask`, es decir, prediccion de tokens enmascarados.

Su relevancia radica en que propone una familia de modelos de lenguaje formulados como modelos basados en energia, un enfoque alternativo a la prediccion autorregresiva clasica, materializado en un repositorio abierto con licencia MIT, codigo en GitHub y un informe tecnico asociado (OpenESM, arXiv:2610.33005). Es un modelo de investigacion mas que un modelo listo para produccion: no se han publicado resultados de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Implementacion personalizada OpenEBFM (variante d20); modelo basado en energia con codigo remoto propio |
| Parametros totales | 477.519.360 segun metadatos del Hub (etiquetado como 477M / 520M en el identificador) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | No disponible (solo se distribuye model.safetensors en precision original) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors (model.safetensors), con codigo remoto `modeling_ebfm.py` y `configuration_ebfm.py` |
| Bloques transformer | 20 |
| Dimension de embedding | 1280 |
| Cabezas de atencion | 10 |
| Tamano de vocabulario | 32768 |
| Tarea de pipeline | fill-mask |
| Dataset de entrenamiento | DCLM (preentrenamiento) |
| Tamano del repo | 6,1 GB |

## Arquitectura y entrenamiento

El modelo sigue la implementacion OpenEBFM (variante d20), descrita en el repositorio github.com/datamllab/openebfm y en el informe tecnico OpenESM (arXiv:2610.33005). La configuracion del checkpoint exportado indica 20 bloques, dimension de embedding 1280, 10 cabezas de atencion, vocabulario de 32768 tokens y contexto de 2048. Al tratarse de un modelo basado en energia, la formulacion no es la prediccion autorregresiva estandar de un transformer causal; la model card no detalla la funcion de energia concreta, el esquema de atencion ni la innovacion exacta, por lo que estos puntos quedan como no disponibles.

El entrenamiento se realizo en etapa de preentrenamiento sobre el dataset DCLM. No se detalla el numero de tokens, la composicion del dataset, ni si hubo fases de ajuste como SFT, RLHF o DPO. El repositorio incluye un fichero `token_bytes.pt` que contiene la tabla de bytes por token usada por las metricas de OpenEBFM, lo que sugiere que las evaluaciones internas se hacen en terminos de bytes por token o metricas derivadas de bytes.

## Capacidades

- Prediccion de tokens enmascarados (fill-mask) sobre secuencias de hasta 2048 tokens.
- Modelado de lenguaje a nivel de token con vocabulario de 32768 entradas mediante tokenizador propio serializado en `tokenizer.pkl`.
- Generacion de texto no esta documentada de forma explicita: el pipeline declarado es fill-mask, no text-generation.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Investigacion sobre modelos basados en energia: el modelo sirve como punto de partida reproducible para comparar la formulacion EBFM frente a transformers autorregresivos de tamano similar, usando DCLM como referencia comun de preentrenamiento.
- Relleno de texto enmascarado en tareas academicas: dada su tarea de fill-mask y contexto de 2048 tokens, puede aplicarse a experimentos de prediccion de tokens ocultos en textos cortos de investigacion.
- Evaluacion de infraestructura de codigo remoto en transformers: por requerir `trust_remote_code=True`, es un caso practico para auditar y validar pipelines de carga de modelos con implementaciones personalizadas.
- Linea base en laboratorios academicos: con 477M parametros y licencia MIT, es util como referencia de bajo coste para experimentos de preentrenamiento y analisis de metricas de bytes, dado que el repo incluye `token_bytes.pt`.
- Estudio de tokenizadores propios: el tokenizador serializado en `tokenizer.pkl` y `tokenizer_config.json` permite analizar el comportamiento de un vocabulario de 32768 tokens bajo el esquema de tokenizacion EBFM.
- Pruebas de proseguimiento de la investigacion OpenESM: al ser un checkpoint abierto de la familia, sirve para reproducir y extender los experimentos del informe tecnico y del repositorio github.com/datamllab/openebfm.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Con 477,5 millones de parametros en safetensors en precision completa (probablemente FP32, dado que el repo pesa 6,1 GB con un solo `model.safetensors`), la inferencia requiere aproximadamente 1,9 GB para pesos en FP32, en torno a 1 GB en FP16/BF16 y unos 0,5-0,6 GB en cuantizacion de 8 bits.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM en FP32 o 1 GB en FP16; modelos como RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, pero no se dispone de mediciones especificas de latencia ni throughput.
- Cabe holgadamente en GPU de consumo (GTX 1650, RTX 2060, RTX 3060 en adelante), e incluso en CPU para inferencia puntual.
- Opciones de despliegue: solo transformers con `trust_remote_code=True` segun la model card; no hay evidencias de soporte en vLLM, llama.cpp, Ollama ni TGI, al requerir codigo remoto propio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EBFM-DCLM-520M (este modelo) | 477,5M | 2048 | fill-mask / modelo basado en energia | MIT | Hub + codigo remoto |
| EBFM-DCLM-477M | 477M | 2048 | fill-mask | MIT | Mencionado en la model card |
| OpenESM (familia) | No disponible | No disponible | Modelos basados en energia | No disponible | Repo GitHub datamllab/openebfm |
| Alternativas transformer ~500M de proposito general | No disponible | No disponible | text-generation / encoders | Varias | No disponible |

No se dispone de datos de rendimiento ni de modelos directamente comparables fuera de la propia familia OpenEBFM; el informe tecnico (arXiv:2610.33005) es la fuente indicada para comparaciones.

## Limitaciones y advertencias

- Es un checkpoint de preentrenamiento puro sobre DCLM, sin ajuste de instrucciones ni alineacion documentada, por lo que su comportamiento en tareas conversacionales o de seguimiento de instrucciones no esta garantizado.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo Python remoto del autor al cargar el modelo; debe revisarse `modeling_ebfm.py` y `configuration_ebfm.py` antes de usarlo en entorno de produccion.
- El contexto maximo es de 2048 tokens, insuficiente para tareas de documentos largos.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinacion especificos; al no haber benchmarks publicados, no hay evidencia de calidad comparativa.
- Existe una discrepancia de nomenclatura entre el identificador del repositorio (520M) y la model card y los metadatos (477M / 477.519.360 parametros); conviene usar los pesos reales como referencia.
- La tarea declarada es fill-mask, no generacion de texto; usarlo como generador autorregresivo no esta respaldado por la documentacion.
- No se han publicado resultados de benchmarks ni mediciones de latencia, lo que impide garantizar su idoneidad en produccion sin evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/guan-wang/EBFM-DCLM-520M
- Repositorio OpenEBFM: https://github.com/datamllab/openebfm
- Informe tecnico OpenESM (arXiv:2610.33005): https://huggingface.co/papers/2610.33005
