# atomgptlab/charbench_checkpoints

## Resumen

Charbench checkpoints es un repositorio de adaptadores LoRA publicados por atomgptlab que recoge los 528 modelos ajustados finamente empleados en el artículo *Language models infer atomic structures from multimodal characterization data* (Campbell, Ajith, Waje, Lee y Choudhary, 2026). No es un modelo unico, sino una coleccion de checkpoints resultantes del entrenamiento supervisado con PEFT sobre familias de modelos base como Qwen3, Gemma-3, Llama y Mistral, orientada a la prediccion de estructuras cristalinas a partir de datos experimentales de caracterizacion.

El problema que resuelve es la inversion de datos de caracterizacion de materiales (espectroscopias y difraccion) hacia estructuras atomicas: dada una senal experimental —RMN de estado solido, infrarrojo, Raman, dispersion inelastica de neutrones, UV-Vis, densidad electronica, difraccion de rayos X o STEM—, los adaptadores permiten que un LLM o VLM infiera la formula quimica y el grupo espacial del material. Es relevante porque estandariza una evaluacion reproducible (CharacterizationBench) sobre 8 modalidades y 4 variantes de prompt, con resultados de test generados por parada temprana.

Los adaptadores cubren desde modelos de 270M parametros hasta 14B, en dos experimentos: uno centrado en Qwen3 (0,6B-14B) y Gemma-3 (270M-12B) con 288 ejecuciones, y otro sobre familias Qwen3, Llama y Mistral con 240 ejecuciones. El repositorio pesa 86,4 GB en total y cada carpeta contiene un `adapter_config.json` y un `adapter_model.safetensors`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (PEFT) sobre LLM y VLM transformers (Qwen3, Gemma-3, Llama, Mistral) |
| Parametros totales | No aplica al adaptador; depende del modelo base (270M a 14B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base) |
| Tipos de cuantizacion | No especificados en la model card; los modelos base incluyen variantes bnb-4bit (p. ej. `Qwen3-4B-unsloth-bnb-4bit`) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 para los adaptadores; cada modelo base conserva su propia licencia |
| Formato de pesos | `adapter_model.safetensors` + `adapter_config.json` (formato PEFT/LoRA) |

## Arquitectura y entrenamiento

Cada checkpoint es un adaptador LoRA entrenado mediante PEFT sobre un modelo base de lenguaje o vision-lenguaje. La model card documenta el agrupamiento en dos experimentos: `experiment_one/` con 288 ejecuciones sobre Qwen3 (0,6B a 14B) y Gemma-3 (270M a 12B); y `experiment_two/` con 240 ejecuciones sobre Qwen3, Llama y Mistral, distinguiendo tres configuraciones: `llm_text` (LLM con entrada experimental en texto), `vlm_text` (VLM con entrada en texto) y `vlm_image` (VLM con la senal experimental como imagen).

Las variantes de prompt son cuatro (`formula`, `formula_spg`, `formula_signal`, `formula_signal_spg`) y los datasets ocho (`nqr`, `ir`, `raman`, `ins`, `uvvis`, `edos`, `xrd`, `stem`). El adaptador almacenado corresponde al checkpoint seleccionado por parada temprana que produjo los resultados de test del articulo. No se detalla en la model card el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; los datos y el codigo estan referenciados en el GitHub y el dataset enlazados.

## Capacidades

