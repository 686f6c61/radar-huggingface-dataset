# bisectgroup/NovoMolGen_qwen3_300m_smiles_gpe_bcbd8412

## Resumen

NovoMolGen_qwen3_300m_smiles_gpe_bcbd8412 es un checkpoint preentrenado de un modelo de lenguaje químico (chemical language model) desarrollado por bisectgroup, orientado a la generacion de moleculas en representacion SMILES. Se basa en la arquitectura Qwen3 con aproximadamente 299,3 millones de parametros y se distribuye en formato safetensors bajo licencia Apache 2.0.

El modelo ha sido entrenado bajo parametrizacion de actualizacion maxima (muP, maximal-update parameterization) con una anchura base `d_base = 384`, lo que introduce un requisito critico de escalado en la lectura de logits (`logit_mult = 384 / d_model`; para este checkpoint con `d_model = 1024`, el multiplicador es 0,375). Esta particularidad lo hace relevante para investigadores en drug discovery y quimica computacional que necesitan modelos de generacion molecular reproducibles y de tamano contenido, aunque exige cargarlo mediante utilidades especificas (`load_novomolgen`) para no degradar la calidad del muestreo.

Su interes actual radica en ser un ejemplo de aplicacion de tecnicas de parametrizacion escalable (muP) a dominios cientificos especializados, con un modelo pequeno (300M) que puede ejecutarse en hardware modesto y que sirve como base para fine-tuning en tareas de generacion molecular.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only basada en Qwen3, entrenada con muP (`d_base = 384`) |
| Parametros totales | 299.303.168 (~299,3M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no especificada por el autor) |
| Idiomas soportados | no disponible (modelo de dominio quimico, no de lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer decoder-only derivada de Qwen3, con `d_model = 1024` y aproximadamente 299,3 millones de parametros. La innovacion tecnica principal es el entrenamiento bajo parametrizacion muP (maximal-update parameterization) con anchura base `d_base = 384`, lo que permite transferir hiperparametros entre anchuras de modelo. Como consecuencia, la lectura de logits debe escalarse con el factor `logit_mult = 384 / d_model = 0,375` en este checkpoint; de lo contrario, la temperatura efectiva del muestreo resulta incorrecta. El autor proporciona la funcion `load_novomolgen`, que instala automaticamente un hook de escalado de logits.

El dominio de entrenamiento es la generacion de moleculas en formato SMILES (tag `smiles` en el identificador del checkpoint), con el sufijo `gpe` en el nombre que sugiere una fase o configuracion especifica de entrenamiento no detallada en la model card. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto en dominio quimico: produce cadenas SMILES validas correspondientes a moleculas.
- Modelado de lenguaje autoregresivo sobre representaciones moleculares.
- Generacion condicionada por prompt (pipeline `text-generation`), lo que permite tareas de continuacion o generacion guiada en espacio SMILES.
- Compatible con text-generation-inference y endpoints (tags `text-generation-inference`, `endpoints_compatible`).
- No se documentan capacidades de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingues ni de vision o audio.
- No se documenta un modo de razonamiento (thinking mode) ni etiquetas think.

## Casos de uso

- Generacion de moleculas candidatas en drug discovery: el modelo genera SMILES a partir de prompts o prefijos, util como generador de bibliotecas quimicas iniciales para cribado virtual.
- Fine-tuning para quimica medicinal: al ser un checkpoint preentrenado de 300M con licencia Apache 2.0, sirve como base para ajuste en tareas especificas (generacion condicionada a propiedades, scaffolds, etc.).
- Aumento de datos en pipelines de ML quimico: generacion de moleculas sinteticas para ampliar datasets de entrenamiento de modelos de prediccion de propiedades.
- Exploracion de espacio quimico en investigacion academica: muestreo de moleculas bajo temperatura controlada (aplicando correctamente el multiplicador muP) para estudiar distribuciones aprendidas.
- Prototipado en entornos con hardware limitado: con ~300M de parametros, es viable ejecutar inferencia en GPU consumer o incluso CPU para experimentos exploratorios.
- Integracion en servicios de generacion via TGI: el tag `text-generation-inference` y `endpoints_compatible` permiten desplegarlo como endpoint de generacion de texto para aplicaciones quimicas internas.
- Estudio de tecnicas muP: como ejemplo reproducible de aplicacion de muP a modelos de dominio cientifico, util para investigacion en escalado de hiperparametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): ~1,2 GB para 299,3M de parametros; en fp16/bf16: ~0,6 GB; en cuantizacion de 8 bits: ~0,3 GB; en 4 bits: ~0,15-0,2 GB (estimaciones teoricas a partir del numero de parametros, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente en fp16; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo es demasiado pequeno para aprovechar GPUs de gama alta.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer moderna (incluso integradas con suficiente memoria) y es viable en CPU.
- Opciones de despliegue: transformers (via `load_novomolgen`), text-generation-inference (tag `text-generation-inference`), endpoints compatibles. No se documenta soporte explicito para vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles.
- Nota critica: el tamano del repo es de 18,0 GB, muy superior al de los pesos del modelo (~0,6-1,2 GB), lo que sugiere la inclusion de multiples revisiones o artefactos adicionales; conviene revisar el contenido del repo antes de descargarlo.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada. Como referencia estructural, cualquier modelo de generacion molecular basado en transformers de ~300M (por ejemplo, variantes de GPT quimicos o modelos SMILES de tamano similar) seria el grupo comparable, pero no se aportan cifras para comparar parametros, contexto, rendimiento ni licencia.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_300m_smiles_gpe_bcbd8412 | ~299,3M | no disponible | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Requisito critico de muP: muestrear con `AutoModelForCausalLM` sin aplicar el multiplicador `logit_mult = 384 / 1024 = 0,375` produce logits con temperatura efectiva incorrecta. Es obligatorio cargar con `load_novomolgen`.
- Sesgos conocidos: no documentados, pero al ser un modelo entrenado sobre un dataset quimico no especificado, puede reflejar sesgos del corpus (sesgo hacia ciertos scaffolds o familias quimicas).
- Riesgo de alucinacion: como modelo generativo de SMILES, puede producir cadenas sintacticamente invalidas o moleculas quimicamente inestables; se requiere validacion con herramientas de quimica computacional (RDKit u equivalentes) antes de cualquier uso real.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el modelo es de dominio quimico, no un modelo de lenguaje natural multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el uso en produccion farmaceutica o clinica requeriria validacion regulatoria adicional independiente de la licencia.
- Caveat de produccion: el repo ocupa 18,0 GB para un modelo de ~300M, lo que indica artefactos extra (posibles checkpoints intermedios o revisiones); verificar antes de desplegar. Las descargas son muy bajas (16) y no hay likes, por lo que el modelo no ha sido ampliamente validado por la comunidad.
- No se documentan datos de entrenamiento, dataset ni evaluacion, lo que dificulta auditar su comportamiento.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_300m_smiles_gpe_bcbd8412
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
