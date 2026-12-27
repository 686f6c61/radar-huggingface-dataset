# kingjones777/Agnes-3.0-Flash-Preview-MTP-ROCmFP4-GGUF

## Resumen

Agnes-3.0-Flash-Preview-MTP-ROCmFP4-GGUF es una cuantización comunitaria en formato GGUF del checkpoint de vista previa Agnes-3.0-Flash, un modelo multimodal (texto e imagen) de 33.000 millones de parámetros y arquitectura densa híbrida que combina capas de atención global con capas de atención recurrente basadas en gated delta rule. El paquete lo publica el usuario kingjones777 sobre el modelo base Agnes-AI/Agnes-3.0-Flash, con cuantizaciones ROCmFP4 (4 bits) y ROCmFPX (8 bits) optimizadas para las GPU integradas AMD de la familia Strix Halo (gfx1151), en particular el Ryzen AI Max+ 395 con gráficos Radeon 8060S.

La particularidad técnica del repositorio es que cada archivo GGUF incluye el cabezal de decodificación especulativa MTP (multi-token prediction) dentro del propio peso, además de un proyector de visión en BF16 y, como archivo independiente, el cabezal MTP en Q8_0 para configuraciones que lo cargan con `--mtp-model`. El autor publica mediciones reales en una máquina Strix Halo de 128 GB con ROCm 7.2.4: 423 tok/s de procesamiento de prompt, 21,5 tok/s de generación y 29,2 tok/s medios en generación de código.

Es relevante ahora porque permite ejecutar un modelo multimodal de 33B con 262.144 tokens de contexto en hardware AMD de consumo con memoria unificada, un nicho que tradicionalmente queda relegado frente a las cuantizaciones CUDA. El repositorio es de 109,3 GB porque agrupa cuatro variantes de cuantización más los archivos auxiliares, y tiene 3.472 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido denso: atención global + atención recurrente con gated delta rule; MLP con rama SwiGLU paralela plegada a un MLP estándar `qwen35` |
| Parametros totales | 33B (dato del modelo base, según la model card) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens (según la model card del modelo base) |
| Tipos de cuantizacion | ROCmFP4 (4 bits, 4,25 o 4,5 bits/valor con una o dos escalas por cada 32 pesos), ROCmFPX (8 bits, 8,25 bits/valor), Q4_0, Q5_K, Q6_K, Q8_0, BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp y con el servidor Super ROC) |

Detalle de archivos del repositorio:

| Archivo | Cuantizacion | Bits por peso (media) | Tamano |
|---|---|---:|---:|
| `Agnes-3.0-Flash-Preview-MTP-Q4_0-ROCmFP4-STRIX_LEAN.gguf` | Q4_0 / ROCmFP4, Q5_K (embeddings), Q6_K (cabeza de salida) | 4,42 | 18,05 GB |
| `Agnes-3.0-Flash-Preview-MTP-Q4_0-ROCmFP4-COHERENT.gguf` | Q4_0 / ROCmFP4, Q6_K (cabeza de salida y embeddings) | 4,67 | 19,06 GB |
| `Agnes-3.0-Flash-Preview-MTP-Q8_0-ROCmFPX.gguf` | ROCmFPX 8 bits, Q8_0 (cabeza de salida y embeddings) | 8,27 | 33,77 GB |
| `Agnes-3.0-Flash-Preview-MTP-Q8_0-ROCmFPX-AGENT.gguf` | Q8_0 y ROCmFPX 8 bits | 8,39 | 34,25 GB |
| `mmproj-Agnes-3.0-Flash-Preview-BF16.gguf` | BF16 | No disponible | 0,93 GB |
| `mtp-Agnes-3.0-Flash-Preview-Q8_0.gguf` | Q8_0 (cabezal MTP como sidecar) | No disponible | 3,19 GB |

Las normas y escalas se mantienen en FP32 en todas las variantes.

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 33B con atención híbrida: capas de atención global intercaladas o combinadas con capas de atención recurrente basadas en gated delta rule, lo que reduce el coste de memoria del contexto largo frente a una atención plenamente cuadrática. El bloque MLP original incluye una rama SwiGLU paralela que en esta cuantización se plegó de forma exacta (el autor indica que la conversión resultó bit a bit idéntica) al MLP estándar del tipo `qwen35`, evitando que el usuario necesite un parche específico de Agnes para cargar los pesos en llama.cpp.

