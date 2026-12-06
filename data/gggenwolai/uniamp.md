# gggenwolai/uniamp

## Resumen

UniAMPv3 es un framework basado en modelos de lenguaje de proteinas (protein language models, pLM) orientado a la prediccion de peptidos antimicrobianos (AMP) y, de forma especifica, a la identificacion de peptidos con actividad frente a especies del genero *Fusarium*. Lo desarrolla el autor identificado como `gggenwolai` y se distribuye a traves de un repositorio de Hugging Face que, mas que un modelo empaquetado para inferencia directa, funciona como un paquete de reproducibilidad cientifica: incluye los conjuntos de datos, las particiones de validacion cruzada predefinidas y los pesos de los backbones preentrenados utilizados para inicializar el modelo.

El nucleo del sistema es ProtT5, sometido a un preentrenamiento adaptativo al dominio (domain-adaptive pretraining) con actualizacion de todos los parametros y, posteriormente, a un ajuste fino supervisado mediante LoRA para la tarea concreta de prediccion de peptidos anti-*Fusarium*. El repositorio incorpora tambien los pesos preentrenados originales de tres backbones (ProtT5, UniRep y ESMC-600M) para facilitar la inicializacion reproducible de los experimentos.

La relevancia del proyecto es aplicada: la resistencia a antifungicos y las perdidas agricolas asociadas a *Fusarium* son problemas importantes, y el cribado computacional de peptidos candidatos permite priorizar experimentos de laboratorio. El repositorio ocupa 33,4 GB, lo que refleja el peso de los backbones incluidos y de los conjuntos de datos, no el de un unico checkpoint ligero. No se han publicado en la informacion disponible las dimensiones exactas del modelo final ni su ventana de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (ProtT5) con preentrenamiento adaptativo al dominio y ajuste fino LoRA; backbones auxiliares UniRep y ESMC-600M |
| Parametros totales | no disponible (el backbone ProtT5 base ronda los 3.000 millones, pero el dato exacto del checkpoint final no se especifica) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica en el sentido convencional; opera sobre secuencias de aminoacidos (20 aminoacidos estandar) |
| Licencia | no disponible (la model card remite a las licencias especificadas en el repositorio; los backbones externos mantienen sus licencias originales) |
| Formato de pesos | `.pth` (ESMC-600M), ficheros de backbone ProtT5 y UniRep en `prott5_pre_models/` y `unirep_pre_models/`; checkpoint final de UniAMPv3 en `checkpoint/` |

## Arquitectura y entrenamiento

El modelo parte de ProtT5, un transformer encoder-decoder preentrenado sobre secuencias de proteinas, y aplica sobre el un preentrenamiento adaptativo al dominio con actualizacion completa de parametros. Sobre esa base se realiza un ajuste fino supervisado con LoRA para la tarea de clasificacion de peptidos anti-*Fusarium*. El repositorio incluye ademas los pesos preentrenados de UniRep y ESMC-600M como backbones de inicializacion, lo que sugiere un diseno experimental comparativo entre representaciones proteicas, aunque la model card indica que el modelo final se basa en ProtT5.

En cuanto a los datos, se proporcionan tres conjuntos con particiones de validacion cruzada de cinco folds: un conjunto general de peptidos antimicrobianos (`data/AMPs/`), un conjunto especifico anti-*Fusarium* (`data/Fusarium_AMPs/`) y una particion mas estricta generada con GraphPart (`data/Fusarium_AMPs_GraphPart/`) en la que las secuencias de folds distintos comparten menos del 40 % de identidad por pares. Esta ultima particion es relevante porque reduce el riesgo de fuga de informacion entre entrenamiento y evaluacion, un problema habitual en tareas de proteinas con familias muy similares. Los ficheros contienen secuencias, etiquetas de clase e informacion de particion, y solo se retienen los 20 aminoacidos estandar. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se emplearon tecnicas de RLHF o DPO (poco probables en este dominio).

## Capacidades

- Prediccion de peptidos antimicrobianos a partir de secuencia de aminoacidos.
- Clasificacion especifica de peptidos con actividad frente a especies de *Fusarium*.
- Representacion de proteinas mediante embeddings derivados de ProtT5, UniRep o ESMC-600M.
- Evaluacion reproducible mediante particiones de validacion cruzada predefinidas (cinco folds).
- Evaluacion con particiones estrictas de baja identidad de secuencia (GraphPart, <40 % de identidad por pares).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- No se documenta capacidad multilingue en el sentido de texto natural; el dominio de entrada son secuencias proteicas.

## Casos de uso

