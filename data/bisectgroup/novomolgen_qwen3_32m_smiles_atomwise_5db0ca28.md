# bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_5db0ca28

## Resumen

NovoMolGen_qwen3_32m_smiles_atomwise_5db0ca28 es un checkpoint de modelo de lenguaje quimico de tipo causal (arquitectura Qwen3) desarrollado por bisectgroup, disenado para la generacion de moleculas representadas como cadenas SMILES. Con 31.928.064 parametros (aproximadamente 32M) y una anchura de modelo (`d_model`) de 384, se trata de un modelo compacto orientado a tareas de generacion molecular atomwise, entrenado bajo parametrizacion de actualizacion maxima (muP) con anchura base `d_base = 384`.

El modelo se distribuye en formato safetensors bajo licencia Apache 2.0 y es compatible con la libreria transformers y con text-generation-inference. Su relevancia radica en su naturaleza especializada: no es un LLM de proposito general, sino un modelo de dominio quimico pensado para pipelines de descubrimiento de farmacos y generacion de moleculas validas.

Es importante destacar que el checkpoint requiere cargarse mediante la utilidad `load_novomolgen` del repositorio del autor para aplicar correctamente el escalado de lectura muP (`logit_mult = 384 / d_model`); para este checkpoint concreto, `d_model = 384`, el multiplicador es 1, pero la carga directa con `AutoModelForCausalLM` no esta recomendada por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Qwen3 (text-generation) |
| Parametros totales | 31.928.064 (aproximadamente 32M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio: SMILES quimicos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Anchura del modelo (d_model) | 384 |
| Parametrizacion | muP (maximal-update parameterization), d_base = 384 |
| Libreria | transformers |
| Tamano del repo | 0.1 GB |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer causal de tipo Qwen3 con 31.928.064 parametros y `d_model = 384`. Ha sido entrenado bajo parametrizacion de actualizacion maxima (muP) con anchura base `d_base = 384`, una tecnica que permite transferir hiperparametros optimos entre distintas anchuras de modelo. El autor especifica que la lectura de logits debe escalarse como `logits = raw_logits * (384.0 / d_model)`; para este checkpoint el multiplicador es 1.

El sufijo del nombre (`smiles_atomwise`) indica que el modelo opera sobre representaciones SMILES de moleculas en modalidad atomwise, es decir, generando o procesando moleculas atomo a atomo en notacion de cadena. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto en el dominio de la quimica, especificamente cadenas SMILES de moleculas.
- Generacion molecular atomwise (construccion de moleculas atomo a atomo en notacion SMILES).
- Modelo de lenguaje causal de proposito general en arquitectura Qwen3, aunque su entrenamiento y uso previsto son de dominio quimico.
- Compatible con text-generation-inference y con endpoints compatibles.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el dominio es notacion SMILES, no lenguaje natural).
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Generacion de moleculas candidatas para descubrimiento de farmacos: el modelo produce cadenas SMILES validas que pueden filtrarse y evaluarse en pipelines de docking molecular o prediccion de propiedades, aprovechando su entrenamiento especifico en notacion quimica.
- Aumento de datos en quimioinformatica: generar variantes de moleculas similares a un conjunto semilla para ampliar datasets de entrenamiento de modelos predictivos de propiedades (ADMET, toxicidad, solubilidad).
- Exploracion de espacio quimico: muestrear moleculas novedosas en regiones del espacio SMILES poco representadas, con el escalado muP correctamente aplicado para controlar la temperatura efectiva de muestreo.
- Integracion en pipelines de generacion condicionada: al ser un modelo causal de 32M, puede afinarse (fine-tuning) sobre subconjuntos especificos (por ejemplo, inhibidores de una diana concreta) con coste computacional bajo.
- Prototipado rapido en entornos con recursos limitados: su tamano de 0.1 GB permite desplegarlo en GPU de consumo o incluso CPU para experimentacion inicial en generacion molecular.
- Servicio de generacion via text-generation-inference: el checkpoint es compatible con TGI y endpoints compatibles, lo que facilita su despliegue como API de generacion de SMILES en infraestructura existente.
- Validacion de pipelines muP: al ser un checkpoint con `d_model = 384` igual a `d_base`, sirve como referencia para verificar la implementacion correcta del hook de escalado de lectura muP en `load_novomolgen`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de aproximadamente 32M de parametros en safetensors (repo de 0.1 GB), la inferencia en precision completa (fp32) requiere del orden de 128 MB de pesos, mas memoria para activaciones y cache KV; en fp16/bf16 aproximadamente 64 MB de pesos.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requiere A100 ni H100. Una RTX 4090, RTX 3090 o incluso GPUs de gama media (RTX 3060, T4) sobran para este tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo con al menos 1-2 GB de VRAM libre, y tambien en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: transformers (carga via `load_novomolgen` segun el autor), text-generation-inference (TGI) y endpoints compatibles. No se menciona soporte explicito de llama.cpp, Ollama o vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia estructural, el checkpoint pertenece a la familia NovoMolGen (variantes Qwen3 de distinto tamano y configuracion, segun el nombre del repositorio), pero no se aportan datos de rendimiento ni especificaciones de esas variantes.

## Limitaciones y advertencias

- Carga obligatoria via `load_novomolgen`: el autor advierte explicitamente de que no se debe muestrear directamente con `AutoModelForCausalLM` sin aplicar el multiplicador de lectura muP (`logit_mult = 384 / d_model`), o la temperatura efectiva de los logits sera incorrecta en anchuras distintas de 384.
- Dominio restringido: el modelo esta entrenado para generacion molecular en notacion SMILES; no es un LLM de proposito general y su uso fuera de quimica no esta respaldado.
- Riesgo de generar SMILES invalidos: como todo modelo generativo sobre notacion quimica, puede producir cadenas sintacticamente incorrectas o moleculas quimicamente inestables; se recomienda validacion con RDKit u otra herramienta de quimioinformatica antes de usar las salidas.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto o idioma: no disponible; no se especifica longitud de contexto ni cobertura linguistica.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de licencia; no se identifican restricciones adicionales en la informacion disponible.
- Caveat de produccion: el checkpoint tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que sugiere que es un artefacto reciente o poco validado por la comunidad; conviene evaluar su calidad antes de integrarlo en produccion.
- Dependencia de codigo externo: la carga requiere utilidades del repositorio del autor (`src.utils.runtime`), no incluidas en el paquete estandar de transformers.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_5db0ca28
