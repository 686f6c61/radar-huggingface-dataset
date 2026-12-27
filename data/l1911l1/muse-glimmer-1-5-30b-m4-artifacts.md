# l1911l1/muse-glimmer-1.5-30b-m4-artifacts

## Resumen

Muse-Glimmer-1.5-30B-M4-Artifacts es un paquete de cuantizaciones GGUF personalizadas del modelo multimodal Muse-Glimmer-1.5-30B-Unbound, publicado por el usuario l1911l1 el 24 de diciembre de 2026. Se trata de un conjunto de artefactos derivados de nokeepai/Muse-Glimmer-1.5-30B-Unbound (a su vez basado en meta-models/Muse-Glimmer-1.5-30B), un modelo de visión y lenguaje (VLM) de razonamiento de 29,6B de parametros en arquitectura densa con 52 capas de texto y contexto nativo de 1M de tokens.

El valor anadido de este repositorio no es el modelo en si, sino la optimizacion empirica de las cuantizaciones para ejecutarse dentro de los 16 GB de memoria unificada de un Apple M4. El autor emplea una matriz de importancia fusionada de 285 fragmentos (1,17M de tokens) en seis dominios, asignacion back-loaded por tensor (418 overrides), medicion de divergencia KL contra logits BF16 de referencia y validacion con benchmarks publicos acreditados.

Los tags del repositorio destacan usos orientados a programacion poliglota, ciberseguridad e ingenieria inversa, uso de herramientas y agentes web multi-turno, Computer Use (OCR y GUI) y arabe estandar moderno y egipcio, con flujos de contexto largo entre 128K y 512K. La licencia declarada es Apache-2.0 y los pesos se distribuyen en formato GGUF para llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (VLM) con atencion GQA 32Q/2KV y diseno hibrido 1:3 SWA/Global NoPE, 52 capas de texto |
| Parametros totales | 29,6B (modelo base); 27.854.794.240 segun metadatos del Hub |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M nativo segun model card del base; cuantizaciones verificadas hasta 512K (texto) y 256K (texto/vision) en M4 16 GB |
| Tipos de cuantizacion | GGUF personalizados con mezcla de tensor per-tensor: iq2_s, iq3_xxs, iq3_s, q4_k, q5_k, q6_k; las matematicas de dKL usan q8_0/q4_1 o q8_0/q8_0 para KV |
| Idiomas soportados | Ingles y arabe (MSA y egipcio, segun el autor) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (4 builds en el repo, tamano total del repo: 43,5 GB) |

## Arquitectura y entrenamiento

El modelo base es un VLM denso de 29,6B de parametros con 52 capas de texto y atencion grouped-query (32 cabezas de query y 2 de KV). Incorpora un esquema hibrido de atencion con proporcion 1:3 entre sliding window attention y atencion global sin positional encoding (NoPE), lo que facilita el manejo de contextos muy largos con un coste de memoria contenido. El contexto maximo nativo declarado en la model card es de 1M de tokens.

El entrenamiento original del modelo no se detalla en la informacion disponible. Lo que si documenta el autor de este repo es el proceso de cuantizacion: partir del modelo BF16 real, construir una matriz de importancia limpia de 285 fragmentos (1,17M de tokens) fusionando la imatrix publica de unsloth/Muse-Glimmer-1.5-30B-GGUF (200 fragmentos) con una calibracion propia de 85 fragmentos en seis dominios y sin fuga del conjunto de evaluacion. Sobre esa matriz se aplican 418 mapas de asignacion back-loaded de tensores y se ejecuta llama-quantize en una sola pasada (llama.cpp b13681). El ajuste se verifica midiendo KLD contra logits BF16 de 30 fragmentos retenidos (15.360 tokens de entrada, 7.650 tokens puntuados) y con 400 tests propios multi-dominio y 428 preguntas de benchmarks publicos acreditados.

## Capacidades

