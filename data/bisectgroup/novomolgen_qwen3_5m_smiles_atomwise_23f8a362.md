# bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_23f8a362

## Resumen

NovoMolGen_qwen3_5m_smiles_atomwise_23f8a362 es un checkpoint preentrenado de un modelo de lenguaje quimico de la familia NovoMolGen, desarrollado por bisectgroup y basado en la arquitectura Qwen3. Con 4.755.840 parametros totales y una anchura de modelo (`d_model`) de 192, esta pensado para generar representaciones moleculares en formato SMILES con tokenizacion atomwise, es decir, un modelo de dominio especifico para quimica computacional y diseno de moleculas.

El checkpoint se distribuye en formato safetensors bajo licencia Apache 2.0 y es compatible con la libreria transformers y con text-generation-inference. Su relevancia radica en que aplica parametrizacion muP (maximal-update parameterization) con anchura base `d_base = 384`, lo que permite escalar el modelo a distintos tamanos manteniendo hiperparametros de entrenamiento transferibles. Para este checkpoint concreto (`d_model = 192`), el multiplicador de logits es `logit_mult = 384 / 192 = 2`.

Es un modelo de nicho, con muy poca traccion en el Hub (11 descargas, 0 likes en el momento de la consulta), orientado a investigadores que necesitan un generador de moleculas pequeno y ligero que pueda ejecutarse en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (causal LM), parametrizacion muP |
| Parametros totales | 4.755.840 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; se puede cuantizar con herramientas estandar de transformers) |
| Idiomas soportados | no disponible (modelo de dominio quimico, no de lenguaje natural general) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Datos adicionales del Hub: tamano del repo 0.3 GB, pipeline `text-generation`, libreria `transformers`, tags `chemistry`, `molecular-generation`, `mup`, `novomolgen`, `endpoints_compatible`.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer causal decoder-only, pero adaptada al dominio quimico con tokenizacion atomwise sobre cadenas SMILES. La innovacion tecnica principal es el uso de muP (maximal-update parameterization) con anchura base `d_base = 384`. Bajo muP, los logits deben escalarse como `logits = raw_logits * (384.0 / d_model)`. Para este checkpoint con `d_model = 192`, el factor es 2.

La model card advierte explicitamente de que no se debe muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador de lectura muP, porque la temperatura efectiva de los logits seria incorrecta en anchuras distintas de 384. El uso previsto es cargar el modelo mediante `load_novomolgen`, que instala automaticamente el hook de escalado de logits.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla si el preentrenamiento incluyo objetivos auxiliares propios de quimica (por ejemplo, prediccion de propiedades o validacion de validez SMILES).

## Capacidades

- Generacion de texto en el dominio quimico, concretamente cadenas SMILES con tokenizacion atomwise.
- Generacion de moleculas validas como tarea principal (molecular generation).
- Modelo de lenguaje causal autoregresivo, apto para muestreo secuencial de tokens.
- Compatible con text-generation-inference y con endpoints de Hugging Face.
- No se documenta soporte de tool calling, function calling ni agentes.
- No se documenta modo de razonamiento (thinking) ni capacidades multimodales (vision, audio).
- Capacidades multilingues en lenguaje natural: no disponibles; el modelo esta especializado en notacion quimica.

## Casos de uso

