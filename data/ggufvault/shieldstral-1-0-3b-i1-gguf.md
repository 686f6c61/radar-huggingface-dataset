# ggufvault/Shieldstral-1.0-3B-i1-GGUF

## Resumen

Shieldstral-1.0-3B-i1-GGUF es la version cuantizada en formato GGUF del modelo Shieldstral-1.0-3B de Mistral AI, publicada por el usuario ggufvault el 21 de diciembre de 2026. Se trata de una cuantizacion no lineal de tipo iMatrix (perfiles IQ4_NL, IQ4_XS e IQ3_M) generada con llama.cpp, pensada para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. El modelo base cuenta con aproximadamente 3.430 millones de parametros segun los metadatos del Hub (la model card indica 3,85B) y se deriva de la linea Ministral-3-3B-Base-2512 de Mistral.

La relevancia de esta ficha radica en que ofrece una alternativa compacta, con licencia Apache 2.0 y multilingue (ocho idiomas declarados: ingles, frances, espanol, aleman, italiano, portugues, neerlandes y chino), para ejecutar un modelo de ~3B en hardware de consumo. La cuantizacion con proteccion de tensores de salida y embeddings en Q8_0 busca preservar calidad frente a cuantizaciones K-quant estaticas, y la model card documenta el corpus de calibracion empleado (bartowski_v6), lo que facilita reproducir y evaluar el proceso.

El repositorio ocupa 6,1 GB en total (sumando todos los ficheros GGUF) y acumula 1.742 descargas desde su publicacion. La arquitectura declarada en la model card es Mistral3ForConditionalGeneration, con plantilla de chat Mistral compatible con Jinja y con soporte documentado para llamadas a herramientas y modo de razonamiento (etiquetas think).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral3ForConditionalGeneration (transformer denso, familia Mistral 3) |
| Parametros totales | 3.429.006.336 segun metadatos del Hub; 3,85B segun la model card |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (con proteccion Q8_0 en tensores de salida y embeddings); las K-quants estaticas (Q8_0, Q6_K, Q5_K_M, Q4_K_M) se distribuyen en el repositorio hermano ggufvault/Shieldstral-1.0-3B-GGUF |
| Idiomas soportados | en, fr, es, de, it, pt, nl, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (generado con llama.cpp); el modelo base esta en safetensors |

## Arquitectura y entrenamiento

El modelo base Shieldstral-1.0-3B procede de la linea Ministral-3-3B-Base-2512 de Mistral AI y se clasifica como Mistral3ForConditionalGeneration, un transformer denso de la familia Mistral 3. Esta publicacion concreta es una cuantizacion de post-entrenamiento realizada por ggufvault mediante llama.cpp, no un reentrenamiento: se aplican cuantizaciones no lineales de tipo iQuant con un perfil de proteccion de tensores denominado sota_protect, que mantiene en Q8_0 los tensores de salida y de embedding para reducir la degradacion de calidad.

La calibracion se realizo sobre el corpus bartowski_v6, descrito en la model card como un mix estratificado multi-dominio (chat multiturno, llamadas a herramientas, razonamiento matematico y codigo). Su composicion incluye Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. No se detallan en la informacion disponible el numero de tokens de entrenamiento del modelo base, la composicion de su dataset original ni si hubo etapas de RLHF o DPO.

La model card embebe una plantilla Jinja2 completa con soporte para system prompt, bloque [AVAILABLE_TOOLS] con esquema JSON de herramientas, etiquetas think para razonamiento y marcadores [IMG] para entrada de imagen, lo que sugiere que la familia Mistral 3 contempla capacidades multimodales, aunque esta cuantizacion se etiqueta unicamente como text-generation.

## Capacidades

- Generacion de texto conversacional multiturno con plantilla de chat Mistral.
- Llamadas a herramientas y function calling mediante el bloque [AVAILABLE_TOOLS] y [TOOL_CALLS] documentado en la model card.
- Razonamiento explicito con etiquetas think (modo de pensamiento) segun la plantilla Jinja2 embebida.
- Soporte multilingue en ocho idiomas: ingles, frances, espanol, aleman, italiano, portugues, neerlandes y chino.
- Capacidad teorica de entrada de imagenes en la plantilla de chat ([IMG]); no confirmada como funcional en esta cuantizacion.
- Compatibilidad con servidores y entornos de inferencia local: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y vLLM (etiquetado en los tags del Hub).
- Compatibilidad con endpoints del Hub (endpoints_compatible en los tags).
- Capacidades de codigo y matematicas inferidas del corpus de calibracion, sin evaluacion publicada en la informacion disponible.

## Casos de uso

