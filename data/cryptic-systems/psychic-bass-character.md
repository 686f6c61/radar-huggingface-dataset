# Cryptic-Systems/psychic-bass-character

## Resumen

Psychic Bass Character es un modelo de clasificacion de audio desarrollado por Cryptic-Systems, disenado para etiquetar el caracter del rango de graves (bass) de una pista musical dentro del motor de procesado de audio adaptativo Psychic. El modelo clasifica cada pista en una de cinco categorias: `indeterminate`, `deep_sub_dominant`, `upper_bass_dominant`, `transient_weighted` y `broad_or_balanced`, a partir de 19 caracteristicas nativas de audio extraidas por un extractor en C++ (`extract_track_features`).

Se trata de un proyecto en estado inicial: el repositorio fue creado en diciembre de 2026 y, segun la model card, esta pensado para alojar los pesos exportados, metricas y helpers de inferencia de los modelos base y futuros del sistema Psychic. No es un modelo de lenguaje ni de vision, sino un clasificador de audio especializado en analisis espectral de graves para DSP adaptativo.

Su relevancia radica en que forma parte de una arquitectura de procesado de audio en tiempo real orientada a adaptar el tratamiento de frecuencias graves segun el caracter acustico de la pista, un problema comun en mastering, mezcla y sistemas de reproduccion adaptativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador de audio (baseline softmax en Python; arquitectura final no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de clasificacion, no secuencial) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (audio, sin idioma) |
| Licencia | MIT |
| Formato de pesos | no disponible (el repositorio alojara pesos exportados) |

## Arquitectura y entrenamiento

La model card indica que el baseline se implementa como un clasificador softmax en Python puro (`train_baseline.py`), sin dependencias pesadas, y que existe una variante multitarea con supervision debil (`train_multitask_weak.py`). La entrada del modelo son 19 caracteristicas de audio nativas de Psychic, extraidas mediante la funcion C++ `extract_track_features`. La salida es una de las cinco etiquetas de caracter de graves.

El pipeline de datos se construye alrededor del dataset FMA (Free Music Archive) combinado con etiquetas humanas de referencia obtenidas a traves del espacio Bass Listening Lab. No se especifican en la informacion disponible el numero de tokens, horas de audio, composicion exacta del dataset ni si se emplearon tecnicas de refinamiento como RLHF o DPO (no aplicables a un clasificador). La innovacion tecnica destacable es la integracion nativa con el motor DSP Psychic y el uso de caracteristicas espectrales especificas del dominio de graves.

## Capacidades

- Clasificacion de audio en cinco categorias de caracter de graves: `indeterminate`, `deep_sub_dominant`, `upper_bass_dominant`, `transient_weighted` y `broad_or_balanced`.
- Extraccion de 19 caracteristicas de audio nativas mediante el extractor C++ de Psychic.
- Integracion con el motor de DSP adaptativo Psychic para ajuste automatico del procesado de graves.
- Entrenamiento multitarea con supervision debil disponible como variante.
- No soporta generacion de texto, codigo, matematicas, vision ni tool calling.
- No dispone de capacidades multilingues ni de modo de razonamiento (no aplica).

## Casos de uso

- Mastering adaptativo: el modelo clasifica el caracter de graves de una pista y el motor Psychic ajusta automaticamente la cadena de procesado (compresion, saturacion, ecualizacion) segun si la pista es `deep_sub_dominant` o `transient_weighted`.
- Sistemas de reproduccion inteligente: en un reproductor o altavoz conectado, el clasificador permite adaptar el refuerzo de graves en tiempo real segun el perfil acustico de cada pista.
- Etiquetado automatico de bibliotecas musicales: clasificacion masiva de catalogos para filtrar o agrupar pistas por caracter de graves, util en servicios de streaming y archivos musicales.
- Herramientas de produccion musical: asistencia a productores que necesitan identificar si una mezcla tiene exceso de subgraves o de medios-graves antes de exportar.
- Investigacion en analisis musical: generacion de etiquetas de referencia para estudios sobre distribucion espectral de graves en generos y epocas.
- Control de calidad en cadenas de broadcast: deteccion automatica de pistas con caracter de graves problematico (`deep_sub_dominant`) para revision manual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al tratarse de un clasificador sobre 19 caracteristicas de audio, el requisito es minimo y probablemente ejecutable en CPU.
- GPU recomendadas: no disponible; no se requiere GPU para el baseline softmax en Python puro.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU o incluso en CPU, aunque no se especifica.
- Opciones de despliegue: integracion via el motor Psychic (repositorio C++/Python); no se documentan servidores de inferencia como vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia conceptual, existirian clasificadores de audio genericos (por ejemplo, modelos de clasificacion de genero o de instrumentos basados en espectrogramas), pero no se aportan datos concretos para comparar parametros, contexto, rendimiento ni licencia.

## Limitaciones y advertencias

- Proyecto en estado inicial: el repositorio fue creado en diciembre de 2026 y la model card indica que los pesos exportados, metricas y helpers de inferencia se anadiran mas adelante; no hay garantia de disponibilidad de artefactos listos para produccion.
- No se documentan sesgos conocidos ni riesgos de alucinacion (no aplica a un clasificador), pero tampoco se aportan metricas de precision, recall o matriz de confusion.
- El modelo depende de las 19 caracteristicas extraidas por el extractor C++ de Psychic; cambios en dicho extractor pueden invalidar los pesos entrenados.
- La licencia MIT permite uso comercial, pero la ausencia de documentacion sobre el dataset FMA y las etiquetas humanas del Bass Listening Lab impide verificar restricciones derivadas de los datos de entrenamiento.
- No se especifican limitaciones de contexto ni de idioma porque no aplican, pero tampoco se detalla el rango de generos musicales o condiciones acusticas cubiertas.
- Para produccion, conviene tratar el modelo como experimental hasta que se publiquen pesos, metricas y pruebas de robustez.

## Enlaces

- Hugging Face: https://huggingface.co/Cryptic-Systems/psychic-bass-character
- Repositorio Psychic: https://github.com/Cryptic-Systems/Psychic
- Directorio de entrenamiento: `tools/model_training/` dentro del repositorio Psychic (archivos `train_baseline.py` y `train_multitask_weak.py`)
- Bass Listening Lab Space: no se proporciona URL directa en la informacion disponible.
