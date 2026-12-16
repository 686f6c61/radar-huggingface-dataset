# bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_a5e3dc6f

## Resumen

NovoMolGen_qwen3_5m_smiles_atomwise_a5e3dc6f es un checkpoint preentrenado de un modelo de lenguaje quimico (chemical language model) de la familia NovoMolGen, desarrollado por bisectgroup. Se trata de un modelo causal tipo Qwen3 con 4.755.840 parametros totales y una anchura de modelo (`d_model`) de 192, entrenado para generar representaciones de moleculas en formato SMILES mediante una tokenizacion atomwise. El problema que aborda es la generacion y exploracion de moleculas validas en el espacio quimico, una tarea relevante para diseno de farmacos, cribado virtual y quimica computacional asistida por IA.

El modelo se entrena bajo maximal-update parameterization (muP) con anchura base `d_base = 384`, lo que introduce un factor de escalado de logits (`logit_mult = 384 / d_model = 2` para este checkpoint). Este detalle es critico: no debe muestrearse directamente con `AutoModelForCausalLM` sin aplicar el multiplicador de readout muP, ya que la temperatura efectiva de los logits seria incorrecta. El checkpoint se distribuye en formato safetensors, con licencia Apache 2.0, y ocupa aproximadamente 0,3 GB en el repositorio del Hub.

