# karwin7664/AX-Llama-3.3-70B-Instruct-Uncensored-FITQ

## Resumen

AX-Llama-3.3-70B-Instruct-Uncensored-FITQ es una redistribucion cuantizada en formato GGUF del modelo huihui-ai/Llama-3.3-70B-Instruct-abliterated, una variante "abliterated" (sin mecanismos de rechazo) de Llama-3.3-70B-Instruct de Meta. Lo publica el usuario karwin7664 y esta empaquetado especificamente para el runtime AmpereXceed-Dense (`axd`), una libreria de inferencia orientada a GPUs Ampere y anteriores con soporte de decodificacion especulativa.

La aportacion principal no es el modelo base, sino el pipeline de cuantizacion propietario FITQ (con variantes T3, T3P5 y T4 segun el tipo de capa) y la inclusion de un drafter companero (Llama-3.2-1B-Instruct cuantizado) para decodificacion especulativa sin perdida. El repositorio ocupa 62,1 GB e incluye tres artefactos GGUF: dos variantes del modelo de 70B (26,63 GiB y 30,61 GiB) y el drafter de 615 MiB.

Es relevante para desarrolladores que necesiten ejecutar un modelo de 70B en GPUs de 24-32 GB (por ejemplo, V100 32GB o RTX 3090) con throughput aceptable gracias a la combinacion de cuantizacion agresiva y decodificacion especulativa, y para quienes requieran una variante sin censura del modelo de Llama 3.3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Llama-3.3-70B-Instruct) |
| Parametros totales | 70B (segun el modelo base; el recuento del repo no esta verificado) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 16.384 tokens (valor usado en el ejemplo de `axd serve`; el modelo base soporta mas) |
| Tipos de cuantizacion | FITQ_T3, FITQ_T3P5, FITQ_T4 (esquema propietario por bloques de capas) |
| Idiomas soportados | no disponibles oficialmente; la model card menciona generacion coherente en ingles y coreano |
| Licencia | llama3.3 (Llama 3.3 Community License) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es Llama-3.3-70B-Instruct, un transformer denso de 70.000 millones de parametros desarrollado por Meta. Sobre el se aplico la tecnica de "abliteration" (huihui-ai), que consiste en identificar y eliminar las direcciones de activacion asociadas al rechazo en los pesos, produciendo una variante sin filtros de seguridad aprendidos. No se dispone de informacion sobre el dataset ni el procedimiento exacto de abliteration en la informacion proporcionada.

La innovacion tecnica de este repositorio es el esquema de cuantizacion FITQ, aplicado de forma diferenciada por tipo de capa: FITQ_T3 para las capas FFN, FITQ_T3P5 para atencion y FITQ_T4 para la cabeza de salida en la variante mas pequena; y FITQ_T3P5 en FFN con FITQ_T4 en atencion y cabeza en la variante mayor. Ademas, se incluye un drafter Llama-3.2-1B-Instruct cuantizado en FITQ_T4 para decodificacion especulativa, con verificacion sin perdida reportada por el autor (E[tau] de 4,40 en codigo y 3,81 en prosa coreana). Todos los artefactos incluyen checksums en `SHA256SUMS.txt` verificados en hardware fisico.

## Capacidades

- Generacion de texto en ingles y coreano (verificado por el autor); otros idiomas no confirmados.
- Razonamiento y generacion de codigo heredados de Llama-3.3-70B-Instruct.
- Modo "uncensored": ausencia de rechazos aprendidos por abliteration, lo que permite respuestas a peticiones que el modelo original rechazaria.
- Decodificacion especulativa sin perdida con el drafter Llama-3.2-1B-Instruct incluido.
- Compatible con endpoints (`endpoints_compatible` en los tags).
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada (el modelo base Llama-3.3 lo soporta, pero la variante abliterated no lo documenta explicitamente).
- Capacidades de agente y razonamiento multi-paso: no documentadas en la model card.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Inferencia de un modelo de 70B en GPU de 24-32 GB: la variante FITQ_T3 (26,63 GiB) permite cargar el modelo completo en una V100 32GB o en una RTX 3090 24GB con configuracion hibrida 3-Way, algo inviable con pesos en BF16 (que requieren ~140 GB).
- Generacion de codigo en produccion con throughput moderado: el drafter de 1B y la decodificacion especulativa reportan 28,33 tok/s en V100 32GB sobre prompts de codigo, adecuado para herramientas de autocompletado o generacion de tests en entornos con GPU limitada.
- Procesamiento de documentos en coreano e ingles: el autor verifica generacion coherente en ambos idiomas, util para pipelines de resumen o extraccion en organizaciones con contenido bilingue.
- Investigacion sobre alineacion y seguridad: la variante abliterated sirve como caso de estudio para medir el efecto de eliminar direcciones de rechazo sobre el comportamiento del modelo, comparandola con Llama-3.3-70B-Instruct original.
- Despliegue con runtime `axd` en infraestructura existente: el comando `axd serve` con `--ctx 16384` y `--drafter` permite levantar un endpoint HTTP en el puerto 8080 con decodificacion especulativa activada.
- Evaluacion de esquemas de cuantizacion FITQ: los dos niveles (T3 y T3P5/T4) permiten comparar el compromiso entre tamano (26,63 vs 30,61 GiB) y calidad de generacion en el mismo hardware.
- Generacion de contenido creativo sin filtros: para casos donde el modelo base rechaza peticiones legitimas por sobrecensura (ficcion, roleplay, temas sensibles), la variante abliterated evita esos rechazos.