- Generacion de texto y razonamiento multimodal (visión y lenguaje).
- Programacion poliglota y depuracion de codebases grandes con curvas de contexto 32K-512K.
- Ciberseguridad e ingenieria inversa (analisis de binarios, ensamblador, audicion de seguridad).
- Uso de herramientas y function calling; agentes web multi-turno y Computer Use (OCR de pantalla y control de GUI).
- Comprension de arabe, incluyendo arabe estandar moderno y dialecto egipcio.
- Soporte de razonamiento ajustable mediante el parametro reasoning_effort (niveles low y medium documentados en la evaluacion).
- Soporte de decodificacion especulativa ngram-mod (sin RAM adicional) en llama.cpp; los drafters DFlash-2 no se recomiendan para M4 16 GB segun las pruebas del autor.

## Casos de uso

- Asistente de programacion local en MacBook con Apple M4 16 GB: el build de 9,85 GiB permite trabajar con 128K de contexto y vision activa, suficiente para tareas de autocompletado y refactorizacion sobre archivos grandes sin depender de la nube.
- Depuracion de codebases extensas: el contexto de 256K-512K verificado con el build de 9,5 GiB permite cargar varios archivos interdependientes y localizar errores entre modulos mediante recuperacion en una sola ventana.
- Analisis de seguridad y ingenieria inversa asistida: con un conjunto de pruebas propio del autor sobre ensamblador, SQL, hexadecimal y auditorias, el modelo puede resumir cadenas de llamadas, clasificar vulnerabilidades y redactar informes preliminares.
- Agentes web multi-turno con uso de herramientas: el soporte de function calling y la ventana larga facilitan bucles de planificacion-ejecucion con memoria de la sesion completa.
- Computer Use dentro de un flujo local: el proyector mmproj-INT4 ocupa 1,55 GiB y resuelve tareas de OCR y de coordenadas GUI, con la advertencia de evitar drafters que introducen desplazamiento vertical en las coordenadas.
- Atencion y traduccion en arabe: el modelo soporta arabe estandar moderno y tambien dialecto egipcio, util para aplicaciones de atencion al cliente regional o transcripcion normalizada.
- Razonamiento matematico de grado escolar y de competicion basica: el resultado de 99/100 en GSM8K con el build de 11 GiB indica que es apto para tutoria y generacion de problemas razonados.

## Benchmarks y rendimiento

Evaluacion del autor sobre NVIDIA A100-SXM4-80GB con llama.cpp b13681, sampling oficial (temperature=1.0, top_p=0.95, top_k=64), reasoning_effort=low, KV q8_0/q4_1 y -np 8 -c 65536:

| Build | tamano (GiB) | Overall (428) | HumanEval (164) | GSM8K (100) | MMLU-Sec (100) | ArabicMMLU-CS (64) | Trunc | tok/s |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Custom 11,00 GiB-dKL | 10,953 | 400/428 (93,46 %) | 161/164 (98,17 %) | 99/100 (99,00 %) | 87/100 (87,00 %) | 53/64 (82,81 %) | 1 | 164,5 |
| Custom 9,85 GiB-dKL | 9,849 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion compartida se interrumpe tras la fila del build de 9,85 GiB, por lo que no se dispone de los resultados completos de los builds de 10,2 GiB y 9,5 GiB. Tampoco se publican por separado los resultados de la suite propia de 400 tests mas alla de la declaracion de 0 desbordamientos de contexto y 0 bucles de repeticion, ni las curvas numericas 32K-512K.

## Requisitos de hardware

