# BuilderHelm/Kanso-Koi-1.0

## Resumen

Kanso Koi 1.0 es un modelo de limpieza de dictado para transcripción de voz a texto, desarrollado por BuilderHelm como parte de la aplicación ZenVoice para macOS. Se trata de un ajuste LoRA de rango 32 sobre el modelo base Qwen3-1.7B en cuantización 4-bit de la comunidad MLX (`mlx-community/Qwen3-1.7B-4bit`), empaquetado como base de 968 MB más un adaptador bf16 de 70 MB que debe aplicarse en tiempo de carga.

El modelo resuelve un problema concreto: tomar la salida cruda de un motor de reconocimiento automático del habla (ASR) y restaurar puntuación, mayúsculas, eliminación de muletillas y reinicios falsos, normalización inversa de texto (números, importes, fechas, horas, porcentajes, correos, URLs y teléfonos) y reparación gramatical que preserva el significado. Está diseñado para ejecutarse íntegramente en dispositivo mediante MLX en Apple Silicon.

Su relevancia actual radica en que demuestra que un adaptador LoRA pequeño sobre un modelo de 1.7B cuantizado a 4-bit puede superar a variantes más grandes (incluido el tier de 4B de la misma familia) en métricas de limpieza de dictado, con un paquete de 1,05 GB y un pico de memoria de 1,19 GB, lo que lo hace viable en portátiles con Apple Silicon sin conexión a red.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-1.7B base) con adaptador LoRA |
| Parametros totales | No disponible (el recuento no está verificado; no inferir tamaño de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base en 4-bit (MLX); adaptador LoRA en bf16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX); adaptador LoRA en `adapters/` |

## Arquitectura y entrenamiento

El modelo parte de `mlx-community/Qwen3-1.7B-4bit`, un transformer Qwen3 de 1.7B parámetros cuantizado a 4-bit para el framework MLX de Apple. Sobre esa base se entrena un adaptador LoRA con rango 32, alpha 64 y escala 2.0, con decaimiento coseno de 1e-4 a 1e-6 sin warmup, dropout de 0.05 y 3.500 iteraciones sobre un corpus de 90.000 pares procedente de 10 fuentes.

El corpus de entrenamiento incluye pares de limpieza de dictado y pares de ASR real, muletillas en mitad de frase de DisfluencySpeech, entonación interrogativa de Hansard y datos de la fuente "earnin" (el texto de la model card se corta en ese punto, por lo que no se dispone de la lista completa de las 10 fuentes).

Una innovación operativa destacable es el formato de distribución: el adaptador no debe fusionarse con los pesos base. La model card advierte explícitamente de que la fusión daña de forma medible el comportamiento, en particular la normalización inversa de importes monetarios y la eliminación de muletillas. El adaptador se aplica en vivo mediante `LoRAContainer` en mlx-swift-lm o `adapter_path` en mlx-lm. Respecto a la versión anterior (Kanso Koi 0.9, antes ZenPolish v2.2), esta versión Lite usa la base 4-bit limpia sobre la que se entrenó el adaptador, es un 32% más pequeña, decodifica aproximadamente un 40% más rápido y obtiene mejores métricas.

## Capacidades

- Limpieza de dictado: restauración de puntuación y mayúsculas sobre texto ASR crudo.
- Eliminación de muletillas, tanto al inicio como en mitad de frase.
- Eliminación de reinicios falsos (false restarts) en el habla.
- Normalización inversa de texto (ITN): números, importes monetarios, fechas, horas, porcentajes, correos electrónicos, URLs y números de teléfono.
- Reparación gramatical que preserva el significado y las palabras del hablante.
- Adaptación de estilo y mayúsculas al contexto de aplicación cuando se proporciona una línea `app:` en el prompt de sistema.
- Generación de texto conversacional con plantilla de chat de Qwen3 y modo de pensamiento desactivado (`enable_thinking=False`) en el ejemplo de uso.
- Ejecución completamente en dispositivo mediante MLX en Apple Silicon.
- No se documentan capacidades de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Dictado en aplicaciones de escritorio para macOS: el modelo se integra en el pipeline de ZenVoice para transformar la salida cruda del ASR en texto limpio antes de insertarlo en el campo activo, con un tiempo medio de 0,23 s por dictado en el runtime de la aplicación.
- Normalización de importes y fechas en notas de voz: la normalización inversa convierte "dos mil quinientos dólares con cincuenta" en "$2,500.50", adecuado para registrar gastos o recordatorios por voz sin edición manual.
- Transcripción de reuniones y entrevistas: la eliminación de muletillas y reinicios falsos reduce el trabajo de posprocesado de transcripciones largas, manteniendo la formulación original del hablante.
- Accesibilidad y entrada por voz sin conexión: al ejecutarse íntegramente en dispositivo con un pico de memoria de 1,19 GB, es adecuado para usuarios que necesitan dictado en portátiles Apple Silicon sin enviar audio a la nube.
- Limpieza de correos y URLs dictados: la ITN restaura direcciones de correo y enlaces pronunciados por voz, un caso frecuente en asistentes de voz donde el ASR crudo produce texto no utilizable.
- Formateo contextual según la aplicación activa: mediante la línea `app:` del prompt de sistema, el modelo ajusta mayúsculas y tono al contexto (por ejemplo, un cliente de correo frente a un editor de notas).
- Evaluación de pipelines ASR: el modelo sirve como etapa de posprocesado comparable en suites de evaluación controladas contra fugas de datos, como la suite de 500 dictados y la de 234 filas publicadas por el autor.

## Benchmarks y rendimiento

