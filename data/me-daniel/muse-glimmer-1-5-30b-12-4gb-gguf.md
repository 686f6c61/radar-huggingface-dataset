# Me-Daniel/Muse-Glimmer-1.5-30B-12.4GB-GGUF

## Resumen

Muse Glimmer 1.5 30B es un modelo multimodal abierto de Meta orientado a programacion y tareas de agente, capaz de leer texto, imagenes y video y de generar texto. Este repositorio, publicado por Me-Daniel, contiene cuantizaciones GGUF para llama.cpp del modelo base `meta-models/Muse-Glimmer-1.5-30B`, con un archivo principal de 12,4 GB pensado para Macs con 24 GB de memoria unificada y GPUs de 16 GB.

La propuesta del repositorio es un empaquetado mixto ("DMix") que asigna una precision distinta a cada capa segun mediciones de divergencia KL frente a la version Q8_0, en lugar de aplicar un unico tipo de cuantizacion. Segun el autor, el archivo de 12,4 GB queda mas cerca del 8-bit que UD-Q2_K_XL (14 % menos de divergencia KL media y 19 % menos en contexto largo sobre 72 prompts reservados), con tres conjuntos de tareas publicos sin perdida frente a esa referencia.

El modelo pesa 27.854.794.240 parametros (unos 27,9 mil millones) en metadatos del Hub, tiene 52 capas y solo 13 de ellas conservan todo el contexto, lo que reduce mucho el coste de la ventana de contexto en memoria KV. La relevancia inmediata es practica: permite ejecutar un 30B multimodal en hardware de gama alta de consumo con cuantizaciones IQ2/IQ3 y un proyector INT4 de 1,7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto/imagen/video a texto); 52 capas, de las cuales 13 retienen el contexto completo |
| Parametros totales | 27.854.794.240 (aprox. 27,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (configuracion de ejemplo en la model card); coste aproximado de 13 MB por cada 1.000 tokens adicionales |
| Tipos de cuantizacion | DMix mixta: IQ2_S, IQ2_M, IQ3_XXS, IQ3_S, Q4_K, Q5_K segun capa; archivos principales IQ3_M (12,4 GB), IQ2_M (9,8 GB) e IQ2_S (9,1 GB); proyector INT4 de 1,7 GB |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) mas archivo `mmproj` INT4 para vision |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de Meta: procesa texto, imagenes y video y produce texto. La model card del repositorio no documenta el regimen de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO), por lo que esos datos deben consultarse en la model card original de `meta-models/Muse-Glimmer-1.5-30B`. Lo que si documenta este repositorio es que el proyector multimodal es el de Meta, sin modificar, cuantizado a INT4, y que el modelo expone un parametro de esfuerzo de razonamiento con cuatro niveles: `low`, `medium`, `high` y `xhigh` (por defecto).

La innovacion tecnica del repositorio es la asignacion de precision por capa. Segun la descripcion grafica, las capas iniciales usan IQ2_S e IQ3_XXS, la mayor parte usa IQ3_S, las capas 32 a 35 usan Q4_K y las proyecciones descendentes de las capas 28 a 31 usan Q5_K. La medicion se realizo sobre 72 prompts reservados, con divergencia KL media de 0,025 frente a Q8_0 en el archivo de 12,4 GB (UD-IQ2_M 0,030; UD-Q2_K_XL 0,029; IQ3_S de AtomicChat 0,051; Q4_K de Meta INT4 0,027) y 0,066 en contexto largo (UD-IQ2_M 0,084; IQ3_XS 0,157). Se menciona tambien un "drafter" para decodificacion especulativa en el apartado de velocidad, aunque los datos concretos de esa seccion no estan completos en la informacion disponible.

## Capacidades

