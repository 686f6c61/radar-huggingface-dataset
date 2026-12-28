# 0x5446/Velora-Polish-4B-v7.3-OSS

## Resumen
Velora-Polish-4B-v7.3-OSS es un modelo de generacion de texto afinado por el usuario 0x5446, derivado de Velora-Polish-4B-v7.2-OSS, orientado a la limpieza de transcripciones de voz (dictado) en dispositivos Apple Silicon, ademas de traduccion en dos pasos y ejecucion de comandos de voz para Velora 2.2+. El modelo se distribuye en precision BF16 con un adaptador LoRA fusionado, bajo licencia Apache 2.0, y cubre ingles, chino, japones y coreano. Su relevancia reside en el enfoque de producto: no es un asistente generalista, sino un pulidor especializado que elimina muletillas, autocorrecciones y reinicios del habla, preservando el contenido literal y la estructura de listas dictadas, con metricas especificas de dictado en lugar de benchmarks genericos. La ficha, en su version 7.3, incorpora una actualizacion QLoRA sobre 970 filas sinteticas para corregir cuatro fallos empiricos detectados en benchmarks de terceros, con mejoras relativas de entre el 43% y el 88% en tasa de error de palabras (WER) y tasa de error de caracteres (CER) segun categorias.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3 (etiqueta `qwen3`), con adaptador LoRA fusionado en BF16; no disponible el detalle exacto de capas y atencion |
| Parametros totales | No disponible (el recuento de parametros del Hub no esta verificado; el nombre indica 4B, pero no se confirma en la model card) |
| Parametros activos | No aplica (no se describe arquitectura MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (version principal, repo de 8,2 GB); variante MLX de 6 bits (~3,27 GB) publicada como modelo companero |
| Idiomas soportados | Ingles (en), chino (zh), japones (ja), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16, LoRA fusionado); variante MLX 6-bit en repositorio separado |

## Arquitectura y entrenamiento
El modelo parte de Velora-Polish-4B-v7.2-OSS, basa de la familia Qwen3 segun las etiquetas del repositorio, sobre la que se aplica un refresco QLoRA de 970 filas (872 de entrenamiento y 98 de desarrollo) con r=16, alpha=32, learning rate 4e-5 y 2 epocas. El adaptador se fusiona en BF16 sobre CPU de forma sin perdida, y los parametros entrenables representan el 0,81% del total. El conjunto de datos es 100% sintetico, unico y sin fugas, disenado para atacar cuatro huecos concretos: autocorreccion a mitad de frase y abandono de clausulas (en y zh), dictado entre comillas o enmarcado para evitar ejecucion de instrucciones, preservacion de prosa limpia y generacion de listas ordinales sin frase introductoria.

No se menciona en la informacion disponible el uso de RLHF o DPO, ni el numero de tokens de entrenamiento previo de la base. La model card destaca la compatibilidad de formato (`velora_format.txt = v7.2`) con Velora 2.2+ y la existencia de una variante MLX 6-bit para Apple Silicon, ademas de un modelo hermano de 1,7B para equipos con 8-16 GB de RAM. Las etiquetas incluyen decodificacion especulativa, pero no se especifica su implementacion tecnica (por ejemplo, modelo borrador o medusa) mas alla de la referencia al blog del autor.

## Capacidades
- Limpieza de transcripciones de voz en ingles y chino: eliminacion de muletillas, reinicios y frases incompletas, con deteccion y resolucion de autocorrecciones a mitad de frase.
- Preservacion de contenido literal en prosa limpia: evita reescrituras innecesarias, cambios de puntuacion no justificados y alucinacion de encabezados en listas.
- Deteccion de dictado entre comillas o enmarcado: transcribe literalmente notas y recordatorios sin ejecutar instrucciones contenidas en el texto.
- Generacion de listas ordinales habladas (por ejemplo, «primero..., segundo..., tercero...») sin frase introductoria, con tasa de recuperacion del 100% en el benchmark EnviousWispr.
- Traduccion en dos pasos y comandos de voz: la model card menciona retencion del 100% en comandos de voz marcados como `<delivery>` y en invariantes de traduccion zh ↔ en.
- Compatibilidad de integracion con Velora 2.2+ mediante esquema de cable v7.2, sin cambios en el cliente.
- Generacion de texto conversacional (pipeline `text-generation`).
- No se describen capacidades de tool calling, agentes, vision, audio ni modo de razonamiento.
- El japones y el coreano figuran en las etiquetas de idioma, pero no se detallan evaluaciones especificas para ellos.

