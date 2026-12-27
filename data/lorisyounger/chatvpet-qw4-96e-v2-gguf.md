# LorisYounger/ChatVPet-qw4-96e-v2-GGUF

## Resumen

ChatVPet-qw4-96e-v2-GGUF es la version cuantizada en formato GGUF del modelo de conversacion de la mascota virtual Lolis v2 (ChatVPet), desarrollado por LorisYounger. El modelo esta disenado para ejecutar conversaciones de escritorio localmente mediante llama.cpp o LM Studio, gestionando el dialogo de la mascota virtual e interpretando etiquetas de protocolo que activan acciones del host (cambios de expresion, capturas de pantalla, consultas de diario, animaciones, etc.).

El modelo base esta construido sobre un Qwen4-35B-A3B podado, con arquitectura Mixture-of-Experts de 96 expertos, activando 8 por token y con 40 capas. El repositorio ofrece tres niveles de cuantizacion (Q4_K_M, Q5_K_M y Q6_K) junto con un proyector visual opcional en F16 para que el propio modelo procese capturas de pantalla sin depender de un modelo de vision externo.

Es relevante para desarrolladores interesados en asistentes conversacionales ligeros con control de herramientas via etiquetas estructuradas, ya que demuestra un patron de integracion LLM-a-host donde el modelo emite comandos parseados por la aplicacion anfitriona, y por su perfil de despliegue inusual: un modelo MoE de ~35B que cabe en GPU de 10-16 GB gracias a la externalizacion de la tabla de embeddings por capa a CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE tipo Qwen4 (`qwen4exp`), 96 expertos, 8 activos, 40 capas |
| Parametros totales | 35.372.299.392 (metadatos Hub) |
| Parametros activos | 8 de 96 expertos por token (A3B segun nombre del modelo; cifra exacta no disponible) |
| Longitud de contexto | 8192 tokens (configuracion recomendada y validada) |
| Tipos de cuantizacion | Q4_K_M (21.65 GiB), Q5_K_M (24.25 GiB), Q6_K (31.70 GiB); mmproj opcional en F16 (858 MiB) |
| Idiomas soportados | Chino simplificado (principal), chino tradicional, ingles (parcial, con fugas ocasionales de caracteres chinos) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors B16/BF16 en el modelo base) |

## Arquitectura y entrenamiento

Arquitectura MoE heredada de Qwen4-35B-A3B tras un proceso de poda: 96 expertos por capa, 8 activados por token y 40 capas de transformer. Incluye una tabla de embeddings por capa (`per_layer_token_embd`) de gran tamano (13,1-20,3 GiB segun la cuantizacion), que solo se usa para consulta por indice, sin computo, lo que permite mantenerla en RAM y cargar las 40 capas en GPU. El formato GGUF requiere soporte de la arquitectura `qwen4exp` en versiones recientes de llama.cpp o LM Studio.

El entrenamiento v2 reorganiza y optimiza el conjunto de datos completo: complementa historial de chats, diarios, resumenes de contexto previo, citas y recibos de herramientas, y construye dialogos largos siguiendo la logica real de `ChatVPet.ChatProcess`. Ademas, refuerza activacion y desactivacion de actividades, observacion de pantalla e interacciones de clic. Los datos de entrenamiento incluyen RLHF/DPO: no disponible. El numero de tokens de entrenamiento no esta disponible. El protocolo de respuesta permite etiquetas de accion en la primera linea (`[delegate]`, `[recall]`, `[screenshot]`, `[animation]`, `[quit]`, `[expression:...]`) que el host parsea, y el modelo tambien puede habilitar raisonamiento con etiquetas think aunque en la configuracion recomendada se desactiva.

## Capacidades

- Generacion de texto conversacional en chino simplificado, chino tradicional e ingles basico.
- Razonamiento y dialogo multi-turno de larga duracion (validado en conversaciones L0-L6 con hasta 8K tokens de contexto).
- Emision de etiquetas de protocolo para control del host: cambio de expresion, delegacion, recall de diario, peticion de captura de pantalla, animaciones y salida.
- Soporte de tool calling indirecto: el modelo decide que accion ejecutar mediante etiquetas parseadas por el C# `ChatProtocol.TryParse` del plugin.
- Capacidades de agente: activacion/desactivacion de actividades, observacion de pantalla y clic interactivo fueron reforzadas explicitamente en v2.
- Vision opcional: mediante el proyector `mmproj` F16 el modelo puede leer capturas de pantalla directamente (lectura de numeros, deteccion de formas y colores en imagenes de prueba).
- Soporte multilingue limitado: ingles con fugas ocasionales de caracteres chinos (~5-6 de 48 pruebas).