## Benchmarks y rendimiento

El autor publica mediciones de throughput en hardware real (V100 32GB, best-of-3, temperatura 0.0):

| Configuracion | Suite de prompts | Throughput (tok/s) | E[tau] / Notas |
|---|---|---|---|
| V100 32GB · FITQ_T3 + Llama-3.2-1B Companion | sparkDash EN Code | 28,33 | E[tau]=4,40, sin perdida |
| V100 32GB · FITQ_T3 + Llama-3.2-1B Companion | sparkDash-KO Prose | 24,42 | E[tau]=3,81, sin perdida |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las cifras anteriores miden velocidad de inferencia, no capacidad del modelo.

## Requisitos de hardware

- VRAM para la variante FITQ_T3 (26,63 GiB): cabe en GPU de 32 GB (V100 32GB) o en RTX 3090 24GB con configuracion hibrida 3-Way.
- VRAM para la variante FITQ_T3P5/T4 (30,61 GiB): recomendada para A6000 de 48 GB o A100 de 80 GB en modo full-VRAM con drafter companero.
- Drafter Llama-3.2-1B (615 MiB): anade ~0,6 GB de VRAM.
- GPUs recomendadas: V100 32GB (verificado), RTX 3090 24GB (hibrido), A6000 48GB, A100 80GB.
- Consumer GPU: si, en RTX 3090 24GB con configuracion hibrida; en GPUs de 16 GB o menos no cabe.
- Opciones de despliegue: runtime `axd` (AmpereXceed-Dense) con soporte CUDA y decodificacion especulativa. Compatibilidad con vLLM, llama.cpp u Ollama: no confirmada en la informacion proporcionada (el formato es GGUF, pero el esquema FITQ es propietario).
- Latencia y throughput: 28,33 tok/s en codigo y 24,42 tok/s en prosa coreana sobre V100 32GB con drafter activo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Throughput reportado |
|---|---|---|---|---|---|
| AX-Llama-3.3-70B-Instruct-Uncensored-FITQ | 70B | 16.384 (ejemplo) | FITQ propietario (26,63 / 30,61 GiB) | llama3.3 | 28,33 tok/s (V100 32GB, codigo) |
| huihui-ai/Llama-3.3-70B-Instruct-abliterated | 70B | 128K (modelo base) | safetensors BF16 (~140 GB) | llama3.3 | no disponible |
| Llama-3.3-70B-Instruct (Meta) | 70B | 128K | safetensors BF16 | llama3.3 | no disponible |
| Versiones GGUF comunitarias de Llama-3.3-70B (Q4_K_M) | 70B | 128K | Q4_K_M (~42 GB) | llama3.3 | no disponible |

La ventaja de esta ficha frente a las alternativas es el tamano reducido (26,63 GiB frente a ~42 GB de un Q4_K_M estandar) y el drafter incluido para especulacion; la desventaja es la dependencia del runtime `axd` y la ausencia de benchmarks de calidad publicados.

## Limitaciones y advertencias

- La abliteration elimina los rechazos aprendidos: el modelo puede generar contenido danino, ilegal o sesgado sin filtros, lo que exige moderacion externa en produccion.
- Sesgos conocidos: hereda los sesgos de Llama-3.3-70B-Instruct y la abliteration puede amplificar respuestas en temas sensibles.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; el modelo base tiene alucinaciones conocidas y la cuantizacion agresiva (FITQ_T3) puede degradar la calidad respecto a BF16.
- Idiomas: solo ingles y coreano verificados por el autor; el rendimiento en castellano no esta documentado.
- Licencia llama3.3: restricciones de uso comercial segun la Llama 3.3 Community License (requiere cumplir la politica de uso aceptable de Meta, lo que puede entrar en conflicto con el caracter "uncensored" del modelo).
- Dependencia de `axd`: el esquema FITQ es propietario y no hay confirmacion de compatibilidad con llama.cpp, vLLM u Ollama.
- Contexto: el ejemplo usa 16.384 tokens, muy por debajo de los 128K del modelo base; no se documenta si el contexto completo es viable con este esquema de cuantizacion.
- Recuento de parametros del repo sin verificar segun Hugging Face; no se debe inferir VRAM a partir de el.
- Repositorio con 790 descargas y 0 likes: ecosistema pequeno, sin validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/AX-Llama-3.3-70B-Instruct-Uncensored-FITQ
- Modelo base (abliterated): https://huggingface.co/huihui-ai/Llama-3.3-70B-Instruct-abliterated
- Drafter companero: https://huggingface.co/unsloth/Llama-3.2-1B-Instruct
- Runtime AmpereXceed-Dense: https://github.com/wjsghk7664/AmpereXceed-Dense
