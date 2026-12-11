# Mugearite/Qwen3.8-Flash-Next-IQ3_S-Q4

## Resumen

Qwen3.8-Flash-Next IQ3_S-Q4 es una cuantizacion de precision mixta del modelo Qwen3.8-Flash-Next, publicada por el usuario Mugearite sobre el pack IQ3_S de ISTA-DASLab (GSQ-RCO). No es un modelo nuevo ni un fine-tuning: es un empaquetado de pesos cuantizados en el que se sustituyen selectivamente los expertos enrutados de 20 de las 48 capas por otras cuantizaciones (UD-Q4_K_XL de Unsloth e IQ3_XXS del propio GSQ-RCO), y se elevan a 8 bits dos tensores no experto (la tabla de n-gramas y las proyecciones de salida de las 36 capas Gated DeltaNet). El objetivo es mejorar la fidelidad respecto al modelo de referencia a un coste de bits moderado: 3,89 bits por peso frente a 3,49 del IQ3_S original.

La relevancia del artefacto es practica: demuestra una metodologia de cuantizacion guiada por mediciones de divergencia KL capa a capa, en lugar de aplicar una receta uniforme. El autor documenta que las capas tardias (31-47) son las que mas pierden a 3 bits y las intermedias (7-29) las que menos, y que las mejoras se acumulan al combinarlas mientras que las degradaciones se componen de forma negativa. El resultado es un 36 % menos de divergencia KL que el IQ3_S de partida, con 9 respuestas correctas mas de 198 en GPQA-Diamond y una penalizacion de decodificacion del 7-12 % en el fork Mugearite.

El modelo subyacente, Qwen3.8-Flash-Next, es una arquitectura MoE hibrida con atencion y capas Gated DeltaNet (SSM), con un drafter MTP integrado y proyector de vision. El fichero se distribuye en formato `.basalt` version 2, un contenedor propio del runtime Basalt, no en GGUF ni safetensors, lo que limita su uso a dicho ecosistema. La licencia es la Qwen Community License 1.0. El autor lo marca explicitamente como experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: atencion + Gated DeltaNet (SSM), con drafter MTP y proyector de vision |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (config de 1 slot); 1.048.576 tokens con YaRN (config alternativa) |
| Tipos de cuantizacion | Precision mixta: IQ3_S base, IQ3_XXS, UD-Q4_K_XL, Q8_0, Q2_0, Q4_K, Q5_K, Q6_K, IQ4_NL (segun tensor) |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (`license: other`) |
| Formato de pesos | `.basalt` version 2 (runtime Basalt 0.2.1 o superior) |
| Tamano del fichero | 111,4 GiB (119,6 GB reportados en la tabla de calidad) |
| Bits por peso (todas las pesos) | 3,89 (expertos enrutados: 3,74) |
| Capas totales | 48 (36 con Gated DeltaNet) |
| Repo en Hugging Face | 213,5 GB |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next combina atencion con capas Gated DeltaNet, un mecanismo de estado recurrente que sustituye la atencion en 36 de las 48 capas. Incluye un drafter MTP (multi-token prediction) para decodificacion especulativa y un proyector de vision, lo que indica capacidad multimodal de entrada. La estructura MoE distribuye expertos enrutados por capa, con expertos compartidos adicionales, routers y una tabla de n-gramas (`per_layer_token_embd`) que actua como mecanismo auxiliar de prediccion.

Sobre el entrenamiento original no se aporta informacion en la model card: no se detallan tokens, composicion del dataset ni si hubo RLHF o DPO. Lo que si se documenta con detalle es el proceso de cuantizacion. El autor construyo una build de desarrollo que cargaba los expertos de capas seleccionadas desde un segundo pack, de modo que cada sustitucion pudiera medirse sin regenerar el fichero. Cada capa se evaluo contra cada pack fuente (UD-Q4_K_XL completo, solo las filas `down` de UD-Q4_K_XL, IQ3_XXS y Q2_0) mediante divergencia KL frente a una referencia Q8_0 sobre 50 fragmentos de wikitext-2, y los conjuntos de sustituciones se validaron sobre otros 50 fragmentos no vistos. Los tensores no experto se eligieron con el mismo criterio, clase a clase, sobre 100 fragmentos.

Las sustituciones aplicadas son: capas 3, 5, 31, 36 y 39 con expertos UD-Q4_K_XL; capas 1, 8, 10, 12, 13, 20 y 21 con gate y up en IQ3_S y down en UD-Q4_K_XL; capas 0, 18, 28, 30, 32, 34, 37 y 43 con IQ3_XXS de GSQ-RCO; las 28 restantes conservan IQ3_S. La tabla de n-gramas pasa de IQ4_NL a Q8_0 y las proyecciones `ssm_out` de las 36 capas Gated DeltaNet pasan a Q8_0 (frente a Q6_K en 29 capas y Q4_K o Q5_K en 7). Todos los tensores sustituidos se copian byte a byte desde su pack de origen, sin recuantizar.

