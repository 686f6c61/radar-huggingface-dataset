# ggufvault/Foundation-Sec-8B-i1-GGUF

## Resumen

Foundation-Sec-8B-i1-GGUF es la version cuantizada en formato GGUF del modelo Foundation-Sec-8B, desarrollado originalmente por fdtn-ai y derivado de la arquitectura Llama 3.1 8B. Esta publicacion corre a cargo de ggufvault y emplea cuantizaciones no lineales del tipo IQ (IQ4_NL e IQ4_XS) generadas con llama.cpp mediante calibracion con imatrix, pensadas para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. El modelo esta especializado en ciberseguridad y soporta una ventana de contexto de hasta 131.072 tokens.

El problema que resuelve es doble: por un lado, ofrece un modelo de 8.031 millones de parametros afinado para tareas de seguridad (analisis de CTI, razonamiento sobre amenazas), y por otro, pone a disposicion versiones de 4,94 GB y 5,15 GB que caben en GPU de consumo y en equipos con unos 6 GB de VRAM. La relevancia actual radica en que las cuantizaciones IQ con proteccion de tensores de salida y embedding en Q8_0 logran una relacion calidad/tamano superior a los K-quants estaticos a igualdad de bits por peso (~4,25 y ~4,50 bpw respectivamente).

La licencia es Apache 2.0, lo que facilita el uso comercial, y el repositorio acumula 1.547 descargas desde su creacion el 21 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 8.031.309.888 (8,03 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | IQ4_NL (~4,50 bpw) e IQ4_XS (~4,25 bpw), con tensores de salida/embedding en Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien descargable via transformers/Hugging Face CLI) |

Ficheros disponibles en este repositorio:

| Cuantizacion | Fichero | Tamano | RAM/VRAM minima | Notas |
|---|---|---|---|---|
| IQ4_NL | Foundation-Sec-8B.i1-IQ4_NL.gguf | 5,15 GB | ~6,2 GB | 4 bits no lineal con imatrix; supera a Q4_K_S a tamano similar; recomendado |
| IQ4_XS | Foundation-Sec-8B.i1-IQ4_XS.gguf | 4,94 GB | ~6,0 GB | 4 bits compacto con imatrix; buen equilibrio calidad/tamano; recomendado |

## Arquitectura y entrenamiento

La arquitectura subyacente es LlamaForCausalLM, un transformer decoder-only de 8,03 B de parametros derivado de Llama 3.1 8B y posteriormente especializado por fdtn-ai en el dominio de ciberseguridad (Foundation-Sec-8B). El modelo base no es MoE, por lo que todos los parametros estan activos en cada paso de inferencia.

