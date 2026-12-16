# kevinclcheng/m31-ehr-forecasting

## Resumen

`m31-ehr-forecasting` es un modelo de prediccion clinica sobre historiales electronicos de salud (EHR) sinteticos generados con Synthea, publicado por el usuario de Hugging Face `kevinclcheng`. Su tarea es multi-etiqueta: dado el historial de un paciente truncado en una fecha ancla, predice cuales de 40 condiciones clinicas se diagnosticaran por primera vez en los cinco anos siguientes. No es un modelo de lenguaje generalista, sino un transformer decoder-only de escala muy reducida (1,06 millones de parametros) entrenado especificamente para forecasting de eventos clinicos.

El modelo sigue el diseno de nanoGPT: 4 bloques pre-LayerNorm, 4 cabezas de atencion, ancho 128 y contexto de 1.024 tokens sobre una secuencia de eventos EHR tokenizados con un vocabulario de 915 tokens. Se preentrena con objetivo de prediccion del siguiente evento y despues se ajusta con una cabeza sigmoide de 40 salidas sobre el token `[ANCHOR]`. La version principal es un ensemble de tres semillas de fine-tuning cuyas probabilidades se promedian.

Su relevancia es metodologica mas que de producto: sirve como referencia reproducible y ligera para experimentos de forecasting clinico sobre datos sinteticos, con resultados de validacion documentados (macro AUROC 0,762 y mAP 0,238) y una ablacion explicita sobre fuga de informacion (el ano del ancla y las variables genomicas). El repo ocupa 0,2 GB e incluye todos los checkpoints del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo nanoGPT (4 bloques pre-LayerNorm, 4 cabezas, ancho 128) |
| Parametros totales | 1,06 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (checkpoints en PyTorch `torch.save`, sin versiones GGUF ni cuantizadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje natural; opera sobre tokens de eventos EHR) |
| Licencia | no disponible |
| Formato de pesos | Checkpoints PyTorch (`.pt`, dict serializado con `torch.save`: `config`, `state_dict`, `epoch`, `dev_loss`, y en fine-tuning `vocab`, `codes`, `args`) |

## Arquitectura y entrenamiento

El modelo es un decoder-only transformer de 4 bloques con pre-LayerNorm, 4 cabezas de atencion, dimension de modelo 128 y dropout 0,2, con una ventana de 1.024 tokens. El vocabulario tiene 915 tokens, que codifican eventos del historial clinico y puntos de corte por deciles de analiticas de laboratorio. El preentrenamiento usa un objetivo de prediccion del siguiente evento sobre las lineas temporales de los pacientes de entrenamiento.

El ajuste fino anade una cabeza sigmoide de 40 salidas aplicada sobre el token `[ANCHOR]`, de modo que la salida son 40 probabilidades independientes (una por condicion objetivo). Durante el fine-tuning se anaden anclas adicionales situadas entre 1 y 3 anos antes del ancla oficial de cada paciente de entrenamiento (`_multianchor`). El ano calendario del ancla se excluye de la entrada en la version principal (`_noyear`); segun la model card, el ano codifica principalmente supervivencia en estos datos y se conserva solo como ablacion de fuga de informacion. Las condiciones ya diagnosticadas antes del ancla se fijan a probabilidad 0.

Los datos son pacientes sinteticos de Synthea procedentes de la release del take-home de M31: 2.512 pacientes para ajuste, 279 para early stopping y 365 para validacion (solo scoring). El modelo principal es la media de las probabilidades predichas por tres semillas de fine-tuning (`s0`, `s1`, `s2`). El repositorio incluye ademas checkpoints de preentrenamiento para tres semillas y variantes con opciones como `_map` (early stopping por mAP), `_genomics` (tokens de portador patogenico por gen), `_blr` (escalado del learning rate), `_frz` (congelado de bloques), `_lm` (perdida auxiliar de siguiente evento) y `_allpairs`.

## Capacidades

- Prediccion multi-etiqueta de 40 condiciones clinicas a cinco anos vista a partir de un historial EHR truncado en una fecha ancla.
- Modelado de secuencias de eventos clinicos con contexto de hasta 1.024 tokens.
- Preentrenamiento autoregresivo de siguiente evento, reutilizable como inicializacion para tareas derivadas sobre el mismo vocabulario.
- Ensemble por promedio de probabilidades entre semillas de fine-tuning.
- Fijado determinista a probabilidad 0 de las condiciones ya diagnosticadas antes del ancla.
- No soporta generacion de texto libre, tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- No hay soporte multilingue en el sentido habitual: el modelo opera sobre tokens de eventos EHR, no sobre lenguaje natural.

## Casos de uso

