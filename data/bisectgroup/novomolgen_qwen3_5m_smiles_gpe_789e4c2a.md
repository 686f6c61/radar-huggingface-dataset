# bisectgroup/NovoMolGen_qwen3_5m_smiles_gpe_789e4c2a

## Resumen

NovoMolGen es una familia de modelos de lenguaje quimico (chemical language models) preentrenados por bisectgroup para la generacion de moleculas representadas como cadenas SMILES. Este checkpoint concreto, `NovoMolGen_qwen3_5m_smiles_gpe_789e4c2a`, emplea una arquitectura basada en Qwen3 con aproximadamente 4,92 millones de parametros totales y una dimension de modelo (`d_model`) de 192, lo que lo situa en la categoria de modelos muy pequenos especializados en un dominio cientifico concreto.

El modelo se entrena bajo parametrizacion de actualizacion maxima (muP, maximal-update parameterization) con un ancho base `d_base = 384`, lo que permite escalar hiperparametros de forma transferible entre distintos tamanos de la familia. Esta es la caracteristica tecnica mas distintiva del checkpoint: requiere aplicar un multiplicador de lectura (`logit_mult = 384 / d_model = 2` para `d_model = 192`) para que la temperatura efectiva de muestreo sea correcta. No se debe usar directamente con `AutoModelForCausalLM` sin ese ajuste.

Es relevante para investigadores en quimica computacional y diseno de farmacos que necesitan modelos ligeros, desplegables en hardware modesto, para tareas de generacion y exploracion de espacio quimico. Su licencia Apache 2.0 facilita su integracion en pipelines de investigacion y produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only basada en Qwen3 (familia NovoMolGen) |
| Parametros totales | 4.922.304 (~4,92 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | No disponible (modelo de dominio quimico, no de lenguaje natural general) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3 (transformer decoder-only) adaptada al dominio quimico mediante la familia NovoMolGen. Con `d_model = 192` y ~4,92 M de parametros, se trata de un modelo compacto entrenado sobre representaciones SMILES de moleculas. La innovacion tecnica principal es el uso de muP (maximal-update parameterization) con ancho base `d_base = 384`, que permite transferir hiperparametros entre distintos tamanos de la familia sin reajuste. Para este checkpoint, el multiplicador de lectura de logits es `logit_mult = 384 / 192 = 2`, y debe aplicarse obligatoriamente mediante la funcion `load_novomolgen`, que instala el hook de escalado automaticamente.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset quimico, ni si se aplicaron tecnicas de RLHF o DPO. El sufijo `gpe` y el hash `789e4c2a` del identificador sugieren una configuracion experimental concreta dentro de la familia, pero su significado no esta documentado en la informacion disponible.

## Capacidades

- Generacion de moleculas en notacion SMILES (chemical language modeling).
- Exploracion y muestreo del espacio quimico mediante decodificacion autoregresiva.
- Modelado de secuencias quimicas con arquitectura transformer decoder-only.
- Compatible con `text-generation-inference` y endpoints compatibles segun los tags del Hub.
- Capacidad de razonamiento general, codigo o matematicas: no disponible (modelo de dominio especifico).
- Tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Generacion de moleculas candidatas para drug discovery: el modelo puede muestrear cadenas SMILES validas para construir librerias quimicas virtuales que alimenten cribados in silico, aprovechando su entrenamiento especifico en el dominio.
- Filtrado y priorizacion de espacio quimico: integrado en pipelines de quimica computacional para proponer estructuras con propiedades deseadas antes de simulaciones costosas de docking o dinamica molecular.
- Aumento de datos para modelos predictivos de propiedades: generar moleculas sinteticas que amplien datasets de entrenamiento de modelos de QSAR/QSPR.
- Investigacion en parametrizacion muP: el checkpoint sirve como caso de estudio reproducible para validar tecnicas de transferencia de hiperparametros entre anchos de modelo.
- Despliegue en entornos con recursos limitados: con ~4,92 M de parametros, puede ejecutarse en CPU o GPU consumer para experimentos de generacion masiva de SMILES.
- Prototipado rapido en pipelines de TGI: los tags `text-generation-inference` y `endpoints_compatible` permiten servirlo como endpoint estandar para aplicaciones de quimica generativa.
- Educacion e investigacion academica: modelo ligero y de licencia permisiva para demostrar conceptos de language modeling aplicado a quimica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (~20 MB de pesos) y menos aun en fp16/bf16; el repo ocupa 0,3 GB principalmente por ficheros auxiliares.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: `transformers` con la funcion `load_novomolgen` (obligatoria para aplicar el escalado muP), `text-generation-inference` (segun tags), endpoints compatibles del Hub.
- Latencia y throughput estimados: no disponibles; por el tamano del modelo se espera baja latencia, pero no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen_qwen3_5m_smiles_gpe_789e4c2a | ~4,92 M | No disponible | Quimica (SMILES) | Apache 2.0 | Hugging Face |
| Modelos comparables de generacion molecular | No disponible | No disponible | Quimica | No disponible | No disponible |

No se dispone de informacion sobre modelos comparables en la misma categoria dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo critico de uso incorrecto: muestrear directamente con `AutoModelForCausalLM` sin aplicar el multiplicador muP (`logit_mult = 2`) produce temperaturas efectivas incorrectas y degrada la calidad de las moleculas generadas. Es obligatorio usar `load_novomolgen`.
- Modelo de dominio muy especifico (quimica/SMILES): no debe esperarse capacidad de lenguaje natural general, codigo ni razonamiento fuera del dominio.
- Sesgos conocidos: no documentados, pero al entrenarse sobre datasets quimicos puede sobrerrepresentar ciertas clases de moleculas y sesgar la generacion hacia regiones concretas del espacio quimico.
- Riesgo de alucinacion: puede generar SMILES sintacticamente validos pero quimicamente inestables o no sintetizables; se requiere validacion con herramientas de quimica (RDKit, filtros de validez).
- Longitud de contexto no documentada: limita el uso en tareas que requieran secuencias largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar la procedencia de los datos de entrenamiento por posibles restricciones de datasets quimicos subyacentes.
- Caveat de produccion: el identificador incluye un hash experimental (`789e4c2a`) y el sufijo `gpe` sin documentar; conviene validar el comportamiento antes de desplegarlo en produccion.
- Idiomas soportados no disponibles: no apto para tareas multilingues.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_5m_smiles_gpe_789e4c2a
- Repositorio del autor en Hugging Face: https://huggingface.co/bisectgroup
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
