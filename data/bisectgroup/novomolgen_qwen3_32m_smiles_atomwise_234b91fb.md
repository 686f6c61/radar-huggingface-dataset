# bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_234b91fb

## Resumen

NovoMolGen es una familia de modelos de lenguaje quimico desarrollada por bisectgroup, orientada a la generacion de moleculas representadas como cadenas SMILES. Este checkpoint concreto, `NovoMolGen_qwen3_32m_smiles_atomwise_234b91fb`, emplea la arquitectura Qwen3 con 31.928.064 parametros y una anchura de modelo (`d_model`) de 384, y se distribuye en formato safetensors bajo licencia Apache 2.0.

El modelo se ha entrenado bajo parametrizacion de actualizacion maxima (muP, maximal-update parameterization) con anchura base `d_base = 384`, lo que permite escalar hiperparametros de forma consistente entre distintos tamanos de la familia. La model card advierte de forma explicita de que la lectura de logits requiere aplicar un multiplicador muP (`logit_mult = 384 / d_model`), que en este checkpoint es 1 al coincidir `d_model` con `d_base`.

Su relevancia radica en que ofrece un modelo pequeno (aproximadamente 32 millones de parametros) y ligero (repo de 0,1 GB) para generacion molecular, disenable en GPU de consumo y facilmente integrable en pipelines de descubrimiento de farmacos o quimica computacional. Es un checkpoint preentrenado, no afinado para una tarea concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) |
| Parametros totales | 31.928.064 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible (modelo de lenguaje quimico, no de lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer decoder-only con atencion causal estandar, configurado con `d_model = 384` y 31.928.064 parametros totales. Se entrena bajo muP (maximal-update parameterization) con anchura base `d_base = 384`, una tecnica que permite transferir hiperparametros (tasa de aprendizaje, inicializacion, escalado de logits) entre modelos de distinta anchura de la misma familia sin reajuste manual.

La model card indica que se trata de un checkpoint preentrenado de la familia NovoMolGen, con la tarea de generacion de moleculas en representacion SMILES y una variante de tokenizacion "atomwise". No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron etapas de RLHF o DPO. La innovacion tecnica destacable es el escalado muP del readout: los logits en bruto deben multiplicarse por `384 / d_model` para obtener la temperatura efectiva correcta; en este checkpoint el factor es 1, pero la carga debe hacerse mediante `load_novomolgen` para que el hook de escalado quede instalado correctamente.

## Capacidades

- Generacion de moleculas en formato SMILES mediante modelado autoregresivo de texto.
- Tokenizacion atomwise, orientada a representar atomos y enlaces de forma consistente.
- Generacion de texto condicionada por prompt (pipeline `text-generation`).
- Compatible con `transformers`, `text-generation-inference` y `endpoints_compatible`.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento.
- Capacidades multilingues: no aplica / no disponible (dominio quimico).

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo puede muestrear SMILES novedosos a partir de prompts o prefijos, sirviendo como generador en un pipeline de virtual screening previo al filtrado por propiedades ADMET.
- Aumento de datos para modelos predictivos de propiedades: generar moleculas sinteticas validas para ampliar datasets de entrenamiento de modelos de QSAR o prediccion de toxicidad.
- Exploracion de espacio quimico en quimica computacional: muestreo masivo de estructuras para analizar cobertura de espacio quimico o diversidad estructural.
- Prototipado rapido en entornos con recursos limitados: al tener ~32 M de parametros y un repo de 0,1 GB, cabe en GPU de consumo y permite iterar en portatiles o estaciones de trabajo sin cluster.
- Base para fine-tuning especifico: al ser un checkpoint preentrenado, puede afinarse para tareas como generacion condicionada a dianas, familias quimicas concretas o propiedades objetivo.
- Integracion en servicios de inferencia: compatible con TGI y endpoints, puede desplegarse como microservicio de generacion molecular dentro de una plataforma de quimica asistida por IA.
- Educacion e investigacion metodologica: util como referencia para estudiar escalado muP en modelos de dominio cientifico de pequeno tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (32 M de parametros); aproximadamente 0,2-0,5 GB en fp16/bf16, mas overhead de activaciones y KV cache.
- GPU recomendadas: cualquier GPU moderna; no requiere A100 ni H100. Funciona en RTX 3060, RTX 4090, T4, L4 y similares.
- Cabe holgadamente en GPU de consumo e incluso en CPU para inferencia de baja latencia.
- Opciones de despliegue: `transformers` (via `load_novomolgen`), `text-generation-inference` (TGI) y endpoints compatibles. No se documenta soporte GGUF, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NovoMolGen qwen3 32M (este) | 31,9 M | no disponible | Apache 2.0 | Hugging Face | SMILES atomwise, muP |
| Otros modelos de generacion molecular SMILES | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Es un checkpoint preentrenado, no afinado: la calidad de generacion para tareas concretas puede requerir fine-tuning.
- Riesgo de generar SMILES sintacticamente invalidos o moleculas quimicamente inestables; se recomienda validacion con RDKit u herramientas equivalentes antes de uso downstream.
- La carga directa con `AutoModelForCausalLM` sin aplicar el multiplicador muP produce logits con temperatura efectiva incorrecta; debe usarse `load_novomolgen`.
- No se documentan sesgos especificos, pero el modelo refleja la distribucion del dataset de entrenamiento, no disponible en la informacion.
- No se especifica longitud de contexto ni idiomas; no debe asumirse soporte de lenguaje natural.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar atribuciones y condiciones del proyecto NovoMolGen.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; se trata de un checkpoint reciente o poco difundido, sin validacion comunitaria publica.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_234b91fb
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
