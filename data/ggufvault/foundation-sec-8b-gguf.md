# ggufvault/Foundation-Sec-8B-GGUF

## Resumen

Foundation-Sec-8B-GGUF es la version cuantizada en formato GGUF de Foundation-Sec-8B, un modelo de lenguajes de 8.031.309.888 parametros orientado a ciberseguridad y desarrollado originalmente por fdtn-ai. Esta publicacion corre a cargo de ggufvault, que genera los ficheros estaticos K-Quant mediante llama.cpp (`Q8_0`, `Q6_K`, `Q5_K_M` y `Q4_K_M`) para su despliegue local en motores como llama.cpp, Ollama, LM Studio, Jan u Open WebUI.

El modelo hereda la arquitectura LlamaForCausalLM de la familia Llama 3.1, con una ventana de contexto maxima de 131.072 tokens, y se distribuye bajo licencia Apache 2.0. Su relevancia actual radica en que ofrece un modelo especializado en tareas de seguridad (inteligencia de amenazas, analisis de vulnerabilidades y clasificacion CTI) en un unico fichero de 5,36 GB (Q4_K_M), ejecutable en GPUs de consumo, algo que las versiones en precision completa no permiten sin alojamiento de mayor coste.

La publicacion acumula 1.662 descargas y un repositorio de 26,9 GB que contiene todas las variantes de cuantizacion. Existe ademas una edicion separada con cuantizaciones tipo iMatrix (`IQ4_NL`, `IQ4_XS`, `IQ3_M`) en el repositorio `ggufvault/Foundation-Sec-8B-i1-GGUF`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only, linaje Llama 3.1 8B) |
| Parametros totales | 8.031.309.888 (8,03B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); variantes iMatrix en repositorio i1 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (ficheros principales); libreria declarada: transformers |

Desglose de ficheros disponibles:

| Cuantizacion | Tamano de fichero | RAM/VRAM minima | Notas del autor |
|---|---:|---:|---|
| Q8_0 | 8,54 GB | ~10,4 GB | Calidad casi indistinguible de BF16; maximo GGUF recomendado |
| Q6_K | 6,88 GB | ~8,4 GB | Retencion muy alta en razonamiento y codigo |
| Q5_K_M | 6,10 GB | ~7,4 GB | Equilibrio calidad/memoria |
| Q4_K_M | 5,36 GB | ~6,6 GB | ~4,85 bpw; recomendado como opcion diaria por velocidad/calidad |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de tipo Llama (`LlamaForCausalLM`), derivado de la estirpe Llama 3.1 8B y afinado posteriormente por fdtn-ai para dominios de ciberseguridad. El modelo base tiene 8,03B de parametros densos y soporta hasta 131.072 tokens de contexto, lo que permite procesar informes tecnicos extensos, trazas de seguridad o diffs de codigo sin truncamiento.

Esta publicacion concreta no aporta datos sobre el volumen de tokens de entrenamiento, la composicion del dataset ni sobre si se aplicaron tecnicas de RLHF o DPO; esa informacion no esta disponible en la pagina. Lo que si se documenta es el corpus de calibracion utilizado para generar las cuantizaciones K-Quant: `bartowski_v6` (GGUFVault v6 Hybrid, mezcla de chat, tool calling, codigo y chain-of-thought), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Se trata de una mezcla estratificada multidominio pensada para preservar la precision en matematicas, codigo y llamadas a herramientas tras la cuantizacion, no de datos de preentreno del modelo.

## Capacidades

- Generacion de texto en ingles con ventana de contexto de hasta 131.072 tokens.
- Razonamiento especializado en ciberseguridad: analisis de inteligencia de amenazas (CTI), clasificacion de informes, interpretacion de vulnerabilidades y objetos maliciosos.
- Chain-of-thought y razonamiento matematico, reforzado por la presencia de `openai/gsm8k` en el corpus de calibracion.
- Generacion y explicacion de codigo, con el corpus `python_code_instructions_18k_alpaca` como referencia de calibracion.
- Soporte declarado de chat multi-turno y de function/tool calling mediante el corpus de calibracion, aunque la model card no detalla esquemas de herramienta concretos.
- Uso como modelo base para agentes y razonamiento multi-paso con contexto largo.
- Capacidad multilingue: limitada al ingles segun la etiqueta `language: en`.
- No se declaran capacidades de vision, audio ni modos de razonamiento con etiquetas think.

## Casos de uso

- **Triage de alertas de seguridad**: ingestando boletines, alertas SIEM y descripciones de CVE dentro de la ventana de 131.072 tokens, el modelo puede resumir y priorizar incidentes en una sola pasada sin fragmentar el contexto.
- **Analisis de inteligencia de amenazas (CTI)**: clasificacion de informes de grupos de amenaza y extraccion de indicadores (TTPs, IOCs) aprovechando el ajuste de fdtn-ai sobre datos CTI, que le permite superar a Llama 3.1 8B base en CTI-MCQA y CTI-RCM.
- **Asistente de revision de codigo seguro**: analisis de diffs y fragmentos de codigo Python en busca de patrones inseguros, ejecutable en local con Q4_K_M (5,36 GB) sin enviar codigo propietario a servicios externos.
- **Atencion a desarrolladores de seguridad**: bot multi-turno en Ollama o LM Studio que responde consultas sobre vulnerabilidades, mitigaciones y buenas practicas, con despliegue en una sola maquina.
- **Generacion de reglas y firmas**: redaccion asistida de reglas de deteccion (por ejemplo, expresiones para sistemas de deteccion de intrusiones) y de descripciones de hallazgos, con validacion humana posterior.
- **Pipelines de analisis offline con contexto largo**: procesamiento de logs extensos o informes de pentest de decenas de miles de tokens en entornos aislados, usando llama-server con `-c 32768` o superior y offload completo en GPU.
- **Integracion en flujos de agentes**: el soporte de tool calling y el contexto amplio permiten encadenar consultas a APIs de vulnerabilidades o bases de datos internas mediante llama-server con interfaz compatible con OpenAI.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los del modelo base antes de cuantizar, copiados de `fdtn-ai/Foundation-Sec-8B`:

| Benchmark | Foundation-Sec-8B | Llama 3.1 8B | Llama 3.1 70B |
|---|---:|---:|---:|
| CTI-MCQA | 67,39 | 64,14 | 68,23 |
| CTI-RCM | 75,26 | 66,43 | 72,66 |

No se han publicado resultados de benchmarks especificos para las cuantizaciones GGUF en la informacion disponible, ni mediciones de perplejidad o degradacion por cuantizacion. El autor indica cualitativamente que Q8_0 es practicamente indistinguible de BF16 y que Q6_K retiene casi por completo el rendimiento en razonamiento y codigo, pero sin cifras que lo respalden.

## Requisitos de hardware

- VRAM/RAM estimada segun cuantizacion (cifras del autor): Q8_0 ~10,4 GB, Q6_K ~8,4 GB, Q5_K_M ~7,4 GB, Q4_K_M ~6,6 GB. A esas cifras debe sumarse el espacio del contexto KV cache, que crece con la longitud de contexto elegida.
- GPU recomendadas: ninguna se cita explicitamente, pero por memoria las variantes Q6_K y superiores encajan en GPUs de 12-16 GB (por ejemplo RTX 4070 Ti, RTX 4080, RTX 4090), mientras que Q4_K_M entra en GPUs de 8 GB si se limita el contexto y se hace offload parcial.
- Cabe en GPU de consumo: si, con Q5_K_M y Q4_K_M en tarjetas de 8-12 GB; para contexto completo de 131.072 tokens se necesita margen adicional de VRAM que no se cuantifica en la ficha del autor.
- Opciones de despliegue: llama.cpp (`llama serve`, `llama-cli`, `llama-server`), Ollama (`ollama run hf.co/ggufvault/Foundation-Sec-8B-GGUF:Q4_K_M`), LM Studio, Jan, KoboldCpp y Open WebUI. La model card incluye comandos con `-ngl 99` y `-fa auto` para offload total y Flash Attention.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato disponible |
|---|---|---|---|---|---|
| Foundation-Sec-8B-GGUF (este) | 8,03B | 131.072 | Ciberseguridad | Apache 2.0 | GGUF (Q4-Q8) |
| fdtn-ai/Foundation-Sec-8B | 8,03B | 131.072 | Ciberseguridad | Apache 2.0 | Pesos completos del base |
| Llama 3.1 8B | 8,03B | 131.072 | Uso general | Licencia Llama 3.1 | Original y multiples GGUF |
| Llama 3.1 70B | ~70B | 131.072 | Uso general | Licencia Llama 3.1 | Original y GGUF |

En los benchmarks CTI publicados, Foundation-Sec-8B supera a Llama 3.1 8B en CTI-MCQA (67,39 frente a 64,14) y CTI-RCM (75,26 frente a 66,43), y en CTI-RCM tambien supera a Llama 3.1 70B (72,66). No hay datos comparativos de las cuantizaciones concretas de ggufvault frente a otras publicaciones GGUF del mismo modelo base.

## Limitaciones y advertencias

- Idioma: el modelo esta etiquetado unicamente como ingles; su rendimiento en castellano no esta documentado y previsiblemente sera inferior.
- Riesgo de alucinacion: al ser un modelo de 8B sin datos publicados sobre mitigaciones posteriores, puede generar referencias a CVE, firmas o procedimientos inventados; en ciberseguridad esto debe validarse siempre contra fuentes autoritativas.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible.
- Cuantizacion: las variantes Q4_K_M y Q5_K_M introducen perdida de precision; la model card no publica mediciones de esta degradacion. Para tareas de clasificacion fina en CTI conviene usar Q6_K o Q8_0.
- Licencia: Apache 2.0 en esta publicacion, pero el linaje original es Llama 3.1; deben revisarse las condiciones de la licencia Llama aplicables al modelo base mas alla de la etiqueta de la ficha.
- Repositorio de terceros: la cuantizacion es obra de ggufvault, no del autor original fdtn-ai; no hay garantia de mantenimiento ni de correspondencia exacta con el modelo base.
- Contexto: aunque se declaran 131.072 tokens, la model card no documenta si el modelo base fue entrenado con extension de contexto efectiva a esa longitud ni si la calidad se degrada en posiciones muy aleatorias.
- Produccion: no hay benchmark de latencia ni de tasa de errores en tool calling; la integracion con agentes requiere evaluacion propia.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Foundation-Sec-8B-GGUF
- Modelo base: https://huggingface.co/fdtn-ai/Foundation-Sec-8B
- Variante iMatrix: https://huggingface.co/ggufvault/Foundation-Sec-8B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Linaje Llama 3.1 8B: https://huggingface.co/meta-llama/Llama-3.1-8B
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