- Inferencia de estructuras cristalinas a partir de senales de caracterizacion: formula quimica y grupo espacial.
- Procesamiento de ocho modalidades experimentales: NQR, IR, Raman, INS, UV-Vis, EDOS, XRD y STEM.
- Modo texto multimodal: acepta la senal experimental como texto (`llm_text`, `vlm_text`) o como imagen (`vlm_image`).
- Modelos base cubiertos de 270M a 14B parametros.
- Compatible con PEFT para cargar adaptadores sobre el modelo base nombrado en `base_model_name_or_path`.
- Soporte de tool calling y agentes: no disponible / no documentado.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Identificacion de fases cristalinas en flujos de caracterizacion: dado un patron XRD o una senal Raman, el adaptador entrenado con el prompt `formula_signal_spg` predice formula y grupo espacial, integrandose en pipelines de analisis de materiales.
- Analisis automatizado de espectroscopias vibracionales (IR, Raman) en laboratorio: se emplea un adaptador por dataset y prompt para clasificar muestras sin intervencion manual del quimico.
- Clasificacion de datos de microscopia electronica (EDOS y STEM): los adaptadores sobre VLM en modo `vlm_image` procesan la senal directamente como imagen.
- Reproduccion de resultados de investigacion: cargar el adaptador por carpeta exacta reproduce el checkpoint de parada temprana que genero las cifras del articulo, lo que permite auditar y comparar variantes.
- Exploracion academica de escalado de modelos: comparar el mismo dataset y prompt entre Qwen3-0.6B, 4B, 14B o Gemma-3-270M vs 12B evalua el efecto del tamano del modelo base en la inversion de estructuras.
- Descubrimiento de materiales en entornos de I+D: usar el adaptador como modulo de extraccion de candidatos antes de validacion con simulacion DFT o sintesis experimental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los adaptadores almacenados son los que produjeron los resultados de test del articulo, pero las cifras numericas no se recogen en el texto proporcionado; estan en el repositorio GitHub enlazado.

## Requisitos de hardware

- No disponible para el adaptador en si, que es pequeno; los requisitos dependen del modelo base (desde 270M hasta 14B parametros).
- Modelos base de hasta ~4B caben en GPUs de consumo como RTX 4090 o RTX 3090, especialmente con cuantizacion de 4 bits (como la variante `unsloth-bnb-4bit`).
- Modelos base de 12B-14B requieren A100 40/80GB o H100 para inferencia en precision completa; con cuantizacion pueden caber en GPUs de 24-32GB.
- Despliegue: compatible con `peft` + `transformers`; no se documentan configuraciones especificas para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Charbench checkpoints (este) | Conjunto de 528 adaptadores LoRA sobre LLM/VLM | 270M-14B (base) | No disponible | Apache 2.0 (adaptadores) | Hugging Face, 86,4 GB |
| Qwen3 (base) | LLM | 0,6B-14B | No disponible | Propia del modelo base | Hugging Face |
| Gemma-3 (base) | LLM/VLM | 270M-12B | No disponible | Propia del modelo base | Hugging Face |
| Materia-especificos (no disponibles) | Modelos de prediccion estructural (p. ej. GNN/contrastivos) | No disponible | No disponible | No disponible | No disponible |

No se han encontrado en la informacion disponible comparativas numericas con modelos de la misma tarea; los modelos base Qwen3, Gemma-3, Llama y Mistral son el punto de partida sobre el que se aplican los adaptadores.

## Limitaciones y advertencias

- La coleccion no es un modelo unico sino 528 adaptadores; es necesario seleccionar la carpeta exacta (experimento, base, prompt y dataset) para obtener el comportamiento documentado.
- Las licencias de los modelos base (Qwen3, Gemma-3, Llama, Mistral) se aplican adicionalmente a los adaptadores cuando se combinan; comprobar los terminos comerciales de cada base antes de desplegar.
- Riesgo de alucinacion en la prediccion de formula y grupo espacial: se trata de un dominio de alta precision donde una salida incorrecta del LLM puede producir una estructura invalida; en produccion se recomienda validacion con simulacion fisica.
- El dominio es especifico de ciencia de materiales; fuera de las 8 modalidades y 4 prompts entrenados el rendimiento no esta garantizado.
- Idiomas soportados no disponibles; el entrenamiento documentado se centra en tareas de caracterizacion, sin evaluacion multilingue.
- Contexto maximo no disponible y condicionado por la arquitectura del modelo base elegido.
- La model card no detalla sesgos, numero de tokens de entrenamiento ni composicion del dataset; revisar el articulo y el repositorio de datos para esas cifras.

## Enlaces

- Hugging Face: <https://huggingface.co/atomgptlab/charbench_checkpoints>
- Codigo y resultados (GitHub): <https://github.com/atomgptlab/charbench>
- Dataset (Hugging Face): <https://huggingface.co/datasets/knc6/characterizationbench>
- Articulo de referencia: *Language models infer atomic structures from multimodal characterization data* (C. R. Campbell, A. Ajith, A. Waje, J. Lee, K. Choudhary, 2026); enlace directo no disponible en la informacion proporcionada.
