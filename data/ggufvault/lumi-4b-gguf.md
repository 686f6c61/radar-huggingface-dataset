# ggufvault/lumi-4b-GGUF

## Resumen

lumi-4b-GGUF es la version cuantizada en formato GGUF del modelo ceia-research/lumi-4b, un modelo de generacion de texto de 3.973.556.832 parametros (~3,97B) especializado en portugues y desarrollado por el grupo de investigacion CEIA. La cuantizacion la firma ggufvault, que distribuye ficheros Q6_K, Q5_K_M y Q4_K_M listos para ejecutarse en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo base pertenece a la familia Nemotron 3 Nano de NVIDIA: emplea la arquitectura `NemotronHForCausalLM` (`nemotron_h`) y soporta una ventana de contexto de 262.144 tokens. Su linaje parte de `nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16` y se ha sometido a entrenamiento continuado y destilacion de conocimiento sobre un corpus mixto de portugues y datos educativos y especializados (fineweb-2, gigaverbo-v2, Nemotron-CC-v2.1, Nemotron-Pretraining-Specialized-v1.1 y Nemotron-Pretraining-SFT-v1).

Su relevancia practica radica en que ofrece un modelo conversacional en portugues con tool calling y contexto muy largo en un tamano (4B) que cabe en GPUs de consumo mediante las cuantizaciones K-Quant, lo que facilita el despliegue local sin infraestructura dedicada. La licencia es `other`, por lo que conviene revisar los terminos del modelo base antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NemotronHForCausalLM (`nemotron_h`) |
| Parametros totales | 3.973.556.832 (~3,97B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q4_K_M (K-Quant estaticos; variantes iQuant IQ4_NL, IQ4_XS, IQ3_M en ggufvault/lumi-4b-i1-GGUF) |
| Idiomas soportados | Portugues (pt) |
| Licencia | other |
| Formato de pesos | GGUF (cuantizado con llama.cpp); repo de 10,2 GB |

## Arquitectura y entrenamiento

La arquitectura declarada es `NemotronHForCausalLM` (`nemotron_h`), con codigo personalizado asociado al modelo base ceia-research/lumi-4b. No se detalla en la informacion disponible la composicion interna de capas ni los hiperparametros de atencion. El modelo deriva de NVIDIA-Nemotron-3-Nano-4B-BF16 y presenta una ventana maxima de 262.144 tokens, plantilla de chat ChatML compatible con modo pensamiento (etiquetas think) y capacidad de tool calling mediante bloques `<tool_call>` en formato JSON.

El entrenamiento del modelo base combina entrenamiento continuado (continual-pretraining) y destilacion de conocimiento (knowledge-distillation) sobre un conjunto de datos formado por `finepdfs-edu`, `fineweb-2`, `gigaverbo-v2`, `Nemotron-CC-v2.1`, `Nemotron-Pretraining-Specialized-v1.1` y `Nemotron-Pretraining-SFT-v1`; no se especifica en la informacion disponible el numero total de tokens ni si hubo fases de RLHF o DPO. La cuantizacion de ggufvault emplea K-Quants estaticos generados con llama.cpp y un corpus de calibracion propio (bartowski_v6 Hybrid: Bartowski calibration_datav5.txt, OpenHermes-2.5, gsm8k y python_code_instructions_18k_alpaca) que mezcla conversacion, tool calling, razonamiento matematico y codigo.

## Capacidades

- Generacion de texto conversacional en portugues, con plantilla ChatML y soporte de turnos multi-interaccion.
- Razonamiento y modo pensamiento: la plantilla Jinja define `enable_thinking` (por defecto True) y truncado del historial de pensamiento entre turnos.
- Tool calling / function calling: la plantilla admite un bloque `# Tools` con JSON y respuestas en `<tool_call>`.
- Contexto largo de hasta 262.144 tokens, adecuado para documentos extensos en portugues.
- Prompts de sistema y seguimiento de instrucciones conversacionales.
- Generacion de codigo y resolucion de problemas matematicos, segun el corpus de calibracion empleado por ggufvault (no confirmado como capacidad específicamente evaluada en el modelo base).
- Capacidades multilingues: limitadas al portugues segun metadatos; no se declaran otros idiomas.
- Compatibilidad de despliegue con llama.cpp, Ollama, LM Studio, Jan y Open WebUI (tags `endpoints_compatible`).

## Casos de uso

- Atencion al cliente en portugues: el modelo maneja conversaciones multi-turno con prompts de sistema y una ventana de 262.144 tokens, suficiente para incluir politicas e historial de cliente en una sola peticion.
- Asistentes locales en portatil o sobremesa: las cuantizaciones Q4_K_M y Q5_K_M reducen el peso a un rango apto para GPUs de consumo y permiten inferencia offline via Ollama o llama.cpp sin conexion.
- Procesamiento de documentos largos en portugues: resumen, extraccion de entidades o preguntas y respuestas sobre informes extensos aprovechando el contexto de 256K tokens.
- Agentes con herramientas: integracion del bloque `<tool_call>` en orquestadores que invocan funciones (busqueda, bases de datos, APIs) en portugues.
- Proteccion de datos sensibles con inferencia on-premise: al ejecutarse en local con GGUF, el modelo evita enviar contenido confidencial a servicios en la nube, condicionado por la licencia del modelo base.
- Educacion y tutoria en portugues: asistencia con explicaciones y resolucion de ejercicio paso a paso gracias al modo pensamiento y al flujo de razonamiento encadenado.
- Evaluacion de modelos en investigacion: como baseline de 4B cuantizado frente al modelo BF16 original, comparando Q6_K, Q5_K_M y Q4_K_M en tareas de portugues.

## Benchmarks y rendimiento

La model card enlaza graficas de rendimiento en portugues e ingles (`pt_benchmarks.svg` y `en_benchmarks.svg`) copiadas de ceia-research/lumi-4b, pero no aparecen valores numericos legibles en la informacion proporcionada.

No se han publicado resultados de benchmarks numericos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada (inferencia): ~4,5-5 GB para Q6_K, ~3,8-4,2 GB para Q5_K_M y ~3,2-3,6 GB para Q4_K_M, excluida la cache KV, que crece con la longitud de contexto y puede requerir varios GB adicionales en ventanas cercanas a 262K tokens.
- GPU recomendadas: RTX 4090, RTX 4080, RTX 3090 o similares con 8 GB o mas de VRAM para las cuantizaciones K-Quant mencionadas; en entornos de servidor A100, H100 o L40S sobran recursos y permiten contextos mayores.
- GPU de consumo: cabe en GPUs de 6-8 GB (por ejemplo, RTX 3060 de 12 GB, RTX 4060 Ti de 8 GB, RTX 3070) con Q4_K_M; para Q6_K conviene disponer de 8 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y servicios compatibles con endpoints GGUF.
- Latencia y throughput estimados: no disponible; depende de la GPU, la cuantizacion y la longitud del contexto.
- El repositorio pesa 10,2 GB, por lo que hay que prever espacio en disco para las variantes descargadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ggufvault/lumi-4b-GGUF | 3,97B | 262.144 tokens | other | GGUF en llama.cpp, Ollama, LM Studio | Cuantizaciones K-Quant Q6_K/Q5_K_M/Q4_K_M |
| ceia-research/lumi-4b | 3,97B | 262.144 tokens | other | Pesos originales del modelo base | Referencia BF16/transformers |
| nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 | 4B (aproximado) | no disponible en la informacion | no disponible | BF16 en Hugging Face | Linaje anterior; el contexto y la licencia deben verificarse en su model card |

No se dispone de datos de benchmarks comparados en la informacion proporcionada para contrastar el rendimiento numerico frente a estos modelos.

## Limitaciones y advertencias

- Idioma: solo se declara portugues; el rendimiento en castellano u otros idiomas no esta garantizado y las graficas de referencia son para portugues e ingles.
- Licencia `other`: no es una licencia permisiva estandar; es imprescindible revisar los terminos del modelo base ceia-research/lumi-4b y del linaje NVIDIA antes de uso comercial.
- Riesgo de alucinacion: como cualquier modelo generativo de 4B, puede producir contenido plausible pero incorrecto, especialmente en dominios especializados o con contexto muy largo.
- Cuantizacion: las variantes Q4_K_M y Q5_K_M introducen perdida respecto a los pesos BF16; conviene evaluar la degradacion en tareas criticas antes de produccion.
- Contexto efectivo: aunque la ventana nominal es de 262.144 tokens, la calidad en ventanas muy largas no esta cuantificada en la informacion disponible y la cache KV puede agotar VRAM en GPUs de consumo.
- Modo pensamiento: las etiquetas think se generan por defecto (`enable_thinking=True`); en produccion puede ser necesario truncar el historial de razonamiento con `truncate_history_thinking` para controlar latencia y tokens.
- Tool calling: depende de que el runtime respete la plantilla Jinja embebida (`--jinja` en llama.cpp); otros motores pueden no aplicar el formato correcto.
- Codigo personalizado: la arquitectura `nemotron_h` requiere soporte en la libreria de inferencia; verificar compatibilidad de version de llama.cpp o transformers antes del despliegue.

## Enlaces

- Repositorio GGUF cuantizado: https://huggingface.co/ggufvault/lumi-4b-GGUF
- Modelo base: https://huggingface.co/ceia-research/lumi-4b
- Linaje NVIDIA Nemotron 3 Nano 4B BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Variante iQuant (IQ4_NL, IQ4_XS, IQ3_M): https://huggingface.co/ggufvault/lumi-4b-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Graficas de benchmarks del modelo base: https://huggingface.co/ceia-research/lumi-4b/resolve/main/pt_benchmarks.svg y https://huggingface.co/ceia-research/lumi-4b/resolve/main/en_benchmarks.svg