Esta version concreta no re-entrena los pesos: aplica cuantizacion post-entrenamiento con llama.cpp usando calibracion imatrix (perfil de tensor protegido `sota_protect` con corpus de referencia `bartowski_v6`). El corpus de calibracion es una mezcla estratificada multidisciplinar que combina `bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, cubriendo chat multi-turno, function/tool calling, razonamiento matematico con cadena de pensamiento y fragmentos de codigo. Los tensores de salida y de embedding se mantienen en Q8_0 para limitar la degradacion de precision.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de pre-entrenamiento del modelo base ni si se utilizo RLHF o DPO en su alineamiento.

## Capacidades

- Generacion de texto en ingles y razonamiento general heredado de Llama 3.1 8B.
- Especializacion en ciberseguridad: analisis de inteligencia de amenazas (CTI), razonamiento sobre aparicion de amenazas y tareas de seguridad defensiva.
- Soporte de generacion de codigo y matematicas (incluido razonamiento con cadena de pensamiento, incentivado por el corpus de calibracion).
- Function calling y tool calling, segun la mezcla de calibracion que incluye datos de llamada a herramientas.
- Compatibilidad con flujos de agentes y razonamiento multi-paso.
- Capacidad multilingue limitada al ingles (idioma declarado: en).
- Ejecucion en runtimes de inferencia local via GGUF: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y KoboldCpp.
- No se han documentado capacidades de vision, audio ni modo de pensamiento explicito con etiquetas think en la informacion disponible.

## Casos de uso

- Analisis de informes de ciberseguridad: el modelo puede resumir y responder preguntas multifamilia sobre informes de CTI gracias a su ventana de 128K tokens, lo que permite ingerir documentos largos sin truncar.
- Clasificacion y evaluacion de amenazas: uso en tareas tipo CTI-MCQA y CTI-RCM, donde el modelo base rinde por encima de Llama 3.1 8B segun los benchmarks del autor (ver seccion siguiente).
- Asistente local de operaciones de seguridad: despliegue en estaciones de trabajo aisladas (air-gapped) gracias a que las cuantizaciones de 4,94-5,15 GB caben en unos 6 GB de VRAM, sin dependencia de la nube.
- Generacion de codigo de scripting defensivo: soporta tool calling y puede integrarse en pipelines para generar scripts de analisis, parseo de logs o automatizacion de respuestas.
- Automatizacion en pipelines de CI/CD: como herramienta de revision de alertas de seguridad y analisis de codigo dentro de flujos automatizados que invocan al modelo mediante llama-server (API compatible con OpenAI).
- Atencion a desarrolladores con LM Studio u Ollama: puesta en marcha en minutos con una sola instruccion (`ollama run hf.co/ggufvault/Foundation-Sec-8B-i1-GGUF:IQ4_XS`) para experimentacion e investigacion en seguridad con contexto largo.
- Razonamiento con cadena de pensamiento para problemas matematicos y de logica: aprovechando la inclusion de gsm8k en el corpus de calibracion para tareas cuantitativas basicas en entornos de seguridad (metricas, puntuaciones, calculos de riesgo).

## Benchmarks y rendimiento

Los unicos resultados disponibles provienen del modelo base fdtn-ai/Foundation-Sec-8B, es decir, datos de referencia previos a la cuantizacion. No se han publicado resultados especificos de los ficheros cuantizados IQ4_XS e IQ4_NL.

| Benchmark | Foundation-sec-8B | Llama 3.1 8B | Llama 3.1 70B |
|---|---:|---:|---:|
| CTI-MCQA | 67,39 | 64,14 | 68,23 |
| CTI-RCM | 75,26 | 66,43 | 72,66 |

En CTI-MCQA, Foundation-Sec-8B supera a Llama 3.1 8B en 3,25 puntos y se queda a 0,84 puntos de Llama 3.1 70B. En CTI-RCM supera a Llama 3.1 8B en 8,83 puntos y a Llama 3.1 70B en 2,60 puntos.

## Requisitos de hardware

- VRAM/RAM estimada: ~6,2 GB minimos para IQ4_NL (5,15 GB de fichero) y ~6,0 GB para IQ4_XS (4,94 GB de fichero), segun la tabla del autor.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM (por ejemplo RTX 3060 8 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090). En tarjetas de 6 GB el margen es minimo y puede requerir offload parcial a CPU.
- GPU recomendadas de mayor capacidad: A100, H100 o RTX 4090 permiten descarga completa en GPU y contextos mas largos; el autor recomienda `-ngl 99` (todo en GPU) con Flash Attention (`-fa auto`).
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`, `llama serve`), Ollama, LM Studio, Jan, KoboldCpp, Open WebUI y llama-swap.
- Contexto en despliegue: el autor sugiere `-c 16384` o `-c 32768` en los ejemplos, inferior al maximo de 131.072 tokens, debido al coste adicional de memoria de la cache KV.
- Latencia y throughput: no disponible (no se proporcionan cifras de tokens por segundo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato | Benchmark CTI-RCM |
|---|---|---|---|---:|---|---:|
| Foundation-Sec-8B (base) | 8,03 B | 128K | Ciberseguridad | Apache 2.0 | safetensors | 75,26 |
| Foundation-Sec-8B-i1-GGUF (este) | 8,03 B | 128K | Ciberseguridad | Apache 2.0 | GGUF (IQ4) | no disponible (derivado) |
| Llama 3.1 8B | 8,03 B | 128K | Generalista | Llama 3.1 Community | safetensors/GGUF | 66,43 |
| Llama 3.1 70B | 70 B | 128K | Generalista | Llama 3.1 Community | safetensors/GGUF | 72,66 |

Frente a los cuantizados estandar del mismo modelo (Q8_0, Q6_K, Q5_K_M, Q4_K_M) publicados en `ggufvault/Foundation-Sec-8B-GGUF`, esta edicion i1-GGUF ofrece cuantizaciones no lineales IQ con proteccion de tensores a igualdad o menor tamano; no hay datos de benchmark publicados para compararlas numericamente.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada, aunque hereda los sesgos del modelo base Llama 3.1 8B y del corpus de calibracion del cuantizador.
- Riesgo de alucinacion: presente como en cualquier modelo de 8 B; no existe validacion factual especifica en el dominio de seguridad, por lo que sus recomendaciones no deben tomarse como asesoramiento de seguridad sin revision humana.
- Limitacion de idioma: solo ingles declarado; el rendimiento en castellano no esta garantizado ni evaluado.
- Contexto: aunque el maximo teorico es de 131.072 tokens, los ejemplos del autor emplean 16K-32K por el coste de la cache KV; usar el maximo requiere memoria adicional no cuantizada.
- Cuantizacion 4 bits: las versiones IQ4_XS e IQ4_NL introducen perdida de precision frente al modelo base; no hay benchmarks publicados que cuantifiquen esa degradacion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Llama 3.1 8B tiene la licencia Llama 3.1 Community, cuyas condiciones pueden aplicar al uso derivado; conviene revisar ambas.
- En produccion: los datos de benchmarks son del modelo sin cuantizar y no de estos ficheros; la calibracion es generalista (chat, tool, code, CoT) y no especifica de seguridad, lo que puede introducir desviaciones en tareas muy tecnicas de CTI.
- Numero de likes: 0 y 1.547 descargas indican una adopcion temprana; no hay evidencia comunitaria de estabilidad en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Foundation-Sec-8B-i1-GGUF
- Modelo base: https://huggingface.co/fdtn-ai/Foundation-Sec-8B
- Cuantizaciones K estandar del mismo modelo: https://huggingface.co/ggufvault/Foundation-Sec-8B-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Linaje Llama 3.1 8B: https://huggingface.co/meta-llama/Llama-3.1-8B
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Ficheros directos:
  - https://huggingface.co/ggufvault/Foundation-Sec-8B-i1-GGUF/resolve/main/Foundation-Sec-8B.i1-IQ4_XS.gguf
  - https://huggingface.co/ggufvault/Foundation-Sec-8B-i1-GGUF/resolve/main/Foundation-Sec-8B.i1-IQ4_NL.gguf