- Generacion de texto en modalidad conversacional (`conversational`), comparable con endpoints compatibles (`endpoints_compatible`).
- Comprension de imagenes y video como entrada (`image-text-to-text`); el video requiere `ffmpeg` y `ffprobe` en el PATH.
- Razonamiento con esfuerzo configurable: `low`, `medium`, `high` y `xhigh` (recomendado `high` por Meta para codigo, agentes y problemas dificiles). La model card menciona etiquetas think para el modo de razonamiento.
- Programacion y tareas de agente: el modelo base se presenta como modelo de Meta para coding y trabajo con agentes.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Parametros de muestreo recomendados: temperatura 1,0, top-p 0,95, top-k 64 y min-p 0 (llama.cpp aplica min-p 0,05 por defecto).

## Casos de uso

- Asistente de programacion en local: el modelo base esta orientado a coding y el archivo de 12,4 GB cabe en una GPU de 16 GB o en un Mac de 24 GB, de modo que se puede usar con `llama-server` como backend compatible con OpenAI sin salir del equipo; con esfuerzo `high` para refactorizaciones y depuracion.
- Agentes multi-paso sobre repositorios: la ventana de 32K tokens y el coste reducido de la cache (solo 13 de 52 capas guardan todo el contexto, unos 13 MB por cada 1.000 tokens extra) permiten mantener el historial de conversacion y fragmentos de codigo sin agotar la VRAM.
- Analisis de imagenes tecnicas: capturas de pantalla de errores, diagramas de arquitectura o graficos; basta cargar el `mmproj` INT4 de 1,7 GB y anadir unos 1,8 GiB de memoria sobre el modelo (11,6 GiB de texto a 32K pasan a unos 13,4 GiB con proyector en el archivo de 12,4 GB).
- Procesado de video para resumenes o extraccion de eventos: la pipeline `image-text-to-text` admite video con `ffmpeg`/`ffprobe` instalados; util para revision de grabaciones o transcripcion descritiva en local.
- Despliegue en portatiles y equipos de consumo: las variantes de 9,1 GB y 9,8 GB estan medidas para Macs de 16 GB y GPUs de 10-12 GB, lo que habilita prototipado de asistentes multimodales sin servidor.
- Filtrado y clasificacion de contenido multimodal en lotes: para conjuntos de imagenes con etiquetas o preguntas, el modelo puede ejecutarse con `-np 1` y contexto 32K por instancia, y en GPU de 10 GB mantener el proyector en memoria normal (`--no-mmproj-offload`) si la memoria es ajustada.
- Evaluacion comparativa de cuantizaciones: el propio repositorio sirve como referencia para medir el impacto de IQ2/IQ3/IQ4 en tareas de codigo y contexto largo, reutilizando la metodologia de KL frente a Q8_0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K) en la informacion disponible. La unica metrica publicada es la divergencia KL frente a la version Q8_0 en 72 prompts reservados y en 6 prompts de contexto largo:

| Archivo | Tamano | KL media (72 prompts) | KL contexto largo (6 prompts) |
|---|---|---|---|
| Este archivo DMix (12,44 GB) | 12,4 GB | 0,025 | 0,066 |
| UD-IQ2_M (Unsloth) | 12,25 GB | 0,030 | 0,084 |
| UD-Q2_K_XL (Unsloth) | 12,44 GB | 0,029 | no disponible |
| IQ3_XS (bartowski) | 12,32 GB | 0,065 | 0,157 |
| IQ3_S (AtomicChat) | 12,52 GB | 0,051 | no disponible |
| KLDQ-v4 IQ3_S | 12,52 GB | 0,042 | no disponible |
| UD-IQ3_XXS (Unsloth) | 13,12 GB | 0,024 | no disponible |
| Q4_K (Meta INT4) | 15,69 GB | 0,027 | no disponible |

