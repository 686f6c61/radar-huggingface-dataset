# 1jamesthompson1/Qwen3.8-27B-nz-wvs-full_string_distribution-overall

## Resumen

Este repositorio no contiene un modelo completo, sino un adaptador LoRA (Low-Rank Adaptation) entrenado sobre el modelo base Qwen/Qwen3.8-27B, un transformer denso de 27 mil millones de parametros desarrollado por el equipo Qwen de Alibaba. El adaptador ha sido producido por el usuario 1jamesthompson1 en el marco del proyecto AIML589, un trabajo de investigacion academica orientado al alineamiento de valores, y su proposito concreto es especializar el modelo base en la generacion de distribuciones de cadenas completas (full string distribution) sobre respuestas de alineamiento de valores de Nueva Zelanda.

El adaptador se ha entrenado sobre la configuracion full_string_distribution del subconjunto overall del dataset wvs-nz-value-alignment, derivado de la World Values Survey. Esto lo convierte en una herramienta de nicho para investigadores que estudian como los modelos de lenguaje reproducen distribuciones de opinion de una poblacion concreta, mas que en un modelo de proposito general. El entrenamiento se completo en 145 minutos y 3 segundos sobre una GPU NVIDIA RTX PRO 6000 Blackwell Workstation Edition.

La relevancia de esta ficha es doble: por un lado documenta un caso practico de fine-tuning PEFT con TRL sobre un modelo de 27B en hardware de estacion de trabajo; por otro, advierte de las limitaciones de un adaptador de investigacion con muy poca traccion (39 descargas, 0 likes) y sin evaluacion publicada de capacidades generales. No debe confundirse con un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Qwen/Qwen3.8-27B |
| Parametros totales | 318.767.104 parametros entrenables (adaptador LoRA); modelo base: 27B (no disponible el desglose exacto) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (el entrenamiento uso max_seq_length de 1024; el contexto nativo del base Qwen3.8-27B no se especifica en la informacion) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponibles |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, 1.275.137.464 bytes) |

## Arquitectura y entrenamiento

El adaptador emplea LoRA con rango 64 y alpha 128, dropout 0.05 y sin DoRA, aplicado sobre las capas del transformer Qwen3.8-27B. El entrenamiento se realizo con la libreria TRL (SFTTrainer) en precision bf16, con learning rate 2e-4, batch size 4, acumulacion de gradientes 4, 3 epocas y longitud maxima de secuencia de 1024 tokens. El comando exacto esta registrado en el repositorio: `finetune.py --model Qwen/Qwen3.8-27B --dataset full_string_distribution --subpopulation overall --upload-to-hf --lora-r 64 --lora-alpha 128`.

El dataset de entrenamiento es la configuracion full_string_distribution del subconjunto overall del dataset wvs-nz-value-alignment, que codifica respuestas de la World Values Survey para Nueva Zelanda como cadenas completas. La curva de entrenamiento muestra una loss inicial de 6,26 que desciende hasta aproximadamente 4,5-5,0 en las ultimas iteraciones registradas, mientras que la eval_loss baja de 1,35 a 1,20 en torno al paso 140, con un minimo de 1,2043 en el paso 140 y una ligera estabilizacion posterior. No se documenta uso de RLHF ni DPO, solo SFT supervisado. La innovacion tecnica destacable es el propio enfoque de modelar distribuciones de cadenas completas en lugar de respuestas unicas, util para estudiar la variabilidad de opinion generada.

## Capacidades

