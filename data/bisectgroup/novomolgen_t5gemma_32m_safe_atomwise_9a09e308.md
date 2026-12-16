# bisectgroup/NovoMolGen_t5gemma_32m_safe_atomwise_9a09e308

## Resumen

NovoMolGen es una familia de modelos de lenguaje quimico preentrenados por bisectgroup, orientados a la generacion de moleculas. Este checkpoint concreto, `NovoMolGen_t5gemma_32m_safe_atomwise_9a09e308`, emplea la arquitectura t5gemma (un encoder-decoder derivado de Gemma adaptado al paradigma T5) con aproximadamente 30,8 millones de parametros, lo que lo situa en la gama de modelos ligeros aptos para inferencia en CPU o GPU de consumo.

El modelo se ha entrenado bajo parametrizacion de actualizacion maxima (muP) con anchura base `d_base = 384`, un detalle tecnico critico: la lectura de logits requiere aplicar un multiplicador `logit_mult = 384 / d_model` para mantener la temperatura efectiva correcta. Para este checkpoint, con `d_model = 384`, el multiplicador es 1, pero la model card advierte explicitamente de que no debe muestrearse directamente con las clases estandar de transformers sin instalar el hook de escalado de muP.

Su relevancia radica en el nicho de generacion molecular atomwise ("safe atomwise"), donde modelos pequenos y bien calibrados permiten explorar espacios quimicos con coste computacional bajo. La licencia Apache 2.0 facilita su uso comercial e integracion en pipelines de descubrimiento de farmacos o diseno de materiales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | t5gemma (encoder-decoder transformer derivado de Gemma, paradigma T5) |
| Parametros totales | 30.829.056 (~30,8 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, cuantizacion no documentada) |
| Idiomas soportados | no disponibles (modelo de dominio quimico, no conversacional) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura t5gemma, un diseno encoder-decoder que adapta los bloques de Gemma al esquema text2text de T5. Con 30,8 millones de parametros y anchura de modelo `d_model = 384`, el checkpoint esta pensado para tareas de generacion de secuencias quimicas (probablemente representaciones tipo SMILES o similares, aunque la model card no lo explicita).

El entrenamiento se realizo bajo maximal-update parameterization (muP) con anchura base `d_base = 384`, lo que implica que la lectura de logits debe escalarse como `logits = raw_logits * (384.0 / d_model)`. Para este checkpoint concreto el factor es 1, pero el mecanismo debe respetarse para garantizar compatibilidad con el resto de la familia NovoMolGen. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El sufijo "safe_atomwise" sugiere un entrenamiento orientado a generacion atomwise con restricciones de validez quimica, pero no se proporcionan detalles tecnicos al respecto.

## Capacidades

- Generacion de texto en dominio quimico: produccion de representaciones moleculares (previsiblemente SMILES u otro formato lineal) mediante generacion seq2seq.
- Generacion molecular atomwise: el sufijo del checkpoint indica un modo de construccion atomo a atomo con filtros de seguridad quimica.
- Compatibilidad con el ecosistema transformers: etiquetado como `text2text-generation` y `endpoints_compatible`.
- Integracion con el runtime NovoMolGen: carga mediante `load_novomolgen`, que instala automaticamente el hook de escalado muP.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingue conversacional.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo produce estructuras quimicas validas de forma rapida y con bajo coste computacional, adecuado para cribados masivos previos a simulacion molecular.
- Filtrado atomwise con restricciones de seguridad: el modo "safe atomwise" permite construir moleculas evitando fragmentos problematicos, util en pipelines de diseno de compuestos con criterios de toxicidad o reactividad.
- Aumento de datos para modelos quimicos mayores: al ser un modelo de 30,8 M de parametros, puede generar grandes volumenes de moleculas sinteticas para preentrenar o afinar modelos mas grandes.
- Exploracion de espacio quimico en entornos con recursos limitados: cabe en CPU o en GPU de consumo, lo que permite ejecutar experimentos de generacion en portatiles o nodos sin aceleradores dedicados.
- Integracion en pipelines de CI/CD quimicos: la licencia Apache 2.0 y el formato safetensors facilitan su despliegue como servicio de generacion en flujos automatizados de validacion de compuestos.
- Investigacion academica en modelos de lenguaje para quimica: sirve como linea base ligera para comparar tecnicas de tokenizacion molecular, parametrizacion muP o estrategias de generacion atomwise.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 123 MB solo de pesos (30,8 M x 4 bytes), mas overhead de activaciones; en FP16/BF16 baja a unos 62 MB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; tambien cabe en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU (RTX 3060, RTX 4090, incluso integradas) y en CPU.
- Opciones de despliegue: transformers con el runtime NovoMolGen (`load_novomolgen`); no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de otros checkpoints NovoMolGen en la informacion proporcionada para establecer una comparativa cuantitativa fiable. Como referencia estructural, el modelo comparte arquitectura t5gemma con otros checkpoints de la misma familia (con distintas anchuras `d_model`), pero no se detallan sus especificaciones.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_t5gemma_32m_safe_atomwise_9a09e308 | 30,8 M | no disponible | Apache 2.0 | Hugging Face |
| Otros checkpoints NovoMolGen | no disponible | no disponible | Apache 2.0 (presumible) | Hugging Face |
| Alternativas de generacion molecular | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo critico de calibracion: no debe muestrearse directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador muP `logit_mult = 384 / d_model`; hacerlo produce temperaturas efectivas incorrectas en anchuras distintas de 384.
- Dependencia de codigo externo: la carga correcta requiere `load_novomolgen` del repositorio `src.utils.runtime`, que no forma parte del paquete transformers estandar.
- Dominio muy restringido: es un modelo de lenguaje quimico, no un asistente conversacional; no se documentan capacidades multilingues ni de razonamiento general.
- Sin datos de evaluacion publicados: no hay benchmarks que permitan estimar la calidad de las moleculas generadas ni su tasa de validez quimica.
- Sesgos y alucinacion: no se documentan sesgos conocidos, pero al ser un modelo generativo de dominio especifico puede producir representaciones moleculares invalidas o no sintetizables.
- Contexto desconocido: la longitud de contexto no esta documentada, lo que dificulta planificar tareas con moleculas grandes.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar si el codigo auxiliar del runtime NovoMolGen tiene licencia independiente.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_32m_safe_atomwise_9a09e308
- Repositorio del autor en Hugging Face: https://huggingface.co/bisectgroup
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
