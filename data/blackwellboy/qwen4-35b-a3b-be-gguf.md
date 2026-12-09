# BlackwellBoy/Qwen4-35B-A3B-BE-GGUF

## Resumen

Qwen4-35B-A3B-BE-GGUF es una cuantizacion GGUF del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario independiente BlackwellBoy bajo el sello "Blackwell Edition". Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con 35 000 millones de parametros totales de los que solo unos 3000 millones se activan por token, lo que permite ejecutarlo en tarjetas graficas de consumo de 8, 12 y 16 GB de VRAM combinando la GPU con RAM del sistema y lectura desde SSD. El autor lo distribuye como una unica cuantizacion IQ4_XS de 31,8 GB que mantiene atencion, experto compartido y capas DeltaNet a 6-8 bits.

La relevancia de esta ficha radica en su estrategia de despliegue: en lugar de comprimir el modelo a 2 bits para que quepa en la tarjeta, el autor reparte los expertos entre VRAM, RAM y disco, y anade una tabla de n-gramas de 11 GB leida directamente del SSD. Con ello consigue velocidades de 43-76 tok/s y contexto de hasta 128K en hardware modesto, algo poco habitual en un modelo de 35B. El modelo base incorpora ademas una variante "uncensored/heretic" que elimina los rechazos del modelo original.

La informacion disponible sobre el modelo base (Qwen4-35B-A3B) es limitada en esta ficha: no se detallan los datos de entrenamiento, la composicion del dataset ni los idiomas soportados. Los datos tecnicos proceden de la model card del autor de la cuantizacion y de los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con capas DeltaNet y experto compartido |
| Parametros totales | 56 376 690 560 (segun safetensors); 35B segun la model card del autor |
| Parametros activos | 3B por token |
| Longitud de contexto | Hasta 128K (131 072 tokens) en GPU de 12-16 GB; 32K en GPU de 8 GB |
| Tipos de cuantizacion | IQ4_XS (unica publicada); expertos a IQ4_XS, atencion/experto compartido/DeltaNet a 6-8 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero unico de 31,8 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture-of-Experts con 35 000 millones de parametros totales y 3000 millones activos por token. La model card de la cuantizacion menciona explicitamente capas DeltaNet, un experto compartido y una tabla de n-gramas de 11 GB integrada en el fichero, lo que sugiere una arquitectura hibrida con componentes de atencion lineal y decodificacion asistida por n-gramas. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

