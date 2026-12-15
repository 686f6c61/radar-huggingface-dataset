# bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_2ac3b020

## Resumen

NovoMolGen_qwen3_5m_smiles_atomwise_2ac3b020 es un punto de control preentrenado de un modelo de lenguaje quimico de la familia NovoMolGen, desarrollado por bisectgroup. Se trata de un modelo de tipo decoder-only basado en la arquitectura Qwen3, con aproximadamente 4,76 millones de parametros, disenado para la generacion de moleculas representadas en formato SMILES (representacion lineal de estructuras quimicas). El sufijo "atomwise" del identificador sugiere un enfoque de tokenizacion o modelado a nivel de atomo, aunque la model card no lo detalla explicitamente.

El modelo destaca por haberse entrenado bajo maximal-update parameterization (muP) con una anchura base de 384, lo que permite escalar hiperparametros de forma controlada entre distintos tamanos de la familia. Un detalle tecnico critico es que, al tener `d_model = 192`, requiere aplicar un multiplicador de readout (`logit_mult = 384 / 192 = 2`) para corregir la temperatura efectiva de los logits; por ello, la model card insiste en cargarlo mediante la funcion `load_novomolgen` en lugar de con `AutoModelForCausalLM` directamente.

Es relevante ahora porque representa un ejemplo de modelo pequeno y ligero (repo de 0,3 GB) para generacion molecular en investigacion quimica y descubrimiento de farmacos, con licencia Apache 2.0 y compatible con transformers y text-generation-inference. No obstante, la informacion publicada es muy escasa: no hay datos de benchmarks, idiomas ni dataset de entrenamiento detallados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only tipo Qwen3 (transformers), entrenado bajo muP con d_base = 384 |
| Parametros totales | 4.755.840 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio quimico, SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer decoder-only. Segun los metadatos del Hub, cuenta con 4.755.840 parametros totales, y la model card indica que la anchura del modelo es `d_model = 192`, coherente con un modelo pequeno de unos 5 millones de parametros. El entrenamiento se realizo bajo maximal-update parameterization (muP) con anchura base `d_base = 384`, lo que implica que el readout de logits debe escalarse por `384 / d_model` (en este caso, factor 2) para mantener la temperatura efectiva correcta.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El identificador y las etiquetas ("chemistry", "molecular-generation", "smiles", "atomwise") indican que el modelo fue entrenado para modelar secuencias SMILES de moleculas, presumiblemente con una tokenizacion atomwise, pero la model card no aporta detalles adicionales sobre el procedimiento.

## Capacidades

- Generacion de texto en el dominio quimico, concretamente cadenas SMILES que representan moleculas.
- Modelado autoregresivo de secuencias moleculares (text-generation).
- Compatible con la libreria transformers y con text-generation-inference (TGI), segun las etiquetas del Hub.
- Compatibilidad con endpoints de inferencia (etiqueta "endpoints_compatible").
- No se documentan capacidades de razonamiento general, codigo, matematicas, vision, tool calling, agentes ni multilingue.
- No se documenta modo de razonamiento (etiquetas think) ni capacidades multimodales.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo puede muestrear cadenas SMILES validas para proponer estructuras candidatas que luego se filtran con herramientas de quimioinformatica (RDKit) y docking molecular. Su tamano reducido permite generar grandes lotes en GPU consumer.
- Aumento de datos para modelos quimicos: al ser un modelo ligero, puede usarse para generar variaciones de SMILES y ampliar datasets de entrenamiento de modelos mas grandes de prediccion de propiedades.
- Exploracion de espacio quimico en investigacion academica: con 4,76 M de parametros y licencia Apache 2.0, es adecuado para experimentos de bajo coste en entornos con recursos limitados.
- Punto de partida para fine-tuning especifico de dominio: al estar entrenado bajo muP, permite transferir hiperparametros a otros tamanos de la familia NovoMolGen y ajustar el modelo a familias quimicas concretas.
- Integracion en pipelines de generacion con TGI: la compatibilidad con text-generation-inference facilita desplegar el modelo como servicio HTTP para generar moleculas bajo demanda en un flujo de trabajo automatizado.
- Estudio de escalado muP en modelos pequenos: el checkpoint sirve como referencia para validar tecnicas de parametrizacion maximal-update en modelos de lenguaje de dominio especifico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 4,76 M de parametros, los pesos en fp32 ocupan aproximadamente 19 MB, en fp16 unos 9,5 MB y en int8 unos 4,8 MB; la VRAM total dependera principalmente del contexto y del overhead del runtime.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien puede ejecutarse en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM libre, e incluso en CPU.
- Opciones de despliegue: transformers (via `load_novomolgen` para aplicar el escalado muP), text-generation-inference (TGI, segun etiquetas), y potencialmente llama.cpp u Ollama si se convierte a GGUF (no confirmado en la informacion disponible).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion suficiente para establecer una comparativa rigurosa con alternativas de la misma categoria (modelos de lenguaje quimico para generacion de SMILES). Como referencia cualitativa, existen modelos como ChemGPT o MolGPT en la literatura, pero no se han proporcionado datos de parametros, contexto ni rendimiento de esos modelos en la informacion disponible, por lo que no se incluye tabla comparativa.

## Limitaciones y advertencias

- La model card advierte explicitamente de que no se debe muestrear con `AutoModelForCausalLM` sin aplicar el multiplicador muP de readout (`logit_mult = 384 / d_model = 2`); hacerlo produce logits con temperatura efectiva incorrecta.
- No hay informacion sobre sesgos del modelo ni sobre la distribucion del dataset de entrenamiento.
- Riesgo de alucinacion: como todo modelo generativo de SMILES, puede producir cadenas quimicamente invalidas o moleculas no sintetizables; se recomienda validacion con RDKit u otras herramientas.
- No se documentan idiomas soportados ni longitud de contexto; el uso esta orientado al dominio quimico en formato SMILES.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los terminos de la libreria y del codigo de carga (`src.utils.runtime`) no incluido en el repositorio.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el 15 de diciembre de 2026; se trata de un artefacto muy reciente y poco validado por la comunidad.
- No se aportan detalles sobre el tokenizador, la longitud maxima de secuencia ni el procedimiento de entrenamiento, lo que limita la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_2ac3b020
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