Por su tamano reducido (menos de 5 millones de parametros), el modelo esta pensado como pieza base de un pipeline de generacion molecular, no como un asistente generalista. Su relevancia actual radica en que demuestra la aplicacion de tecnicas de parameterizacion muP y tokenizacion atomwise a modelos quimicos pequenos, lo que facilita el entrenamiento reproducible y el despliegue en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Qwen3 (familia `qwen3`) |
| Parametros totales | 4.755.840 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible (el modelo opera sobre SMILES, no sobre lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer causal de la familia Qwen3, con `d_model = 192` y 4.755.840 parametros totales. Se entrena bajo maximal-update parameterization (muP) con anchura base `d_base = 384`, lo que implica que los logits deben escalarse por `384 / d_model` (en este caso, factor 2) antes del muestreo. Esta parameterizacion permite transferir hiperparametros de entrenamiento entre anchuras de modelo, una practica habitual en modelos pequenos de investigacion.

La especializacion del modelo es la generacion de moleculas en formato SMILES con tokenizacion atomwise, es decir, los tokens corresponden a atomos o fragmentos atomicos en lugar de a caracteres individuales de la cadena SMILES. No se dispone de informacion publicada sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de cadenas SMILES correspondientes a moleculas, con tokenizacion atomwise.
- Modelado de lenguaje causal sobre secuencias quimicas (prediccion del siguiente token atomico).
- Exploracion y muestreo del espacio quimico mediante decodificacion autoregresiva.
- Compatibilidad con la libreria `transformers` y con text-generation-inference (tags `text-generation-inference` y `endpoints_compatible`).
- Integracion con el ecosistema NovoMolGen mediante la funcion `load_novomolgen`, que instala automaticamente el hook de escalado muP.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Generacion de moleculas candidatas para cribado virtual: el modelo muestrea SMILES atomicos que pueden filtrarse por propiedades fisicoquimicas (peso molecular, logP, reglas de Lipinski) antes de pasar a simulacion o sintesis. Su tamano reducido permite generar miles de candidatos en segundos en una GPU consumer.
- Aumento de datos para modelos quimicos: al generar moleculas sinteticas validas, se puede ampliar un dataset de entrenamiento para modelos de prediccion de propiedades o de actividad biologica, reduciendo el coste de adquisicion de datos experimentales.
- Fine-tuning especifico de una familia quimica: al ser un checkpoint preentrenado de 5M de parametros, es viable reentrenarlo con un dataset pequeno de una clase de compuestos concreta (por ejemplo, inhibidores de una diana) en una unica GPU.
- Integracion en pipelines de descubrimiento de farmacos: el checkpoint puede actuar como modulo generador dentro de un bucle de optimizacion (generar, evaluar con un oraculo, reentrenar), aprovechando su bajo coste de inferencia para iterar rapidamente.
- Validacion de tecnicas muP en modelos quimicos: sirve como referencia reproducible para estudiar el efecto del escalado de logits (`logit_mult = 2`) en la calidad de las moleculas generadas, comparando con modelos entrenados sin muP.
- Despliegue en entornos con recursos limitados: con menos de 5M de parametros y pesos en safetensors de ~0,3 GB, puede ejecutarse en CPU o en GPUs de gama baja para tareas de generacion por lotes, sin necesidad de infraestructura de servidor.
- Prototipado de tokenizadores atomwise: el checkpoint permite evaluar como afecta la tokenizacion atomwise frente a tokenizacion por caracteres en la validez de los SMILES generados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (4.755.840 parametros en fp32 equivalen a ~19 MB de pesos; el repo ocupa 0,3 GB por metadatos y otros artefactos). En fp16 o bf16, el uso de memoria es de decenas de MB, dominado por el contexto y los buffers de inferencia.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 o H100, aunque estas ultimas estan sobredimensionadas para este tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: la model card indica carga mediante `load_novomolgen` (funcion propia del proyecto NovoMolGen) sobre `transformers`. Los tags del Hub incluyen `text-generation-inference` y `endpoints_compatible`, lo que sugiere compatibilidad con TGI y con los endpoints gestionados de Hugging Face. No se documenta soporte explicito de llama.cpp, Ollama o vLLM, y en cualquier caso el escalado muP debe aplicarse manualmente si se usan esos motores.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento publicados para este checkpoint ni de una comparativa oficial con otros modelos quimicos de la misma categoria. A continuacion se listan alternativas de la misma familia o categoria con la informacion disponible:

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| NovoMolGen_qwen3_5m_smiles_atomwise_a5e3dc6f | 4.755.840 | no disponible | Apache 2.0 | Checkpoint preentrenado, tokenizacion atomwise, muP |
| Otros checkpoints NovoMolGen (misma familia) | no disponible | no disponible | Apache 2.0 | No se detallan en la informacion proporcionada |
| Modelos quimicos de generacion SMILES de terceros | no disponible | no disponible | no disponible | No se han identificado en la informacion proporcionada |

## Limitaciones y advertencias

- Escalado muP obligatorio: no se debe muestrear directamente con `AutoModelForCausalLM` sin aplicar `logit_mult = 384 / d_model = 2`. Omitir este factor produce una temperatura efectiva incorrecta y degrada la calidad de las moleculas generadas.
- Tamano muy reducido: con 4.755.840 parametros, la capacidad del modelo para capturar quimica compleja es limitada; es previsible una tasa de SMILES invalidos no despreciable que debe filtrarse en produccion.
- Riesgo de alucinacion quimica: el modelo puede generar cadenas SMILES sintacticamente validas pero quimicamente inestables o no sintetizables; toda molecula generada requiere validacion mediante herramientas de quimica computacional (RDKit, calculo de propiedades, reglas de validez).
- Idiomas: no se documenta soporte de lenguaje natural; el modelo esta especializado en SMILES y no debe usarse como asistente conversacional.
- Longitud de contexto: no disponible; se desconoce el maximo de tokens atomwise soportado, lo que limita el diseno de moleculas grandes.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero se recomienda revisar las obligaciones de atribucion y las condiciones del proyecto NovoMolGen para el codigo de carga (`load_novomolgen`).
- Datos de entrenamiento no documentados: no se conoce la composicion del dataset ni si existe sesgo hacia ciertas familias quimicas, lo que puede limitar la diversidad de las moleculas generadas.
- Adopcion muy baja: 0 descargas y 1 like en el Hub en el momento de la consulta; no hay evidencia de uso en produccion ni de validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_a5e3dc6f
- Repositorio del proyecto NovoMolGen: no disponible en la informacion proporcionada
- Paper o blog tecnico: no disponible en la informacion proporcionada
