# Kawlyn/qwen3.5-9b-vision-q4_k_m-loom

## Resumen
`Kawlyn/qwen3.5-9b-vision-q4_k_m-loom` es una cuantizacion GGUF en formato Q4_K_M del modelo multimodal Qwen3.5-9B de Qwen, empaquetada como bundle para HRX Loom v0.3.0, un runtime orientado a GPU AMD de consumo (RDNA4 y RDNA3). La ficha la publica el usuario Kawlyn y se distribuye con licencia Apache-2.0, con 470 descargas y un unico like en el Hub.

El paquete incluye el modelo de lenguaje cuantizado junto con el proyector de vision en F16 (`mmproj-F16.gguf`) y presets de despliegue especificos para hardware AMD: `chat` (16K de contexto, 4 filas), `chat-8gb` (8K, 1 fila), `chat-12g` y `chat-igpu`. El autor reporta validacion de vision 6/6 en cuatro dispositivos AMD (RX 9060 XT 8 GB, RX 9070 XT 16 GB, Radeon 780M iGPU y Legion Go Z1E) y rendimiento de 55,6 tok/s en decodificacion y 3.143 tok/s de prefill a 1K en la RX 9060 XT.

Es relevante porque ofrece una ruta de ejecucion verificada y optimizada para inferencia multimodal local en GPU AMD consumer, un nicho donde el soporte de los stacks habituales (llama.cpp, vLLM) es mas limitado que en NVIDIA. La arquitectura subyacente es un hibrido Gated DeltaNet con 8.953.803.264 parametros en pesos completos (aproximadamente 9B).

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | transformer hibrido con Gated DeltaNet, multimodal con proyector de vision F16 |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible |
| Longitud de contexto | 16K en preset `chat`, 8K en `chat-8gb` |
| Tipos de cuantizacion | GGUF Q4_K_M (con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (modelo de lenguaje Q4_K_M + `mmproj-F16.gguf`) |

## Arquitectura y entrenamiento
El modelo base es Qwen/Qwen3.5-9B, descrito por el autor del bundle como un hibrido Gated DeltaNet, una familia que combina mecanismos de atencion con capas de estado lineal recurrente (tipo DeltaNet con compuertas) para reducir el coste de prefill y memoria en secuencias largas. El componente de vision es un proyector F16 separado (`mmproj-F16.gguf`), siguiendo el patron de llama.cpp para modelos multimodales con codificador de vision acoplado.

No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o similar. Tampoco se detallan innovaciones tecnicas del entrenamiento. El paquete de cuantizacion Q4_K_M se genero con imatrix y reporta ser el gemelo sin drafter del bundle `Kawlyn/qwen3.5-9b-vision-dflash-q4_k_m-loom`, con salidas identicas en decodificacion voraz (greedy-identical).

## Capacidades
- Generacion de texto conversacional y multimodal (imagen + texto).
- Procesamiento de imagenes: el autor reporta validacion 6/6 en categorias shapes, chart, text, photo, tall y wide, con coincidencia de tokens de prompt y respuestas exactas en tokens frente a llama.cpp con `--mmproj`.
- Razonamiento de varios pasos y comprension de contexto largo (hasta 16K en preset `chat`).
- Generacion de codigo: se reporta 55,6 tok/s en una prueba de codigo en RX 9060 XT.
- Tool calling y salida JSON: 8/8 en la evaluacion JSON/Tools del autor.
- Seguimiento de instrucciones: 10/10 en IFEval, con 0 fugas de etiquetas think segun el autor.
- Recuperacion ante distractores en contexto largo: 3/3 en Needle in a Haystack (NIAH).
- Capacidades multilingues: no detalladas en la informacion disponible.

## Casos de uso
- Agentes de codigo locales: el modelo soporta tool calling (8/8 en la evaluacion del autor) y 55,6 tok/s en RX 9060 XT, lo suficiente para ciclos de edicion y ejecucion en un flujo agente local sin depender de la nube.
- Analisis de imagenes en local: el bundle incluye `mmproj-F16.gguf` y validacion 6/6 en shapes, charts, texto en imagen, fotos e imagenes estrechas o anchas, adecuado para extraer datos de graficos o capturas de pantalla.
- Asistente de documentacion multimodal: con hasta 16K de contexto y NIAH 3/3, puede responder preguntas sobre documentos e imagenes combinadas que quepan en el preset `chat`.
- Despliegue en portatil o mini-PC con GPU integrada: el preset `chat-igpu` cubre Radeon 780M iGPU, y la validacion 6/6 se hizo en un Legion Go Z1E, permitiendo uso offline en equipos de bajo consumo.
- Razonamiento y generacion de texto con seguimiento estricto de instrucciones: 10/10 en IFEval con 0 fugas de etiquetas think, util en pipelines donde las etiquetas de razonamiento no deben filtrarse a la salida.
- Procesamiento por lotes en GPU AMD de consumo: 3.143 tok/s de prefill a 1K en RX 9060 XT permite indexar o resumir conjuntos de documentos medianos localmente.
- Integracion con Lemonade Server: el paquete se instala con `lemonade pull` y expone pesos GGUF endpoint-compatible, encajando en servidores de desarrollo local para prototipado rapido.
- Pruebas de calidad de cuantizacion: al ser el gemelo sin drafter de `qwen3.5-9b-vision-dflash-q4_k_m-loom` con salidas greedy-identicas, sirve como referencia para validar el efecto de un especulador.

## Benchmarks y rendimiento
El autor no publica benchmarks estandar (MMLU, HumanEval, GSM8K). Los datos reportados son mediciones propias de rendimiento y evaluaciones internas:

| Metrica | RX 9060 XT 8 GB (RDNA4) | RX 9070 XT 16 GB (RDNA3/RDNA4 segun autor) |
|---|---|---|
| Decodificacion (codigo) | 55,6 tok/s | 97,3 tok/s (decodificacion) |
| Prefill a 1K | 3.143 tok/s | no disponible |
| TTFT de imagen (shapes / chart / photo) | no disponible | 124 / 146 / 312 ms |
| Usabilidad (autor) | 18/18 (8/8 JSON/Tools, 10/10 IFEval, 0 think leaks) | no disponible |
| NIAH | 3/3 | no disponible |
| Vision 6/6 (shapes/chart/text/photo/tall/wide) | validado | validado |

El autor indica que el prefill de imagen es aproximadamente 2x mas rapido que llama.cpp con ROCm en RX 9070 XT. No hay comparacion contra modelos de referencia publicos.

## Requisitos de hardware
- VRAM estimada: el repositorio ocupa 6,6 GB en total y el paquete Q4_K_M se cita como 6,20 GB; con proyector de vision F16 incluido se requiere un dispositivo de 8 GB como minimo operativo.
- GPU recomendadas: AMD Radeon RX 9060 XT 8 GB (gfx1200) como entrada; RX 9070 XT 16 GB para mejor rendimiento; Radeon 780M iGPU y Legion Go Z1E mediante presets dedicados.
- GPU NVIDIA: no se documenta soporte; el bundle es especifico de AMD (rdna4/rdna3) mediante HRX Loom.
- Opciones de despliegue: Lemonade Server (`lemonade pull`), runtime HRX Loom v0.3.0; compatibilidad con llama.cpp verificada para vision mediante `--mmproj`, si bien las metricas de rendimiento son con Loom.
- Latencia y throughput: 55,6 tok/s de codigo y 3.143 tok/s de prefill a 1K en RX 9060 XT; 97,3 tok/s de decodificacion y TTFT de imagen de 124-312 ms en RX 9070 XT.
- No se proporcionan requisitos para vLLM, TGI ni Ollama.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Kawlyn/qwen3.5-9b-vision-q4_k_m-loom` | ~9B (8.953.803.264) | 16K (preset chat) | 55,6-97,3 tok/s dec.; 18/18 usabilidad (autor) | Apache-2.0 | GGUF en Hub, runtime HRX Loom |
| `Kawlyn/qwen3.5-9b-vision-dflash-q4_k_m-loom` | ~9B | no disponible | salidas greedy-identicas con la variante sin drafter | Apache-2.0 | GGUF en Hub, runtime HRX Loom |
| `Qwen/Qwen3.5-9B` (base) | 8.953.803.264 | no disponible | no disponible | Apache-2.0 | pesos originales en Hub |

No se dispone de datos sobre otros modelos multimodales de 9B en el Hub para comparar parametros, contexto y rendimiento.

## Limitaciones y advertencias
- Solo se documenta soporte para GPU AMD (RDNA3/RDNA4) a traves de HRX Loom; no hay datos de rendimiento ni compatibilidad en NVIDIA.
- La cuantizacion Q4_K_M introduce perdida de precision; el autor no publica evaluaciones formales de degradacion frente al modelo base.
- Los datos de usabilidad (18/18) y NIAH (3/3) son mediciones propias del autor, no benchmarks independientes.
- Idiomas soportados no detallados: el comportamiento multilingue no esta verificado.
- El contexto maximo practico es 16K en el preset `chat` y 8K en `chat-8gb`; no se especifica la longitud de contexto nativa del modelo base.
- Riesgo de alucinacion no cuantificado; no se han publicado tasas de error en tareas abiertas.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen/Qwen3.5-9B.
- No se conocen restricciones adicionales del bundle, pero el proyecto HRX Loom v0.3.0 es joven (el repo se creo el 28 de diciembre de 2026).
- Los enlaces a metricas en vivo (`lemoncream.paniclab.org`) no estan verificados en esta ficha.

## Enlaces
- Hugging Face: https://huggingface.co/Kawlyn/qwen3.5-9b-vision-q4_k_m-loom
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante con drafter: https://huggingface.co/Kawlyn/qwen3.5-9b-vision-dflash-q4_k_m-loom
- Benchmarks e informe interactivo: https://lemoncream.paniclab.org/
