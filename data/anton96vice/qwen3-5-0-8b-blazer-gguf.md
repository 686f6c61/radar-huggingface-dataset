# anton96vice/Qwen3.5-0.8B-Blazer-GGUF

## Resumen

Qwen3.5-0.8B-Blazer-GGUF es una cuantizacion post-entrenamiento en formato GGUF del modelo base Qwen/Qwen3.5-0.8B, publicada por el usuario anton96vice el 24 de diciembre de 2026. El modelo completo tiene 772.845.888 parametros (aproximadamente 0,77 milliardos) y la exportacion cuantizada ocupa 542 MB, con un unico archivo denominado Qwen3.5-0.8B-Blazer-Q4.gguf. La licencia es Apache 2.0.

La relevancia de esta ficha radica en el metodo de cuantizacion: Blazer Quant v1 aplica precision mixta asignando tipos de quantizacion (Q3_K, Q4_K, Q5_K, Q6_K) de forma no uniforme a 150 matrices elegibles, cambiando el tipo de 104 de ellas respecto al control Q4_K_M. El autor reporta un ahorro de 31,15 MB frente al archivo UD-Q4_K_XL publicado por Unsloth. Esta orientado a inferencia local en Apple Silicon, si bien solo se ha validado en un Apple M4 de 32 GiB con Metal.

El proposito declarado es ofrecer una alternativa de bajo peso para equipos de consumo, sacrificando la cuantizacion uniforme en favor de asignar mas bits a las matrices mas sensibles al redondeo. La model card advierte explicitamente que el modelo comete errores de aritmetica basica y que en tareas donde un fallo es critico conviene usar un modelo mayor o verificar el resultado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la del modelo base Qwen/Qwen3.5-0.8B; la model card no la describe) |
| Parametros totales | 772.845.888 |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF de precision mixta con mezcla de Q3_K, Q4_K, Q5_K y Q6_K; el archivo distribuido es una variante Q4 (Qwen3.5-0.8B-Blazer-Q4.gguf) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repositorio) |

Datos adicionales: tamano del repositorio 0,5 GB; tamano del archivo principal 542 MB; metadatos Hub declaran compatibilidad con endpoints; cuantizacion realizada con un llama.cpp fijado a revision (commit 963971fd8d6e3a8f3c9fb980c1f4a4aea3cf499a); SHA-256 de la exportacion original Q4: fc14775be7e4d98094fed813044f93834f7e8bb904f4b1b3a92a1b6b4a222a34.

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base. Lo que si documenta es el proceso de cuantizacion, que consta de cuatro pasos: (1) ejecutar el modelo BF16 sobre ocho secciones de 256 tokens de un manual tecnico y registrar la magnitud de activacion de cada canal de entrada; (2) probar Q3_K, Q4_K, Q5_K y Q6_K sobre 16 filas muestreadas de cada matriz elegible, midiendo cuanto altera el redondeo a los pesos y dando mas peso a los canales activos; (3) repartir un presupuesto fijo de bytes entre el modelo, concediendo mas bits a las matrices mas afectadas por el redondeo; (4) exportar con el cuantizador de llama.cpp fijado y auditar los tipos de tensor resultantes junto con el tamano total.

No hubo fine-tuning, actualizacion de gradientes ni cambios en el tokenizador: la transformacion es puramente de cuantizacion post-entrenamiento sobre los pesos entrenados de Qwen3.5-0.8B, tomando como entrada el GGUF BF16 del repositorio unsloth/Qwen3.5-0.8B-MTP-GGUF en una revision concreta. La evaluacion de calidad reportada no emplea benchmarks estandar, sino divergencia KL entre la distribucion de siguiente token de cada cuantizacion y la del modelo BF16, medida sobre un manual de servidor dividido en 16 secciones de 256 tokens con 127 predicciones por seccion. El autor advierte de que las 16 secciones comparten dominio y documento de origen, y que una KL baja por si sola no garantiza mejores respuestas.

## Capacidades

- Generacion de texto conversacional en ingles (la model card solo documenta texto y no especifica idiomas soportados).
- Respuesta a preguntas cortas: en la evaluacion del autor, este archivo respondio correctamente 7 de 12 preguntas breves, frente a 6 de 12 del control Q4_K_M local.
- Inferencia local en Apple Silicon mediante Metal, con servidor HTTP local integrado en la herramienta Blazer.
- Cuantizacion mixta auditable: el repositorio publica el reparto exacto de tipos de tensor (types.txt), las mediciones de KL (kl.txt) y las respuestas exactas (answers.json).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo de pensamiento, vision, audio): no disponibles; la model card cubre solo texto.

## Casos de uso

- Generacion de texto en local sobre equipos Apple Silicon: el archivo de 542 MB se ejecuta con la herramienta Blazer en un M4 de 32 GiB mediante Metal, lo que permite tener un asistente textual sin conectividad ni dependencias de servidor.
- Prototipado rapido de chatbots conversacionales: la licencia Apache 2.0 y el tamano reducido permiten levantar y descartar prototipos en minutos con la orden `blazer chat --model ./Qwen3.5-0.8B-Blazer-Q4.gguf`, sin coste de GPU.
- Pruebas de comparacion de recetas de cuantizacion: al publicar KL por seccion y tipos de tensor, el repositorio sirve como material de referencia para quien evalue el impacto de la precision mixta frente a cuantizaciones uniformes.
- Ejecucion en entornos con memoria muy limitada: 542 MB de pesos encajan en dispositivos de consumo y placas de un solo nodo que no admiten variantes mayores de Qwen3.5, siempre que la tarea tolere errores de razonamiento.
- Filtrado y clasificacion de texto de baja responsabilidad: tareas de resumen corto, etiquetado o reescritura donde la correccion exacta no es critica y se puede revisar la salida, aprovechando la latencia baja de un modelo de 0,77 millardos.
- Validacion de pipelines de inferencia GGUF: el archivo incluye sumas SHA-256 y tipos de tensor documentados, lo que facilita integrarlo en pruebas de regresion de un stack llama.cpp o Blazer.
- Demostraciones offline: dado que solo necesita un archivo local, es util en demos o entornos aislados donde no se puede descargar un modelo mayor en tiempo real.

