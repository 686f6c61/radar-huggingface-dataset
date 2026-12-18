# jekunz/Qwen3-4B-sv-Base-CPT

## Resumen

Qwen3-4B-sv-Base-CPT es una variante de Qwen3-4B-Base adaptada al sueco mediante preentrenamiento continuado (CPT). Lo publica el usuario jekunz como parte de un estudio comparativo sobre como recuperar la capacidad de seguir instrucciones despues del CPT, comparando tres enfoques: residuos de instruccion, ajuste fino con datos de instrucciones traducidos automaticamente y CPT sobre el modelo ya instruido.

El modelo parte de Qwen/Qwen3-4B-Base (4.022.468.096 parametros) y se entrena sobre 3 millones de contextos de texto en sueco extraidos de FineWeb2. La relevancia principal es metodologica: sirve como linea base ("Base+CPT") en el estudio de residuos de instruccion y permite evaluar cuanto se degrada la capacidad instruccional al especializar un modelo base en un idioma de recursos medios como el sueco.

La ficha se limita a los datos publicados en el Hub; no hay informacion sobre benchmarks, arquitectura interna detallada ni resultados de evaluacion en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3; detalles internos no disponibles) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | sueco (sv) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen3-4B-Base, un transformer denso de 4.022 millones de parametros. El autor no detalla en la model card capas, dimensiones, atencion ni funcion de activacion, por lo que esos datos figuran como no disponibles.

El entrenamiento consiste en preentrenamiento continuado (CPT) sobre 3 millones de contextos de texto en sueco procedentes del dataset HuggingFaceFW/fineweb-2. No se especifica el numero total de tokens, la composicion del dataset, la mezcla con datos originales ni si hubo etapas posteriores de RLHF o DPO. La configuracion "Base+CPT" forma parte de un estudio comparativo sobre recuperacion de la capacidad de seguir instrucciones tras el CPT; el autor menciona tres estrategias evaluadas (residuos de instruccion, ajuste fino con instrucciones traducidas automaticamente y CPT del modelo instruido).

## Capacidades

- Generacion de texto en sueco, heredada del modelo base Qwen3-4B-Base y reforzada con el CPT.
- Capacidad conversacional declarada en las etiquetas del Hub (text-generation, conversational), aunque al tratarse de una variante "Base+CPT" la adherencia a instrucciones puede haberse degradado respecto al modelo original.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: limitadas al sueco segun la etiqueta de idioma; no se documenta cobertura de otros idiomas.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Generacion de texto en sueco: el modelo puede producir continuaciones de texto en sueco gracias al CPT sobre 3 millones de contextos de FineWeb2, util para tareas de redaccion o completado en ese idioma.
- Linea base en investigacion sobre CPT: sirve como referencia "Base+CPT" para medir la perdida de adherencia a instrucciones frente a las otras estrategias del estudio (residuos de instruccion, ajuste fino con instrucciones traducidas).
- Evaluacion de especializacion linguistica: permite comparar el rendimiento en sueco del modelo CPT frente al Qwen3-4B-Base original en tareas de modelado de lenguaje.
- Ajuste fino posterior: al ser un modelo base con licencia Apache 2.0, puede usarse como punto de partida para SFT o DPO en sueco en dominios concretos.
- Experimentos academicos de recuperacion de instrucciones: el autor lo publica dentro de una coleccion ("Instruction Residuals collection") destinada a reproducir y comparar metodos.
- Despliegue experimental con text-generation-inference: las etiquetas indican compatibilidad con TGI y endpoints, lo que facilita pruebas de inferencia en infraestructura estandar.
- Generacion de datos sinteticos en sueco para entrenamiento de otros modelos o para aumento de datasets.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; por el tamano de 4.022 millones de parametros, en fp16 rondaria los 8 GB de pesos, aunque no hay cifras oficiales.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no documentada.
- Opciones de despliegue: text-generation-inference (TGI) segun las etiquetas del Hub; no se documentan llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma principal | Licencia | Notas |
|---|---|---|---|---|---|
| jekunz/Qwen3-4B-sv-Base-CPT | 4.022.468.096 | no disponible | sueco | Apache 2.0 | Base+CPT sobre FineWeb2 sueco |
| Qwen/Qwen3-4B-Base | 4.022.468.096 (segun modelo base) | no disponible | multilingue | Apache 2.0 | Modelo original sin CPT en sueco |
| Otras variantes de la coleccion Instruction Residuals | no disponible | no disponible | sueco | Apache 2.0 (segun coleccion) | Estrategias alternativas del mismo estudio |

No se dispone de datos de rendimiento para comparar numericamente con alternativas.

## Limitaciones y advertencias

- Sesgos: no documentados; al entrenarse sobre FineWeb2 en sueco, puede heredar sesgos del corpus web.
- Riesgo de alucinacion: no evaluado en la model card.
- Limitaciones de contexto e idioma: solo se declara sueco; la longitud de contexto no se especifica.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero no se aportan garantias ni evaluaciones de seguridad.
- Caveat para produccion: al ser una variante "Base+CPT" de un estudio metodologico, la adherencia a instrucciones puede ser inferior a la del modelo original; no se recomienda su uso directo en produccion sin evaluacion previa.
- No hay informacion sobre cuantizaciones, requisitos de hardware ni benchmarks; el repositorio ocupa 24,1 GB y no registra descargas ni likes en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jekunz/Qwen3-4B-sv-Base-CPT
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Dataset FineWeb2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Coleccion Instruction Residuals: https://huggingface.co/collections/jekunz/instruction-residuals-69eb2d44e03a017140b1cecf
