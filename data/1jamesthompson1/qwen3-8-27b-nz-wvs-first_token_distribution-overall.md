# 1jamesthompson1/Qwen3.8-27B-nz-wvs-first_token_distribution-overall

## Resumen

Este repositorio no contiene un modelo completo, sino un adaptador LoRA entrenado sobre el modelo base Qwen/Qwen3.8-27B. Lo publica el usuario 1jamesthompson1 como parte del proyecto AIML589, un trabajo académico sobre alineamiento de valores aplicado al contexto neozelandés. El adaptador se ha afinado con la configuración `first_token_distribution` del dataset `wvs-nz-value-alignment`, en la subpoblación `overall`, es decir, para modelar la distribución del primer token de respuesta en encuestas de valores de la World Values Survey para Nueva Zelanda.

El interés de esta ficha es acotado: no se trata de un modelo generalista que compita con los grandes lanzamientos, sino de un artefacto de investigación reproducible que documenta un experimento de fine-tuning supervisado (SFT) con LoRA de rango 64 sobre un modelo de 27 mil millones de parámetros. El adaptador ocupa 1,27 GB en disco y añade 318.767.104 parámetros entrenables, lo que permite reproducir el experimento con un coste de cómputo moderado (27 minutos y 42 segundos en una NVIDIA RTX PRO 6000 Blackwell Workstation Edition).

La relevancia actual reside en su utilidad como referencia metodológica: muestra cómo adaptar un modelo grande a una tarea de distribución de probabilidad sobre respuestas tipo encuesta, con hiperparámetros documentados y una traza de entrenamiento completa. No obstante, la información pública es escasa en cuanto a evaluación cualitativa, idiomas soportados y rendimiento en benchmarks estándar, por lo que debe tratarse como un artefacto de investigación más que como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen/Qwen3.8-27B; rango 64, alpha 128, dropout 0.05, sin DoRA |
| Parametros totales | 318.767.104 parametros entrenables en el adaptador; el modelo base Qwen3.8-27B no se distribuye en este repositorio |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 1024 tokens durante el entrenamiento (max seq length); la ventana nativa del modelo base no se detalla en la informacion proporcionada |
| Tipos de cuantizacion | no disponible; el adaptador se entrena en bf16 y los pesos se publican en safetensors |
| Idiomas soportados | no disponible |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); tamano del repositorio 7,7 GB, adaptador 1.275.137.464 bytes |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.8-27B, un transformer decoder-only del que no se detallan en la informacion proporcionada ni el numero exacto de capas, ni la composicion del dataset de preentrenamiento, ni si emplea mezcla de expertos. Lo que si se documenta con precision es el procedimiento de ajuste: fine-tuning supervisado (SFT) con la libreria TRL y PEFT, LoRA de rango 64 y alpha 128, dropout 0,05, learning rate 2e-4 con scheduler de calentamiento y decaimiento, batch size 4 con acumulacion de gradientes 4 (batch efectivo 16), tres epochs y longitud maxima de secuencia de 1024 tokens. El entrenamiento se ejecuto en bf16 sobre una NVIDIA RTX PRO 6000 Blackwell Workstation Edition en 27 minutos y 42 segundos.

El dataset empleado es la configuracion `first_token_distribution` de `wvs-nz-value-alignment`, restringida a la subpoblacion `overall`. La traza de entrenamiento muestra una loss que desciende desde 1,475 en el paso 10 hasta valores en torno a 1,19-1,23 hacia el paso 140, con una eval_loss que baja de 1,397 a aproximadamente 1,185 en el mismo tramo. El grad_norm se mantiene bajo (0,16-1,68), lo que sugiere estabilidad en el ajuste. No se documenta el numero total de tokens de entrenamiento ni la composicion exacta del dataset mas alla de su nombre y configuracion. Tampoco se indica si hubo RLHF, DPO o tecnicas de decodificacion especulativa; el unico mecanismo de adaptacion es el LoRA supervisado.

## Capacidades