## Benchmarks y rendimiento

El autor publica una evaluacion propia basada en 12 preguntas breves y en divergencia KL frente al modelo BF16, no en suites estandar (MMLU, HumanEval, GSM8K).

| Metrica | Blazer Q4 | Unsloth UD-Q4_K_XL | Control local Q4_K_M |
|---|---|---|---|
| Tamano del archivo | 542 MB | 573,15 MB (inferido del ahorro de 31,15 MB reportado) | no disponible |
| Respuestas correctas de 12 | 7 | 7 | 6 |
| Coincidencia del token top con BF16 | ligeramente inferior | ligeramente superior | no disponible |
| Divergencia KL media | publicada en kl.txt | publicada por el autor de Unsloth | no disponible |

Nota del autor: el control local empleo calibracion y pesos fuente identicos; el archivo de Unsloth siguio su propia receta. El resultado de 7 de 12 correctas indica errores en aritmetica basica.

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo pesa 542 MB, por lo que la memoria de pesos a cargar es de aproximadamente 0,5 GB; hay que sumar la memoria de la clave-valor, no cuantificada y dependiente de la longitud de contexto, que no es un dato disponible.
- GPU recomendadas: el autor solo ha validado Apple M4 de 32 GiB con Metal. NVIDIA CUDA, AMD ROCm y Apple M5 quedan explicitamente sin probar.
- GPU de consumo: por tamano, el archivo cabe con holgura en cualquier GPU de consumo con al menos 1-2 GB de memoria libre; no obstante, no se ha verificado en RTX 4090 ni en tarjetas similares.
- Opciones de despliegue: herramienta Blazer (propia del autor, compilada localmente) y, por formato GGUF, llama.cpp y derivados como Ollama; la model card no documenta compatibilidad verificada con esos backends.
- Latencia y throughput: no disponibles. La model card no publica tokens por segundo ni latencia medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Rendimiento reportado | Disponibilidad |
|---|---|---|---|---|---|---|
| anton96vice/Qwen3.5-0.8B-Blazer-GGUF | 772.845.888 | no disponible | 542 MB | Apache 2.0 | 7/12 en preguntas breves; KL por debajo de UD-Q4_K_XL segun el autor | Hugging Face, 0 descargas |
| unsloth/Qwen3.5-0.8B-MTP-GGUF (UD-Q4_K_XL) | no disponible | no disponible | 573,15 MB (inferido) | no disponible en la informacion | 7/12; mayor coincidencia de token top con BF16 | Hugging Face |
| Control local Q4_K_M del autor | no disponible | no disponible | no disponible | no disponible | 6/12 | no distribuido |

La comparativa directa disponible se limita a estas tres variantes del mismo modelo base. No se proporcionan datos de otros modelos de tamano comparable.

## Limitaciones y advertencias

- Errores de razonamiento: el propio autor senala que el modelo comete errores de aritmetica basica y recomienda usar un modelo mayor o verificar la salida en tareas donde un fallo tenga consecuencias.
- Evaluacion muy reducida: los 7/12 aciertos provienen de 12 preguntas breves, una muestra demasiado pequena para inferir calidad general.
- Medida de KL sesgada por dominio: las 16 secciones de evaluacion provienen de un unico documento y un unico dominio, por lo que la KL no es extrapolable a otros ambitos.
- KL no equivale a correccion: el autor indica que una divergencia KL menor no demuestra mejores respuestas.
- Calibracion dependiente de canal: los bits se asignaron segun activaciones de un manual tecnico; su comportamiento en otros dominios no esta validado.
- Validacion de hardware restringida: solo probado en Apple M4 con Metal; M5, CUDA y ROCm sin verificar.
- Idiomas no declarados, contexto no declarado y soporte de tool calling no documentado, lo que limita su uso en integraciones agenticas.
- Licencia Apache 2.0: permite uso comercial, pero el autor remite a NOTICE para la atribucion, que conviene revisar antes de redistribuir.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de robustez.
- Sesgos: no hay informacion disponible sobre sesgos del modelo base ni de la cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anton96vice/Qwen3.5-0.8B-Blazer-GGUF
- Archivo GGUF Q4: https://huggingface.co/anton96vice/Qwen3.5-0.8B-Blazer-GGUF/resolve/main/Qwen3.5-0.8B-Blazer-Q4.gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio Blazer (GitHub): https://github.com/antonvice/blazer
- GGUF BF16 fuente (Unsloth, revision fijada): https://huggingface.co/unsloth/Qwen3.5-0.8B-MTP-GGUF/tree/cf8a611f6ed2c2060046219a19f12cd3d5ecd67c
- Cuantizador llama.cpp fijado: https://github.com/unslothai/llama.cpp/tree/963971fd8d6e3a8f3c9fb980c1f4a4aea3cf499a
- Artefactos del repositorio citados en la model card: ./SHA256SUMS, ./NOTICE, ./benchmark.png, ./kl.txt, ./answers.json, ./types.txt