Sobre el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) no hay información en la documentación disponible. Las innovaciones técnicas documentadas en el repositorio corresponden a la capa de cuantización y despliegue: formato ROCmFP4 de 4 bits con cuantización de doble escala por bloque de 32 pesos para GPU AMD; incorporación del cabezal MTP de decodificación especulativa dentro de cada GGUF (añade 258-270 MiB frente a un archivo separado de 1,91 GiB); y un parche para `llama-server` en `recipe/patches/` que restaura la reutilización de la caché de prompt cuando el cabezal MTP está cargado, algo que en esa línea de builds ROCmFPX impedía reutilizar nada.

## Capacidades

- Generación de texto y razonamiento conversacional, con modo de razonamiento desactivable mediante etiquetas think (`--think off` en el servidor).
- Comprensión de imágenes junto a texto: el pipeline declarado es `image-text-to-text` y el repositorio incluye proyector de visión.
- Generación de código, con mediciones de hasta 256 tokens por prompt.
- Soporte de tool calling: el autor reporta 7/7 aciertos con `tool_choice` en modo `required` y 7/7 en modo `auto`.
- Decodificación especulativa mediante cabezal MTP integrado, con 1.086 de 1.514 tokens borrador aceptados en las pruebas de código.
- Ventana de contexto de 262.144 tokens según el modelo base.

## Casos de uso

- Asistente local con contexto largo en máquinas AMD Strix Halo: con 262.144 tokens de contexto y un GGUF de 18 GB en 4 bits, se puede mantener el historial completo de un proyecto o de una conversación extensa en memoria unificada sin depender de GPU NVIDIA.
- Generación de código asistida con decodificación especulativa: el cabezal MTP integrado acelera la salida (29,2 tok/s medios en generación de código) en un uso interactivo típico de autocompletado o escritura de funciones.
- Agentes con tool calling y múltiples pasos: la combinación de soporte de function calling verificado (7/7 en ambos modos de `tool_choice`) y el parámetro `--context 65536` del ejemplo de despliegue permite construir flujos de agente con herramientas locales.
- Análisis de imágenes con texto local: el proyector `mmproj` en BF16 (0,93 GB) añade entrada visual, útil para extraer información de capturas, diagramas o documentos escaneados sin salida a la nube.
- Servidor compatible con OpenAI en un bucle de CI/CD o entorno de desarrollo interno: el repositorio tiene la etiqueta `endpoints_compatible` y el ejemplo arranca `superroc serve` con un nombre de servicio (`agnes-3.0-flash`) que los clientes pueden consumir como API.
- Pruebas de cuantización y evaluación de precisión en hardware AMD: el repositorio ofrece pares comparables (4,42 y 4,67 bits por peso, y 8,27 frente a 8,39 bits) para medir el efecto cualitativo de cada configuración en la misma máquina.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible. Las únicas cifras son mediciones de rendimiento del servidor en un Ryzen AI Max+ 395 (Radeon 8060S, gfx1151), 128 GB de RAM unificada, ROCm 7.2.4, una petición a la vez, temperatura 0 y caché de prompt en frío:

| Medicion | Resultado |
|---|---:|
| Procesamiento de prompt, prompt de 1.566 tokens | 423,0 tok/s |
| Generacion tras ese prompt (hasta 256 tokens) | 21,5 tok/s |
| Generacion de codigo, 6 prompts, media (rango) | 29,2 tok/s (23,4-32,0) |
| Tokens borrador aceptados en esos prompts | 1.086/1.514 |
| Tool calls correctos, `tool_choice` required / auto | 7/7 / 7/7 |

