# bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_955ca157

## Resumen

NovoMolGen es una familia de modelos de lenguaje quimico preentrenados por bisectgroup, orientados a la generacion de moleculas representadas como cadenas SMILES. Este checkpoint concreto, `NovoMolGen_qwen3_5m_smiles_atomwise_955ca157`, emplea una arquitectura Qwen3 con 4.755.840 parametros totales y una anchura de modelo (`d_model`) de 192, lo que lo situa en la categoria de modelos ultraligeros de 5M de parametros.

El modelo se entrena bajo parametrizacion de actualizacion maxima (muP) con anchura base `d_base = 384`, una tecnica que permite transferir hiperparametros entre tamanos de modelo sin reajuste. La model card advierte de forma critica que la lectura final de logits debe escalarse con `logit_mult = 384 / d_model` (en este caso, 2), por lo que no debe muestrearse directamente con `AutoModelForCausalLM` sin aplicar dicho factor; se recomienda cargar el modelo mediante `load_novomolgen`, que instala automaticamente el hook de escalado.

Su relevancia radica en ofrecer un modelo de dominio especifico (quimica) muy pequeno, con licencia Apache 2.0 y compatible con el ecosistema transformers y text-generation-inference, adecuado para tareas de generacion molecular en entornos con recursos limitados o para investigacion en diseno de farmacos asistido por IA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (causal LM), entrenado con muP |
| Parametros totales | 4.755.840 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible (dominio quimico; SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer causal de tipo Qwen3, con una anchura de modelo `d_model = 192` y 4.755.840 parametros totales. Se entrena bajo parametrizacion de actualizacion maxima (muP) con anchura base `d_base = 384`, lo que implica que los logits deben multiplicarse por `384 / d_model` (aqui, factor 2) para obtener una temperatura efectiva correcta. Esta es una innovacion tecnica relevante: permite reutilizar hiperparametros de entrenamiento entre variantes de distinto tamano de la familia NovoMolGen.

La especializacion del modelo es la generacion de moleculas en notacion SMILES con un enfoque "atomwise" (segun el nombre del checkpoint), orientado a la generacion de moleculas a nivel de atomo. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto en el dominio quimico: produce cadenas SMILES validas de moleculas.
- Generacion molecular atomwise: el checkpoint esta especializado en la construccion de moleculas a nivel de atomo.
- Compatible con el ecosistema transformers y text-generation-inference (endpoints compatibles).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el dominio es la notacion SMILES.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo puede muestrear cadenas SMILES como punto de partida para cribado virtual, gracias a su especializacion en quimica y su bajo coste de inferencia.
- Aumento de datos para modelos quimicos: al ser un modelo de 5M de parametros, puede generar grandes volumenes de moleculas sinteticas para aumentar datasets de entrenamiento de modelos mayores.
- Prototipado rapido en entornos de investigacion con recursos limitados: su tamano permite ejecutarlo en CPU o en GPU consumer, facilitando experimentos iterativos de generacion molecular.
- Filtrado y exploracion de espacios quimicos: el modelo puede generar variantes estructurales de moleculas semilla para analizar regiones del espacio quimico poco exploradas.
- Integracion en pipelines de text-generation-inference: al ser compatible con TGI y endpoints compatibles, puede desplegarse como servicio de generacion molecular dentro de una infraestructura existente.
- Educacion y demostraciones de IA generativa aplicada a quimica: su ligereza y licencia permisiva lo hacen adecuado para talleres y prototipos docentes sobre modelado de lenguaje en dominios cientificos.
- Investigacion en parametrizacion muP: al ser un checkpoint de anchura 192 entrenado con muP base 384, sirve como caso de estudio para validar tecnicas de transferencia de hiperparametros entre tamanos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 4,76M de parametros, los pesos en fp32 ocupan aproximadamente 19 MB, en fp16 unos 9,5 MB y en int8 unos 4,8 MB; la VRAM total dependera del contexto y del runtime, pero es del orden de cientos de MB como maximo.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requiere A100 ni H100. Funciona en RTX 4090, RTX 3090, GPUs consumer de gama media e incluso en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer, y tambien en CPU.
- Opciones de despliegue: transformers (cargando via `load_novomolgen` para aplicar el escalado muP), text-generation-inference (TGI), endpoints compatibles. No se documenta soporte explicito para llama.cpp, Ollama o vLLM en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, la familia NovoMolGen incluye variantes con distinta anchura (`d_model`), pero no se dispone de sus parametros ni resultados. No disponible.

## Limitaciones y advertencias

- Escalado muP obligatorio: no debe muestrearse directamente con `AutoModelForCausalLM` sin aplicar `logit_mult = 384 / d_model` (factor 2 en este checkpoint); de lo contrario, la temperatura efectiva de los logits sera incorrecta. Cargar siempre via `load_novomolgen`.
- Riesgo de alucinacion: como modelo de lenguaje generativo, puede producir cadenas SMILES sintacticamente invalidas o moleculas quimicamente inestables; se requiere validacion quimica posterior (p. ej., con RDKit).
- Sesgos conocidos: no disponibles en la informacion proporcionada; al entrenarse sobre datos quimicos, puede reflejar los sesgos de la composicion del dataset de entrenamiento.
- Limitaciones de contexto o idioma: no se documenta la longitud de contexto ni el soporte multilingue; el dominio es exclusivamente SMILES.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de cambios.
- Caveat para produccion: el modelo es un checkpoint de preentrenamiento ("pretrained"), no necesariamente ajustado para instrucciones; puede requerir fine-tuning para tareas concretas. El repositorio incluye codigo en `src/utils/runtime` que debe estar disponible para cargar el modelo correctamente.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_955ca157