- Cribado computacional de peptidos antifungicos: dado un conjunto de secuencias candidatas, el modelo puntua su probabilidad de actividad antimicrobiana, lo que permite priorizar que peptidos se sintetizan y ensayan in vitro frente a *Fusarium*.
- Descubrimiento de peptidos anti-*Fusarium* en pipelines de biologia computacional: el modelo sirve como filtro previo sobre bibliotecas de secuencias generadas por diseno racional o generativa, reduciendo el coste experimental.
- Investigacion en proteccion vegetal: identificacion de candidatos para el control de enfermedades fungicas en cultivos afectados por *Fusarium*, con la particion GraphPart como referencia para estimar generalizacion a secuencias novedosas.
- Reproduccion de experimentos academicos: los folds predefinidos y los backbones incluidos permiten replicar los resultados del estudio asociado y comparar variantes de backbone (ProtT5, UniRep, ESMC-600M) bajo el mismo protocolo.
- Benchmarking de modelos de lenguaje de proteinas: el repositorio ofrece un marco listo para evaluar pLM en una tarea de clasificacion con control de identidad de secuencia, util para grupos que investigan representaciones proteicas.
- Analisis de familias de peptidos: el uso de particiones con baja identidad permite estudiar si el modelo generaliza mas alla de familias conocidas, informacion critica antes de proponer candidatos terapeuticos o agroquimicos.
- Docencia y formacion en bioinformatica: el paquete de datos, particiones y backbones sirve como material practico para ensenar ajuste fino de pLM en tareas de clasificacion biologica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta. El repositorio pesa 33,4 GB, pero incluye datos y varios backbones, no un unico checkpoint de inferencia.
- El backbone ProtT5 es un modelo de aproximadamente 3.000 millones de parametros; su inferencia en precision completa requiere del orden de decenas de GB de VRAM, aunque el dato exacto del checkpoint final no se especifica.
- GPU recomendadas: para ProtT5 a precision completa se requieren GPU de datacenter (A100, H100 o similares). Con cuantizacion o precision reducida podria ejecutarse en GPU de consumo con suficiente VRAM, pero no se documentan configuraciones probadas.
- Cabe en GPU de consumo: no confirmado en la informacion disponible.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI. El repositorio esta orientado a uso via scripts de Python del codigo fuente, que se publicara en GitHub tras la aceptacion del manuscrito.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| UniAMPv3 | ProtT5 adaptado + LoRA | no disponible | no disponible | Prediccion de AMP y peptidos anti-*Fusarium* | no disponible | Pesos y datos en Hugging Face; codigo pendiente |
| ProtT5 (backbone base) | Transformer encoder-decoder | ~3.000 M | no disponible | Representacion general de proteinas | licencia original de ProtT5 | Publico |
| ESMC-600M (backbone incluido) | Transformer de proteinas | ~600 M | no disponible | Embeddings de proteinas | licencia original de ESMC | Publico |
| UniRep (backbone incluido) | Modelo de proteinas tipo mLSTM | no disponible | no disponible | Embeddings de proteinas | licencia original de UniRep | Publico |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no es un paquete de inferencia listo para usar: incluye datos, particiones y backbones, y el codigo de entrenamiento e inferencia solo se publicara tras la aceptacion del manuscrito asociado.
- La licencia del checkpoint y de los datos procesados no esta explicitada de forma concreta en la informacion disponible; la model card remite a las licencias del repositorio, por lo que es imprescindible verificarlas antes de cualquier uso comercial.
- Los backbones ProtT5, UniRep y ESMC-600M conservan las licencias y terminos de sus desarrolladores originales, que pueden imponer restricciones adicionales.
- No se documentan sesgos conocidos, pero al ser un modelo entrenado sobre datos de peptidos antimicrobianos, su dominio de aplicacion es estrecho y no debe extrapolarse a otras tareas de proteinas sin validacion.
- Riesgo de alucinacion en sentido biologico: las predicciones son probabilidades computacionales y requieren validacion experimental; un falso positivo puede llevar a sintetizar peptidos inactivos o, peor, a descartar candidatos validos.
- No se especifican la longitud de contexto ni el rango de longitudes de secuencia soportado, lo que limita el uso con proteinas largas.
- El modelo esta especializado en *Fusarium*; su aplicacion a otros patogenos requiere reentrenamiento o validacion especifica.
- La particion GraphPart (<40 % de identidad) es la referencia mas fiable para estimar generalizacion; usar los folds estandar puede sobreestimar el rendimiento.
- No hay informacion sobre cuantizacion ni sobre despliegue en produccion, por lo que el coste de inferencia a escala es incierto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gggenwolai/uniamp
- Codigo fuente (pendiente de publicacion): https://github.com/quietbamboo/uniamp
