# Dimitrex93/neo1.0-3b

## Resumen

Neo 1.0:3b es un ajuste fino (fine-tuning) del modelo Qwen2.5-3B-Instruct desarrollado por el usuario independiente Dimitrex93, orientado a tareas de administración de sistemas, DevOps y homelab con enfasis en aleman. Se entrenó mediante QLoRA sobre una GPU NVIDIA P2000 de 5 GB (arquitectura Pascal), sin acceso a hardware de datacenter, lo que lo convierte en un caso representativo de ajuste fino de bajo presupuesto sobre un modelo base de 3.000 millones de parametros.

El modelo parte de la arquitectura transformer densa de Qwen2.5-3B-Instruct y hereda su ventana de contexto nativa, aunque el entrenamiento se realizó con secuencias de 512 tokens. Su interes practico reside en la especializacion: cubre Docker, Linux, redes (DHCP, TCP, HTTP/1.1, TLS 1.3), Python y C++, y gramatica alemana, con un conjunto de datos de 1.644 muestras derivadas de 84 preguntas originales ampliadas por 20.

Es relevante como ejemplo de metodologia reproducible: el autor publica el codigo de entrenamiento, las recetas de datos y el arnes de evaluacion bajo Apache-2.0, junto con una bateria de 134 preguntas en aleman. Los resultados, no obstante, muestran mejoras modestas sobre el modelo base (+5 y +6 puntos porcentuales) y una marcada sensibilidad al system prompt, lo que acota su uso a entornos controlados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2.5-3B-Instruct) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (entrenado con secuencias de 512 tokens; los ejemplos usan num_ctx 2048) |
| Tipos de cuantizacion | GGUF, con Q4_K_M publicado y verificado en benchmarks |
| Idiomas soportados | aleman (de), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria llama.cpp); el modelo base se distribuye en safetensors |
| Metodo de ajuste | QLoRA (r=16, alpha=32, dropout 0.05), cuantizacion NF4 de 4 bits con bitsandbytes 0.43.3 |
| Epocas | 3 |
| Muestras de entrenamiento | 1.644 (84 preguntas originales ampliadas x20) |
| Hardware de entrenamiento | NVIDIA P2000 5 GB, aproximadamente 6,5 horas |
| Framework | Axolotl 0.4.0, torch 2.2.2, transformers 4.37.0 |
| Tamano del repositorio | 8,1 GB |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura transformer densa decoder-only de Qwen2.5-3B-Instruct, con 3.085.938.688 parametros y atención por grupos de consultas (GQA) propia de la familia Qwen2.5. No se introducen modificaciones estructurales: el trabajo consiste integramente en un ajuste supervisado (SFT) mediante QLoRA, con adaptadores de rango 16 y alpha 32, sobre el modelo base en fp16 cuantizado a NF4. No se menciona en la informacion disponible el uso de RLHF, DPO u otra etapa de alineamiento posterior.

El corpus de entrenamiento combina cuatro bloques: preguntas de benchmark propias (84 items con respuesta de referencia y explicacion, categorias de preguntas de opcion multiple y de deteccion de alucinacion), codigo de the-stack-smol y code_search_net (Python, C, C++, Dockerfile), documentacion tecnica de tldr-pages, docker-docs y RFC de DHCP, TCP, HTTP/1.1 y TLS 1.3, y contenido en aleman procedente de german.stackexchange, StackOverflow y wiki propia. Se incluyen tambien issues de los repositorios docker/cli, docker/compose, moby/moby y ollama. Los corpora web mixtos no se publican por motivos de licencia; solo se libera la bateria de preguntas. El entrenamiento se realizó con longitud de secuencia de 512 tokens y 3 epocas, un regimen muy corto que explica tanto la especializacion como la limitada generalizacion fuera del dominio.

## Capacidades