El autor indica que no hay medición de calidad registrada para el archivo sidecar `mtp-Agnes-3.0-Flash-Preview-Q8_0.gguf`.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el GGUF Q4_0-ROCmFP4-STRIX_LEAN ocupa 18,05 GB y el COHERENT 19,06 GB; con caché de contexto de 65.536 tokens y buffers de trabajo conviene reservar bastante más. Las variantes ROCmFPX de 8 bits ocupan 33,77 y 34,25 GB.
- GPU medidas: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151) y 128 GB de memoria unificada.
- Otras GPU AMD objetivo en versión de vista previa: RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201). No hay velocidades publicadas para estas; el autor pide reportar resultados en la issue #4 del repositorio superroc.
- Si la GPU tiene menos memoria que el modelo, se pueden dejar capas en memoria del sistema a menor velocidad.
- Opciones de despliegue: llama.cpp con tipos ROCmFP4/ROCmFPX y `--spec-type draft-mtp`, o el servidor Super ROC (`superroc serve`, con `--speculative mtp --mtp-model ... -d 4 --min-draft-tokens 1`). No hay datos de despliegue con vLLM, Ollama o TGI en la información disponible.
- Latencia y throughput: 423,0 tok/s de prompt, 21,5 tok/s de generación general y 29,2 tok/s medios en código en la máquina Strix Halo citada.

## Comparativa con modelos similares

No hay comparativas publicadas en la información disponible. Se puede confrontar con el modelo base full-precision sin cuantizar (Agnes-AI/Agnes-3.0-Flash, 33B denso, 262.144 tokens de contexto, licencia no indicada en estos datos) y con las variantes de cuantización propias del repositorio, que difieren en precisión y tamaño:

| Modelo / variante | Bits por peso | Tamano | Ventaja | Licencia |
|---|---:|---:|---|---|
| Q4_0-ROCmFP4-STRIX_LEAN | 4,42 | 18,05 GB | Menor huella, valida para 128 GB con contexto largo | Apache 2.0 |
| Q4_0-ROCmFP4-COHERENT | 4,67 | 19,06 GB | Q6_K en embeddings, probablemente menor pérdida de calidad | Apache 2.0 |
| Q8_0-ROCmFPX | 8,27 | 33,77 GB | Mayor fidelidad numérica | Apache 2.0 |
| Q8_0-ROCmFPX-AGENT | 8,39 | 34,25 GB | Q8_0 en más capas | Apache 2.0 |

No se dispone de resultados de benchmarks comparativos que respalden diferencias de calidad entre estas variantes.

## Limitaciones y advertencias

- No hay mediciones de calidad publicadas para estas cuantizaciones ni para el archivo sidecar MTP; el autor lo declara explícitamente.
- Los tipos de tensor ROCmFP4 y ROCmFPX no los reconoce Hugging Face, de modo que la etiqueta de precisión de la propia plataforma puede diferir de los bits reales; las cifras deben leerse de las cabeceras de los archivos.
- Las velocidades publicadas son de una única configuración (Ryzen AI Max+ 395, ROCm 7.2.4, una petición a la vez, temperatura 0, caché en frío) y no son extrapolables a otros chips AMD.
- Los idiomas soportados no están documentados; no se puede asumir un rendimiento multilingüe concreto.
- La decodificación especulativa con MTP no reproduce la caché de prompt sin el parche de `llama-server` incluido en `recipe/patches/`; sin él, en builds de la línea ROCmFPX no se reutiliza nada con el cabezal cargado.
- Riesgo de alucinación: no hay datos de evaluación de calidad, alucinaciones o sesgos en la información disponible.
- Uso comercial: la licencia declarada es Apache 2.0, pero no hay documentación de sesgos, evaluación de seguridad ni procedencia de los datos de entrenamiento del modelo base.
- El repositorio ocupa 109,3 GB; descargar un único archivo requiere selección explícita, no el clonado completo.
- Etiquetas think: no hay documentación sobre el formato exacto del modo de razonamiento más allá del parámetro `--think off` del servidor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kingjones777/Agnes-3.0-Flash-Preview-MTP-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/Agnes-AI/Agnes-3.0-Flash
- Servidor Super ROC: https://github.com/kingjones30/superroc
- Release de vista previa para otras GPU AMD: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reporte de resultados en otras GPU AMD: https://github.com/kingjones30/superroc/issues/4