- Generacion de moleculas candidatas en pipelines de diseno de farmacos: el modelo muestrea cadenas SMILES que luego se filtran por validez quimica y propiedades deseadas (por ejemplo, Lipinski) antes de pasar a docking o simulacion. Su tamano reducido (4,75 M de parametros) permite generar grandes lotes en una sola GPU consumer.
- Aumento de datos para modelos de propiedades moleculares: generar moleculas sinteticas en SMILES para ampliar datasets de entrenamiento de predictores de solubilidad, toxicidad o afinidad, con control sobre la distribucion mediante temperatura y muestreo.
- Exploracion de espacio quimico en investigacion academica: al ser un modelo pequeno y con licencia Apache 2.0, es adecuado para experimentos de investigacion sobre modelos generativos de moleculas sin requerir infraestructura de gran escala.
- Prototipado rapido de generadores de moleculas en entornos con recursos limitados: con menos de 5 millones de parametros, el modelo cabe en CPU y en GPUs de gama baja, lo que facilita iteracion rapida en laboratorios sin clúster.
- Comparativa de tokenizacion atomwise frente a tokenizacion BPE de SMILES: el checkpoint sirve como referencia para estudiar el efecto de la tokenizacion atomwise en la validez y diversidad de las moleculas generadas.
- Fine-tuning especifico de dominio: al estar bajo muP y con licencia permisiva, es una base para ajuste fino en familias quimicas concretas (por ejemplo, peptidos o compuestos heterociclicos) manteniendo coherencia de hiperparametros al escalar la anchura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 20 MB para los pesos (4,75 M de parametros x 4 bytes), mas overhead de activaciones y contexto. Cabe holgadamente en cualquier GPU.
- En fp16/bf16: aproximadamente 10 MB de pesos.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090, etc.) es sobrada; tambien es viable en CPU.
- Cabe en GPU consumer y en CPU sin problemas.
- Opciones de despliegue: transformers (via `load_novomolgen` del repositorio del autor), text-generation-inference (el tag `text-generation-inference` esta presente) y endpoints de Hugging Face (tag `endpoints_compatible`).
- Latencia y throughput estimados: no disponibles. Dado el tamano, se espera una latencia muy baja por token, pero no hay mediciones publicadas.
- Advertencia critica de despliegue: no usar `AutoModelForCausalLM` directamente sin aplicar el multiplicador muP (`logit_mult = 2` para este checkpoint), o la temperatura efectiva sera incorrecta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_5m_smiles_atomwise_23f8a362 | 4,76 M | no disponible | Apache 2.0 | Hugging Face (11 descargas) |
| Modelos generativos de moleculas tipo ChemGPT / MolGPT | no disponible en la informacion proporcionada | no disponible | variable | no disponible |
| Modelos Qwen3 generales de menor tamano | no disponible en la informacion proporcionada | no disponible | Apache 2.0 (segun familia Qwen3) | Hugging Face |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas de generacion de moleculas. La comparativa cualitativa se limita a senalar que este checkpoint es un modelo de dominio quimico de muy bajo numero de parametros, con licencia permisiva y soporte muP, lo que lo diferencia de generadores de moleculas de mayor tamano y de modelos de lenguaje generales.

## Limitaciones y advertencias

- Riesgo de generar SMILES invalidos: como todo modelo generativo de moleculas, puede producir cadenas que no corresponden a moleculas quimicamente validas; es necesario aplicar filtros de validez.
- Sesgo de dominio: entrenado presumiblemente sobre un corpus quimico concreto (no documentado), por lo que la distribucion de moleculas generadas puede estar sesgada hacia las familias presentes en el dataset de entrenamiento.
- Advertencia critica de muP: si se carga con `AutoModelForCausalLM` sin el hook de escalado de logits, la temperatura efectiva sera incorrecta (`logit_mult = 2` para `d_model = 192`). Usar siempre `load_novomolgen`.
- Longitud de contexto no documentada: no se conoce la ventana maxima, lo que limita el diseno de prompts largos o generacion de moleculas grandes.
- Idiomas: no es un modelo multilingue de lenguaje natural; su uso fuera del dominio SMILES no esta soportado.
- Licencia Apache 2.0: permite uso comercial y modificaciones, pero no se documentan restricciones adicionales ni garantias.
- Modelo de nicho con muy poca validacion externa (11 descargas, 0 likes): no hay evidencia publica de calidad en produccion.
- No se documentan datos de entrenamiento ni evaluaciones de seguridad, por lo que no se recomienda su uso en aplicaciones sensibles sin validacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_23f8a362
- Repositorio del autor (referenciado en la model card como `src.utils.runtime`): no disponible como URL publica en la informacion proporcionada.
- Paper, blog o demo: no disponibles en la informacion proporcionada.