- Generacion de texto conversacional en aleman e ingles, con registro tecnico.
- Respuesta a preguntas de administracion de sistemas: comandos de Linux, gestion de procesos, puertos, permisos y systemd.
- Docker y contenedores: diferencias entre comandos, ciclo de vida de contenedores, Dockerfile, docker compose.
- Redes: conceptos de DHCP, TCP, HTTP/1.1 y TLS 1.3 derivados de RFC incluidos en el entrenamiento.
- Programacion en Python y C++, incluyendo lectura de codigo y explicacion de fragmentos.
- Diagnostico de errores en codigo, aunque con rendimiento limitado (65 % en la categoria code-bug del benchmark propio).
- Diferenciacion de comandos y terminos similares (categoria "verwechslung", 81 % de acierto).
- Soporte de plantilla de chat ChatML de Qwen (etiquetas im_start e im_end), compatible con llama.cpp y Ollama.
- No se documenta soporte de tool calling, function calling, modo de razonamiento explicito, vision ni audio en la informacion disponible.

## Casos de uso

- Asistente de operaciones en homelab: el modelo responde consultas sobre comandos de Linux y Docker con un consumo de VRAM bajo, adecuado para ejecutarse en la misma maquina que administra o en un servidor secundario de 8 GB.
- Base para un bot de documentacion interna en aleman: dado que el entrenamiento incluye tldr-pages y documentacion de Docker, puede redactar resumenes de comandos y procedimientos para un equipo germanoparlante, siempre con revision humana.
- Generacion de borradores de Dockerfile y scripts de despliegue: util como primer borrador en pipelines internos donde el coste por token importa y la salida se valida con linters y tests.
- Soporte de primer nivel en mesa de ayuda tecnica: con system prompt fijo y temperatura baja, gestiona preguntas frecuentes sobre contenedores y redes, derivando los casos ambiguos a un modelo mayor.
- Entorno de aprendizaje y formacion: sirve para explicar diferencias entre comandos y conceptos de red a desarrolladores junior, con la advertencia de que las salidas deben contrastarse.
- Evaluacion comparativa de ajustes finos: el arnes y la bateria de 134 preguntas publicados permiten reproducir el experimento y medir el efecto de cambios en datos o hiperparametros sobre un modelo de 3B.
- Prototipado offline en hardware antiguo: al caber en GPUs Pascal de 5 GB y en CPU via llama.cpp, permite desplegar un asistente tecnico en entornos sin aceleradores modernos ni conexion a la nube.

## Benchmarks y rendimiento

Evaluacion propia del autor sobre 134 preguntas en aleman, cuantizacion Q4_K_M ejecutada en Ollama, temperatura 0, un unico intento por modelo, con system prompt identico. El conjunto de generalizacion (50 preguntas, 104 puntos) no formo parte del entrenamiento.

| Modelo | 84 preguntas (168 puntos) | 50 preguntas no vistas (104 puntos) |
|---|---|---|
| Qwen2.5-3B-Instruct (base) | 96 (57 %) | 68 (65 %) |
| Neo 1.0:3b | 104 (62 %) | 74 (71 %) |
| Diferencia | +8 (+5 pp) | +6 (+6 pp) |

Rendimiento por categoria del modelo Neo (segun el autor): Linux 83 %, C++ 86 %, redes 80 %, diferenciacion de terminos similares 81 %, deteccion de errores en codigo 65 %, gramatica alemana 62 %, preguntas con trampas numericas 71 %.

