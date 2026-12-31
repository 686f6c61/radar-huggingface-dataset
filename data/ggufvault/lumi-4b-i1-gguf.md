# ggufvault/lumi-4b-i1-GGUF

## Resumen
lumi-4b-i1-GGUF es la version cuantizada en formato GGUF del modelo lumi-4b de ceia-research, un modelo conversacional de 3.973.556.832 parametros (3,97B) especializado en portugues. La cuantizacion la realiza ggufvault mediante la metodologia i1 basada en iMatrix, generando ficheros compactos IQ4_XS con proteccion de tensores de salida y embeddings en Q8_0.

El modelo subyacente desciende de nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 y utiliza la arquitectura NemotronHForCausalLM (nemotron_h), con una ventana de contexto maxima de 262.144 tokens (256K). Esto lo posiciona como una opcion interesante para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI, con un tamano de repositorio de 2,7 GB que permite ejecucion en hardware consumer.

Su relevancia actual radica en combinar un contexto extremadamente largo para su tamano, soporte de plantilla ChatML con capacidad de razonamiento (etiquetas think) y tool calling, y un proceso de ajuste de dominio para portugues mediante entrenamiento continuado y destilacion de conocimiento. El modelo acumula 1440 descargas desde su publicacion el 21 de diciembre de 2026.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | NemotronHForCausalLM (nemotron_h), transformer causal con codigo personalizado |
| Parametros totales | 3.973.556.832 (3,97B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | IQ4_XS (edicion i1 con iMatrix); otros K-quants disponibles en ggufvault/lumi-4b-GGUF |
| Idiomas soportados | Portugues (pt) |
| Licencia | other (categoria personalizada, condiciones no detalladas) |
| Formato de pesos | GGUF (safetensors en el modelo base ceia-research/lumi-4b) |

## Arquitectura y entrenamiento
lumi-4b emplea la arquitectura NemotronHForCausalLM (identificador `nemotron_h`), un transformer causal con implementacion de codigo personalizado y una ventana de contexto de 256K tokens. El modelo base fue sometido a entrenamiento continuado (continual pretraining) y destilacion de conocimiento sobre fuentes multilingues y de dominio general: HuggingFaceFW/finepdfs-edu, HuggingFaceFW/fineweb-2, Polygl0t/gigaverbo-v2 (corpus portugues), nvidia/Nemotron-CC-v2.1, nvidia/Nemotron-Pretraining-Specialized-v1.1 y nvidia/Nemotron-Pretraining-SFT-v1. No se especifica el numero exacto de tokens de entrenamiento ni la composicion porcentual del dataset.

La cuantizacion IQ4_XS se genera con llama.cpp usando una matriz de importancia (iMatrix) y un corpus de calibracion hibrido propietario de ggufvault (GGUFVault v6: Bartowski calibration_datav5, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca), orientado a preservar rendimiento en chat multi-turno, tool calling, razonamiento matematico y codigo. Se aplica proteccion de tensores de salida y embeddings en Q8_0. Los valores por defecto de generacion son temperature=1.0 y top_p=1.0. La plantilla de chat es ChatML compatible con plantillas Jinja2 y modo razonamiento, con tokens de parada `<|im_end|>` y `<|im_start|>`.

## Capacidades
- Generacion de texto conversacional multi-turno en portugues, con plantilla ChatML.
- Razonamiento con modo pensamiento activable (etiquetas think en la plantilla).
- Tool calling y function calling mediante bloques `<tool_call>` con argumentos JSON.
- Aplicaciones de agentes y razonamiento multi-paso gracias al formato de herramientas y contexto largo.
- Procesamiento de contextos extensos de hasta 256K tokens para documentos largos o historial conversacional amplio.
- Capacidad de seguimiento de instrucciones en contexto de codigo y matematicas, respaldada por el corpus de calibracion que incluye GSM8K y codigo Python.
- Soporte multilingue limitado al portugues (unico idioma declarado); no se documenta soporte explicito de otros idiomas.

## Casos de uso
- Atencion al cliente en portugues: el modelo puede gestionar conversaciones multi-turno de largo alcance con hasta 262.144 tokens de contexto, manteniendo informacion del cliente a lo largo de sesiones extensas.
- Despliegue local en escritorio: sus 3,97B de parametros y cuantizacion IQ4_XS permiten ejecucion en portatiles y ordenadores personales mediante Ollama o LM Studio sin GPU dedicada.
- Asistentes personales offline con privacidad: al ejecutarse en local via llama.cpp, los datos sensibles no salen del dispositivo, util para entorno sanitario o juridico en portugues.
- Agentes con herramientas mediante function calling: integracion con APIs internas empleando la plantilla de tool calling, adecuado para automatizaciones de empresa en Brasil o Portugal.
- Analisis de documentos largos en portugues: ventana de 256K permitiria procesar informes, contratos o expedientes extensos en una sola pasada, sujeto a validacion empirica del rendimiento a esa longitud.
- Generacion de codigo y resolucion de tareas matematicas: soportado por el entrenamiento en codigo y GSM8K, util como copiloto basico en entornos donde no se puede usar la nube.
- Educacion y tutoria: modelo conversacional en portugues con modo razonamiento, util para explicaciones paso a paso en plataformas de aprendizaje.
- Prototipado y evaluacion de modelos: investigacion sobre cuantizacion iMatrix y despliegue GGUF verificando el compromiso entre tamano (2,7 GB) y calidad.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card referencia graficos (`pt_benchmarks.svg` y `en_benchmarks.svg`) publicados en el repositorio del modelo base ceia-research/lumi-4b, pero no se incluyen valores numericos concretos en la informacion proporcionada. No se han incluido cifras para no inventarlas.

## Requisitos de hardware
- VRAM estimada: aproximadamente 2,3-2,7 GB para el fichero IQ4_XS, mas el overhead de la cache KV. Con contexto de 256K la cache KV puede crecer mucho; se recomienda cuantizacion de cache o longitudes efectivas reducidas.
- GPU recomendadas: cualquier GPU consumer con 4-6 GB de VRAM (RTX 3050, RTX 4060, RTX 3060); tambien funciona en Apple Silicon (M1/M2/M3) y CPU.
- Cabe en GPU consumer: si, con margen en GPUs de 6 GB o mas para el modelo y contexto moderado; en GPUs de 4 GB requiere contexto reducido o cache KV cuantizada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI; tambien puede usarse via transformers con `--jinja` habilitado.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser un modelo de 3,97B en IQ4_XS se espera ejecucion en tiempo real en GPUs consumer modernas, pero no hay cifras publicadas.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lumi-4b-i1-GGUF | 3,97B | 262.144 | Portugues | other | GGUF en HF (ggufvault) |
| ceia-research/lumi-4b | 3,97B | 262.144 | Portugues | other | Safetensors en HF |
| nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 | ~4B | no disponible | Ingles mayoritario | no disponible | Hugging Face |
| Alternativas portuguesas (p. ej. modelos GigaVerbo/Bloom) | varios | no disponible | Portugues | varias | no disponible |

No se dispone de datos comparativos de benchmarks ni de otros modelos cuantizados de la misma familia en la informacion proporcionada; la comparativa se limita a los identificadores y tamanos documentados.

## Limitaciones y advertencias
- Riesgo de alucinacion: no se documentan garantias de calibracion; como modelo de 3,97B, la fiabilidad en tareas factuales puede ser limitada.
- Sesgos conocidos: no se detallan; al entrenar sobre corpora web y portugueses, pueden persistir sesgos culturales o linguisticos no controlados.
- Cobertura linguistica reducida: solo portugues declarado; el uso en castellano o ingles puede deteriorar la calidad.
- Contexto efectivo: aunque la ventana es de 256K, no se han aportado resultados que confirmen el rendimiento a longitudes extremas.
- Licencia: "other" sin condiciones explicitas en la model card; es necesario revisar la licencia del modelo base ceia-research/lumi-4b y del upstream NVIDIA-Nemotron-3-Nano-4B-BF16 antes de un uso comercial en produccion.
- Cuantizacion: IQ4_XS introduce perdida de calidad frente a los pesos originales; para tareas sensibles se recomienda validar con Q6_K o Q8_0 del repositorio ggufvault/lumi-4b-GGUF.
- Codigo personalizado: la arquitectura `nemotron_h` requiere una version de llama.cpp/transformers con soporte para esta implementacion; versiones antiguas pueden no cargarla.

## Enlaces
- Repositorio GGUF: https://huggingface.co/ggufvault/lumi-4b-i1-GGUF
- Modelo base: https://huggingface.co/ceia-research/lumi-4b
- Upstream NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- K-quants estandar: https://huggingface.co/ggufvault/lumi-4b-GGUF
- Perfil ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Datasets de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/finepdfs-edu, https://huggingface.co/datasets/HuggingFaceFW/fineweb-2, https://huggingface.co/datasets/Polygl0t/gigaverbo-v2, https://huggingface.co/datasets/nvidia/Nemotron-CC-v2.1, https://huggingface.co/datasets/nvidia/Nemotron-Pretraining-Specialized-v1.1, https://huggingface.co/datasets/nvidia/Nemotron-Pretraining-SFT-v1