## Casos de uso

- Mascota virtual de escritorio: el modelo gestiona el dialogo de la mascota con personalidad fija y emite etiquetas `[expression:...]` para cambiar la expresion facial del personaje, integrándose en el plugin ChatVPet via `/v1/chat/completions` con `system_prompt.txt` y la plantilla Jinja del modelo.
- Asistente conversacional local sin dependencia de nube: con 10-16 GB de VRAM y llama.cpp puede ejecutarse como servidor local (`llama-server`) ofreciendo conversacion en chino/ingles con latencias de cientos de tokens por segundo en hardware consumer.
- Control de aplicaciones via etiquetas estructuradas: el modelo decide acciones del host (abrir diario, pedir captura, delegar tarea a otro sistema) que el programa parsea, util para prototipos de agentes de escritorio con protocolo restringido.
- Lectura de pantalla asistida en local: con el `mmproj` F16 cargado, el modelo lee capturas y responde sobre ellas sin llamar a un modelo de vision externo, reduciendo el numero de inferencias por turno.
- Chat de acompanamiento con historial largo: el contexto de 8K tokens permite mantener conversaciones extensas con resumenes de contexto previo y consultas a diario, verificado en tests L0-L6 con 132-136/140 de acierto segun cuantizacion.
- Desarrollo sobre infraestructura `qwen4exp`: sirve como caso reproductible de cuantizacion MoE con tabla de embeddings externalizada para investigadores que evaluen formatos GGUF de modelos Qwen4.
- Registro y repaso de actividad diaria: el modelo usa la herramienta `[recall]` para consultar entradas de diario del host, permitiendo que la mascota retome temas de dias anteriores.

## Benchmarks y rendimiento

Resultados auto-reportados por el autor en RTX 5090 D con `-ngl 99 -ot 'per_layer_token_embd=CPU' -c 8192`, `temperature=0`, `max_new_tokens=160` y validacion con `ChatProtocol.TryParse`:

| Version | Tamano fichero | VRAM (c=8192) | tg128 | Loss validacion (ΔBF16) | Regresion total (/749) | Rutas core (/464) | Dialogo largo L0-L6 (/140) | Long-form (/145) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Q6_K | 31.70 GiB | 12,770 MiB (12.47 GiB) | 172.3 t/s | 1.66893 (+0.00176) | 709/749 | 441/464 | 136/140 | 132/145 |
| Q5_K_M | 24.25 GiB | 11,308 MiB (11.04 GiB) | 148.0 t/s | 1.67466 (+0.00749) | 699/749 | 435/464 | 135/140 | 129/145 |
| Q4_K_M | 21.65 GiB | 9,934 MiB (9.70 GiB) | 185.5 t/s | 1.69089 (+0.02371) | 682/749 | 425/464 | 132/140 | 125/145 |
| BF16 (original) | 66.8 GiB | - | - | 1.66717 (0.00000) | 710/749 | 443/464 | 138/140 | 129/145 |

Metricas adicionales de rendimiento (RTX 5090 D, `-c 8192`):

| Version | pp512 | tg128 | Memoria mmap (tabla embeddings) |
|---|---:|---:|---:|
| Q6_K | 4983 t/s | 172.3 t/s | 20.27 GiB |
| Q5_K_M | 5417 t/s | 148.0 t/s | 14.31 GiB |
| Q4_K_M | 5008 t/s | 185.5 t/s | 13.11 GiB |

