# gatilin/MiniCPM5-15B-A2.5B-URRA-GGUF

## Resumen

MiniCPM5-15B-A2.5B-URRA-GGUF es la distribucion en formato GGUF del modelo gatilin/MiniCPM5-15B-A2.5B-URRA, una variante optimizada del MiniCPM5-15B-A2.5B. Se trata de un transformer de tipo mezcla de expertos (MoE) con 15.002.556.640 parametros totales y, segun la nomenclatura del autor, unos 2.500 millones de parametros activos por token. El autor de esta version cuantizada es el usuario gatilin, que publica los pesos en formato llama.cpp bajo licencia Apache 2.0.

La particularidad de esta variante es la aplicacion de una tecnica denominada "MoE Active Top-K Compression", que reduce de 16 a 12 el numero de expertos enrutados activos (`expert_used_count = 12`, un 25 por ciento menos), ademas de un ajuste de auditoria dimensional "ConeFisher" (140D a 28D) y una configuracion de bucle de capas ("URRA-Looped"). Segun la model card, estas modificaciones se incorporan de forma nativa en los metadatos del GGUF, de modo que el comportamiento optimizado esta presente en la propia cuantizacion.

Es relevante ahora porque demuestra una via practica de reducir el coste computacional de un MoE en inferencia (menos expertos activos y menor cache KV) manteniendo, segun el autor, el rendimiento del modelo base en una suite de razonamiento de 112 elementos. No obstante, el modelo cuenta con cero descargas y cero likes en el momento de la consulta, y no dispone de documentacion independiente que valide sus afirmaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con compresion Top-K de expertos activos y configuracion "URRA-Looped" |
| Parametros totales | 15.002.556.640 |
| Parametros activos | ~2.500 millones (segun nomenclatura A2.5B; no confirmado de forma independiente) |
| Longitud de contexto | Hasta 512k referenciado en la model card (la cache KV se mide a 512k); valor maximo nativo no disponible |
| Tipos de cuantizacion | Q8_0 (~16,0 GB) y Q4_K_M (~9,5 GB, indicado como "if present") |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con 160 expertos enrutados en total y 12 activos por token tras la compresion aplicada (frente a 16 en el modelo base). La variante URRA incorpora tres modificaciones descritas por el autor: compresion Top-K de expertos activos, una auditoria "ConeFisher" que reduce dimensionalidad de 140D a 28D, y un "Belly Loop" entre las capas 14 y 17 con repeticion R=2. Esta combinacion se denomina "Full Composed URRA (ConeFisher-SWA-14 + MoE Top-12 + Belly Loop L14–17 R=2)".

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF, DPO o similares, ni para el modelo base ni para esta variante. La innovacion tecnica destacable es la reduccion del numero de expertos activos y de la cache KV (de 14,34 GB a 7,17 GB a 512k de contexto, un 50 por ciento menos segun el autor), lo que abarata la inferencia y la memoria necesaria en contextos largos.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento y logica: la model card reporta resultados en ARC-E, ARC-C, WinoGrande y una prueba de matematicas/logica.
- Recuperacion de informacion en contexto largo: prueba Passkey con resultado del 100 por cien a T=1024.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Ejecucion en llama.cpp con soporte de plantilla Jinja (`--jinja`), lo que habilita el formateo de conversaciones y potencialmente tool calling si la plantilla lo define (no confirmado).
- Capacidades multilingues: no disponible.
- Vision, audio o modo thinking explicito: no disponible.

## Casos de uso