La cuantizacion de BlackwellBoy emplea datos de importancia (imatrix) generados a partir de las propias respuestas del modelo, y preserva a mayor precision (6-8 bits) las capas de atencion, el experto compartido y las capas DeltaNet, mientras que los expertos se cuantizan a IQ4_XS. El autor reporta que esta configuracion mantiene el 92,4 % de las elecciones de siguiente token identicas a la version BF16 y una divergencia KL de 0,064 frente a la referencia. La variante "heretic/uncensored" implica un ajuste fino adicional para eliminar comportamientos de rechazo, aunque no se documentan los detalles de dicho proceso.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 128K tokens.
- Razonamiento y matematicas: la model card reporta 195 de 200 en GSM8K con la cuantizacion IQ4_XS, igual que la version BF16.
- Conocimiento general: 294 de 400 en MMLU con esta cuantizacion, ligeramente por encima de la referencia Q8_0 (287).
- Modo "thinking" desactivable (las mediciones del autor se realizan con thinking off).
- API compatible con OpenAI a traves de llama-server, lo que habilita function calling e integracion con clientes existentes.
- Capacidad de borrador especulativo (draft-mtp) disponible en llama.cpp, aunque el autor indica que no compensa en GPU de 8-16 GB.
- Variante sin censura ("uncensored/heretic") que reduce los rechazos del modelo base.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en estacion de trabajo: con una RTX 4090 de 16 GB y 32 GB de RAM se obtienen 73-76 tok/s y 128K de contexto, suficiente para mantener conversaciones largas con historial completo sin depender de la nube.
- Procesamiento de documentos extensos: el contexto de 128K ocupa solo 1,7 GB en cache q8, por lo que se pueden ingerir contratos, informes o bases de codigo completas y hacer preguntas sobre ellos en una sola pasada.
- Generacion de codigo en local: el modelo base es un MoE de 35B con 3B activos, adecuado para autocompletado y refactorizacion en entornos con GPU de consumo; la API compatible con OpenAI permite integrarlo en editores y pipelines de CI/CD mediante llama-server.
- Servicio de API interno de bajo coste: llama-server expone un endpoint compatible con OpenAI en `http://127.0.0.1:8080/v1`, lo que permite sustituir llamadas a APIs comerciales en prototipos y herramientas internas sin cambiar el codigo cliente.
- Experimentacion con modelos sin censura: la variante heretic resulta util para investigacion sobre sesgos, red teaming y evaluacion de comportamientos que los modelos alineados rechazan, siempre dentro de marcos eticos y legales.
- Despliegue en hardware heterogeneo: la estrategia de reparto GPU/RAM/SSD permite montar un nodo de inferencia con una GPU de 8 GB y 32 GB de RAM a 43-47 tok/s, util para laboratorios con hardware modesto.
- Evaluacion comparativa de cuantizaciones: el autor publica metricas de KL, coincidencia de top-token, GSM8K y MMLU para varias cuantizaciones, lo que facilita estudiar el impacto de la compresion en modelos MoE.

## Benchmarks y rendimiento

Datos reportados por el autor de la cuantizacion, comparando contra su propia referencia BF16 y otras cuantizaciones no publicadas (greedy, thinking off, mismo build de llama.cpp):

| Build | Tamano | KL vs BF16 | Mismo top token | GSM8K (de 200) | MMLU (de 400) |
|---|---:|---:|---:|---:|---:|
| Q8_0 (referencia, no subido) | 60,0 GB | 0,027 | 94,9 % | 195 | 287 |
| IQ4_XS (este fichero) | 31,8 GB | 0,064 | 92,4 % | 195 | 294 |
| IQ3_XXS (no subido) | 26,9 GB | 0,155 | 88,1 % | 195 | 259 |
| IQ2_M (no subido) | 25,0 GB | 0,232 | no disponible | no disponible | no disponible |

Rendimiento de inferencia medido en una RTX 5090 con Ryzen 7 9800X3D y DDR5 (`-t 6`, un usuario, respuestas de 300 tokens, thinking off):

| GPU | RAM | Contexto | Flags | Velocidad escritura | Lectura de prompt |
|---|---|---:|---|---:|---:|
| 16 GB | 32 GB | 131 072 | `-cmoe --moe-cache-mib 7900` | 73-76 tok/s | 1160 tok/s |
| 16 GB | 16 GB | 131 072 | `-ncmoe 21` | 54 tok/s | 1780 tok/s |
| 12 GB | 32 GB | 65 536 | `-cmoe --moe-cache-mib 5700` | 67 tok/s | 1140 tok/s |
| 12 GB | 16 GB | 65 536 | `-ncmoe 26` | 50 tok/s | 1750 tok/s |
| 8 GB | 32 GB | 32 768 | `-cmoe --moe-cache-mib 2800` | 47 tok/s | 1040 tok/s |
| 8 GB | 32 GB | 32 768 | `-ncmoe 33` | 43 tok/s | 1500 tok/s |

