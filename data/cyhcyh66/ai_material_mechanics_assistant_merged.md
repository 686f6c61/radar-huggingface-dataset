# CYHcyh66/AI_Material_mechanics_assistant_merged

## Resumen

AI Material Mechanics Assistant (Merged) es un ajuste fino por instrucciones del modelo Qwen2.5-7B, desarrollado por Yanghao Chen (CYHcyh66), especializado en mecanica de materiales y mecanica de ingenieria introductoria en chino. El modelo parte de la familia Qwen2.5-7B y se adapta mediante LoRA (con Unsloth 2025.3.19 y Transformers 4.50.3) sobre un conjunto de datos publico de 774 ejemplos que cubren pandeo, analisis de tensiones, flexion de vigas, torsion, metodos energeticos y calculos de miembros compuestos.

La relevancia del proyecto es acotada pero concreta: ofrece un asistente capaz de explicar como las hipotesis mecanicas (por ejemplo, las restricciones en los extremos de una barra) determinan la eleccion de una formula y su interpretacion. El repositorio contiene pesos completos en BF16 (no solo el adaptador LoRA), tokenizer y configuracion para Hugging Face Transformers, con un tamano de repositorio de 15,2 GB.

Se trata de un modelo de nicho, orientado a docencia y resolucion de problemas de mecanica de materiales en chino, sin resultados de evaluacion cuantitativa publicados ni comparativa reproducible frente al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`Qwen2ForCausalLM`), 28 capas |
| Parametros totales | no disponible (el recuento de parametros del repositorio no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la configuracion exportada incluye un ajuste de contexto, pero la model card advierte que no debe interpretarse como rendimiento validado en contexto largo) |
| Tipos de cuantizacion | no disponible (los pesos publicados estan en BF16; no se documentan variantes cuantizadas) |
| Idiomas soportados | chino (zh) |
| Licencia | no disponible |
| Formato de pesos | safetensors (cuatro shards, indice, configuracion y ficheros de tokenizer) |

## Arquitectura y entrenamiento

El modelo utiliza la arquitectura `Qwen2ForCausalLM` de la familia Qwen2.5-7B, con 28 capas de transformer y pesos almacenados en precision BF16. La adaptacion se realizo mediante ajuste fino por instrucciones con LoRA, tecnica en la que se entrenan matrices de bajo rango mientras los pesos base permanecen congelados. El repositorio exporta los pesos fusionados completos, no un adaptador aislado.

El conjunto de datos asociado, `CYHcyh66/Material-mechanics-merge`, contiene 774 registros publicos con los campos `instruction`, `input` y `output`, orientados a explicaciones de tension, deformacion, resistencia, rigidez, interpretacion de formulas, calculos de carga axial, torsion, flexion de vigas, tensiones principales, relaciones constitutivas, pandeo, metodos energeticos y miembros compuestos. La model card no documenta la seleccion exacta de ejemplos usados en el entrenamiento, la particion interna de entrenamiento y validacion, los hiperparametros, el hardware ni el tiempo de computo. Tampoco se especifica la revision exacta del modelo base upstream.

## Capacidades