- Asistente local en portatil sin GPU dedicada: con cuantizacion IQ3_M o IQ4_XS, el modelo puede ejecutarse en CPU con llama.cpp u Ollama ocupando entre 2 y 3 GB de memoria, adecuado para prototipos y uso personal con requisitos de privacidad.
- Atencion al cliente multilingue de bajo coste: el soporte declarado de ocho idiomas permite atender consultas en espanol, ingles, frances o aleman con un unico modelo de ~3B, integrdo en un backend que gestione la sesion.
- Agente con llamadas a herramientas en entornos de desarrollo: el formato [AVAILABLE_TOOLS]/[TOOL_CALLS] permite conectar el modelo a APIs internas (calendario, busqueda, bases de datos) y encadenar varios pasos en una conversacion.
- Generacion y revision de codigo en local: la calibracion incluye instrucciones de codigo Python (python_code_instructions_18k_alpaca), lo que lo hace razonable para autocompletado o explicacion de fragmentos en entornos sin conexion.
- Razonamiento matematico de nivel escolar y pre-universitario: la inclusion de gsm8k en el corpus de calibracion y el modo think apuntan a tareas de problemas verbales, aunque sin metricas publicadas.
- Prototipado rapido de chatbots en LM Studio o Open WebUI: al estar en GGUF y con plantilla Jinja incluida, se puede importar directamente y probar sin escribir codigo.
- Filtrado y clasificacion de texto multilingue: por su tamano y latencia baja, sirve para tareas de etiquetado o moderacion en pipelines de bajo presupuesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada (inferencia): aproximadamente 2,0-2,3 GB para IQ3_M, 2,3-2,7 GB para IQ4_XS y 2,6-3,0 GB para IQ4_NL, considerando 3,43B parametros y margen para contexto.
- GPU de consumo: cabe en GPUs con 4 GB o mas de VRAM (GTX 1650 4GB, RTX 3050, RTX 4060, RTX 4090) y en iGPUs con memoria unificada suficiente mediante llama.cpp.
- GPU de datacenter: A100, H100 o L40S son sobredimensionadas para este tamano; utiles solo en despliegues por lotes o con requisitos de throughput muy altos.
- CPU: ejecutable en CPU con llama.cpp; el rendimiento dependera del numero de nucleos y del ancho de banda de memoria.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y vLLM (segun los tags del Hub); el repositorio GGUF es compatible con --jinja.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Shieldstral-1.0-3B-i1-GGUF (esta ficha) | 3,43B (metadatos) / 3,85B (model card) | no disponible | apache-2.0 | GGUF (IQ3_M, IQ4_XS, IQ4_NL) | Hugging Face, 1.742 descargas |
| mistralai/Shieldstral-1.0-3B | ~3B | no disponible | apache-2.0 | safetensors | Hugging Face (modelo base) |
| ggufvault/Shieldstral-1.0-3B-GGUF | ~3B | no disponible | apache-2.0 | GGUF (K-quants estaticas) | Hugging Face (repositorio hermano) |
| mistralai/Ministral-3-3B-Base-2512 | ~3B | no disponible | no disponible | safetensors | Hugging Face (linea upstream) |

No se dispone de datos de rendimiento que permitan comparar benchmarks entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Discrepancia de parametros: los metadatos del Hub indican 3.429.006.336 parametros y la model card declara 3,85B; conviene verificar cuando se planifique el dimensionamiento de memoria.
- La cuantizacion IQ3_M introduce perdida de precision apreciable; para tareas sensibles se recomienda IQ4_XS o IQ4_NL, o las K-quants del repositorio hermano.
- La longitud de contexto no se documenta en la informacion disponible, por lo que no puede garantizarse el rendimiento en contextos largos.
- Modo de razonamiento y entrada de imagen aparecen en la plantilla de chat, pero no se confirma su soporte efectivo en esta cuantizacion; conviene validarlo antes de usarlos en produccion.
- Riesgo de alucinacion propio de un modelo de ~3B; no se han publicado evaluaciones de fiabilidad en la informacion disponible.
- Sesgos: no hay informacion sobre evaluaciones de sesgo o seguridad del modelo base.
- Licencia apache-2.0 permite uso comercial, pero es responsabilidad del usuario revisar los terminos del modelo base mistralai/Shieldstral-1.0-3B y de las dependencias.
- El repositorio no tiene likes ni documentacion de evaluaciones independientes; la calidad de la cuantizacion depende de la metodologia declarada por ggufvault y no ha sido verificada externamente en la informacion disponible.
- El tamano total del repositorio (6,1 GB) incluye varios ficheros GGUF; al descargar, seleccionar solo la cuantizacion necesaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Shieldstral-1.0-3B-i1-GGUF
- Modelo base: https://huggingface.co/mistralai/Shieldstral-1.0-3B
- Upstream (Ministral-3-3B-Base-2512): https://huggingface.co/mistralai/Ministral-3-3B-Base-2512
- Repositorio hermano con K-quants: https://huggingface.co/ggufvault/Shieldstral-1.0-3B-GGUF
- Perfil del autor de la cuantizacion: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
