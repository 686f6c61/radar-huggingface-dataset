# Jitheswar/Qwen4-35B-A3B-Ludwig

## Resumen

Qwen4-35B-A3B-Ludwig es una variante "abliterated" (decensurada) del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario independiente Jitheswar. El objetivo declarado es eliminar los comportamientos de rechazo del modelo original preservando sus capacidades de razonamiento, generacion de codigo, vision y generacion multilingue. Se distribuye con licencia Apache 2.0 y pesos en BF16 mas un conjunto amplio de cuantizaciones GGUF.

Tecnicamente es un transformer MoE con capacidad vision-language (pipeline image-text-to-text). La nomenclatura "35B-A3B" sugiere 35 mil millones de parametros totales con aproximadamente 3 mil millones activos por token, aunque el recuento real de safetensors en el repositorio asciende a 55.964.637.040 parametros, discrepancia que conviene verificar antes de planificar el despliegue.

La modificacion se realizo mediante Heretic (fork comunitario de Vinay-Umrethe), aplicando Arbitrary-Rank Ablation (ARA) sin entrenamiento sobre los pesos BF16 originales, con busqueda multiobjetivo Optuna TPE de 200 trials que co-minimiza tasa de rechazo y divergencia KL respecto al modelo base. Es relevante para quienes necesitan un modelo multimodal sin filtros de rechazo y con la flexibilidad de la licencia Apache 2.0, asumiendo los riesgos asociados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capacidad vision-language (qwen4_moe) |
| Parametros totales | 55.964.637.040 (segun safetensors); la nomenclatura del nombre indica 35B |
| Parametros activos | Aproximadamente 3B (segun el sufijo A3B del nombre; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (merged), GGUF: Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, IQ3_M, IQ2_M, IQ2_XXS, IQ1_M |
| Idiomas soportados | Ingles, telugu, hindi, chino, espanol, frances (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) y GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con entrada multimodal de imagen y texto. Esta variante no introduce cambios estructurales: parte de los pesos BF16 originales sin cuantizar y aplica unicamente una modificacion en el espacio de pesos.

El metodo empleado es Heretic v2.2.0.dev0 (fork de Vinay-Umrethe), que implementa Arbitrary-Rank Ablation (ARA) sin entrenamiento. La configuracion concreta incluye `preserve_row_magnitudes=true`, `lora_rank=64`, `n_optimization_steps=8`, `max_iter=25` y semilla 42, con busqueda Optuna TPE de 200 trials que co-minimiza la tasa de rechazo y la divergencia KL respecto al modelo original; se selecciono un checkpoint del frente de Pareto equilibrado. El resultado se exporto fusionado en BF16 en la raiz del repositorio. Las cuantizaciones GGUF se generaron a posteriori de forma independiente, con un corpus de calibracion imatrix que cubre razonamiento, codigo y varios idiomas. No se realizo fine-tuning sobre datos daninos.

## Capacidades

- Generacion de texto y razonamiento multi-paso, preservando el comportamiento del modelo base segun las pruebas del autor.
- Generacion de codigo.
- Vision-language: procesamiento conjunto de imagen y texto (pipeline image-text-to-text).
- Generacion multilingue en ingles, telugu, hindi, chino, espanol y frances.
- Comportamiento decensurado: responde a peticiones que el modelo original rechaza.
- Capacidades MoE de generacion del modelo base.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes: no confirmado en la informacion disponible.
- Modo thinking: no confirmado en la informacion disponible.

## Casos de uso

- Investigacion sobre alineacion y rechazo: permite estudiar como la ablacion de direcciones de rechazo afecta al comportamiento del modelo comparando salidas con el Qwen4-35B-A3B original, usando el checkpoint BF16 fusionado y el corpus de benchmarks incluido.
- Analisis de contenido sensible en entornos controlados: util para equipos de seguridad que necesitan generar y clasificar contenido que el modelo base rechazaria, con registro de salidas y revision humana.
- Procesamiento multimodal de documentos: al ser image-text-to-text, puede extraer y razonar sobre informacion de imagenes y texto combinados en pipelines internos.
- Generacion de codigo en produccion: el modelo conserva capacidades de codigo del base; puede integrarse en flujos de asistencia al desarrollo, aunque requiere validacion propia al no haber benchmarks publicados.
- Traduccion y atencion multilingue: cubre seis idiomas declarados, adecuado para prototipos de soporte en ingles, espanol, frances, chino, hindi y telugu.
- Despliegue en hardware limitado mediante GGUF: las cuantizaciones IQ2_XXS e IQ1_M permiten ejecutar el modelo con llama.cpp en equipos con VRAM reducida, a costa de perdida de calidad.
- Experimentacion con tecnicas de ablacion: sirve como referencia practica de Heretic/ARA para replicar el metodo sobre otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente "Benchmarks pending" y remite a `benchmarks/capability_benchmark.json` en el repositorio, con comparaciones cualitativas por prompt frente al modelo original, pero sin cifras de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 112 GB solo para pesos (55.964 millones de parametros x 2 bytes), mas overhead de activaciones y cache KV; requiere multiples GPU o nodos de alta memoria.
- GPU recomendadas para BF16: H100 80 GB en configuracion multi-GPU, A100 80 GB multi-GPU; una sola GPU de 80 GB no es suficiente para los pesos completos.
- Cuantizaciones GGUF: Q8_0 ronda los 60 GB, Q4_K_M aproximadamente 34 GB, IQ2_XXS en torno a 15-18 GB (estimaciones a partir del recuento de parametros; no confirmadas por el autor).
- GPU de consumo: las variantes IQ2/IQ3 podrian caber en RTX 4090 (24 GB) o RTX 3090 (24 GB) con offload parcial a CPU; Q4_K_M requiere 32-48 GB, viable en dos RTX 4090 o una RTX A6000.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM y TGI para safetensors BF16 en servidor; transformers como libreria de referencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Ludwig | 55,96B (nominal 35B) | no disponible | imagen-texto | Apache 2.0 | Variante abliterated, sin benchmarks publicados |
| Qwen4-35B-A3B (base) | 35B (nominal) | no disponible | imagen-texto | Apache 2.0 | Modelo original con rechazos activos; referencia directa |
| Otras variantes abliterated de la familia Qwen | no disponible | no disponible | texto o multimodal | variable | No se dispone de datos verificables en la informacion proporcionada |

No se dispone de informacion suficiente para comparar con alternativas de otros desarrolladores en terminos de rendimiento medido.

## Limitaciones y advertencias

- El modelo puede generar contenido inseguro o danino; la ablacion elimina los rechazos y no se ha realizado entrenamiento de seguridad compensatorio.
- No hay benchmarks publicados: el rendimiento real frente al modelo base es desconocido mas alla de las pruebas cualitativas del autor.
- Discrepancia entre el nombre (35B) y el recuento de safetensors (55,96B): verificar el tamano real antes de dimensionar hardware.
- Riesgo de alucinacion no cuantificado; la modificacion de pesos puede degradar la coherencia en tareas de razonamiento.
- La longitud de contexto no esta documentada.
- Idiomas declarados limitados a seis; el rendimiento fuera de ellos no esta evaluado.
- Licencia Apache 2.0 permite uso comercial, pero el despliegue de un modelo decensurado exige revision legal y de politicas de contenido propia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad.
- La model card menciona el fallecimiento del autor original de Heretic y el uso de un fork comunitario; conviene revisar el estado de mantenimiento del metodo.
- El modelo se publico en 2026-12-07, por lo que la informacion sobre su comportamiento es muy reciente y escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jitheswar/Qwen4-35B-A3B-Ludwig
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Heretic (fork comunitario de Vinay-Umrethe): https://github.com/Vinay-Umrethe/heretic
- Heretic original de Philipp Emanuel Weidmann: https://github.com/p-e-w/heretic