- Razonamiento sobre documentos largos: con contexto de hasta 512k y cache KV reducida a la mitad, el modelo puede procesar contratos, informes o expedientes extensos en una sola pasada manteniendo un consumo de memoria contenido.
- Asistente conversacional autoalojado: su licencia Apache 2.0 y su formato GGUF permiten desplegarlo en infraestructura propia sin dependencias de API externas, con `llama-server` como backend compatible con la API de OpenAI.
- Prototipado en hardware de consumo: la cuantizacion Q4_K_M (~9,5 GB) permite ejecutar el modelo en GPUs consumer de gama alta, lo que facilita experimentacion local con un MoE de 15B.
- Procesamiento por lotes de clasificacion y extraccion: al reducir los expertos activos, el coste por token baja y resulta viable procesar grandes volumenes de texto en pipelines offline.
- Evaluacion de tecnicas de compresion MoE: sirve como caso de estudio reproducible para investigadores que quieran medir el impacto de reducir expertos activos y cache KV sobre el rendimiento.
- Recuperacion aumentada (RAG) con contexto amplio: la ventana larga y la prueba Passkey al 100 por cien a T=1024 lo hacen adecuado para inyectar muchos fragmentos recuperados en el prompt.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (suite de razonamiento de 112 elementos):

| Metrica | Base MiniCPM5-15B-A2.5B | URRA Top-12 |
|---|---|---|
| Suite de razonamiento (112 items) | 67,86 % | 71,43 % (+3,57 pts) |
| ARC-E | no disponible | 92 % |
| ARC-C | no disponible | 88 % |
| WinoGrande | no disponible | 76 % |
| Matematicas/logica | no disponible | 66,67 % |
| Passkey T=1024 | no disponible | 100,0 % |
| Cache KV global a 512k | 14,34 GB | 7,17 GB (-50 %) |

No se han publicado resultados de benchmarks independientes (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos anteriores proceden unicamente del autor y no han sido verificados por terceros.

## Requisitos de hardware

- VRAM estimada: ~16,0 GB para Q8_0 y ~9,5 GB para Q4_K_M solo de pesos; anadir overhead de cache KV segun contexto (la cache global reportada es de 7,17 GB a 512k con la configuracion URRA).
- GPU recomendadas: A100 40/80 GB o H100 para contextos muy largos y Q8_0; RTX 4090 (24 GB) para Q8_0 con contexto moderado; RTX 3090/4080 (16-24 GB) para Q4_K_M.
- Cabe en GPU consumer: si, en Q4_K_M en tarjetas de 12-16 GB o superiores, y en Q8_0 en tarjetas de 24 GB.
- Opciones de despliegue: llama.cpp (b12847 o superior), `llama-server` con `-ngl 99 -fa on --jinja`; compatible con endpoints estilo OpenAI. Otras opciones (vLLM, TGI, Ollama) no estan confirmadas para este GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-URRA-GGUF | 15B totales / ~2,5B activos | hasta 512k (referenciado) | Apache 2.0 | GGUF | Variante optimizada, sin validacion externa |
| MiniCPM5-15B-A2.5B (base) | 15B totales / ~2,5B activos | no disponible | no disponible | safetensors (presumible) | Referencia de la que deriva esta version |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

## Limitaciones y advertencias

- Modelo sin descargas ni likes y sin validacion independiente: las cifras de mejora proceden exclusivamente del autor.
- La cuantizacion Q4_K_M aparece marcada como "if present", por lo que su disponibilidad real en el repositorio no esta garantizada.
- Idiomas soportados no documentados; el rendimiento multilingue es desconocido.
- Riesgo de alucinacion inherente a los modelos generativos; no hay evaluacion de fidelidad factual.
- La ventana de 512k se menciona en el contexto de la medicion de cache KV, no como contexto maximo nativo confirmado.
- Las modificaciones estructurales (bucle de capas, compresion de expertos) pueden introducir comportamientos no documentados fuera de la suite de evaluacion del autor.
- Licencia Apache 2.0 permite uso comercial, pero al tratarse de una modificacion de un modelo base conviene verificar las condiciones del modelo original MiniCPM5-15B-A2.5B.
- No hay informacion sobre sesgos, datos de entrenamiento ni procesos de alineacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/gatilin/MiniCPM5-15B-A2.5B-URRA-GGUF
- Modelo base URRA: https://huggingface.co/gatilin/MiniCPM5-15B-A2.5B-URRA
- llama.cpp (runtime recomendado, b12847+): no disponible en la informacion proporcionada
- Paper, blog o demo adicionales: no disponibles