## Casos de uso
- Limpieza de dictado en escritorio Apple Silicon: el modelo recibe la transcripcion cruda de un motor de reconocimiento de voz y devuelve el texto pulido, eliminando muletillas y reinicios; esta optimizado para el tier de calidad de Velora 2.2+ con 24 GB o mas de RAM.
- Notas y recordatorios dictados entre comillas: un usuario dicta «transcribe esto literalmente: ...» y el modelo respeta el texto enmarcado sin convertirlo en orden ni alterarlo, gracias a la correccion de fugas de ejecucion de instrucciones.
- Autocorreccion en dictado bilingue chino-ingles: en frases del tipo «lo dejo en la puerta... no, mejor en el almacen frio», el modelo resuelve la clausula abandonada y conserva la version final; la model card reporta 0 inversiones de significado en esta categoria.
- Listas dictadas sin introduccion: en reuniones o notas rapidas donde el hablante enumera elementos sin decir «la lista es», el modelo detecta la estructura ordinal y la formatea, con 114/114 de recuperacion en el benchmark Kanso.
- Asistente de voz para comandos de dispositivo: el modelo interpreta comandos de voz marcados y los mantiene con retencion del 100% segun la model card, integrándose en la cadena de control de Velora.
- Traduccion rapida zh ↔ en en dictadores multilingues: la model card reporta invariantes de traduccion retenidas al 100% en las filas de prueba, lo que permite usarlo como paso intermedio de traduccion en flujos de voz.
- Prototipado de pipelines de pulido de ASR: al ser Apache 2.0 y con variante MLX 6-bit (~3,27 GB), puede desplegarse en portatiles con 8-16 GB usando el modelo hermano de 1,7B o la cuantizacion de 6 bits del 4B.

## Benchmarks y rendimiento
La model card proporciona resultados propios sobre 3.232 filas de holdout sin contaminacion, en BF16 y con temperatura 0,0, comparando v7.3-OSS con v7.2-OSS.

| Benchmark / metrica | v7.2-OSS | v7.3-OSS | Delta |
|---|---:|---:|---:|
| Kanso Formatting WER (1.200) | 0,58% | 0,30% | -48,3% rel |
| Kanso Preservation EM (300) | 84,3% | 96,7% | +12,4 pp |
| Kanso Preservation WER | 0,54% | 0,13% | -75,9% rel |
| Kanso Facts True Factual Acc (250) | 99,6% | 100,0% | +0,4 pp |
| Kanso Fillers WER | 0,43% | 0,22% | -48,8% rel |
| Kanso Heavy Fillers & Restarts WER | 1,13% | 0,58% | -48,7% rel |
| Kanso Run-ons WER / EM | 1,31% / 60,7% | 0,61% / 68,7% | -53,4% / +8,0 pp |
| Kanso Questions WER | 0,52% | 0,06% | -88,5% rel |
| EnviousWispr EN Pooled CER (1.462) | 3,76% | 1,86% | -50,5% rel |
| EnviousWispr EN Exact Match | 36,9% | 47,2% | +10,3 pp |
| EnviousWispr EN `self_correction` CER (219) | 21,69% | 9,42% | -12,27 pp |
| EnviousWispr ZH Pooled CER (270) | 5,24% | 2,98% | -43,1% rel |
| EnviousWispr ZH `self_correction` CER (40) | 24,95% | 11,11% | -13,84 pp |
| EnviousWispr EN `spoken_list` Recall / Precision | 91,2% / 100,0% | 100,0% / 99,1% | 114/114 y 1/1.348 FP (0,07%) |

