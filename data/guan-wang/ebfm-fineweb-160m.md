# guan-wang/EBFM-FineWeb-160M

## Resumen

EBFM-FineWeb-160M es un modelo de lenguaje basado en energia (energy-based language model) de la familia OpenEBFM, desarrollado por el autor de Hugging Face guan-wang (Guanchu Wang, vinculado al repositorio datamllab/openebfm). Se trata de un checkpoint de preentrenamiento de escala 135M etiquetado como variante d12, entrenado sobre el corpus FineWeb y exportado en formato compatible con Hugging Face Transformers mediante codigo remoto propio.

El modelo resuelve la tarea de fill-mask (prediccion de tokens enmascarados) con una arquitectura personalizada que no sigue el diseno estandar de transformers causales: emplea una implementacion propia de 12 bloques con dimension de embedding de 768, 6 cabezas de atencion, longitud de contexto de 2048 y un vocabulario de 32.768 tokens. Su relevancia radica en ser un punto de referencia abierto y pequeno para investigar modelos de energia aplicados al lenguaje, con pesos en safetensors y licencia MIT.

El identificador del repositorio (160M) no coincide con la etiqueta de escala de la configuracion (135M) ni con los 135.390.720 parametros que reportan los metadatos del Hub; la model card aclara que la escala es solo la etiqueta de configuracion. No se declaran idiomas soportados en los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Implementacion personalizada OpenEBFM (variante d12), con codigo remoto; pipeline fill-mask |
| Parametros totales | 135.390.720 (metadatos del Hub); etiqueta de escala: 135M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`); requiere `modeling_ebfm.py` y `configuration_ebfm.py` |

Detalles adicionales de configuracion: 12 bloques transformer, dimension de embedding 768, 6 cabezas de atencion, tamano de vocabulario 32.768 y tokenizador serializado en `tokenizer.pkl` (compatible con la carga automatica via `tokenizer_config.json`). El repositorio ocupa 1,8 GB.

## Arquitectura y entrenamiento

La arquitectura es una implementacion propia denominada OpenEBFM (energy-based language model), con 12 bloques, dimension de embedding de 768 y 6 cabezas de atencion. El modelo se expone a traves de `AutoModelForMaskedLM`, por lo que su interfaz de inferencia es la de un modelo de lenguaje enmascarado, no la de un modelo causal generativo. El codigo de modelado y configuracion se distribuye en el propio repositorio (`modeling_ebfm.py`, `configuration_ebfm.py`) y exige `trust_remote_code=True` para su carga.

El entrenamiento se realizo en una unica etapa de preentrenamiento sobre el corpus FineWeb. La model card no detalla el numero de tokens, la composicion del dataset, tecnicas de ajuste (RLHF, DPO u otras) ni innovaciones especificas del mecanismo de energia. El informe tecnico asociado, titulado "OpenESM: Energy-Steered Models Are Scalable Foundation Learners" (arXiv:2610.33005), es la referencia para los detalles de metodo.

## Capacidades

- Rellenado de mascaras (fill-mask): prediccion de tokens enmascarados en secuencias de hasta 2048 tokens.
- Modelado de lenguaje basado en energia: la puntuacion de secuencias se realiza mediante el criterio propio de la familia OpenEBFM.
- Inferencia en CPU o GPU via Transformers con `trust_remote_code=True`; el ejemplo de la model card usa `AutoModelForMaskedLM`.
- Tokenizacion mediante el tokenizador serializado del repositorio (`tokenizer.pkl` + `tokenizer_config.json`), con vocabulario de 32.768 tokens.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Investigacion en modelos de energia: el checkpoint sirve como base de 135M parametros para reproducir o extender experimentos de la familia OpenEBFM con coste de computo bajo, dado que el codigo de arquitectura es abierto y la licencia MIT.
- Evaluacion de pipelines fill-mask en Hugging Face: permite probar el ecosistema de `AutoModelForMaskedLM` con arquitecturas personalizadas y codigo remoto, util para desarrolladores que integran modelos no estandar.
- Prototipado de modelos de lenguaje enmascarado en entornos academicos: con 2048 tokens de contexto y 12 bloques, es adecuado para experimentos de ablacion y estudios comparativos frente a modelos enmascarados clasicos de tamano similar.
- Extraccion de representaciones para tareas downstream: el modelo produce logits de fill-mask, lo que permite construir clasificadores o sondas sobre sus estados ocultos para tareas de NLP de laboratorio.
- Validacion de mecanismos de puntuacion por energia: util para comparar la funcion de energia de OpenEBFM frente a probabilidades softmax de transformers causales en corpus de dominio especifico, como subconjuntos de FineWeb.
- Docencia y formacion tecnica: el ejemplo minimo de carga en la model card (4 lineas de codigo mas dependencias) lo hace adecuado para demostrar arquitecturas personalizadas en Transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 0,54 GB solo de pesos (135,4 M de parametros), con sobrecoste de activaciones segun la longitud de secuencia. En fp16/bf16, alrededor de 0,27 GB de pesos.
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano, cualquier GPU con 1-2 GB de memoria libre es suficiente para el modelo en precision reducida.
- Consumer GPU: cabe en GPUs de escritorio y portatiles con 2 GB o mas de VRAM; tambien es viable en CPU segun el ejemplo de la model card (`device = "cuda" if torch.cuda.is_available() else "cpu"`).
- Opciones de despliegue: la model card muestra unicamente Transformers (`AutoModelForMaskedLM`, `AutoTokenizer`) con `trust_remote_code=True`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI, algo esperable con una arquitectura personalizada y `tokenizer.pkl`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pipeline | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EBFM-FineWeb-160M (este) | 135,4 M | 2048 | fill-mask (arquitectura propia) | MIT | Hub de Hugging Face, codigo remoto |
| Modelos fill-mask clasicos de ~110-135M (p. ej. bert-base) | ~110 M | 512 | fill-mask | distinta por modelo | Hub de Hugging Face |
| Inferencia causal de ~135M (p. ej. familias de 0,1B-0,15B) | ~135 M | variable | text-generation | variable | Hub de Hugging Face |

La informacion proporcionada no incluye resultados de rendimiento ni modelos comparables explicitos; la tabla refleja solo categorias de referencia por tamano y tarea, no una comparacion de metricas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al entrenarse sobre FineWeb, cabe esperar los sesgos tipicos del corpus web, pero no se documentan.
- Riesgo de alucinacion: es un modelo de fill-mask de preentrenamiento, no un asistente instruido, por lo que no debe esperarse fiabilidad en generacion abierta.
- Limitaciones de contexto e idioma: contexto maximo de 2048 tokens; no se declaran idiomas soportados, por lo que no hay garantia de cobertura multilingue.
- Restricciones de licencia: MIT, con permisos amplios para uso comercial; sin embargo, el uso requiere cargar codigo remoto del repositorio (`trust_remote_code=True`), lo que implica revisar `modeling_ebfm.py` y `configuration_ebfm.py` antes de ejecutarlo en produccion.
- Caveats de produccion: la arquitectura no es estandar, por lo que herramientas como vLLM o llama.cpp pueden no soportarla; el tokenizador no usa los formatos habituales del ecosistema (es `tokenizer.pkl`) y el codigo remoto introduce dependencias de mantenimiento.
- Discrepancias de nomenclatura: el ID del repositorio indica 160M, la model card titula el modelo "EBFM-FineWeb-135M" y los metadatos del Hub reportan 135.390.720 parametros; conviene verificar la variante antes de integrarlo.
- Metadatos incompletos: sin datos de cuantizacion, benchmarks ni latencia; no recomendable para decisiones de despliegue sin evaluacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/guan-wang/EBFM-FineWeb-160M
- Model card de la variante 135M (referida en el README): https://huggingface.co/guan-wang/EBFM-FineWeb-135M
- Repositorio OpenEBFM: https://github.com/datamllab/openebfm
- Informe tecnico: https://huggingface.co/papers/2610.33005
- arXiv: https://arxiv.org/abs/2610.33005