- Generacion de texto en chino orientada a mecanica de materiales y mecanica de ingenieria introductoria.
- Explicacion de conceptos: tension, deformacion, resistencia, rigidez y validez de hipotesis mecanicas.
- Interpretacion de formulas y resolucion de calculos guiados para carga axial, torsion y flexion de vigas.
- Analisis de tensiones, tensiones principales y relaciones constitutivas.
- Calculos de pandeo, metodos energeticos y miembros compuestos.
- Formato de tutoria en chino, con preguntas y explicaciones paso a paso.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al chino segun la metadata del modelo.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Tutoria academica de mecanica de materiales: el modelo puede responder preguntas de estudiantes sobre tension, deformacion y relaciones constitutivas con explicaciones en chino, aprovechando el formato de instruccion del dataset de ajuste.
- Interpretacion de formulas de pandeo: permite explicar por que dos barras de igual longitud y material pandean con cargas distintas segun sus restricciones en los extremos, distinguiendo longitud efectiva de longitud fisica y condiciones de aplicabilidad de la teoria de Euler.
- Resolucion guiada de problemas de carga axial y torsion: el modelo puede desglosar el calculo paso a paso, aunque los resultados numericos deben revisarse antes de reutilizarlos.
- Apoyo a calculos de flexion de vigas: util como borrador de explicaciones y comprobaciones conceptuales en entornos docentes, no como sustituto de software de calculo estructural.
- Generacion de material didactico en chino: preguntas tipo test, explicaciones de hipotesis mecanicas y ejemplos resueltos para asignaturas de resistencia de materiales.
- Analisis de miembros compuestos y metodos energeticos: asistencia en la exposicion de metodos y en la seleccion de la formulacion adecuada, con revision humana obligatoria.
- Prototipado de asistentes conversacionales de nicho en chino: punto de partida para experimentar con ajuste fino adicional sobre el dominio, dado que se publican pesos completos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el repositorio no proporciona resultados de evaluacion cuantitativa en held-out, ni script de evaluacion, ni comparativa reproducible frente al modelo base, y que no se realiza ninguna afirmacion medida de mejora en precision de mecanica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El repositorio ocupa 15,2 GB en BF16 con pesos completos; el recuento de parametros no esta verificado y no se infiere del tamano de pesos.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; depende del tamano real de pesos y de la cuantizacion aplicada, no documentada.
- Opciones de despliegue: Hugging Face Transformers (formato nativo del repositorio); el tag `text-generation-inference` y `endpoints_compatible` aparece en la metadata, pero no se documentan instrucciones de despliegue.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AI Material Mechanics Assistant (Merged) | no disponible (familia Qwen2.5-7B) | no disponible | Ajuste fino LoRA en mecanica de materiales, chino | no disponible | Hugging Face, 45 descargas, 1 like |
| Qwen2.5-7B (base) | 7B (familia) | no disponible en esta ficha | Modelo generalista multilingue | no disponible en esta ficha | Publico en Hugging Face |
| Alternativas de nicho en mecanica: no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa cuantitativa frente al modelo base no esta documentada en el repositorio; la model card declara que no se afirma mejora medible sobre la version relacionada del modelo.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al estar entrenado solo en chino y en un dominio muy acotado, el comportamiento fuera de dominio es incierto.
- Riesgo de alucinacion: relevante en calculos numericos y seleccion de formulas; la model card recomienda revisar la correccion mecanica de las respuestas del dataset antes de usarlas como referencia de evaluacion.
- Limitaciones de contexto e idioma: solo chino; el ajuste de contexto de la configuracion exportada no debe interpretarse como rendimiento validado en contexto largo.
- Restricciones de licencia: la licencia no esta disponible en la informacion proporcionada, por lo que no puede confirmarse el uso comercial.
- Formato de prompt: el `tokenizer_config.json` publicado no define plantilla de chat; debe confirmarse el formato usado durante el ajuste fino antes de adoptar ejemplos genericos de inferencia con plantilla de chat.
- Reproducibilidad: no se incluyen script de entrenamiento, configuracion LoRA ni registros de entrenamiento; hiperparametros, hardware y tiempo de computo no estan especificados.
- Modelo base: la configuracion exportada no identifica el repositorio ni la revision exactos del modelo upstream.
- Evaluacion: sin resultados cuantitativos en held-out ni comparativa reproducible frente al modelo base.
- Uso en produccion: no apto como fuente de verdad en calculos estructurales sin revision por un ingeniero cualificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CYHcyh66/AI_Material_mechanics_assistant_merged
- Dataset asociado: https://huggingface.co/datasets/CYHcyh66/Material-mechanics-merge
- Fichero del dataset: https://huggingface.co/datasets/CYHcyh66/Material-mechanics-merge/blob/main/material_zh_shujuji.json
- Repositorio relacionado: https://huggingface.co/CYHcyh66/AI_Material_mechanics_assistant
- Animacion del flujo de ajuste fino: https://cyhcyh070126-bot.github.io/research-viewer/?project=mechanics-llm&file=%2Fimages%2Fresearch%2Fllm_finetuning_workflow.gif&from=cv
- GIF original: https://cyhcyh070126-bot.github.io/images/research/llm_finetuning_workflow.gif