- Investigacion reproducible en forecasting clinico: el modelo y todos sus checkpoints permiten replicar las ablaciones del informe tecnico (preentrenamiento frente a entrenamiento desde cero, anclas multiples, ano del ancla, genomica) sobre datos sinteticos de Synthea.
- Prototipado de sistemas de estratificacion de riesgo: integrado en un pipeline que tokenice el historial de un paciente hasta una fecha de corte, devuelve 40 probabilidades por condicion que pueden ordenarse para priorizar seguimiento.
- Evaluacion de fuga de informacion en modelos clinicos: las variantes `_noyear` frente a las que incluyen el ano, y `_genomics` frente a las que no, sirven como caso de estudio de como variables aparentemente predictivas codifican atajos.
- Baseline ligero para comparar arquitecturas: con 1,06 M de parametros y 0,2 GB de repo, es un punto de partida barato para contrastar transformers mas grandes o modelos tabulares en la misma tarea.
- Docencia y formacion en ML aplicado a salud: el codigo `ehrfc` y los checkpoints permiten mostrar de extremo a extremo tokenizacion de EHR, preentrenamiento autoregresivo y fine-tuning multi-etiqueta con conjuntos de datos sinteticos sin problemas de privacidad.
- Seleccion de arquitectura en entornos con restricciones de computo: al caber en CPU y en cualquier GPU consumer, permite iterar rapidamente sobre disenos de vocabulario, anclas y funciones de perdida antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados de validacion (365 pacientes) reportados en la model card, todos sin usar el ano del ancla:

| Modelo | Checkpoints | Macro AUROC | mAP |
|---|---|---|---|
| Desde cero, solo anclas oficiales (1 semilla) | `finetune_scratch_noyear_s0` | 0,741 | 0,180 |
| Preentrenado, solo anclas oficiales (1 semilla) | `finetune_pretrained_noyear_s0` | 0,761 | 0,208 |
| Preentrenado, solo anclas oficiales (3 semillas) | `finetune_pretrained_noyear_s{0,1,2}` | 0,767 | 0,219 |
| Preentrenado + anclas extra (3 semillas) | `finetune_pretrained_noyear_multianchor_s{0,1,2}` | 0,762 | 0,238 |

La model card indica ademas que, al reincorporar el ano del ancla, el ensemble con anclas extra (`finetune_pretrained_multianchor_s{0,1,2}`) alcanza mAP 0,251, pero ese resultado se conserva solo como ablacion de fuga. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) porque el modelo no es de proposito general.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa; con 1,06 M de parametros los pesos ocupan unos pocos megabytes y el cuello de botella es el contexto de 1.024 tokens y el tamano del lote.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU sin problema. Cualquier GPU consumer (por ejemplo GTX 1650, RTX 3060, RTX 4090) es sobrada.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: no hay soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje con pesos en safetensors o GGUF. La carga se hace con `torch.load(..., weights_only=False)` y la clase `GPT` del paquete `ehrfc` del repositorio de GitHub.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han identificado modelos comparables en la informacion disponible. Se trata de un modelo de investigacion de escala muy reducida y tarea especifica (forecasting multi-etiqueta sobre EHR sinteticos de Synthea), sin alternativas equivalentes documentadas en la model card ni en los metadatos de Hugging Face.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `kevinclcheng/m31-ehr-forecasting` | 1,06 M | 1.024 tokens | Forecasting multi-etiqueta de 40 condiciones EHR | no disponible | Hugging Face + GitHub |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado exclusivamente con pacientes sinteticos de Synthea: el rendimiento en datos clinicos reales no esta caracterizado y no debe asumirse transferencia.
- La model card documenta fuga de informacion en la release de test: las variables genomicas filtran el ictus, por lo que los modelos `_genomics` no se usan en la entrega. El ano del ancla tambien actua como atajo (codifica supervivencia) y se excluye de la version principal.
- Riesgo de alucinacion en el sentido de predicciones sobreconfiadas: la salida son probabilidades por condicion y el mAP de 0,238 indica una precision media-baja; no debe usarse como criterio clinico.
- Restricciones de licencia: la licencia no esta declarada en la informacion disponible, por lo que no puede asumirse uso comercial.
- Los checkpoints son pickles de PyTorch y requieren `weights_only=False` al cargar; solo deben cargarse desde fuentes de confianza.
- La carga depende del paquete `ehrfc` del repositorio de GitHub, no de una libreria estandar de Hugging Face; sin ese codigo los checkpoints no son directamente utilizables.
- El contexto maximo de 1.024 tokens limita la longitud de los historiales procesables; historiales mas largos deben truncarse o resumirse.
- El modelo no incorpora el ano calendario en la version principal, de modo que no distingue tendencias temporales ni cambios en practicas clinicas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kevinclcheng/m31-ehr-forecasting
- Repositorio de codigo y preparacion de datos: https://github.com/kevin-apl/m31-ehr-forecasting
