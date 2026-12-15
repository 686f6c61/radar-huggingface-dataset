# bisectgroup/NovoMolGen_qwen3_5m_safe_atomwise_90127d40

## Resumen

NovoMolGen_qwen3_5m_safe_atomwise_90127d40 es un checkpoint preentrenado de un modelo de lenguaje quimico basado en la arquitectura Qwen3, desarrollado por el grupo bisectgroup. Con 4.755.840 parametros, esta orientado a la generacion de moleculas representadas como cadenas de texto (SMILES u otras notaciones quimicas), un campo conocido como lenguaje quimico o molecular generation.

El modelo se entrena bajo parametrizacion muP (maximal-update parameterization) con anchura base d_base = 384, una tecnica de escalado de hiperparametros que permite transferir configuraciones de entrenamiento entre distintos tamanos de red. Para este checkpoint, con d_model = 192, el multiplicador de logits es 2 (384/192), un detalle critico que debe aplicarse al muestrear para no distorsionar la temperatura efectiva.

Su relevancia radica en que demuestra el uso de arquitecturas transformer modernas (familia Qwen3) adaptadas a dominios cientificos especificos con modelos muy pequenos (menos de 5 millones de parametros), lo que permite despliegue en hardware modesto y experimentacion rapida en descubrimiento de farmacos o diseno molecular. La licencia Apache 2.0 facilita su uso comercial y modificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (causal language model) |
| Parametros totales | 4.755.840 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, cuantizacion no documentada) |
| Idiomas soportados | no disponible (dominio quimico, no lenguaje natural) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer causal de la familia Qwen3, con una anchura de modelo (d_model) de 192 y un total de 4.755.840 parametros. Se entrena bajo maximal-update parameterization (muP) con anchura base d_base = 384, lo que implica que la capa de salida (readout) debe escalarse por el factor 384 / d_model = 2 en este checkpoint. Sin esta correccion, los logits tendrian una temperatura efectiva incorrecta y la generacion resultaria degradada.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El sufijo "safe_atomwise" del identificador sugiere un entrenamiento orientado a garantizar validez atomica en las moleculas generadas, aunque no se documenta el procedimiento concreto. El checkpoint se carga mediante la funcion `load_novomolgen`, que instala automaticamente el hook de escalado muP, y no debe muestrearse directamente con `AutoModelForCausalLM` sin aplicar el multiplicador.

## Capacidades

- Generacion de moleculas en notacion quimica (SMILES u otras representaciones textuales).
- Modelado de lenguaje causal sobre secuencias de tokens quimicos.
- Generacion condicionada y no condicionada (segun el prompt).
- Entrenamiento bajo muP, lo que facilita el escalado a otros tamanos de modelo con los mismos hiperparametros.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no aplica (dominio quimico).
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo puede muestrear moleculas validas a partir de prompts o sin condicionamiento, sirviendo como generador inicial en pipelines de cribado virtual.
- Filtrado y priorizacion de espacios quimicos: al ser un modelo de 4,7M de parametros, puede ejecutarse en CPU o GPU de gama baja para generar grandes lotes de moleculas y prefiltrarlas antes de costosos calculos de docking o dinamica molecular.
- Aumento de datos para modelos predictivos de propiedades: las moleculas generadas pueden usarse para ampliar datasets de entrenamiento de modelos de prediccion de propiedades (solubilidad, toxicidad, afinidad).
- Experimentacion academica en modelos de lenguaje quimico: su tamano reducido permite entrenar, ajustar y evaluar rapidamente en un solo GPU consumer, ideal para investigacion en representaciones moleculares.
- Integracion en pipelines de generacion condicionada: con el prompt adecuado, puede generar moleculas con subestructuras o fragmentos especificos, util en diseno de analogos.
- Prototipado de servicios de quimica generativa: al cargarse con `transformers` y soportar `text-generation-inference` y endpoints compatibles, puede desplegarse como API ligera para demos o pruebas de concepto.
- Validacion de tecnicas muP en dominios cientificos: sirve como referencia para estudiar como el escalado muP afecta la generacion en modelos de dominio especifico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (fp32, ~19 MB de pesos) y aun menor en fp16/bf16 (~10 MB). El repo ocupa 0,3 GB por artefactos adicionales.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU; el modelo es extremadamente ligero.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, y tambien en CPU.
- Opciones de despliegue: `transformers` con `load_novomolgen` (obligatorio para aplicar el escalado muP), `text-generation-inference` (tag `text-generation-inference` presente), endpoints compatibles. No se documenta soporte para llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_5m_safe_atomwise_90127d40 | 4,76M | no disponible | Apache 2.0 | Hugging Face (bisectgroup) |
| Modelos de lenguaje quimico comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de generar moleculas quimicamente invalidas o inestables pese al sufijo "safe_atomwise"; no se documenta la tasa de validez.
- Sesgos derivados del dataset de entrenamiento, no documentado; puede sobrerrepresentar ciertas clases quimicas.
- Limitaciones de contexto e idioma no disponibles; el modelo no esta pensado para lenguaje natural.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y atribucion.
- Caveat critico para produccion: es obligatorio aplicar el multiplicador muP (`logit_mult = 384 / d_model = 2`) al muestrear; usar `AutoModelForCausalLM` directamente produce logits con temperatura incorrecta.
- La carga requiere la funcion `load_novomolgen` del repositorio de codigo del autor (no incluida en el repo de pesos), lo que anade una dependencia externa.
- No se documentan procedimientos de seguridad quimica ni validacion de sintetizabilidad; cualquier molecula generada debe validarse con herramientas quimicas externas antes de uso experimental.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere ausencia de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_5m_safe_atomwise_90127d40
- Paper, blog, repositorio de codigo o demos: no disponibles en la informacion proporcionada.
