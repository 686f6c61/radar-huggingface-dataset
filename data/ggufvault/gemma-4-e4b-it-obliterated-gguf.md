# ggufvault/gemma-4-E4B-it-OBLITERATED-GGUF

## Resumen
`ggufvault/gemma-4-E4B-it-OBLITERATED-GGUF` es un repositorio de cuantizaciones estáticas GGUF (Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp a partir del modelo multimodal `OBLITERATUS/gemma-4-E4B-it-OBLITERATED`, una variante "abliterated" (eliminación de mecanismos de rechazo) de `google/gemma-4-E4B-it`. El repositorio lo publica el usuario ggufvault y está pensado para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo subyacente pertenece a la familia Gemma 4 de Google, con arquitectura declarada `Gemma4ForConditionalGeneration` y 8.000 millones de parámetros según la model card (el Hub reporta 7.518.069.290 parámetros en los pesos). Es multimodal —texto e imagen, con soporte declarado en la matriz de benchmarks de la familia para audio— y está etiquetado como `image-text-to-text`.

Su relevancia práctica es doble: permite ejecutar una variante sin rechazos del modelo en hardware de consumo y ofrece archivos `mmproj` para el proyector visual, además de un chat template Gemma 4 Turn Format con soporte de tool calling. El repo pesa 19,9 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Gemma4ForConditionalGeneration` (transformer multimodal, familia Gemma 4) |
| Parametros totales | 8.00B (la card indica 8.00B; el Hub reporta 7.518.069.290) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la matriz de benchmarks de la familia incluye MRCR v2 a 128k, pero la card no fija el contexto oficial de E4B) |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q4_K_M (estáticas); IQ4_NL, IQ4_XS, IQ3_M en el repo i1-GGUF aparte |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) + `mmproj` para la torre de visión |

Otros datos técnicos: el repositorio se publica con la librería `transformers`, pipeline `image-text-to-text` y el chat template Gemma 4 Turn Format (16.317 caracteres, compatible con `--jinja`). Defaults de muestreo del modelo base: `temperature=1.0`, `top_p=0.95`, `top_k=64`. Tokens de parada: `<turn|>` y `<eos>`.

## Arquitectura y entrenamiento
La arquitectura declarada es `Gemma4ForConditionalGeneration`, el contenedor condicional de la familia Gemma 4 para modelos multimodales: una torre de lenguaje con proyección de medios separada (`mmproj` en CPython/GGUF) para procesar imágenes. La card no detalla número de capas, cabezales, tamaño de embedding ni si la atención usa mecanismos híbridos o lineales, por lo que esos datos figuran como no disponibles.

El repositorio no es un entrenamiento original, sino una cuantización de terceros: `ggufvault` convierte el checkpoint de `OBLITERATUS/gemma-4-E4B-it-OBLITERATED`, que a su vez deriva de `google/gemma-4-E4B-it`. La calibración usa el corpus "GGUFVault v6 Hybrid (Chat + Tool + Code + CoT)", compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con el fin de preservar rendimiento en chat multi-turno, tool calling, razonamiento matemático y código. El proceso automático de abliteration (eliminación de direcciones de rechazo) procede de la variante OBLITERATED upstream y no se describe en detalle en esta ficha. No hay datos publicados sobre número de tokens de entrenamiento, composición del dataset original de Google ni etapa de RLHF/DPO.

## Capacidades
- Generación de texto conversacional multi-turno con el chat template Gemma 4 Turn Format.
- Comprensión de imagen y texto (`image-text-to-text`) mediante el proyector `mmproj` incluido en el repo.
- Soporte de tool calling / function calling: el chat template Jinja incluye macros `format_parameters` y `format_argument`, con formato de descripción y tipo para herramientas.
- Compatibilidad con el formato de "thinking" de la familia Gemma 4 (los benchmarks de la tabla comparan Gemma 4 E4B con y sin razonamiento frente a Gemma 3 27B "no think").
- Capacidades audio declaradas en la matriz de benchmarks de la familia (CoVoST 35,54 y FLEURS 0,08 en E4B), si bien la pipeline del repo es `image-text-to-text` y no hay confirmación de que el GGUF incluya el proyector de audio.
- Multilingüismo indirecto: la matriz incluye MMMLU (76,6% en E4B), pero el repo no lista idiomas soportados.
- Modo sin rechazos: la variante OBLITERATED elimina las direcciones de negativa del modelo base, por lo que no aplica filtrado de contenido en tiempo de inferencia.

## Casos de uso
- Atención al cliente con imágenes adjuntas: el modelo puede procesar capturas, capturas de pantalla y fotos de producto junto al historial de conversación mediante la torre de visión `mmproj`, sin depender de APIs externas.
- Clasificación y extracción de datos de documentos escaneados: combinando el pipeline `image-text-to-text` con el template de Gemma 4 se puede extraer tablas y campos de facturas o formularios, ejecutando el modelo completo en local con llama.cpp.
- Agentes locales con tool calling: el chat template trae el formato de parámetros y argumentos de herramientas, lo que permite conectarlo a servidores MCP o funciones locales (calendario, sistema de archivos) desde Ollama o LM Studio.
- Asistente de código offline: la calibración incluye instrucciones de código Python y el modelo base obtiene 52,0% en LiveCodeBench v6, suficiente para autocompletar, explicar y revisar fragmentos en un IDE con privacidad total.
- Análisis de imágenes técnico y matemático: con 59,5% en MATH-Vision y 52,6% en MMMU Pro en el modelo base, es utilizable para resolver problemas de geometría o interpretar gráficas en entornos de estudio y prototipado.
- Investigación sobre seguridad y refusal: al ser una variante abliterated, sirve para auditar cómo cambian las respuestas al eliminar las direcciones de rechazo, comparando salidas con `google/gemma-4-E4B-it` en el mismo prompt.
- Evaluación de cuantizaciones: los tres niveles (Q6_K, Q5_K_M, Q4_K_M) permiten medir la degradación de calidad frente al checkpoint original en tareas de chat, código y visión.

## Benchmarks y rendimiento
Los únicos datos disponibles son los del modelo base `google/gemma-4-E4B-it` antes de la cuantización, copiados en la model card. No hay benchmarks del modelo abliterated ni de los GGUF publicados.

| Benchmark | Gemma 4 E4B | Gemma 4 E2B | Gemma 3 27B (no think) |
|---|---|---|---|
| MMLU Pro | 69.4% | 60.0% | 67.6% |
| AIME 2026 no tools | 42.5% | 37.5% | 20.8% |
| LiveCodeBench v6 | 52.0% | 44.0% | 29.1% |
| Codeforces ELO | 940 | 633 | 110 |
| GPQA Diamond | 58.6% | 43.4% | 42.4% |
| Tau2 (media de 3) | 42.2% | 24.5% | 16.2% |
| BigBench Extra Hard | 33.1% | 21.9% | 19.3% |
| MMMLU | 76.6% | 67.4% | 70.7% |
| MMMU Pro (vision) | 52.6% | 44.2% | 49.7% |
| OmniDocBench 1.5 (menor es mejor) | 0.181 | 0.290 | 0.365 |
| MATH-Vision | 59.5% | 52.4% | 46.0% |
| MedXPertQA MM | 28.7% | 23.5% | - |
| MRCR v2 8 needle 128k | 25.4% | 19.1% | 13.5% |

No se han publicado resultados de benchmarks del modelo abliterated ni de las cuantizaciones Q6_K/Q5_K_M/Q4_K_M en la información disponible.

## Requisitos de hardware
- VRAM estimada para un modelo de ~8B en GGUF: aproximadamente 6,5–7 GB en Q6_K, 5,5–6 GB en Q5_K_M y 4,5–5 GB en Q4_K_M, más overhead de contexto KV (el coste crece con la ventana efectiva) y la torre `mmproj` (unos cientos de MB adicionales).
- GPU recomendadas: RTX 4090, RTX 4080, RTX 3090, L40S o A100/H100 para lotes grandes; una RTX 4070 de 12 GB permite Q6_K con contexto moderado.
- Consumer GPU: cabe en tarjetas de 8 GB en Q4_K_M con contexto reducido y en 12–16 GB con Q5_K_M/Q6_K; también es viable en CPU con llama.cpp, aunque con latencia notablemente mayor.
- Despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y cualquier runtime compatible con GGUF; el repo incluye `mmproj` para visión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/gemma-4-E4B-it-OBLITERATED-GGUF | 8.00B | no disponible | 69.4% (base) | apache-2.0 | GGUF en HF |
| google/gemma-4-E4B-it (base sin abliterar) | 8.00B | no disponible | 69.4% | apache-2.0 (según repo) | HF (safetensors) |
| Gemma 4 E2B | no disponible | no disponible | 60.0% | apache-2.0 (según repo) | HF |
| Gemma 3 27B (no think) | 27B | no disponible | 67.6% | no disponible | HF |

Frente a la familia Gemma 4 clásica, este repo solo cubre la variante E4B abliterated y cuantizada; el resto de comparativas de la matriz proceden de la card de Google y no reflejan el efecto de la eliminación de rechazos ni de la cuantización.

## Limitaciones y advertencias
- La abliteration elimina de forma deliberada el comportamiento de rechazo: el modelo puede responder a solicitudes que el modelo base rechazaría. Requiere moderación externa en producción.
- No se han publicado evaluaciones del modelo abliterated, por lo que el impacto de la intervención sobre MMLU, código o visión es desconocido; la degradación puede ser significativa.
- Las cifras de benchmarks de la card corresponden al modelo original de Google antes de abliteration y cuantización, no a este repositorio.
- La cuantización Q4_K_M/Q5_K_M/Q6_K introduce pérdidas de calidad no medidas; la card no publica perplejidad ni comparativas frente al safetensors.
- El repositorio no declara idiomas soportados ni longitud de contexto oficial: es necesario verificar el `config.json` del upstream antes de fijar ventanas largas.
- La licencia apache-2.0 declarada en este repo puede no reflejar los términos originales de la familia Gemma, que suelen tener su propia Gemma Terms of Use; conviene revisar la licencia del modelo base `google/gemma-4-E4B-it` antes de uso comercial.
- El soporte de audio figura en la matriz de benchmarks pero no se confirma en la pipeline `image-text-to-text` ni en los archivos del repo.
- Cero descargas y cero likes: no hay evidencia comunitaria de que las cuantizaciones funcionen correctamente; el autor es un tercero no verificado.
- El template de chat ocupa 16.317 caracteres y depende de `--jinja`: runtimes sin soporte Jinja pueden romper el formato de herramientas.

## Enlaces
- Repositorio GGUF: https://huggingface.co/ggufvault/gemma-4-E4B-it-OBLITERATED-GGUF
- Modelo base abliterated: https://huggingface.co/OBLITERATUS/gemma-4-E4B-it-OBLITERATED
- Modelo original de Google: https://huggingface.co/google/gemma-4-E4B-it
- Cuantizaciones i1 alternativas: https://huggingface.co/ggufvault/gemma-4-E4B-it-OBLITERATED-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
