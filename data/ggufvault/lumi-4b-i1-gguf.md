# ggufvault/lumi-4b-i1-GGUF

## Resumen
lumi-4b-i1-GGUF es la version cuantizada en formato GGUF del modelo ceia-research/lumi-4b, un modelo de lenguaje de 3,97B parametros especializado en portugues y orientado a generacion de texto conversacional. La cuantizacion la realiza ggufvault mediante el metodo i1 (iMatrix), con ficheros IQ4_XS listos para su despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. Su linaje conduce a NVIDIA-Nemotron-3-Nano-4B-BF16, del que hereda la arquitectura nemotron_h.

El modelo surge de un proceso de continual pretraining y knowledge distillation sobre el checkpoint base, con un dataset que combina corpus portugueses (GigaVerbo v2, FineWeb-2, FinePDFs-edu) y recursos de NVIDIA (Nemotron-CC v2.1, Nemotron-Pretraining-Specialized, Nemotron-Pretraining-SFT). Su ventana de contexto alcanza 262.144 tokens, una cifra notable para un modelo de menos de 4B parametros.

Es relevante porque permite ejecutar un modelo conversacional de origen portugues en hardware de consumo, con plantilla ChatML pensada para razonamiento tipo think y soporte de function calling, lo que facilita su integracion en asistentes y agentes locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NemotronHForCausalLM (nemotron_h) |
| Parametros totales | 3.973.556.832 (3,97B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | IQ4_XS con proteccion Q8_0 en embeddings y salida (iMatrix / i1-GGUF) |
| Idiomas soportados | pt |
| Licencia | other |
| Formato de pesos | GGUF (original en safetensors en el modelo base) |

## Arquitectura y entrenamiento
La arquitectura es nemotron_h (clase NemotronHForCausalLM), la misma que emplea NVIDIA-Nemotron-3-Nano-4B-BF16, del que lumi-4b hereda el diseno. El repositorio cuantizado no detalla la composicion interna de capas (atencion plena, capas recurrentes o hibridas), por lo que este dato figura como no disponible. El modelo parte de 3,97B parametros y conserva una ventana de contexto de 262.144 tokens.

El entrenamiento del modelo base ceia-research/lumi-4b incluye continual pretraining y destilacion de conocimiento. Los datasets citados en la model card son HuggingFaceFW/finepdfs-edu, HuggingFaceFW/fineweb-2, Polygl0t/gigaverbo-v2, nvidia/Nemotron-CC-v2.1, nvidia/Nemotron-Pretraining-Specialized-v1.1 y nvidia/Nemotron-Pretraining-SFT-v1. No se especifica el numero total de tokens ni si se aplicaron etapas de RLHF o DPO. La cuantizacion i1 emplea como corpus de calibracion bartowski_v6 (mezcla hibrida de chat, tool calling, codigo y cadena de razonamiento: Bartowski calibration_datav5, OpenHermes-2.5, gsm8k y python_code_instructions_18k_alpaca).

## Capacidades
- Generacion de texto conversacional en portugues, con plantilla ChatML y etiquetas think para modos de razonamiento.
- Soporte de tool calling / function calling mediante bloques `<tool_call>` con nombre y argumentos JSON.
- Capacidad de agente y razonamiento multi-paso gracias a la ventana de 262.144 tokens y al modo thinking integrado en la plantilla.
- Razonamiento matematico y generacion de codigo, presentes en los datasets de calibracion y en el entrenamiento del modelo base.
- Multilingue limitado: el unico idioma declarado es portugues (pt); el ingles aparece en los benchmarks de referencia del modelo base.
- Ejecucion local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI con soporte `--jinja` para la plantilla de chat.

## Casos de uso
- Asistencia conversacional en portugues: el modelo mantiene conversaciones multi-turno merced a la plantilla ChatML y a los 262.144 tokens de contexto, adecuado para entornos de atencion en portugues.
- Agentes locales con acceso a herramientas: la plantilla incorpora bloque `<tools>` y `<tool_call>`, lo que permite conectar el modelo a APIs y funciones en flujos de agente.
- Procesamiento de documentos largos en portugues: su contexto extenso permite resumir o extraer informacion de informes, contratos o expedientes sin troceado agresivo.
- Generacion y revision de codigo: la cuantizacion se calibro con instrucciones de codigo y puede integrarse en editores o pipelines de asistencia local.
- Despliegue en portatiles y equipos de consumo con Ollama o LM Studio, aprovechando el formato GGUF IQ4_XS de baja huella de memoria.
- Prototipado de asistentes juridicos o administrativos en portugues con datos sensibles que no salen del equipo.
- Educacion y tutoria en portugues con soporte de razonamiento paso a paso mediante el modo think de la plantilla.

## Benchmarks y rendimiento
La model card enlaza graficas de benchmark en portugues (`pt_benchmarks.svg`) e ingles (`en_benchmarks.svg`) copiadas del modelo base ceia-research/lumi-4b, pero no incluye tablas numericas en el texto disponible.

| Benchmark | lumi-4b-i1-GGUF | Notas |
|---|---|---|
| Portugues (grafica upstream) | no disponible en texto | ver `pt_benchmarks.svg` del modelo base |
| Ingles (grafica upstream) | no disponible en texto | ver `en_benchmarks.svg` del modelo base |

No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 2,2 a 2,5 GB con IQ4_XS para 3,97B parametros, mas overhead de contexto KV; el contexto maximo de 262.144 tokens puede elevar la huella segun la longitud usada.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (RTX 3060 6 GB, RTX 4060 8 GB, RTX 4090 para mayor velocidad); tambien funciona en CPU.
- Cabe en GPU de consumo: si, en tarjetas de 4 GB o superiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, con soporte `--jinja` para la plantilla.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Tamanio del repositorio: 2,7 GB (incluye los ficheros GGUF publicados).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| lumi-4b-i1-GGUF | 3,97B | 262.144 | pt | other | Cuantizado IQ4_XS sobre lumi-4b |
| ceia-research/lumi-4b | 3,97B | 262.144 | pt | other | Modelo base sin cuantizar |
| nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 | ~4B | no disponible | no disponible | no disponible | Linaje upstream |

No se dispone de datos suficientes para comparar rendimiento numerico con alternativas equivalentes.

## Limitaciones y advertencias
- Idioma: unicamente portugues declarado; el rendimiento en castellano u otros idiomas no esta verificado.
- Licencia `other`: no se detallan los terminos de uso comercial; revise el texto completo de la licencia en el repositorio antes de utilizarlo en produccion.
- Cuantizacion IQ4_XS: introduce perdida de calidad frente al modelo base BF16, especialmente en tareas de razonamiento y generacion de codigo.
- Riesgo de alucinacion inherente a modelos de 4B; no apto para tareas de alta precision sin verificacion.
- La etiqueta `custom_code` implica que la carga puede requerir codigo personalizado y versiones recientes de llama.cpp/transformers.
- No se dispone de datos sobre sesgos del modelo ni sobre evaluaciones de seguridad.
- La plantilla ChatML con etiquetas think requiere configuracion correcta en el runtime para evitar salidas mal formadas.

## Enlaces
- Hugging Face: https://huggingface.co/ggufvault/lumi-4b-i1-GGUF
- Modelo base: https://huggingface.co/ceia-research/lumi-4b
- Linea upstream: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Cuantizaciones K-quant: https://huggingface.co/ggufvault/lumi-4b-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
