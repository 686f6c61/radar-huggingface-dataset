# guan-wang/EBFM-ClimbMix-520M

## Resumen
EBFM-ClimbMix-477M es un modelo de lenguaje basado en energia (energy-based language model) desarrollado por el autor guan-wang dentro de la familia OpenEBFM (OpenESM). Se trata de un checkpoint de preentrenamiento de 477.519.360 parametros reales (etiquetado como escala de 477M en la configuracion, aunque el ID del repositorio indica 520M) con una arquitectura personalizada de 20 bloques transformer, dimension de embedding de 1280 y 10 cabezas de atencion. El modelo se ha entrenado sobre el conjunto de datos ClimbMix y se exporta en formato compatible con Hugging Face Transformers para tareas de fill-mask.

El modelo aborda la investigacion en modelos de lenguaje guiados por energia, una alternativa al paradigma autoregresivo clasico, y su relevancia radica en ser una implementacion abierta bajo licencia MIT que permite reproducir y experimentar con arquitecturas EBFM en hardware de consumo. Con una longitud de contexto de 2048 tokens y un vocabulario de 32768 tokens gestionado con tiktoken, esta orientado a investigacion y prototipado mas que a produccion directa. La model card indica que se trata solo de un checkpoint de preentrenamiento, sin ajuste posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | OpenEBFM personalizada (d20), energy-based language model con 20 bloques transformer |
| Parametros totales | 477.519.360 (etiqueta de escala 477M; el ID del repo indica 520M) |
| Parametros activos | No procede (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors sin variantes cuantizadas publicadas) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors) con codigo remoto Python |

Otros datos de configuracion: dimension de embedding 1280, 10 cabezas de atencion, vocabulario de 32768 tokens, tamano del repositorio 6.1 GB.

## Arquitectura y entrenamiento
EBFM-ClimbMix-477M emplea una arquitectura personalizada denominada OpenEBFM (variante d20), implementada en codigo remoto (`modeling_ebfm.py` y `configuration_ebfm.py`) en lugar de un transformer estandar de la libreria. Segun la configuracion exportada, consta de 20 bloques transformer, dimension de embedding de 1280 y 10 cabezas de atencion. El modelo pertenece a la familia de modelos de lenguaje basados en energia (EBFM) descritos en el informe tecnico OpenESM, cuyo enfoque es entrenar modelos con funciones de energia en lugar de (o como complemento a) la prediccion autorregresiva clasica. El tokenizador esta serializado en `tokenizer.pkl` y se basa en tiktoken, con una tabla auxiliar `token_bytes.pt` para metricas.

El entrenamiento se realizo en una unica etapa de preentrenamiento sobre el dataset ClimbMix. No se proporciona en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste por instrucciones. Tampoco se detallan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. El checkpoint no incluye ajuste instructivo ni de chat.

## Capacidades
- Rellenado de huecos (fill-mask): la tarea principal declarada (`@model` AutoModelForMaskedLM), permitiendo predecir tokens enmascarados en una secuencia.
- Investigacion en modelado del lenguaje guiado por energia: exponer logits y funciones de energia para experimentos academicos.
- Extraccion de representaciones y puntuaciones de secuencia mediante la API de Transformers con codigo remoto.
- Procesamiento de secuencias de hasta 2048 tokens.
- No se documentan capacidades de generacion autoregresiva libre, chat, tool calling, agentes, vision, audio ni razonamiento multi-paso en la informacion disponible.
- Soporte multilingue: no disponible (los idiomas no estan declarados en el repositorio).

## Casos de uso
- Experimentacion academica con modelos de energia: cargar el checkpoint con `AutoModelForMaskedLM` y `trust_remote_code=True` para evaluar funciones de energia y comparar con transformers densos en tareas de enmascarado.
- Fine-tuning en tareas de fill-mask especificas de dominio: reutilizar el checkpoint preentrenado como punto de partida para clasificacion o prediccion de tokens enmascarados en corpus especializados, aprovechando la licencia MIT.
- Clonado y reproduccion de resultados: validar las metricas de OpenESM sobre ClimbMix comparando las puntuaciones obtenidas con la tabla de bytes de tokens (`token_bytes.pt`).
- Prototipado de pipelines de investigacion: integrar el modelo en cuadernos de analisis de perplexidad con vocabulario de 32768 tokens y contexto de 2048.
- Evaluacion de robustez de arquitecturas personalizadas: servir como referencia para medir costes de inferencia y precision frente a transformers equivalentes en tamano (477M).
- Ensenanza de arquitecturas no estandar: ejemplo pratico de como exportar modelos con `custom_code` a Transformers usando `configuration_ebfm.py` y `modeling_ebfm.py`.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada en precision completa (FP32): aproximadamente 1,9 GB para los 477,5 M de parametros (sin contar los estados de Adam para entrenamiento, que anadirian ~3,8 GB adicionales). El repositorio de 6,1 GB incluye archivos auxiliares y el tokenizador.
- La model card no publica variantes cuantizadas; una conversion manual a FP16/BF16 (unos ~0,95 GB) o a int8/int4 via las herramientas habituales seria necesaria para acelerar la inferencia en GPU de consumo.
- GPU recomendadas: dado el tamano, cabe en cualquier GPU moderna con al menos 4 GB de VRAM, incluidas RTX 3060, RTX 4060, RTX 4070, RTX 4080 y RTX 4090; tambien en A100/H100 con amplio margen.
- Opciones de despliegue: la model card solo documenta la carga via `transformers` con `trust_remote_code=True`. No se mencionan vLLM, llama.cpp, Ollama ni TGI; la compatibilidad con estas herramientas no esta verificada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
No disponible. La informacion proporcionada no incluye benchmarks ni referencias a modelos comparables de la misma categoria (modelos de lenguaje de ~500M con fill-mask y arquitectura EBFM). El informe tecnico OpenESM podria contener comparativas, pero no se ha facilitado su contenido.

## Limitaciones y advertencias
- Es un checkpoint de preentrenamiento, no ajustado para instrucciones ni para conversacion; no debe esperarse comportamiento de asistente.
- Requiere `trust_remote_code=True` para cargar codigo Python remoto, lo que implica ejecutar codigo del autor y supone un riesgo de seguridad si no se revisa `modeling_ebfm.py` y `configuration_ebfm.py`.
- Longitud de contexto limitada a 2048 tokens, suficiente para tareas de enmascarado cortas pero restrictiva para documentos largos.
- No se declara el conjunto de idiomas ni la composicion del dataset ClimbMix, por lo que el comportamiento multilingue y los sesgos son desconocidos.
- Riesgo de alucinacion y sesgos no cuantificado; al ser un modelo de tarea fill-mask, su uso generativo libre no esta validado.
- La discrepancia de nomenclatura entre el ID del repositorio (520M) y la etiqueta de escala de la model card (477M) debe tenerse en cuenta al integrarlo en pipelines.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del dataset ClimbMix y del codigo OpenEBFM, no incluidas en la informacion disponible.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/guan-wang/EBFM-ClimbMix-520M
- Repositorio de codigo OpenEBFM: https://github.com/datamllab/openebfm
- Informe tecnico: https://huggingface.co/papers/2610.33005 (arXiv:2610.33005, "OpenESM: Energy-Steered Models Are Scalable Foundation Learners")
