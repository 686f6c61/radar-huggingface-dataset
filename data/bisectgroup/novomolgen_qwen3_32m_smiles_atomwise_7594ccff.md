# bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_7594ccff

## Resumen

NovoMolGen es una familia de modelos de lenguaje químico preentrenados desarrollada por bisectgroup, orientada a la generacion de moleculas representadas como cadenas SMILES. Este checkpoint concreto, `NovoMolGen_qwen3_32m_smiles_atomwise_7594ccff`, emplea la arquitectura Qwen3 con aproximadamente 31,9 millones de parametros y una representacion atomwise de SMILES. Se distribuye bajo licencia Apache 2.0 y en formato safetensors compatible con la libreria `transformers`.

El modelo resuelve el problema de modelado generativo de moleculas en el espacio de texto quimico: dado un prefijo o una condicion, predice la siguiente unidad atomica de una cadena SMILES. Su relevancia tecnica radica en que ha sido entrenado bajo parametrizacion muP (maximal-update parameterization) con anchura base `d_base = 384`, lo que permite transferir hiperparametros entre distintos tamanos de la familia sin reajustar la tasa de aprendizaje ni la escala de inicializacion.

Para este checkpoint en concreto, `d_model = 384`, por lo que el multiplicador de readout muP (`logit_mult = 384 / d_model`) es exactamente 1. Aun asi, la model card advierte explicitamente de que la carga debe hacerse mediante `load_novomolgen` para instalar el hook de escalado y evitar temperaturas efectivas incorrectas al reutilizar el checkpoint en configuraciones de anchura distinta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen3 bajo parametrizacion muP |
| Parametros totales | 31.928.064 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de dominio quimico; SMILES como lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Anchura del modelo (d_model) | 384 |
| Multiplicador de readout muP | 1 (384 / 384) |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El checkpoint sigue la arquitectura Qwen3 en configuracion decoder-only, con 31,9 millones de parametros y una anchura de modelo `d_model = 384`. El entrenamiento se realiza bajo maximal-update parameterization (muP), una tecnica de escalado que fija una anchura base (`d_base = 384`) y ajusta las inicializaciones, tasas de aprendizaje y escalado de logits en funcion de la anchura real del modelo. En la practica, esto permite entrenar una familia de modelos de distintos tamanos con los mismos hiperparametros transferidos.

La innovacion tecnica destacable es el escalado de readout: los logits brutos deben multiplicarse por `384 / d_model` antes de aplicar softmax. En este checkpoint el factor es 1 porque coincide con la anchura base, pero la model card insiste en cargar siempre a traves de `load_novomolgen` para que el hook de escalado quede instalado de forma consistente. La representacion de entrada es atomwise sobre cadenas SMILES, lo que implica que el tokenizador segmenta la molecula a nivel de atomo y simbolos SMILES asociados.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Generacion de texto en el dominio quimico: produce cadenas SMILES validas como representacion de moleculas.
- Modelado atomwise: la tokenizacion opera a nivel de atomo, adecuada para construir moleculas paso a paso.
- Generacion condicionada por prefijo: permite continuar una cadena SMILES parcial o condicionar la generacion con contexto.
- Compatibilidad con `transformers` y con Text Generation Inference (tag `text-generation-inference` y `endpoints_compatible`).
- Integracion con el ecosistema NovoMolGen mediante la funcion `load_novomolgen` y el modulo `src.utils.runtime`.
- Soporte muP para transferencia de hiperparametros entre tamanos de la familia.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Generacion de librerias de moleculas candidatas: el modelo permite muestrear cadenas SMILES desde prefijos o desde el token de inicio para construir colecciones de moleculas destinadas a cribado virtual.
- Filtrado y priorizacion en descubrimiento de farmacos: al ser un modelo de lenguaje quimico de 32 millones de parametros, puede ejecutarse en pipelines de generacion masiva de candidatos antes de pasar a simulaciones de docking o evaluaciones ADMET.
- Completado de estructuras parciales: dado un fragmento SMILES conocido, el modelo completa la molecula, util en tareas de decoracion de scaffolds o extension de series quimicas.
- Aumento de datos en quimioinformatica: generar variantes SMILES de moleculas existentes para ampliar datasets de entrenamiento de modelos discriminativos.
- Modelado de distribucion quimica: usar la probabilidad asignada a una cadena SMILES como puntuacion para ordenar o filtrar moleculas generadas por otros metodos.
- Investigacion en escalado con muP: al ser un miembro pequeno de una familia entrenada con muP, sirve como referencia para validar transferencia de hiperparametros a modelos de mayor anchura.
- Prototipado en entornos con recursos limitados: sus 31,9 millones de parametros y su tamano de repositorio de 0,1 GB permiten experimentar en GPU de consumo o incluso en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 128 MB para los pesos (31,9 M parametros x 4 bytes), mas overhead de activaciones y cache KV.
- VRAM estimada en FP16/BF16: aproximadamente 64 MB para los pesos, mas overhead.
- Cabe holgadamente en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) y tambien en CPU.
- GPU recomendadas: no se requiere hardware de datacenter; cualquier GPU con al menos 1 GB de VRAM es suficiente. Para lotes grandes, una RTX 4090 o A100 acelera el throughput.
- Opciones de despliegue: `transformers` con `load_novomolgen`, Text Generation Inference (tag `text-generation-inference`), y potencialmente llama.cpp u Ollama si se convierte a GGUF (no documentado en la model card).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_32m_smiles_atomwise | 31,9 M | no disponible | Apache 2.0 | Hugging Face (bisectgroup) |
| Modelos de lenguaje quimico tipo ChemGPT / MolGPT | no disponible | no disponible | no disponible | no disponible en esta busqueda |
| Qwen3 base (familia generalista) | distinto segun variante | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas concretas de generacion molecular. La comparativa con Qwen3 base es estructural (misma arquitectura), pero el checkpoint esta especializado en SMILES atomwise y entrenado bajo muP.

## Limitaciones y advertencias

- Carga obligatoria via `load_novomolgen`: usar directamente `AutoModelForCausalLM` sin aplicar el multiplicador de readout muP (`384 / d_model`) produce temperaturas efectivas incorrectas. En este checkpoint el factor es 1, pero el hook debe instalarse igualmente para mantener consistencia con la familia.
- Sesgos conocidos: no documentados en la informacion disponible; al ser un modelo de dominio quimico entrenado sobre datos de moleculas, heredara los sesgos de la distribucion del dataset de entrenamiento (posible sobrerrepresentacion de ciertas clases quimicas).
- Riesgo de alucinacion: como modelo generativo de SMILES, puede producir cadenas sintacticamente validas pero quimicamente inestables o no sintetizables; se recomienda validacion con RDKit u otras herramientas de quimioinformatica antes de uso en produccion.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el modelo no esta disenado para lenguaje natural general, solo para SMILES.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; revisar obligaciones de distribucion de avisos de licencia.
- Caveat de produccion: no se han publicado benchmarks ni evaluaciones de validez quimica en la informacion disponible, por lo que el rendimiento real en tareas de generacion molecular debe validarse empiricamente antes de desplegarlo.
- El checkpoint fue creado y actualizado el 2026-12-15 y tiene 0 descargas y 0 likes en el Hub, lo que sugiere que es un artefacto reciente o de investigacion sin validacion comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_7594ccff
- No se han encontrado otros enlaces (papers, blogs, repositorios, demos) en la informacion proporcionada.