## Capacidades

- Generacion de texto y razonamiento de proposito general, heredados del modelo base Qwen3.8-Flash-Next.
- Procesamiento de vision mediante el proyector incluido, que se conserva intacto del pack IQ3_S.
- Decodificacion especulativa mediante el drafter MTP integrado, tambien conservado sin cambios.
- Manejo de contexto muy largo: hasta 262.144 tokens en la configuracion estandar y 1.048.576 tokens con YaRN.
- Prediccion asistida por tabla de n-gramas (`per_layer_token_embd`), almacenada a 8 bits en este pack.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking con etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos con contexto de 262.144 tokens: informes anuales, expedientes o bases de codigo completas pueden procesarse en una sola pasada sin troceado, aprovechando la ventana nativa del modelo.
- Procesamiento de repositorios completos con la configuracion de 1.048.576 tokens y YaRN: util para revision de codigo a escala de monorepositorio o auditoria de dependencias, donde el coste de recuperacion por trozos seria prohibitivo.
- Despliegue en una unica RTX 5090 bajo Windows: el pack esta optimizado para el fork Mugearite de Basalt, que cubre todos los pares de formato de experto presentes, lo que permite servir el modelo en hardware de consumo de gama alta.
- Transcripcion y comprension de documentos escaneados o capturas: el proyector de vision se conserva intacto, de modo que tareas de extraccion de datos a partir de imagenes siguen disponibles pese a la cuantizacion.
- Evaluacion comparativa de tecnicas de cuantizacion: el artefacto sirve como referencia reproducible de cuantizacion guiada por KL, con mediciones publicadas por clase de tensor y por capa, para investigadores que estudien el impacto de la precision mixta.
- Generacion de codigo asistida en local con contexto largo: la ventana extendida permite mantener el historial completo de un proyecto pequeno, aunque la penalizacion de decodificacion del 7-12 % frente a IQ3_S debe tenerse en cuenta en flujos interactivos.
- Servicio de inferencia con un solo slot de concurrencia: las configuraciones incluidas (`1slot`) estan pensadas para un unico flujo simultaneo, adecuadas para uso personal o entornos de desarrollo mas que para produccion multiusuario.

## Benchmarks y rendimiento

Calidad medida sobre wikitext-2, 100 fragmentos de 512 tokens, frente a una base de divergencia KL de llama.cpp Q8_0 (PPL base 3,2808), con cache KV int8. Las elecciones de capas usaron solo los fragmentos 0-49; la ultima columna es la validacion en datos no vistos.

| Modelo | Fichero | PPL | KLD media | Mismo top-1 | KLD, fragmentos 50-99 |
|---|---:|---:|---:|---:|---:|
| GSQ-RCO IQ3_S | 87,6 GB | 3,3738 | 0,1520 | 87,29 % | 0,1482 |
| Primera build | 93,9 GB | 3,3230 | 0,1126 | 88,99 % | 0,1136 |
| Este pack | 119,6 GB | 3,2309 | 0,0979 | 89,65 % | 0,0978 |
| UD-Q4_K_XL | 114,6 GB | 3,3234 | 0,0561 | 92,29 % | 0,0575 |
| Q8_0 | 192,2 GB | 3,2854 | 0,0298 | 94,37 % | 0,0287 |

Rendimiento adicional reportado por el autor:

| Metrica | Valor |
|---|---|
| Bits por peso (todas) | 3,89 frente a 3,49 de IQ3_S |
| Reduccion de divergencia KL frente a IQ3_S | 36 % |
| GPQA-Diamond (198 preguntas) | +9 respuestas correctas frente a IQ3_S |
| Penalizacion de decodificacion | 7-12 % mas lento en Mugearite |

Ganancias por clase de tensor no experto, medidas sobre 100 fragmentos con la tabla de n-gramas a 8 bits ya aplicada:

| Clase | Cambio de tamano | Divergencia KL |
|---|---:|---:|
| Proyecciones de salida de Gated DeltaNet | +150 MiB | -6,7 % |
| Proyecciones q/k/v de Gated DeltaNet | +67 MiB | -2,0 % |
| Atencion q/k/v/output | +50 MiB | -1,8 % |
| Gate de Gated DeltaNet | +85 MiB | -0,9 % |
| Expertos compartidos | +65 MiB | aprox. 0 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero ocupa 111,4 GiB, por lo que requiere al menos 112 GiB de memoria de GPU o un esquema de offload a RAM del sistema. Con la configuracion de 1.048.576 tokens, la cache KV anade una demanda adicional significativa no cuantificada en la informacion disponible.
- GPU recomendadas: RTX 5090 (32 GB) es el objetivo declarado del fork Mugearite, lo que implica offload parcial a memoria del sistema. Para carga completa en VRAM harian falta soluciones multi-GPU o aceleradores de 80 GB o mas (A100 80 GB, H100 80 GB), aunque no se documenta soporte explicito en la model card.
- Cabe en GPU de consumo: si, en una RTX 5090 bajo Windows con el fork Mugearite, segun el autor, presumiblemente con offload dado el tamano del fichero.
- Opciones de despliegue: Basalt 0.2.1 o superior (runtime generico) y el fork Mugearite de Basalt (Windows, una RTX 5090), que es mas rapido y cubre todos los pares de formato de experto del pack. No hay soporte de llama.cpp, vLLM, TGI ni Ollama para el formato `.basalt`.
- Latencia y throughput: no se publican valores absolutos de tokens por segundo; solo la penalizacion relativa del 7-12 % en decodificacion frente a IQ3_S y la observacion de que anadir las proyecciones q/k/v y atencion a 8 bits costaba un 11-13 % adicional con 6 peticiones concurrentes.

## Comparativa con modelos similares

| Modelo | Formato | Tamano | Bits/peso | KLD media | Licencia | Runtime |
|---|---|---:|---:|---:|---|---|
| Este pack (IQ3_S-Q4) | `.basalt` | 119,6 GB | 3,89 | 0,0979 | Qwen Community 1.0 | Basalt / Mugearite |
| GSQ-RCO IQ3_S | GGUF | 87,6 GB | 3,49 | 0,1520 | Qwen Community 1.0 | llama.cpp y derivados |
| Unsloth UD-Q4_K_XL | GGUF | 114,6 GB | 5,25 | 0,0561 | Qwen Community 1.0 | llama.cpp y derivados |
| Q8_0 (referencia) | GGUF | 192,2 GB | 8,00 aprox. | 0,0298 | Qwen Community 1.0 | llama.cpp y derivados |

La comparativa relevante es interna al ecosistema de cuantizaciones del mismo modelo base. Frente a IQ3_S, este pack mejora la fidelidad un 36 % en KL a cambio de 32 GB mas de fichero y un 7-12 % menos de velocidad de decodificacion. Frente a UD-Q4_K_XL, ocupa 5 GB mas pero mantiene una KLD casi el doble de alta (0,0979 frente a 0,0561), de modo que la cuantizacion de 4 bits de Unsloth sigue siendo mas fiel; la ventaja de este pack esta en el menor numero de bits por peso (3,89 frente a 5,25) y en un tamano de fichero comparable. No se dispone de comparacion con otras cuantizaciones del mismo modelo base ni con modelos de tamano similar de otros autores.

## Limitaciones y advertencias

- Caracter experimental declarado explicitamente por el autor; no hay garantia de estabilidad ni de soporte a largo plazo.
- Formato propietario `.basalt` version 2: no es compatible con llama.cpp, Ollama, vLLM, TGI ni ninguna herramienta estandar de inferencia. Requiere Basalt 0.2.1 o el fork Mugearite.
- La PPL de este pack (3,2309) es inferior a la de la referencia Q8_0 (3,2854) sobre wikitext-2. El autor lo atribuye a que los errores favorecen los tokens correctos en ese texto concreto; no debe interpretarse como superioridad general del pack cuantizado.
- La validacion se limita a wikitext-2 y GPQA-Diamond. No hay evaluacion en tareas de codigo, matematicas, multilingue ni agentes, por lo que el comportamiento fuera de esos dominios es desconocido.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; cabe esperar el del modelo base incrementado por la cuantizacion a 3-4 bits.
- Idiomas soportados: no disponible. La ventana de 1.048.576 tokens depende de YaRN, una tecnica de extension que puede degradar la calidad en contextos muy largos respecto al entrenamiento original.
- La licencia Qwen Community License 1.0 impone condiciones especificas para uso comercial que deben revisarse en el fichero `LICENSE` incluido; no es una licencia permisiva tipo Apache 2.0.
- La configuracion de un solo slot limita la concurrencia: no esta pensada para servir multiples peticiones simultaneas en produccion.
- El repositorio ocupa 213,5 GB, mas del doble que el fichero principal, por la presencia de multiples configuraciones y posiblemente revisiones anteriores.
- La primera build de este mismo nombre (commit 76d7cec1, 93,9 GB) tenia mayor divergencia KL; conviene verificar el commit descargado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mugearite/Qwen3.8-Flash-Next-IQ3_S-Q4
- Commit de la primera build: https://huggingface.co/Mugearite/Qwen3.8-Flash-Next-IQ3_S-Q4/tree/76d7cec119bfc365dbc8517a5bfee25e36616090
- Runtime Basalt: https://github.com/jesdga95/basalt
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Pack de cuantizacion GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Cuantizaciones Unsloth: https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