- Generacion de texto conversacional en el dominio de alineamiento de valores, heredada del modelo base Qwen3.8-27B y especializada mediante el adaptador.
- Modelado de distribuciones de respuestas (full string distribution): el adaptador esta entrenado para reproducir la distribucion de cadenas de respuesta observada en la subpoblacion overall de la encuesta, no una unica respuesta canonica.
- Razonamiento y codigo: capacidades potenciales del modelo base, no verificadas ni evaluadas en este adaptador.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada para el adaptador; depende del modelo base.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el dataset de entrenamiento es especifico de Nueva Zelanda y presumiblemente en ingles.
- Capacidades especiales (thinking mode, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineamiento de valores: el adaptador permite generar distribuciones de respuesta que imitan las opiniones de la poblacion neozelandesa en las preguntas de la World Values Survey, util para comparar la distribucion generada por el modelo con la distribucion real de la encuesta.
- Estudio de sesgos culturales: al estar entrenado sobre un subconjunto nacional concreto, sirve para analizar como un modelo de 27B se desplaza hacia patrones culturales especificos tras un SFT ligero.
- Reproducibilidad academica: el repositorio incluye el comando de entrenamiento, hiperparametros y log completo, lo que permite replicar el experimento en hardware similar (RTX PRO 6000 Blackwell) en unas 2,5 horas.
- Generacion de datos sinteticos de encuesta: el adaptador puede emplearse para aumentar muestras de respuestas simuladas en estudios piloto antes de lanzar trabajo de campo real, siempre con validacion estadistica posterior.
- Docencia y formacion en PEFT: es un ejemplo compacto (adaptador de 1,27 GB) de como aplicar LoRA con TRL sobre un modelo grande, util en cursos de fine-tuning.
- Analisis de sensibilidad a hiperparametros: al existir variantes del mismo autor para otras configuraciones y subpoblaciones del dataset, permite comparar el efecto de rango, subpoblacion y formato de datos sobre la distribucion generada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos numericos de rendimiento son las curvas de loss de entrenamiento y evaluacion (eval_loss minima de 1,2043 en el paso 140), que no son comparables con metricas estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en si ocupa 1,27 GB, pero requiere cargar el modelo base Qwen3.8-27B. En bf16 el base necesita aproximadamente 54 GB de VRAM; en cuantizacion de 8 bits, unos 27-30 GB; en 4 bits, unos 14-16 GB (estimaciones orientativas, no confirmadas en la informacion).
- GPU recomendadas: A100 80 GB, H100 80 GB o RTX PRO 6000 Blackwell (48 GB o 96 GB segun variante) para bf16 sin cuantizar. Para cuantizacion 4 bits, una RTX 4090 de 24 GB podria ser suficiente, aunque no esta verificado.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) o RTX 3090 (24 GB) solo con cuantizacion agresiva del modelo base; el adaptador no incluye pesos cuantizados.
- Opciones de despliegue: transformers + peft para cargar el adaptador; vLLM y TGI soportan LoRA dinamico, aunque la compatibilidad con este adaptador concreto no esta documentada; llama.cpp y Ollama requeririan fusionar el adaptador con el base y convertir a GGUF, paso no documentado por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este adaptador (Qwen3.8-27B + LoRA) | 318,7 M entrenables sobre base 27B | no disponible | CC BY-SA 4.0 | Hugging Face, 39 descargas | Especializado en WVS Nueva Zelanda |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | no disponible en la informacion | Hugging Face | Modelo generalista sin especializar |
| Otras variantes del mismo autor (wvs-nz-value-alignment) | adaptadores LoRA similares | no disponible | CC BY-SA 4.0 | Hugging Face | Distintas subpoblaciones y configuraciones del mismo dataset |
| Alternativas genericas de alineamiento de valores | no disponible | no disponible | no disponible | no disponible | No se dispone de comparadores directos en la informacion |

No se conocen modelos directamente comparables en la informacion proporcionada; la comparativa mas util es contra el modelo base y contra las demas variantes del mismo proyecto.

## Limitaciones y advertencias

- Nicho muy especifico: el adaptador esta entrenado unicamente sobre la configuracion full_string_distribution y la subpoblacion overall de Nueva Zelanda; no debe esperarse calidad generalista.
- Riesgo de alucinacion elevado fuera del dominio: al ser un SFT de 3 epocas sobre un dataset acotado, el modelo puede degradar capacidades del base en tareas ajenas al alineamiento de valores.
- Sesgos conocidos: el adaptador reproduce deliberadamente los sesgos y la distribucion de opinion de una subpoblacion concreta; usarlo como oraculo de opinion seria metodologicamente incorrecto.
- Limitaciones de contexto: el entrenamiento uso secuencias de 1024 tokens, lo que puede limitar el comportamiento en conversaciones largas aunque el base soporte mas contexto.
- Idiomas: no se documentan idiomas soportados; el dataset es de Nueva Zelanda y probablemente en ingles, con posible degradacion en castellano.
- Licencia CC BY-SA 4.0: permite uso comercial pero impone compartir bajo la misma licencia las obras derivadas, lo que puede ser incompatible con productos propietarios. Ademas, la licencia del modelo base Qwen debe respetarse por separado.
- Falta de evaluacion: no hay benchmarks publicados, ni evaluacion humana, ni pruebas de seguridad; no es apto para produccion sin validacion adicional.
- Traccion minima: 39 descargas y 0 likes indican poca validacion por parte de la comunidad.
- Fecha de creacion futura (2026-08-22) en los metadatos, lo que sugiere que los datos del repositorio deben tratarse con cautela.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/1jamesthompson1/Qwen3.8-27B-nz-wvs-full_string_distribution-overall
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset: https://huggingface.co/datasets/1jamesthompson1/wvs-nz-value-alignment
- Proyecto AIML589: https://github.com/1jamesthompson1/AIML589
- Coleccion wvs-nz-value-alignment: https://huggingface.co/collections/wvs-nz-value-alignment
