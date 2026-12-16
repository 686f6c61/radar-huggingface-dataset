# bisectgroup/NovoMolGen_t5gemma_5m_smiles_gpe_d1e8b3c0

## Resumen

NovoMolGen_t5gemma_5m_smiles_gpe_d1e8b3c0 es un checkpoint de un modelo de lenguaje quimico ("chemical language model") de la familia NovoMolGen, desarrollado por bisectgroup sobre la arquitectura T5Gemma. Su proposito es la generacion de moleculas representadas como cadenas SMILES, un formato textual estandar en quimioinformatica que permite tratar la generacion molecular como una tarea de text2text-generation.

El modelo tiene 5.132.480 parametros totales y una anchura de modelo (d_model) de 160, lo que lo situa en la categoria de modelos muy pequenos, pensados para experimentacion con parametrizacion muP (maximal-update parameterization) y para ser entrenados o ajustados con recursos modestos. Se distribuye en formato safetensors bajo licencia Apache 2.0 y es compatible con la libreria transformers.

Su relevancia practica reside en el detalle tecnico de la model card: el modelo fue entrenado con muP con anchura base d_base = 384, por lo que la lectura de logits requiere un multiplicador de escala (logit_mult = 384 / 160 = 2.4). Sin aplicar esa escala, la temperatura efectiva de muestreo es incorrecta. Es un ejemplo de checkpoint de investigacion donde la reproducibilidad depende de cargar el modelo mediante su utilidad especifica (`load_novomolgen`) y no directamente con las clases estandar de transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5Gemma (encoder-decoder transformer, text2text-generation) |
| Parametros totales | 5.132.480 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio: representaciones SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Anchura del modelo (d_model) | 160 |
| Anchura base muP (d_base) | 384 |
| Multiplicador de logits (logit_mult) | 2.4 (384 / 160) |
| Tamano del repositorio | 0.3 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura T5Gemma, una variante encoder-decoder de la familia Gemma adaptada al paradigma text-to-text de T5. El checkpoint esta etiquetado como "pretrained" dentro de la familia NovoMolGen, orientada a generacion molecular en formato SMILES, con la tarea declarada text2text-generation y etiquetas de dominio chemistry y molecular-generation.

El aspecto tecnico mas destacable es el uso de parametrizacion muP (maximal-update parameterization) con anchura base d_base = 384. En muP, la escala de los logits de salida depende de la anchura del modelo: la model card indica explicitamente que los logits deben multiplicarse por 384 / d_model. Para este checkpoint, con d_model = 160, el factor es 2.4. La model card advierte de que no se debe muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar ese multiplicador, porque la temperatura efectiva seria incorrecta; en su lugar debe cargarse mediante `load_novomolgen`, que instala automaticamente el hook de escalado del readout muP. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto en el dominio de la quimica: produccion de cadenas SMILES que representan moleculas.
- Tarea text2text-generation: transformacion de una secuencia de entrada en una secuencia de salida (por ejemplo, generacion condicionada o no condicionada de moleculas).
- Modelo de lenguaje quimico preentrenado, apto como base para ajuste fino en tareas de diseno molecular.
- Compatibilidad con la libreria transformers y con el ecosistema de pesos safetensors.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidades multilingues: no disponibles; el dominio de trabajo son representaciones SMILES, no lenguaje natural multilingue.

## Casos de uso

- Generacion de moleculas candidatas en cribado virtual: el modelo puede muestrear cadenas SMILES que luego se filtran y puntuan con herramientas de quimioinformatica (RDKit, docking molecular) para priorizar compuestos en fases tempranas de descubrimiento.
- Ajuste fino para diseno molecular condicionado: al ser un checkpoint preentrenado pequeno (5,1 M de parametros), es viable reentrenarlo con datasets propios de propiedades objetivo (logP, solubilidad, actividad) en una sola GPU de consumo.
- Experimentacion con parametrizacion muP: sirve como banco de pruebas para estudiar el escalado de anchura y la transferencia de hiperparametros en modelos quimicos, dado que la model card documenta explicitamente el factor de readout.
- Generacion de bibliotecas de compuestos para entrenamiento de modelos discriminativos: el muestreo de SMILES puede alimentar pipelines de aumento de datos o de preentrenamiento de clasificadores de propiedades.
- Prototipado de pipelines text2text en quimica: integrable en flujos de transformers para tareas de traduccion entre representaciones (por ejemplo, de descripcion textual a SMILES) si se dispone de datos etiquetados para ajuste.
- Docencia e investigacion en modelos de lenguaje para ciencias: su tamano reducido y su licencia Apache 2.0 facilitan su uso en entornos academicos y en reproduccion de experimentos de muP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 5,1 M de parametros (aproximadamente 20 MB en fp32 y 10 MB en fp16), la inferencia cabe holgadamente en cualquier GPU de consumo; el cuello de botella sera el tamano del lote y la longitud de secuencia, no el modelo.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090, etc.) es mas que suficiente; tambien es viable en CPU para inferencia de baja latencia.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas e incluso en GPUs integradas.
- Opciones de despliegue: transformers con la utilidad `load_novomolgen` del repositorio del autor; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. La carga debe hacerse respetando el hook de escalado muP.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, la familia NovoMolGen incluye otros checkpoints de la misma arquitectura T5Gemma con distintas anchuras y datos de entrenamiento, pero no se aportan cifras comparativas.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| NovoMolGen_t5gemma_5m_smiles_gpe_d1e8b3c0 | 5,13 M | no disponible | Apache 2.0 | Checkpoint preentrenado, muP con d_base = 384 |
| Otros checkpoints NovoMolGen | no disponible | no disponible | no disponible | Misma familia, sin datos comparativos en la informacion disponible |
| Alternativas de generacion molecular | no disponible | no disponible | no disponible | No se aportan datos |

## Limitaciones y advertencias

- Riesgo de generar SMILES invalidos o quimicamente improbables: al ser un modelo de lenguaje sobre cadenas de texto, no garantiza validez sintactica ni quimica de las moleculas generadas; es necesario validar con herramientas como RDKit.
- Escalado muP obligatorio: muestrear sin aplicar el multiplicador de logits (2.4 para d_model = 160) produce una temperatura efectiva incorrecta y degrada la calidad de las muestras. La carga debe hacerse con `load_novomolgen`.
- Modelo muy pequeno (5,1 M de parametros): su capacidad de modelado es limitada en comparacion con modelos quimicos de mayor tamano; los resultados dependen fuertemente del ajuste fino.
- Sin informacion sobre datos de entrenamiento: no se conocen la composicion del dataset, la cobertura quimica ni posibles sesgos hacia ciertas clases de compuestos.
- Idiomas y contexto: no documentados; el dominio es SMILES, no lenguaje natural.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; no obstante, la validez de las moleculas generadas y su uso en contextos regulados (farmaceutico, toxico) requiere validacion independiente.
- Caveat de produccion: el modelo se distribuye como checkpoint de investigacion ("pretrained") y no como modelo listo para produccion; no hay garantias de estabilidad, soporte ni mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_5m_smiles_gpe_d1e8b3c0
- Repositorio del autor (utilidad `load_novomolgen`): no disponible en la informacion proporcionada
- Paper o blog tecnico: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
