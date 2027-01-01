# ggufvault/gemma-4-12B-GGUF

## Resumen

Gemma 4 12B GGUF es la version cuantizada en formato GGUF del modelo multimodal `google/gemma-4-12B`, publicada por el usuario ggufvault dentro de su coleccion de cuantizaciones estaticas K-Quant. El modelo original es un modelo de 11,96 B parametros con arquitectura `Gemma4UnifiedForConditionalGeneration` (`gemma4_unified`) capaz de procesar texto e imagenes (pipeline `image-text-to-text`) y orientado a tareas "any-to-any" segun las etiquetas del repositorio.

El repositorio ofrece principalmente el fichero `gemma-4-12B-Q6_K.gguf` (10,03 GB) y un proyector multimodal `mmproj-gemma-4-12B-Q8_0.gguf` (0,16 GB), pensados para su uso local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI. La cuantizacion se ha realizado con llama.cpp sobre el modelo base de Google y se distribuye bajo licencia Apache 2.0.

Es relevante por dos motivos: por un lado, permite ejecutar un modelo de casi 12 B parametros con capacidades de vision en hardware de consumo con alrededor de 12 GB de VRAM o RAM unificada; por otro, la model card incluye resultados de evaluacion del modelo base que sitúan a esta variante de 12 B como una alternativa equilibrada entre los modelos compactos (E2B, E4B) y las versiones grandes (26B A4B, 31B) de la familia Gemma 4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Gemma4UnifiedForConditionalGeneration` (`gemma4_unified`), transformer multimodal |
| Parametros totales | 11.907.350.576 (11,96 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la informacion del repositorio; la model card del base incluye evaluacion de contexto largo de 128k (MRCR v2 8 needle 128k) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (edicion estatica K-Quant); IQ4_NL, IQ4_XS, IQ3_M disponibles en repositorio aparte i1-GGUF |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); proyector multimodal en GGUF aparte (`mmproj-gemma-4-12B-Q8_0.gguf`) |

Parametros adicionales: tamano del repositorio 10,2 GB, descargas 960, likes 1, creado el 22 de diciembre de 2026, actualizado el 29 de diciembre de 2026. Ajustes de muestreo de origen (`generation_config.json`): temperature 1,0, top_p 0,95, top_k 64. Tokens de parada: `<turn|>`, `<eos>`.

## Arquitectura y entrenamiento

El modelo base presenta una arquitectura unificada multimodal (`gemma4_unified`) implementada en la clase `Gemma4UnifiedForConditionalGeneration`. El repositorio cuantizado incluye un proyector multimodal (mmproj) en Q8_0 que se carga de forma automatica en llama.cpp para habilitar la entrada de imagenes junto al texto. El formato de turnos es el formato Gemma 4 (`<|turn>system`, `<|turn>user`, `<|turn>model`, con `<turn|>` y `<eos>` como EOS). La model card del repositorio no detalla el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) del modelo original.

La cuantizacion se ha realizado con llama.cpp mediante K-Quants estaticos (Q6_K como recomendado). El proceso de calibracion utiliza el corpus `bartowski_v6` descrito como "GGUFVault v6 Hybrid (Chat + Tool + Code + CoT)", una mezcla de `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` y `iamtarun/python_code_instructions_18k_alpaca`, lo que presumiblemente busca preservar la calidad en conversacion multi-turno, llamadas a herramientas, razonamiento matematico y codigo tras la cuantizacion.

## Capacidades

- Generacion de texto razonamiento y respuesta a preguntas (MMLU Pro 77,2% en el modelo base).
- Razonamiento matematico y resolucion de problemas con y sin herramientas (AIME 2026 sin herramientas 77,5%; GPQA Diamond 78,8%).
- Generacion de codigo y resolución de problemas competitivos (LiveCodeBench v6 72,0%; Codeforces ELO 1659).
- Vision por computador multimodal: texto-imagen, MMMU Pro 69,1%, MATH-Vision 79,7%, OmniDocBench 1,5 (distancia de edicion media 0,164, menor es mejor).
- Capacidades de audio segun la model card del base: CoVoST 38,5 y FLEURS 0,069 (con asterisco, sugiere resultados con condiciones especificas).
- Multilingue: MMMLU 83,4% (evaluacion de 4 horas en modelo base).
- Contexto largo: MRCR v2 8 needle 128k con 43,4% en el modelo base.
- Soporte de tool calling / function calling: Tau2 media sobre 3 = 69,0%.
- Idoneo para agentes y razonamiento de multiples pasos (Tau2, BigBench Extra Hard 53,0%).
- No se menciona explicitamente un modo "thinking" en el repositorio; la columna de comparacion de la tabla cita "Gemma 3 27B (no think)", pero no hay confirmacion sobre las etiquetas think en el modelo 12B.

## Casos de uso

- Asistente local de atencion al cliente: el modelo puede mantener conversaciones multi-turno con contexto largo y baja latencia en GPU de 12 GB gracias al GGUF Q6_K, desplegable con Ollama o llama.cpp sin infraestructura en la nube.
- Procesado de documentos e imagenes en equipos de desarrollo: con el proyector multimodal `mmproj-gemma-4-12B-Q8_0.gguf`, permite extraer texto de capturas, diagramas o documentos escaneados (OmniDocBench 0,164), util para herramientas internas de digitalizacion.
- Generacion de codigo dentro de un IDE con extension ligera (LM Studio / llama.cpp server): la cuantizacion Q6_K conserva "near-perfect reasoning & coding retention" segun el autor, suficiente para autocompletado y refactorizacion en local con LiveCodeBench 72,0%.
- Agentes autonomos con function calling: Tau2 69,0% indica rendimiento aceptable en tareas donde el modelo debe llamar herramientas de forma repetida, util para automatizar tareas de soporte interno o consultas a API.
- Analisis de imagenes medicas o tecnicas para investigacion: MedXPertQA MM 48,7% (modelo base) sugiere capacidades en preguntas sobre imagenes medicas, suficiente como apoyo en prototipos pero no para uso clinico.
- Razonamiento matematico y resolucion de problemas en plataformas educativas: AIME 2026 77,5% y MATH-Vision 79,7% permiten utilizar el modelo en tutores de matematicas con entrada de texto y foto de problemas.
- Traduccion y tareas multilingues en dispositivos locales: MMMLU 83,4% y CoVoST 38,5 (audio) permiten montar una interfaz experimental bilingue sin salida a servidores externos.

## Benchmarks y rendimiento

Los datos corresponden al modelo base `google/gemma-4-12B` antes de la cuantizacion, copiados directamente por el autor.

| Metrica | Gemma 4 12B Unified | Gemma 4 26B A4B | Gemma 4 31B | Gemma 4 E4B | Gemma 4 E2B | Gemma 3 27B (no think) |
|---|---:|---:|---:|---:|---:|---:|
| MMLU Pro | 77,2% | 82,6% | 85,2% | 69,4% | 60,0% | 67,6% |
| AIME 2026 no tools | 77,5% | 88,3% | 89,2% | 42,5% | 37,5% | 20,8% |
| LiveCodeBench v6 | 72,0% | 77,1% | 80,0% | 52,0% | 44,0% | 29,1% |
| Codeforces ELO | 1659 | 1718 | 2150 | 940 | 633 | 110 |
| GPQA Diamond | 78,8% | 82,3% | 84,3% | 58,6% | 43,4% | 42,4% |
| Tau2 (media de 3) | 69,0% | 68,2% | 76,9% | 42,2% | 24,5% | 16,2% |
| HLE no tools | 5,2% | 8,7% | 19,5% | - | - | - |
| HLE with search | - | 17,2% | 26,5% | - | - | - |
| BigBench Extra Hard | 53,0% | 64,8% | 74,4% | 33,1% | 21,9% | 19,3% |
| MMMLU | 83,4% | 86,3% | 88,4% | 76,6% | 67,4% | 70,7% |
| MMMU Pro | 69,1% | 73,8% | 76,9% | 52,6% | 44,2% | 49,7% |
| OmniDocBench 1.5 (edit distance, menor mejor) | 0,164 | 0,149 | 0,131 | 0,181 | 0,290 | 0,365 |
| MATH-Vision | 79,7% | 82,4% | 85,6% | 59,5% | 52,4% | 46,0% |
| MedXPertQA MM | 48,7% | 58,1% | 61,3% | 28,7% | 23,5% | - |
| CoVoST | 38,5* | - | - | 35,54 | 33,47 | - |
| FLEURS (menor mejor) | 0,069* | - | - | 0,08 | 0,09 | - |
| MRCR v2 8 needle 128k | 43,4% | 44,1% | 66,4% | 25,4% | 19,1% | 13,5% |

No se han publicado resultados de benchmarks especificos para la version cuantizada Q6_K en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para el fichero Q6_K: aproximadamente 12,2 GB segun la model card (10,03 GB de peso mas overhead). Para el proyector mmproj Q8_0 se indica ~0,8 GB minimos de RAM/VRAM.
- GPU recomendadas: no se especifican modelos concretos. Con 12 GB o mas de memoria (RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090, A100, H100) cabe con holgura; en GPUs de 8 GB no cabe la variante Q6_K y seria necesario recurrir a Q4_K_M o a las cuantizaciones i1 del repositorio hermano.
- Uso en GPU de consumo: si, en tarjetas con 12 GB o mas. Tambien es viable en Mac con memoria unificada de 16 GB o superior.
- Opciones de despliegue: llama.cpp (`llama serve -hf ggufvault/gemma-4-12B-GGUF:Q6_K --mmproj-auto -ngl 99 -fa auto`), Ollama (`ollama run hf.co/ggufvault/gemma-4-12B-GGUF:Q6_K`), LM Studio, Jan, Open WebUI. El repositorio esta marcado como `endpoints_compatible`.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU Pro | LiveCodeBench v6 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Gemma 4 12B Unified (este) | 11,96 B | No disponible (128k evaluado) | 77,2% | 72,0% | Apache 2.0 | GGUF Q6_K en repo |
| Gemma 4 E4B | No disponible en la informacion | No disponible | 69,4% | 52,0% | No disponible | Referenciado en tabla |
| Gemma 4 26B A4B | No disponible en la informacion | No disponible | 82,6% | 77,1% | No disponible | Referenciado en tabla |
| Gemma 4 31B | No disponible en la informacion | No disponible | 85,2% | 80,0% | No disponible | Referenciado en tabla |

El modelo 12B Unified se situa en rendimiento intermedio: supera claramente a E4B (MMLU Pro 77,2 vs 69,4; LiveCodeBench 72,0 vs 52,0) y se queda por debajo de 26B A4B y 31B, aunque destaca en Tau2 con 69,0%, por encima de 26B A4B (68,2%). En contexto largo (MRCR 128k) obtiene 43,4% frente al 66,4% de 31B.

## Limitaciones y advertencias

- La cuantizacion reduce la precision numerica: Q6_K es de alta calidad, pero puede degradar ligeramente tareas de razonamiento y codigo en comparacion con el modelo en BF16. El modelo card no incluye evaluacion especifica del quantizado.
- El modelo base obtiene HLE no tools de 5,2%, bajo en tareas de conocimiento muy especializado.
- Alucinacion esperable en tareas abiertas y de conocimiento factual, dado que no se indica proceso de alineacion con RLHF/DPO en la model card.
- Sesgos: no se han publicado analisis de sesgos en la informacion disponible. Se recomienda evaluar en el caso de uso.
- Idiomas: no se detalla la lista de idiomas soportados; las metricas multilingues del base (MMMLU 83,4%) no especifican que lenguas concretas.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones de la licencia del modelo base de Google (`google/gemma-4-12B`) que pueden incluir terminos adicionales de uso aceptable.
- La longitud de contexto no esta indicada explicitamente en el repositorio; las pruebas de 128k corresponden al modelo base.
- En hardware con menos de 12 GB de memoria es necesario usar cuantizaciones menores (Q4_K_M o i1) disponibles en repositorios separados.
- El autor del repositorio no es Google; la calidad de la cuantizacion depende de la calibracion realizada con el corpus bartowski_v6.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/gemma-4-12B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B
- Repositorio i1-GGUF: https://huggingface.co/ggufvault/gemma-4-12B-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- Fichero Q6_K: https://huggingface.co/ggufvault/gemma-4-12B-GGUF/resolve/main/gemma-4-12B-Q6_K.gguf
- Proyector mmproj Q8_0: https://huggingface.co/ggufvault/gemma-4-12B-GGUF/resolve/main/mmproj-gemma-4-12B-Q8_0.gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp
