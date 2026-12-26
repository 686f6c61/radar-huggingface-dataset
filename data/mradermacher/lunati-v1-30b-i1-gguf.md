# mradermacher/Lunati-V1-30B-i1-GGUF

## Resumen

Lunati-V1-30B-i1-GGUF es un repositorio de cuantizaciones en formato GGUF generadas por mradermacher a partir del modelo base deshihito/Lunati-V1-30B. Se trata, por tanto, de una publicacion derivada orientada a la inferencia local: convierte los pesos originales (en formato Hugging Face) a una bateria amplia de niveles de cuantizacion GGUF, incluyendo variantes con imatrix y weighted quants, para reducir los requisitos de memoria en GPU de consumo.

El modelo base declara 30.000 millones de parametros en su nombre, aunque los metadatos del Hub registran 6.661.408 parametros en los pesos completos, cifra que probablemente corresponde a un archivo o tensor parcial y no al total del modelo. La model card de la cuantizacion es minima: no incluye pipeline, licencia, idiomas soportados ni descripcion de la arquitectura.

Su relevancia practica es acotada pero concreta: facilita ejecutar un modelo de la familia 30B en hardware modesto mediante llama.cpp, Ollama o servidores GGUF compatibles, con niveles que van desde Q2_K/IQ1_S (muy agresivos) hasta Q6_K (casi sin perdida apreciable).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no se describe en la model card) |
| Parametros totales | 30.000 millones segun el nombre del modelo; 6.661.408 segun metadatos del Hub (no disponible el dato fiable) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ3_L, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_NL, IQ4_XS, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones de los pesos originales en formato Hugging Face) |

## Arquitectura y entrenamiento

No hay informacion disponible sobre la arquitectura del modelo base en la model card de esta cuantizacion. Los metadatos del proceso de cuantizacion indican `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, lo que confirma que los pesos de origen estaban en formato Hugging Face y se convirtieron a GGUF mediante la herramienta estandar de llama.cpp con version de cuantizacion 2.

Las cuantizaciones son del tipo weighted/imatrix, es decir, utilizan una matriz de importancia calculada sobre un corpus de calibracion para asignar mayor precision a los tensores mas sensibles. No se detalla el corpus de calibracion empleado ni si se omitio el tensor mmproj (el campo `skip_mmproj` aparece vacio), por lo que no se puede confirmar si el modelo base tiene componente multimodal.

## Capacidades

- Generacion de texto autoregresiva en formato GGUF, ejecutable con llama.cpp, Ollama y servidores compatibles.
- No se documentan capacidades especificas (razonamiento, codigo, matematicas, vision, audio) en la informacion disponible.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta comportamiento multilingue ni idiomas concretos.
- No se documenta modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Inferencia local en estacion de trabajo: desplegar la cuantizacion Q4_K_M en una GPU de 24 GB o en CPU con RAM suficiente para experimentar con un modelo de la familia 30B sin depender de la nube.
- Prototipado rapido de aplicaciones de chat: usar llama.cpp u Ollama para levantar un endpoint local y probar prompts y flujos conversacionales antes de decidir el modelo definitivo.
- Evaluacion comparativa de cuantizaciones: el repositorio ofreci, en un unico lugar, niveles desde IQ1_S hasta Q6_K, lo que permite medir la degradacion de calidad frente al modelo base en tareas propias.
- Despliegue en entornos con memoria limitada: las variantes Q2_K, Q3_K_M o IQ3_XXS permiten cargar el modelo en GPUs de 8-12 GB o en equipos con 16 GB de RAM a cambio de mayor perdida de precision.
- Integracion en pipelines offline: servir el GGUF con llama-server en entornos sin acceso a Internet o con requisitos de privacidad, manteniendo los datos dentro de la infraestructura propia.
- Experimentacion academica sobre cuantizacion: al disponer de la matriz de niveles completa, resulta util para estudios sobre el impacto de la cuantizacion en modelos de 30B con imatrix.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun el nivel de cuantizacion, para un modelo de 30B): IQ1_S e IQ1_M alrededor de 4-5 GB; Q2_K y Q2_K_S alrededor de 10-11 GB; Q3_K_M y IQ3_M alrededor de 14-16 GB; Q4_K_M e IQ4_XS alrededor de 18-20 GB; Q5_K_M alrededor de 21-23 GB; Q6_K alrededor de 25-27 GB. Son estimaciones orientativas, no confirmadas en la model card.
- GPU recomendadas: A100 80 GB, H100 80 GB o RTX 6000 Ada para Q5_K_M y Q6_K con contexto amplio; RTX 4090 (24 GB) para Q4_K_M e IQ4_XS; RTX 3090 (24 GB) para Q4_K_M; RTX 4080 (16 GB) para IQ3_M o Q3_K_M.
- Cabe en GPU de consumo: si, en RTX 4090/3090 (24 GB) con Q4_K_M o inferiores, y en tarjetas de 16 GB con cuantizaciones de 3 bits o menores.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), llama-cpp-python, llama-server y servidores compatibles con GGUF. vLLM y TGI dependen de soporte GGUF en la version instalada; no consta compatibilidad verificada para este repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| mradermacher/Lunati-V1-30B-i1-GGUF | 30B (segun nombre); metadatos del Hub: 6,66 M | no disponible | no disponible | Hugging Face, GGUF | Cuantizaciones weighted/imatrix de Lunati-V1-30B |
| deshihito/Lunati-V1-30B | 30B (segun nombre) | no disponible | no disponible | Hugging Face | Modelo base en pesos Hugging Face |
| Alternativas GGUF de la familia 30B | 30B | no disponible | variada | Hugging Face | Existen cuantizaciones comparables de otros 30B, pero no se dispone de datos verificados en la informacion proporcionada |

No se dispone de datos comparativos verificados de otros modelos similares en la informacion disponible.

## Limitaciones y advertencias

- La model card no especifica licencia; no se puede asumir uso comercial permitido sin revisar la licencia del modelo base (deshihito/Lunati-V1-30B).
- No hay descripcion de arquitectura, datos de entrenamiento, sesgos ni comportamiento idiomatico.
- El repositorio tiene 0 descargas y 0 likes; no hay evidencia de comunidad ni de validacion independiente.
- El tamano del repositorio (0,0 GB) no concuerda con las cuantizaciones listadas en tags, por lo que conviene verificar la integridad de los archivos antes de usar.
- La discrepancia entre los 30B declarados en el nombre y los 6.661.408 parametros en metadatos sugiere que estas cifras no son fiables como referencia de tamano.
- Las cuantizaciones de 1 y 2 bits (IQ1_S, IQ1_M, IQ2_XXS) implican perdida de calidad importante; usarlas en produccion requiere validacion propia.
- Riesgo de alucinacion no cuantificado por el autor; no hay evaluaciones publicadas.
- La ausencia de informacion sobre tokenizer, lenguajes y contexto dificulta planificar aplicaciones con requisitos de ventana larga o multilingues.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mradermacher/Lunati-V1-30B-i1-GGUF
- Modelo base: https://huggingface.co/deshihito/Lunati-V1-30B
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la informacion proporcionada.