Suite de 500 dictados (`eval_v500`, controlada contra fugas), decodificación greedy, Apple M5, MLX 0.32.2. "Original v2.2" corresponde a Kanso Koi 0.9 en la revisión `53bd03b`:

| Metrica | Lite (Kanso Koi 1.0) | Original v2.2 |
|---|---|---|
| WER | 5,5% | 6,7% |
| Exact match | 65,8% | 53,6% |
| Punct F1 | 0,863 | 0,759 |
| Sentence-start | 94,4% | 91,6% |
| Tamano del paquete | 1,05 GB | 1,55 GB |
| Memoria pico | 1,19 GB | 1,77 GB |
| Velocidad de decodificacion | 73 tok/s | 51 tok/s |

Runtime de la aplicación ZenVoice (mlx-swift-lm, pipeline propio de formateo, `eval_v500`), con el original v2.2 entre paréntesis:

| Metrica | Valor |
|---|---|
| WER de salida del modelo | 4,0% (4,7%) |
| Exact match | 65,4% (43,2%) |
| Tiempo medio por dictado | 0,23 s (0,27 s) |
| Memoria pico | 1,39 GB (1,94 GB) |

Suite de 234 filas controlada contra fugas, tal como se publicó para v2.2:

| Metrica | v2.2 | v3 (4B) | v2.1 | v2 | Stock 1.7B |
|---|---|---|---|---|---|
| WER | 9,9% | 17,2% | 12,6% | 30,5% | 11,0% |
| Exact match | 50,4% | 41,0% | 29,9% | 23,1% | 5,0% |
| Punct F1 | 0,832 | 0,750 | 0,573 | 0,649 | 0,634 |
| Precision de mayusculas | 98,3% | 95,6% | 97,0% | 92,4% | 96,3% |
| Sentence-start | 90,9% | 80,7% | 86,2% | 62,1% | 74,9% |
| Alucinacion | 0,0–7,2% | 10,8% | 7,2% | 23,0% | 0,9% |

Lite con su adaptador bf16 obtiene WER 9,7%, exact match 50,4% y Punct F1 0,831 en las mismas 234 filas.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el paquete ocupa 1,05 GB (base 4-bit de 968 MB más adaptador bf16 de 70 MB); memoria pico medida de 1,19 GB en MLX y 1,39 GB en el runtime de ZenVoice.
- Plataforma: Apple Silicon con MLX (el benchmark se ejecutó en un Apple M5 con MLX 0.32.2). No se documenta soporte para GPU NVIDIA ni para CUDA.
- GPU consumer: cabe en cualquier Mac con Apple Silicon por su huella de memoria inferior a 1,5 GB; no se dispone de datos para GPUs consumer de NVIDIA.
- Despliegue: `mlx-lm` en Python (`load` con `adapter_path`) y `mlx-swift-lm` en aplicaciones nativas (`LoRAContainer`). No se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 73 tok/s en decodificación greedy sobre Apple M5; 0,23 s de media por dictado en el pipeline de la aplicación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER (suite 234) | Exact match | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Kanso Koi 1.0 (Lite) | Base 1.7B + LoRA r32 | No disponible | 9,7% | 50,4% | Apache 2.0 | Hugging Face (MLX) |
| Kanso Koi 0.9 (v2.2) | Base 1.7B 6-bit + LoRA | No disponible | 9,9% | 50,4% | Apache 2.0 | Hugging Face (MLX) |
| Kanso Satori 1.0 (v3, 4B) | Base 4B + LoRA | No disponible | 17,2% | 41,0% | Apache 2.0 | Hugging Face (MLX) |
| Qwen3-1.7B-4bit sin ajuste | 1.7B | No disponible | 11,0% | 5,0% | Apache 2.0 | Hugging Face (MLX) |

La comparativa se limita a la propia familia Kanso y a la base sin ajuste, ya que no se han encontrado en la información disponible modelos de limpieza de dictado de otros autores con métricas comparables.

## Limitaciones y advertencias

- El adaptador no debe fusionarse con los pesos base: la model card indica que la fusión daña de forma medible la normalización inversa de importes monetarios y la eliminación de muletillas.
- Riesgo de alucinación documentado: entre 0,0% y 7,2% en la suite de 234 filas, frente al 0,9% de la base sin ajuste.
- El modelo está especializado en limpieza de dictado; no se documentan capacidades generales de razonamiento, código, matemáticas o tool calling, y su uso fuera de esa tarea no está evaluado.
- Idiomas soportados no disponibles: no se especifica qué idiomas cubre el ajuste ni si funciona fuera del inglés.
- Longitud de contexto no disponible.
- Solo se distribuye en formato MLX para Apple Silicon; no hay pesos GGUF ni safetensors estándar para otros runtimes.
- El corpus de entrenamiento se describe parcialmente (la model card se corta en la lista de fuentes), por lo que no se puede evaluar su composición completa ni posibles sesgos de dominio.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-1.7B tiene su propia licencia Apache 2.0 enlazada en la model card.
- El recuento de parámetros no está verificado y no debe usarse para inferir tamaño de pesos ni requisitos de VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/BuilderHelm/Kanso-Koi-1.0
- Modelo base: https://huggingface.co/mlx-community/Qwen3-1.7B-4bit
- Versión anterior (Kanso Koi 0.9): https://huggingface.co/BuilderHelm/Kanso-Koi-0.9
- Tier de 4B (Kanso Satori 1.0): https://huggingface.co/BuilderHelm/Kanso-Satori-1.0
- Perfil del autor: https://huggingface.co/BuilderHelm
- ZenVoice (homepage): https://getzenvoice.com
- ZenVoice (descarga para Mac): https://getzenvoice.com/download
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-1.7B/blob/main/LICENSE