Notas del autor: Q6_K produce respuestas identicas al BF16 en el 49.0% de las 749 pruebas; rutas especificas `screenshot` 18/20 y `recall` 16/16. Q5_K_M: `recall` falso positivo 0/56 con respuesta conocida y 0 truncamientos en 464 rutas core. Q4_K_M: `screenshot` cae a 10/20 y `recall` a 11/16. Loss calculada sobre 1,462 conversaciones de validacion (484 multi-turno, 36,710 tokens de respuesta) con bootstrap pareado al 95%.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en inferencia (con `-ot 'per_layer_token_embd=CPU'` y `-ngl 99`): Q4_K_M ~9,7 GiB; Q5_K_M ~11,0 GiB; Q6_K ~12,5 GiB.
- RAM del sistema: 24-32 GB recomendados (la tabla de embeddings mmap ocupa 13,1-20,3 GiB en memoria).
- GPU recomendadas: RTX 5090 D (validado por el autor); cualquier GPU con 12-16 GB de VRAM para Q5_K_M o Q6_K respectivamente; 10-12 GB para Q4_K_M.
- Cabe en GPU consumer de gama alta/diados: RTX 4090/4080/3090 (24 GB) sobran para Q6_K; RTX 3080/4070 con 12 GB admiten Q5_K_M y Q4_K_M.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), LM Studio con soporte `qwen4exp`; endpoints compatibles OpenAI via `/v1/chat/completions`; plantilla Jinja nativa; `--no-repack` (`-nr`) recomendado en CPU puro para evitar cierres por reordenamiento de instrucciones.
- Latencia/throughput: en RTX 5090 D, pp512 entre 4983 y 5417 t/s y tg128 entre 148 y 185 t/s segun cuantizacion.
- Coste adicional del proyector visual: +1,226 MiB de VRAM con `mmproj` en GPU; con `--no-mmproj-offload` el encoder visual pasa a CPU y el uso de VRAM se queda en ~11,318 MiB para Q5_K_M.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| ChatVPet-qw4-96e-v2-GGUF (Q5_K_M) | 35.372.299.392 | 8/96 expertos (A3B) | 8192 | Apache 2.0 | Hugging Face, requiere llama.cpp con `qwen4exp` |
| LorisYounger/ChatVPet-qw4-96e-v2 (BF16) | 35.372.299.392 | 8/96 expertos | no disponible | Apache 2.0 | Hugging Face (modelo base) |
| Qwen4-35B-A3B (base) | ~35B | 3B segun nombre | no disponible | no disponible en la info | no disponible |
| Modelos conversacionales de escritorio ligeros (p. ej. Qwen2.5-7B GGUF) | ~7B | dense | 32K tipico | various | Hugging Face |

Comparacion con alternativas de la misma categoria (asistentes conversacionales locales de escritorio de 7B-14B): el modelo de ChatVPet es sensiblemente mayor en parametros totales (35B) pero activa solo una fraccion por token (MoE), compitiendo en velocidad con modelos densos de menor tamano, mientras aporta un protocolo de etiquetas especifico del proyecto. La licencia Apache 2.0 permite uso comercial sin restricciones conocidas. No se dispone de benchmarks comparables entre el modelo base y alternativas genericas de la categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; modelo especializado en una personalidad concreta ("Lolis") con posible deriva de personaje fuera de contexto.
- Riesgo de alucinacion: alto en tareas factuales fuera del dominio; el autor advierte de errores aritmeticos ocasionales ("算错账"). En Q4_K_M se observa tendencia a adivinar pantallas sin solicitar captura cuando el protocolo lo exigiria.
- Limitaciones de contexto: validado a 8192 tokens; no hay datos publicados para longitudes mayores.
- Idioma: ingles parcial, con fugas de caracteres chinos en ~5-6 de 48 pruebas; chino simplificado como idioma principal.
- Dependencia de protocolo: el modelo solo es util como componente de un host que interprete `[delegate]`, `[recall]`, `[screenshot]`, `[animation]`, `[quit]` y `[expression:...]`; sin el host las etiquetas son ruido.
- Tool calling fuera de dominio: el autor recomienda usar un modelo general separado para operaciones del juego (consultar precios, comprar, alimentar); ChatVPet solo gestiona dialogo y etiquetas.
- Requiere versiones recientes de llama.cpp o LM Studio con soporte `qwen4exp`; la cuantizacion Q4_K_M en CPU puro puede requerir `--no-repack` por crash.
- Consumo de memoria del sistema elevado (13,1-20,3 GiB de tabla de embeddings mmap), no apto para maquinas con menos de 24 GB de RAM recomendados.
- Restricciones de licencia: Apache 2.0, sin limitaciones especificas declaradas para uso comercial en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/LorisYounger/ChatVPet-qw4-96e-v2-GGUF
- Modelo base (BF16): https://huggingface.co/LorisYounger/ChatVPet-qw4-96e-v2
- README en ingles: https://huggingface.co/LorisYounger/ChatVPet-qw4-96e-v2-GGUF/blob/main/README_en.md
- Prompt de sistema: https://huggingface.co/LorisYounger/ChatVPet-qw4-96e-v2-GGUF/blob/main/system_prompt.txt
- Proyector visual F16: https://huggingface.co/LorisYounger/ChatVPet-qw4-96e-v2-GGUF/blob/main/mmproj-ChatVPet-qw4-96e-v2-F16.gguf
- Cheksums: https://huggingface.co/LorisYounger/ChatVPet-qw4-96e-v2-GGUF/blob/main/SHA256SUMS
- Licencia: https://huggingface.co/LorisYounger/ChatVPet-qw4-96e-v2-GGUF/blob/main/LICENSE
- Repositorio ChatVPet: https://github.com/LorisYounger/ChatVPet
