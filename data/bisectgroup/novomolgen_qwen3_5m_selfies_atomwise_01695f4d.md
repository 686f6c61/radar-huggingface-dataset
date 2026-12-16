# bisectgroup/NovoMolGen_qwen3_5m_selfies_atomwise_01695f4d

## Resumen

NovoMolGen_qwen3_5m_selfies_atomwise_01695f4d es un checkpoint preentrenado de un modelo de lenguaje quimico de la familia NovoMolGen, publicado por bisectgroup. Se trata de un modelo de generacion de texto con arquitectura Qwen3 de tan solo 5,65 millones de parametros, especializado en generacion de moleculas representadas en formato SELFIES (representacion textual de moleculas) y entrenado con un objetivo atom-wise.

El modelo resuelve el problema de la generacion de moleculas validas y quimicamente plausibles mediante modelado de lenguaje autoregresivo sobre cadenas SELFIES. Su relevancia radica en que aplica parametrizacion muP (maximal-update parameterization) con anchura base 384, lo que permite escalar el modelo manteniendo hiperparametros transferibles; el checkpoint concreto tiene d_model = 192, por lo que requiere un multiplicador de readout logit_mult = 2.

Es un modelo muy pequeno (5,6 M de parametros) orientado a investigacion en generacion molecular y experimentacion con escalado muP, no a tareas generales de lenguaje. Licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3 (familia qwen3) con parametrizacion muP |
| Parametros totales | 5.649.408 (~5,65 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible (modelo de dominio quimico, no de lenguaje natural) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Modelo causal de tipo transformer basado en la arquitectura Qwen3, con dimension de modelo d_model = 192 y 5,65 millones de parametros totales. Se entrena bajo parametrizacion muP (maximal-update parameterization) con anchura base d_base = 384, lo que implica que la capa de readout debe escalarse con logit_mult = 384 / d_model = 2 en esta configuracion. El modelo opera sobre representacion molecular SELFIES con un objetivo atom-wise.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacable es el uso de muP para permitir transferencia de hiperparametros entre anchuras y el enfoque de modelado atom-wise sobre SELFIES. El autor advierte explicitamente de que no se debe muestrear con AutoModelForCausalLM sin aplicar el multiplicador de readout muP, ya que la temperatura efectiva de los logits seria incorrecta; debe cargarse via load_novomolgen, que instala el hook de escalado automaticamente.

## Capacidades

- Generacion autoregresiva de moleculas en formato SELFIES.
- Modelado de lenguaje quimico de dominio especifico (tags: chemistry, molecular-generation).
- Compatibilidad con la libreria transformers y text-generation-inference.
- Endpoints compatibles segun los tags del Hub.
- No se documentan capacidades de razonamiento general, codigo, matematicas, vision, tool calling ni agentes.
- No se documenta soporte multilingue de lenguaje natural.
- Capacidad especial: escalado muP del readout para mantener temperatura efectiva correcta al cambiar anchura.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo genera cadenas SELFIES que se convierten a moleculas validas para cribado virtual, aprovechando su entrenamiento especifico en quimica.
- Experimentacion con escalado muP: sirve como checkpoint de referencia para estudiar transferencia de hiperparametros entre anchuras (d_model 192 frente a base 384) en modelos pequenos.
- Generacion condicionada atom-wise: el objetivo atom-wise permite explorar generacion a nivel de atomo para tareas de diseno molecular controlado.
- Prototipado rapido en investigacion: con 5,65 M de parametros puede ejecutarse en CPU o GPU consumer para iterar sobre pipelines de generacion molecular.
- Base para fine-tuning en tareas quimicas especificas: al ser un checkpoint preentrenado con licencia Apache 2.0, puede adaptarse a conjuntos de moleculas objetivo.
- Integracion en pipelines de transformers/TGI: al ser compatible con text-generation-inference y endpoints, puede desplegarse como servicio de generacion molecular en un entorno de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en fp32 para los 5,65 M de parametros, mas overhead de activaciones; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090) o incluso CPU; no requiere A100 ni H100.
- Cabe en consumer GPU: si, en practicamente cualquier GPU moderna y en CPU.
- Opciones de despliegue: transformers (via load_novomolgen para el hook muP), text-generation-inference segun tags; no se documenta soporte GGUF/llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen_qwen3_5m_selfies_atomwise_01695f4d | 5,65 M | no disponible | Quimica (SELFIES) | Apache 2.0 | Hugging Face |
| Alternativas de generacion molecular | no disponible | no disponible | Quimica | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo critico de uso incorrecto: muestrear directamente con AutoModelForCausalLM sin el multiplicador muP (logit_mult = 2) produce logits con temperatura efectiva incorrecta; debe usarse load_novomolgen.
- Modelo de dominio quimico: no es un modelo de lenguaje natural general; no debe esperarse calidad en tareas de texto, codigo o razonamiento.
- Sesgos conocidos: no documentados, pero al ser un modelo de generacion molecular puede reflejar sesgos del dataset quimico de entrenamiento (no disponible).
- Riesgo de alucinacion: puede generar cadenas SELFIES quimicamente invalidas o no sintetizables; requiere validacion posterior.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantia.
- Caveat de produccion: checkpoint muy pequeno (5,65 M) con 0 descargas y 0 likes en el Hub; no hay evidencia de validacion externa ni benchmarks publicados.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_5m_selfies_atomwise_01695f4d