- Los cuatro builds estan orientados a Apple M4 con 16 GB de memoria unificada. Tamano de los archivos en disco: 10,953 GiB, 9,849 GiB, 10,191 GiB y 9,496 GiB.
- VRAM pico medida con nvidia-smi en A100-SXM4-80GB: 12,21 GiB (build 11 GiB a 128K, solo texto), 12,94 GiB (build 9,85 GiB + mmproj-INT4 a 128K con vision), 11,45 GiB (build 10,2 GiB a 128K texto) y 12,59 GiB (build 9,5 GiB a 128K con vision).
- Contexto verificado al 100 % de aprobados: 256K (solo texto) con el build 11 GiB y el 10,2 GiB; 128K con vision para el 9,85 GiB; 256K+vision y 512K texto con el 9,5 GiB.
- Configuracion de wired_limit_mb recomendada por el autor: 13312-14336 MiB segun contexto y vision.
- Cabe en consumer GPU de 16 GB de memoria unificada (Apple Silicon) y en tarjetas con 16 GB o mas de VRAM; en GPU dedicada de 24 GB (RTX 3090/4090) hay margen amplio para 128K.
- Despliegue: llama.cpp b13681 (proveedor principal), con soporte de mmproj-INT4 para vision. Ollama y vLLM compatibles con GGUF no estan documentados en la informacion disponible.
- Rendimiento medido en A100: 164,5 tokens/s agregados con -np 8 en el build de 11 GiB. La model card recomienda reducir UBATCH de 1024 a 512 cuando el contexto supera 128K, lo que ahorra 350-600 MiB de memoria Metal del kernel KQ_mask.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---:|---|---|---|
| Muse-Glimmer-1.5-30B-Unbound (BF16, nokeepai) | 29,6B | 1M segun base | Apache-2.0 (heredada) | Hugging Face |
| Muse-Glimmer-1.5-30B-GGUF (unsloth) | 29,6B | 1M segun base | Apache-2.0 | Hugging Face, imatrix de 200 fragmentos |
| Este repo (l1911l1, cuantizaciones M4) | 29,6B | 1M nativo; 512K verificado | Apache-2.0 | Hugging Face, 1990 descargas |
| Alternativas de misma talla (p. ej. familias VLM de 27-32B) | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicos que permitan comparar el modelo con familias VLM de talla equivalente fuera del linaje Muse-Glimmer.

## Limitaciones y advertencias

- El aviso del propio autor: no emplear drafters DFlash-2 en M4 16 GB por sobrecoste de 2,07 GiB de VRAM, deriva de coordenadas Y en GUI y un bug reportado en llama.cpp (issue #35393) que corrompe argumentos de llamadas de herramienta.
- Los cuatro GGUFs reportan general.file_type=23 (IQ3_XXS) en visores y banners por como se aplico la asignacion por tensor; llama.cpp los carga correctamente, pero visores de terceros pueden clasificarlos mal.
- El rango de evaluacion de los benchmarks se limita a 428 preguntas y a las muestras de los cuatro conjuntos citados; no sustituye a una evaluacion completa del modelo.
- La model card no cuantifica sesgos ni tasa de alucinacion; se debe asumir riesgo estandar de un VLM de 30B y validar en tareas sensibles.
- El soporte multilingue documentado se limita a ingles y arabe; no hay evidencia de rendimiento en castellano.
- La licencia Apache-2.0 cubre los artefactos publicados en este repo, pero conviene verificar la licencia del modelo upstream meta-models/Muse-Glimmer-1.5-30B antes de redistribucion comercial.
- Los pesos cuantizados degradan la precision respecto al BF16; el autor reporta una KLD validada frente a BF16 en 30 fragmentos, pero no se detalla la magnitud absoluta de la divergencia.
- La model card cita 128K-512K de contexto en contexto de M4 16 GB, lo que puede ser insuficiente para flujos que requieran el 1M nativo completo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/l1911l1/muse-glimmer-1.5-30b-m4-artifacts
- Modelo base cuantizado: https://huggingface.co/nokeepai/Muse-Glimmer-1.5-30B-Unbound
- Modelo original BF16: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio GGUF upstream (unsloth): https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Repositorio GGUF del cuantizador: https://huggingface.co/nokeepai/Muse-Glimmer-1.5-30B-Unbound-GGUF
- Issue de llama.cpp mencionado: https://github.com/ggml-org/llama.cpp/issues/35393