Los archivos de 9,8 GB y 9,1 GB tienen tablas propias en la model card que no estan completas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada a 32K de contexto, solo texto: unos 8,4 GiB con el archivo de 9,1 GB; 9,3 GiB con el de 9,8 GB; 11,6 GiB con el de 12,4 GB. Con proyecto de vision: 10,2 GiB, 11,1 GiB y 13,4 GiB respectivamente.
- GPU de 10 GB: archivo de 9,1 GB con el proyector en memoria normal (`--no-mmproj-offload`); queda margen de unos 1,6 GiB para driver y pantalla.
- GPU de 12 GB: archivo de 9,8 GB (11,1 GiB con imagenes).
- GPU de 16 GB: archivo de 12,4 GB (unos 13,4 GiB con imagenes); si va justo, `--no-mmproj-offload`.
- Mac de 16 GB: archivo de 9,1 GB; Mac de 24 GB: archivo de 12,4 GB. En Macs con reparto de memoria reducido puede ser necesario `sudo sysctl iogpu.wired_limit_mb=12800`.
- Los embeddings de tokens ocupan otros 0,7 GiB de memoria normal (0,5 GiB con el archivo de 9,8 GB).
- Despliegue: llama.cpp con `llama-server` o `llama-cli`, compilacion del 18 de diciembre de 2026 o posterior que incluya el PR 35153. No se documentan otros motores (vLLM, TGI, Ollama) en la informacion disponible.
- Latencia y throughput: no disponibles. La model card menciona un "drafter" para acelerar la generacion en Macs y GPUs mayores, sin cifras concretas.

## Comparativa con modelos similares

No se dispone de comparativa frente a otros modelos completos; la informacion disponible solo permite comparar cuantizaciones del mismo modelo base.

| Alternativa | Parametros | Contexto | Rendimiento (KL frente a Q8_0) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repositorio (DMix 12,4 GB) | 27,9B | 32K | 0,025 / 0,066 (contexto largo) | Apache 2.0 | GGUF en HF |
| UD-Q2_K_XL (Unsloth, 12,44 GB) | 27,9B | no disponible | 0,029 / no disponible | Apache 2.0 | GGUF en HF |
| UD-IQ2_M (Unsloth, 12,25 GB) | 27,9B | no disponible | 0,030 / 0,084 | Apache 2.0 | GGUF en HF |
| Q4_K INT4 de Meta (15,69 GB) | 27,9B | no disponible | 0,027 / no disponible | Apache 2.0 | GGUF en HF |
| UD-IQ3_XXS (Unsloth, 13,12 GB) | 27,9B | no disponible | 0,024 / no disponible | Apache 2.0 | GGUF en HF |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al tratarse de un modelo de Meta con licencia abierta conviene revisar la model card del modelo base.
- Riesgo de alucinacion: no cuantificado; las cuantizaciones de 2 y 3 bits introducen degradacion medible (KL de hasta 0,066 en contexto largo y 0,157 en IQ3_XS de terceros), que puede traducirse en errores en codigo o datos extraidos de imagenes.
- Idiomas: no se documenta la lista de idiomas soportados; no se garantiza un rendimiento equivalente en castellano.
- Limitaciones de contexto: la configuracion de ejemplo usa 32K tokens; no se documenta soporte ni calidad por encima de esa cifra.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y el proyector provienen de Meta y deben cumplirse sus condiciones; conviene verificar la licencia del repositorio `meta-models/Muse-Glimmer-1.5-30B`.
- Requisito de version: hace falta una build de llama.cpp del 18 de diciembre de 2026 o posterior con el PR 35153; versiones anteriores no cargaran el modelo correctamente.
- El video exige `ffmpeg` y `ffprobe` en el PATH; sin ellos la entrada de video no funciona.
- El muestreo debe fijarse explicitamente (`--min-p 0`) para reproducir los ajustes de Meta, ya que llama.cpp aplica min-p 0,05 por defecto.
- El archivo de 9,1 GB en GPU de 10 GB no deja sitio para el proyector en VRAM; si se fuerza, falla la carga.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Me-Daniel/Muse-Glimmer-1.5-30B-12.4GB-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- PR de llama.cpp requerido: https://github.com/ggml-org/llama.cpp/pull/35153
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