- Generacion de texto conversacional: hereda las capacidades del modelo base Qwen3.8-27B, si bien el adaptador esta especializado en la distribucion del primer token de respuesta en encuestas de valores.
- Modelado de distribuciones de primer token: la configuracion `first_token_distribution` sugiere que el adaptador se entrena para predecir la probabilidad del primer token de respuesta, util para simular respuestas agregadas de poblaciones.
- Alineamiento de valores en contexto neozelandes: el dataset `wvs-nz-value-alignment` apunta a respuestas alineadas con la World Values Survey para Nueva Zelanda.
- Fine-tuning reproducible: el comando exacto de entrenamiento y los hiperparametros estan documentados en la model card y en `finetune_config.json`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; los idiomas no se listan en los metadatos.
- Capacidades especiales (thinking mode, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineamiento de valores: el adaptador permite reproducir el experimento de ajuste de un modelo grande a las distribuciones de respuesta de la World Values Survey en Nueva Zelanda, sirviendo como linea base para comparar metodos de alineamiento en ciencias sociales computacionales.
- Simulacion de encuestas agregadas: al modelar la distribucion del primer token, puede emplearse para generar respuestas sinteticas a preguntas tipo encuesta y comparar su distribucion con la observada en la subpoblacion `overall`.
- Docencia y formacion en fine-tuning: el repositorio documenta comando, hiperparametros y traza de loss, lo que lo convierte en un ejemplo practico para ensenar SFT con LoRA sobre modelos de 27B en una sola GPU de workstation.
- Reproducibilidad de experimentos academicos: el proyecto AIML589 y la configuracion `finetune_config.json` permiten replicar el entrenamiento en 27 minutos, util para validar resultados en un entorno de laboratorio.
- Evaluacion de tecnicas PEFT: sirve como caso de estudio para medir el efecto del rango LoRA (64), alpha (128) y dropout (0,05) sobre la calidad del ajuste en una tarea de distribucion de tokens.
- Analisis de sesgos en modelos ajustados: al trabajar con subpoblaciones de encuestas, permite estudiar como el fine-tuning desplaza las distribuciones de respuesta y que sesgos introduce respecto al modelo base.
- Base para experimentos de calibracion: la traza de eval_loss y la naturaleza probabilistica de la tarea permiten usar el adaptador en estudios de calibracion y temperatura de muestreo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica metrica de rendimiento documentada es la traza de entrenamiento: loss de entrenamiento de 1,475 en el paso 10 y en torno a 1,19-1,23 hacia el paso 140, con eval_loss de 1,397 en el paso 10 y aproximadamente 1,185 en el paso 130. No se proporcionan valores de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en si ocupa 1,27 GB en disco, pero requiere cargar el modelo base Qwen3.8-27B. En bf16, un modelo de 27B necesita del orden de 54 GB de VRAM solo para los pesos; con cuantizacion de 8 bits se reduce a unos 27 GB y con 4 bits a unos 14-16 GB, aunque estas cifras son estimaciones generales y no estan confirmadas en la informacion proporcionada.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell Workstation Edition (la usada en el entrenamiento), A100 80 GB, H100 80 GB para inferencia en bf16 sin cuantizar.
- Cabe en GPU consumer: con cuantizacion agresiva (4 bits) podria caber en GPUs de 24 GB como la RTX 4090, aunque no se documenta soporte ni rendimiento en ese escenario.
- Opciones de despliegue: al ser un adaptador PEFT, se carga con transformers + peft sobre el modelo base; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este adaptador (LoRA sobre Qwen3.8-27B) | 318,7 M entrenables | 1024 tokens en entrenamiento | CC BY-SA 4.0 | Hugging Face, 37 descargas | Adaptador de investigacion, sin benchmarks publicados |
| Qwen/Qwen3.8-27B (modelo base) | 27B (aproximado por el nombre) | no disponible | no disponible en la informacion proporcionada | Hugging Face | Modelo generalista sobre el que se aplica el LoRA |
| Otros adaptadores del proyecto AIML589 | no disponible | no disponible | CC BY-SA 4.0 previsiblemente | Coleccion wvs-nz-value-alignment | Variantes por subpoblacion y configuracion del mismo dataset |

No se dispone de datos de rendimiento comparativo entre este adaptador y alternativas de la misma categoria, por lo que la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere descargar y cargar el modelo base Qwen/Qwen3.8-27B, lo que implica requisitos de hardware muy superiores a los del adaptador.
- Especializacion estrecha: el ajuste esta orientado a la distribucion del primer token en encuestas de valores de Nueva Zelanda; el uso fuera de ese dominio puede degradar el comportamiento respecto al modelo base.
- Sin evaluacion publicada: no hay benchmarks, evaluaciones cualitativas ni comparaciones con el modelo base que permitan estimar la magnitud del cambio.
- Idiomas no declarados: los metadatos no listan idiomas soportados, por lo que no se puede garantizar un comportamiento multilingue adecuado.
- Riesgo de alucinacion: al ser un modelo generativo de 27B, mantiene el riesgo de generar contenido facticamente incorrecto, especialmente en dominios alejados del dataset de ajuste.
- Sesgos: el entrenamiento sobre una subpoblacion `overall` de la World Values Survey puede heredar sesgos de muestreo y de representacion de la encuesta original.
- Licencia CC BY-SA 4.0: permite uso comercial con atribucion y obliga a compartir las obras derivadas bajo la misma licencia, lo que puede ser incompatible con productos propietarios.
- Contexto de entrenamiento limitado a 1024 tokens: aunque el modelo base pueda soportar ventanas mayores, el ajuste se realizo con secuencias cortas, lo que puede afectar al rendimiento en contextos largos.
- Artefacto de investigacion: solo 37 descargas y 0 likes en el momento de la consulta, sin mantenimiento ni soporte documentado.
- Fecha de creacion futura en los metadatos (2026-08-22): conviene verificar la integridad y procedencia del repositorio antes de usarlo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1jamesthompson1/Qwen3.8-27B-nz-wvs-first_token_distribution-overall
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset: https://huggingface.co/datasets/1jamesthompson1/wvs-nz-value-alignment
- Coleccion wvs-nz-value-alignment: https://huggingface.co/collections/wvs-nz-value-alignment
- Proyecto AIML589: https://github.com/1jamesthompson1/AIML589