No se han publicado resultados de benchmarks del modelo base Qwen4-35B-A3B en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 14,9 GiB en GPU de 16 GB; 10,9 GiB en GPU de 12 GB; 7,1 GiB en GPU de 8 GB (incluye runtime CUDA, aproximadamente 1,4 GiB mas que el buffer reportado por llama.cpp).
- RAM del sistema: 16,7 GiB con el layout `-cmoe` (expertos en RAM) o 8,8-13,5 GiB con `-ncmoe` (expertos parcialmente en GPU).
- Almacenamiento: SSD obligatorio, ya que la tabla de n-gramas de 11 GB se lee desde disco bajo demanda; el fichero completo ocupa 31,8 GB.
- GPU recomendadas: RTX 5090 (mediciones del autor), RTX 4090, RTX 4080, RTX 3090 y cualquier GPU con 8-16 GB de VRAM. La velocidad depende mas de la RAM del sistema que de la GPU, porque la mayoria de los expertos se ejecutan en CPU.
- Cabe en GPU de consumo: si, en tarjetas de 8, 12 y 16 GB combinadas con RAM DDR4/DDR5.
- Opciones de despliegue: llama.cpp (build del 6 de diciembre de 2026 o posterior) mediante `llama-server` con API compatible con OpenAI; tambien es compatible con Ollama y otros frontends que acepten GGUF, aunque los flags especificos de MoE (`-cmoe`, `--moe-cache-mib`, `-ncmoe`) son propios de llama.cpp.
- Latencia y throughput: 43-76 tok/s de escritura y 1040-1780 tok/s de lectura de prompt segun la configuracion; una CPU o RAM mas lentas reduciran estas cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---:|---|---|---|---|
| Qwen4-35B-A3B-BE-GGUF (esta ficha) | 35B (56,4B en safetensors) | 3B | 128K | Apache 2.0 | GGUF IQ4_XS | Variante uncensored; despliegue en 8-16 GB |
| Qwen4-35B-A3B (base) | 35B | 3B | no disponible | Apache 2.0 | safetensors | Modelo original de Alibaba Qwen, alineado |
| Qwen4-35B-A3B-BE | 35B | 3B | 128K | Apache 2.0 | no disponible | Variante del mismo autor para GPU de 32 GB |
| Qwen4-35B-A3B-BE-Spark | 35B | 3B | no disponible | Apache 2.0 | no disponible | Variante del mismo autor para DGX Spark |

No se dispone de datos de benchmarks del modelo base ni de las otras variantes en la informacion proporcionada, por lo que la comparacion se limita a parametros, contexto, licencia y formato. No se han identificado en la informacion disponible otros modelos MoE de 35B con 3B activos comparables.

## Limitaciones y advertencias

- La variante "uncensored/heretic" elimina los rechazos del modelo base, lo que aumenta el riesgo de generar contenido danino, sesgado o ilegal; no es adecuada para aplicaciones de cara al publico sin filtros adicionales.
- Riesgo de alucinacion inherente a los modelos de lenguaje; el autor no reporta evaluaciones de veracidad ni de tasa de alucinacion.
- El rendimiento depende criticamente del ancho de banda de la RAM y del SSD: con RAM lenta o disco mecanico la velocidad cae drasticamente.
- La tabla de n-gramas de 11 GB se lee desde disco; sin SSD el modelo puede volverse inutilizable en la practica.
- Los flags de despliegue (`-cmoe`, `--moe-cache-mib`, `-ncmoe`) requieren un build reciente de llama.cpp (6 de diciembre de 2026 o posterior); versiones anteriores no los soportan.
- No hay informacion sobre idiomas soportados ni sobre el comportamiento multilingue del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo ni sobre el cumplimiento normativo en usos sensibles.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion independiente de las metricas reportadas por el autor.
- La discrepancia entre los 35B declarados en la model card y los 56,4B de los safetensors del modelo base conviene verificarla antes de confiar en los calculos de memoria.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/BlackwellBoy/Qwen4-35B-A3B-BE-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante para GPU de 32 GB: https://huggingface.co/BlackwellBoy/Qwen4-35B-A3B-BE
- Variante para DGX Spark: https://huggingface.co/BlackwellBoy/Qwen4-35B-A3B-BE-Spark
- llama.cpp: https://github.com/ggml-org/llama.cpp