En el agregado de 3.232 filas, la model card reporta una ratio de victoria por fila de 498 mejoras frente a 58 empeoramientos (8,6:1), 0 truncamientos, 0 alucinaciones de entidades y 0 disparos de guarda de preservacion. La validacion anti-contaminacion se realizo frente a 8.807 cadenas de holdout de Kanso, EnviousWispr ZH/EN, VoiceCodeBench y Velora Anti-Regression. No se proporcionan resultados de benchmarks genericos como MMLU, HumanEval o GSM8K.

## Requisitos de hardware
- VRAM/RAM estimada: el repo BF16 ocupa 8,2 GB, por lo que la inferencia en BF16 requiere aproximadamente 8-10 GB de memoria util; la variante MLX 6-bit ocupa ~3,27 GB; el modelo hermano de 1,7B esta orientado a equipos de 8-16 GB.
- GPU recomendadas: no se especifican GPU de datacenter. El objetivo declarado es Apple Silicon con 24 GB o mas de RAM unificada para el tier de calidad.
- Cabe en GPU de consumo: no se indica compatibilidad con RTX 4090 u otras GPU NVIDIA; el foco es Apple Silicon.
- Opciones de despliegue: Velora 2.2+ (integracion nativa), MLX para Apple Silicon; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. La model card cita decodificacion especulativa como tecnologia asociada, pero sin cifras.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Velora-Polish-4B-v7.3-OSS | no disponible (nombre indica 4B) | no disponible | Pulido de dictado, traduccion y comandos de voz | Apache 2.0 | Hugging Face, BF16 y MLX 6-bit |
| Velora-Polish-4B-v7.2-OSS | no disponible | no disponible | Version previa base | Apache 2.0 (heredada) | Hugging Face |
| Velora-Polish-1.7B-v7.3-OSS | 1,7B (segun nombre) | no disponible | Version para equipos de 8-16 GB | Apache 2.0 (heredada) | Hugging Face |

No se dispone de datos sobre alternativas externas de pulido de dictado en la informacion proporcionada, por lo que no se compara con modelos de otros autores.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles. El entrenamiento es 100% sintetico y en cuatro idiomas, sin analisis de sesgos publicado.
- Riesgo de alucinacion: la model card reporta 0 alucinaciones de entidades y 0 encabezados generados en el conjunto de holdout, pero no hay evaluacion fuera de distribucion ni en dominios no cubiertos por el conjunto sintetico.
- Limitaciones de idioma: solo en, zh, ja y ko; no hay evaluaciones especificas para japones ni coreano pese a figurar en las etiquetas.
- La metrica de Facts True Factual Acc en Kanso baja el Exact Match de 98,8% a 97,2% por fechas ordinales habladas (`June 10th` frente a `June 10`), un caso de error documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y conservacion del aviso; no se declaran restricciones adicionales.
- El tamano de 4B en el nombre no esta verificado por el recuento de parametros del Hub, por lo que las estimaciones de memoria y latencia deben validarse en destino.
- El modelo esta pensado para tareas de pulido y comandos de voz de Velora; usarlo como asistente generalista o con tool calling no esta soportado ni documentado.
- La compatibilidad de esquema (`velora_format.txt = v7.2`) limita cambios de formato a los clientes existentes.

## Enlaces
- Hugging Face: https://huggingface.co/0x5446/Velora-Polish-4B-v7.3-OSS
- Variante MLX 6-bit: https://huggingface.co/0x5446/Velora-Polish-4B-v7.3-OSS-mlx-6bit
- Modelo hermano 1,7B: https://huggingface.co/0x5446/Velora-Polish-1.7B-v7.3-OSS
- Sitio web: https://velora.novabox.ai
- Codigo fuente: https://github.com/0x5446/velora
- Blog de arquitectura y decodificacion especulativa: https://velora.novabox.ai/blog/speculative-mlx/