Efecto del system prompt: sin system prompt, Neo obtiene 105/168 (62 %) en el conjunto base pero solo 56/104 (54 %) en el de generalizacion, frente a 74/104 (71 %) con prompt. No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,0-2,5 GB para Q4_K_M, en torno a 3,5 GB para Q5_K_M y 4,5-5 GB para Q8_0; el modelo base en fp16 requiere unos 6,2 GB.
- Cabe en GPUs de consumo: RTX 3060 12 GB, RTX 4060 Ti, RTX 4070, RTX 4090, e incluso en tarjetas de 6 GB como la GTX 1660 o la propia P2000 de 5 GB usada para entrenar.
- GPU de datacenter: A100, H100 o L40S quedan sobredimensionadas para inferencia; son utiles solo para servir muchas instancias en paralelo.
- Despliegue: llama.cpp, Ollama (importacion directa desde Hugging Face con `ollama run hf.co/Dimitrex93/neo1.0-3b`), y servidores compatibles con la API de OpenAI mediante llama.cpp. No se documenta compatibilidad con vLLM o TGI para el formato GGUF publicado.
- Latencia: el autor reporta 190 s para 84 preguntas y 76 s para 50 preguntas con Q4_K_M, es decir, del orden de 1,5-2,3 s por respuesta en el hardware empleado; el throughput exacto en tokens por segundo no esta disponible.
- Configuracion recomendada por el autor: temperatura 0,2 y num_ctx 2048 para uso interactivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Especializacion | Disponibilidad |
|---|---|---|---|---|---|
| Neo 1.0:3b | 3,09 B | no disponible (entrenado a 512) | Apache-2.0 | DevOps y aleman | GGUF en Hugging Face |
| Qwen2.5-3B-Instruct | 3,09 B | 32.768 tokens (nativo del modelo base) | Apache-2.0 | Generalista, multilingue | safetensors y GGUF |
| Llama 3.2 3B Instruct | 3,21 B | 128.000 tokens | Llama 3.2 Community License | Generalista, multilingue | safetensors y GGUF |
| Phi-3.5-mini-instruct | 3,82 B | 128.000 tokens | MIT | Generalista, razonamiento y codigo | safetensors y GGUF |

Frente a su modelo base, Neo mejora entre 5 y 6 puntos porcentuales en el benchmark propio pero renuncia a parte de la generalidad y depende criticamente del system prompt. Los modelos comparables de la misma clase ofrecen ventanas de contexto mucho mayores y cobertura multilingue mas amplia; la ventaja de Neo se limita al dominio DevOps en aleman. No se dispone de comparaciones con benchmarks estandar que permitan situarlo frente a estas alternativas fuera de su conjunto de evaluacion propio.

## Limitaciones y advertencias

- Alucinacion documentada: el propio autor muestra ejemplos donde el modelo inventa salidas de comandos (por ejemplo, un campo `{{.GPU}}` inexistente en `docker stats`). No debe usarse sin verificacion en produccion.
- Dependencia del system prompt: sin el, el rendimiento en preguntas no vistas cae de 71 % a 54 %, una diferencia de 17 puntos porcentuales. Cualquier despliegue debe fijar el prompt de sistema.
- Ventana de contexto limitada en la practica: el entrenamiento uso secuencias de 512 tokens y los ejemplos se ejecutan con num_ctx 2048; no se documenta el comportamiento mas alla de ese rango.
- Cobertura linguistica restringida a aleman e ingles; el rendimiento en castellano no esta evaluado y previsiblemente sera pobre.
- Debilidades medidas: deteccion de errores en codigo (65 %), gramatica alemana (62 %) y preguntas con trampas numericas (71 %).
- Entrenamiento muy corto (3 epocas, 1.644 muestras) sobre un dataset parcialmente no reproducible por restricciones de licencia de los corpora web.
- Resultados de benchmark de un solo intento por modelo, con variaciones de varios puntos reconocidas por el autor; no deben tratarse como diferencias estadisticamente significativas.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen2.5-3B-Instruct conserva sus propios terminos, que deben verificarse antes de un despliegue productivo.
- Riesgo de sesgos heredados del corpus de StackOverflow, GitHub Issues y StackExchange, con posible sobrerrepresentacion de practicas y opiniones de esas comunidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Dimitrex93/neo1.0-3b
- Dataset de benchmark (134 preguntas): https://huggingface.co/datasets/Dimitrex93/neo1.0-benchmark
- Repositorio con codigo de entrenamiento y arnes de evaluacion: https://github.com/dimitrex93-cyber/neo-llm
- Foro de discusion del modelo: https://huggingface.co/Dimitrex93/neo1.0-3b/discussions
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
