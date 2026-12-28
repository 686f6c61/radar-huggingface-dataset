# guan-wang/EBFM-DCLM-1B

## Resumen
EBFM-DCLM-1B (etiquetado tambien como EBFM-DCLM-974M en la model card) es un modelo de lenguaje basado en energia (energy-based language model) de 974 millones de parametros, publicado por el autor guan-wang dentro de la familia OpenEBFM y entrenado sobre el corpus DCLM. Se trata de un checkpoint de preentrenamiento exportado a un formato compatible con Hugging Face Transformers mediante codigo remoto (`trust_remote_code`), orientado a tareas de `fill-mask` y a la evaluacion de modelos supervisados por energia.

El modelo emplea una arquitectura propia (variante d26) con 26 bloques transformer, dimension de embedding 1664, 13 cabezas de atencion y una longitud de contexto de 2048 tokens. Su relevancia actual radica en que forma parte de una linea de investigacion (OpenESM: "Energy-Steered Models Are Scalable Foundation Learners") que propone modelos supervisados por energia como alternativa escalable a los modelos de lenguaje convencionales, lo que lo hace interesante para investigadores que trabajan en funciones de energia, scoring de secuencias y metodos de decodificacion alternativos.

Al ser un checkpoint de preentrenamiento y no un modelo afinado para instrucciones, no incorpora capacidades de chat ni de seguimiento de instrucciones, y su uso principal es la investigacion academica y la experimentacion con arquitecturas custom. La licencia es MIT y los pesos se distribuyen en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | OpenEBFM, modelo de lenguaje basado en energia con arquitectura custom (variante d26), 26 bloques transformer |
| Parametros totales | 973.749.504 (974M declarados en configuracion) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors en precision de checkpoint; no se publican GGUF ni variantes cuantizadas) |
| Idiomas soportados | no disponible (vocabulario de 32.768 tokens) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`) con codigo remoto Python (`modeling_ebfm.py`, `configuration_ebfm.py`) |

Detalles adicionales de configuracion: dimension de embedding 1664, 13 cabezas de atencion, vocabulario de 32768 tokens, tamano del repositorio 12,1 GB.

## Arquitectura y entrenamiento
EBFM-DCLM-1B implementa una arquitectura propia denominada OpenEBFM, descripta en el informe tecnico como un modelo supervisado por energia ("energy-based language model"). El backbone consta de 26 bloques transformer con dimension de embedding 1664 y 13 cabezas de atencion, y se exporta con una configuracion de 2048 tokens de contexto. En lugar de la formulacion estandar de modelado de lenguaje autorregresivo, la arquitectura incorpora una formulacion basada en funciones de energia, lo que exige codigo de modelo propio (`modeling_ebfm.py`) y un tokenizer serializado especifico (`tokenizer.pkl`) junto con una tabla de bytes de tokens (`token_bytes.pt`) usada por las metricas de OpenEBFM.

El entrenamiento se realizo sobre el dataset DCLM en etapa de preentrenamiento. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Tampoco se detallan innovaciones adicionales como decodificacion especulativa o atencion lineal. El autor referencia el informe tecnico arXiv:2610.33005 ("OpenESM: Energy-Steered Models Are Scalable Foundation Learners") para los detalles de arquitectura y resultados.

## Capacidades
- Modelado de lenguaje con cabecera de enmascaramiento (`fill-mask`): el pipeline oficial es `fill-mask`, por lo que el uso previsto es la prediccion de tokens enmascarados.
- Scoring de secuencias mediante la funcion de energia: al ser un modelo supervisado por energia, puede utilizarse para puntuar secuencias y comparar probabilidades alternativas.
- Investigacion en arquitecturas de lenguaje no autorregresivas: sirve como punto de partida para estudiar formulaciones basadas en energia a escala de 974M.
- Extraccion de logits: la API de Transformers devuelve `outputs.logits`, aprovechable para analisis interno y evaluacion.
- No se declara soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modo "thinking" en la informacion disponible.
- No se declara soporte de vision, audio ni multimodalidad.
- El soporte multilingue no esta documentado (idiomas "no disponibles" en los metadatos del Hub, vocabulario de 32.768 tokens sin lista de idiomas).

## Casos de uso
- Investigacion academica sobre modelos supervisados por energia: el checkpoint permite reproducir o extender los experimentos del informe OpenESM en escala 974M sobre el corpus DCLM, comparando el comportamiento de la funcion de energia frente a modelos autorregresivos de tamano comparable.
- Evaluacion de funciones de puntuacion para secuencias: al exponer logits y una formulacion energetica, se puede integrar en pipelines de ranking de candidatos (por ejemplo, reordenar generaciones de otro modelo segun su energia).
- Pruebas de arquitectura y benchmarking interno: util para validar implementaciones propias de capas transformer y mecanismos de energia antes de escalar a modelos mayores dentro de la misma familia OpenEBFM.
- Experimentos de enmascaramiento de tokens: mediante `AutoModelForMaskedLM` y el tokenizer provisto se pueden ejecutar tareas de `fill-mask` para estudiar el comportamiento del modelo en prediccion de tokens con contexto de 2048.
- Docencia y formacion tecnica: como ejemplo de exportacion de una arquitectura custom a Transformers con `trust_remote_code=True`, ilustra el flujo de carga de codigo remoto, configuracion y tokenizer serializado.
- Estudio de eficiencia y escalado: con 974M de parametros y contexto de 2048, permite medir costes de inferencia y memoria en GPUs de gama media dentro de lineas de investigacion sobre escalado de modelos energeticos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

El autor no incluye tablas de MMLU, HumanEval, GSM8K ni ningun otro resultado en la informacion proporcionada; se remite al informe tecnico arXiv:2610.33005 para posibles resultados, que no se detallan en el material disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en precision de checkpoint (pesos de ~974M parametros): aproximadamente 2 GB para pesos en fp16/bf16, mas overhead de activaciones y buffers para longitud de contexto de 2048; el repositorio ocupa 12,1 GB, por lo que el almacenamiento debe prever ese tamano.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM efectiva puede cargar los pesos en bf16/fp16; GPU de centro de datos como A100 o H100 resultan sobredimensionadas para 974M, salvo que se busque throughput alto o experimentacion a gran escala.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3060/4070/4090 y similares con 8 GB o mas, aunque no se publican requisitos oficiales ni medidas de latencia.
- Opciones de despliegue: Transformers con `trust_remote_code=True` es el unico soporte documentado (`AutoModelForMaskedLM`, `AutoTokenizer`). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI; ademas, la arquitectura custom basada en energia hace improbable la compatibilidad directa con esos motores sin adaptaciones.
- Latencia y throughput estimados: no disponibles.
- Nota: la carga requiere revisar y permitir codigo Python remoto del repositorio (`trust_remote_code=True`), lo que debe considerarse en entornos de produccion o aislados.

## Comparativa con modelos similares
No se dispone de comparaciones publicadas en la informacion proporcionada entre EBFM-DCLM-1B y alternativas. A modo de referencia estructural, se pueden considerar modelos autorregresivos de escala similar (~1B parametros) con contexto comparable, aunque no hay datos de rendimiento para comparar:

| Modelo | Parametros | Contexto | Enfoque | Licencia | Datos de benchmarks en la info disponible |
|---|---|---|---|---|---|
| EBFM-DCLM-1B (guan-wang) | 974M | 2048 | Modelo de lenguaje supervisado por energia, arquitectura custom | MIT | no disponible |
| Alternativas autorregresivas ~1B (p. ej. modelos de la familia 1B de codigo abierto) | ~1B | no disponible en la info | Transformer autorregresivo | variable | no disponible |
| Otros modelos OpenEBFM de la misma familia | no disponible | no disponible | Modelo supervisado por energia | MIT (segun este repo) | no disponible |

No se aportan datos numericos de comparacion; cualquier contraste de rendimiento debe realizarse mediante experimentacion propia o consultando el informe tecnico.

## Limitaciones y advertencias
- Es un checkpoint de preentrenamiento, no afinado para instrucciones: no debe esperarse comportamiento de asistente, chat ni seguimiento de ordenes.
- Riesgo de alucinacion y de generaciones incoherentes al no estar alineado con preferencias humanas (no se documenta RLHF/DPO).
- Longitud de contexto limitada a 2048 tokens, inferior a la de muchos modelos contemporaneos.
- Idiomas soportados no declarados: no hay garantia de calidad en castellano u otros idiomas distintos del predominante en DCLM.
- Requiere ejecutar codigo remoto (`trust_remote_code=True`), con los riesgos de seguridad asociados; conviene auditar `modeling_ebfm.py` y `configuration_ebfm.py` antes de usarlo en entornos sensibles.
- Compatibilidad limitada con motores de inferencia estandar (vLLM, llama.cpp, Ollama) al tratarse de una arquitectura custom; el despliegue en produccion exigiria trabajo adicional de integracion.
- No hay datos publicados de benchmarks, latencia, throughput ni cuantizaciones en la informacion disponible, lo que dificulta evaluar su idoneidad en produccion.
- La licencia MIT permite uso comercial y modificacion, pero no hay garantias explicitas sobre sesgos ni sobre el origen y filtrado de los datos de DCLM.
- El nombre del modelo difiere entre el identificador del Hub (`EBFM-DCLM-1B`) y la model card (`EBFM-DCLM-974M`), lo que puede generar confusion en automatizaciones.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/guan-wang/EBFM-DCLM-1B
- Repositorio de codigo OpenEBFM: https://github.com/datamllab/openebfm
- Informe tecnico (paper): https://huggingface.co/papers/2610.33005
- arXiv: https://arxiv.org/abs/2610.33005
