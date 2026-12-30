# millrace-ai/qwenpu-bonsai-4b-stock-prism

## Resumen

`millrace-ai/qwenpu-bonsai-4b-stock-prism` es un checkpoint de investigación publicado por Millrace AI (proyecto independiente de Tim Osterhus) que integra el circuito RISC-V y vectorial de QwenPU dentro del bloque de predicción multi-token (MTP) de un modelo Bonsai 2 4B empaquetado en GGUF. El resultado es un único archivo GGUF de 4,03 GB (4.031.384.384 bytes) que contiene tanto el modelo de lenguaje como un procesador ejecutable, de modo que el modelo puede ejecutar código real sobre una CPU virtual alojada en su propio archivo de pesos.

La relevancia practica es la reduccion de requisitos de memoria: la demo original de QwenPU necesitaba 40 GB de VRAM para cargar modelo y procesador juntos, mientras que este checkpoint se ha verificado en una GeForce GTX 1080 de 8 GiB con Prism b12128 para Windows CUDA 12.4. El host de lenguaje conserva el estado oculto nativo de 2.560 dimensiones y los 426 tensores PQ2_0 originales; el circuito ocupa 36.352 filas feed-forward y los tensores empaquetados que requieren la forma ampliada se rellenan con padding neutro.

El checkpoint se apoya en `prism-ml/Ternary-Bonsai-2-4B-gguf` como modelo base, declara una longitud de contexto de 262.144 tokens en la cabecera GGUF y se distribuye bajo licencia Apache 2.0. Es un artefacto experimental orientado a reproducibilidad y auditoria, no un modelo listo para produccion generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer GGUF con arquitectura `qwen35`; 32 bloques de lenguaje + 1 bloque MTP con circuito QwenPU (RISC-V + vectorial) |
| Parametros totales | 11.840.714.242 elementos de tensor contados por el Hub (444 tensores, incluye padding y circuito compilado); el host de lenguaje tiene 4.205.751.296 elementos |
| Parametros activos | No disponible |
| Longitud de contexto | 262.144 tokens (declarados en la cabecera del GGUF) |
| Tipos de cuantizacion | PQ2_0 (formato empaquetado del modelo base); no se documentan otras variantes |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo unico `Bonsai-2-4B-PQ2_0-QwenPU-Stock-Prism.gguf`, 4.031.384.384 bytes) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de la familia `qwen35` con 32 bloques de lenguaje, ancho oculto de 2.560 y 36.352 filas feed-forward por bloque. Sobre esa base se anade un bloque MTP (multi-token prediction) que aloja el circuito RISC-V y vectorial de QwenPU, con la misma forma ampliada. El GGUF combina ambos elementos: conserva los 426 tensores PQ2_0 del modelo de lenguaje original y aplica padding neutro a los tensores empaquetados que necesitan la forma mayor, de modo que los bytes originales permanecen intactos. El recuento del Hub (11.840.714.242 elementos) incluye ese padding y el circuito compilado, por lo que no equivale al numero de parametros del modelo de lenguaje.

No se documenta en la informacion disponible el proceso de entrenamiento del modelo base: no hay datos sobre numero de tokens, composicion del dataset ni uso de RLHF o DPO. La innovacion tecnica del checkpoint es la integracion del procesador invitado en el propio archivo de pesos: un lanzador de Windows carga el ELF, realimenta las acciones seleccionadas por el circuito y aplica las peticiones de cache mediante las API estandar de Prism. El invitado se ejecuta en un contexto separado dentro del checkpoint cargado y una referencia de CPU fijada de forma independiente verifica la ejecucion offline. En la verificacion publicada, el checkpoint ejecuto un invitado `stories260K` de tres tokens hasta su parada limpia, imprimiendo `Once upon a` seguido de un salto de linea; el verificador contrasto 37.080 registros arquitectonicos, 55.375 escrituras ordenadas del invitado y 726 operaciones VMAT, con coincidencia de posicion de texto, cache KV, estado recurrente y logits respecto al Bonsai 2 4B original.

## Capacidades

- Generacion de texto autoregresiva con el modelo base Bonsai 2 4B y prediccion multi-token en el bloque MTP.
- Ejecucion de codigo RISC-V y operaciones vectoriales dentro del checkpoint (circuito QwenPU), con invitados como `stories260K`.
- Realimentacion de acciones del circuito y gestion de peticiones de cache a traves de las API de Prism (seleccion de acciones y aplicacion de peticiones de cache por el lanzador).
- Verificacion reproducible offline mediante referencia de CPU fijada.
- Ventana de contexto amplia: 262.144 tokens declarados en la cabecera GGUF.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`) y uso conversacional segun metadatos del Hub.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento extendido (etiquetas think) en la informacion disponible.

## Casos de uso

- Investigacion en ejecucion de codigo dentro de modelos: replicar la demo `stories260K` y auditar la traza arquitectonica (37.080 registros, 55.375 escrituras) frente al modelo base para validar que el circuito embebido no altera el estado del host.
- Reproduccion de resultados academicos: seguir las instrucciones de Windows (Prism b12128, CUDA 12.4, Python 3.11, NumPy, ijson, QwenPU fijado en el commit `6e2767a`) para regenerar los hashes de estado y las capturas del verificador.
- Evaluacion de memoria en GPU de gama de entrada: medir consumo real en una GTX 1080 de 8 GiB, donde la captura completa registro un pico de 4,73 GiB de VRAM dedicada al proceso y 4,46 GiB de RAM.
- Pruebas de portabilidad de artefactos GGUF: comparar el comportamiento de un GGUF con padding neutro frente al modelo base sin modificar los tensores PQ2_0 originales.
- Prototipado de arquitecturas hibridas modelo-procesador: usar el bloque MTP ampliado (36.352 filas) como plantilla para incorporar otros circuitos compilados en el mismo archivo de pesos.
- Docencia y divulgacion tecnica: el ejemplo de tres tokens con parada limpia constituye una demostracion reproducible y de coste reducido de ejecucion invitada asistida por un modelo de lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos medidos publicados son de ejecucion y memoria, no de calidad del modelo:

| Metrica | Valor |
|---|---|
| Duracion de la captura del invitado | 8 h 49 min en GTX 1080 (8 GiB) |
| Pico de VRAM dedicada al proceso | 4,73 GiB |
| Memoria GPU compartida del proceso | 84 MiB |
| Pico de VRAM a nivel de dispositivo | 6,84 GiB |
| Working set de RAM del proceso | 4,46 GiB |
| Registros arquitectonicos verificados | 37.080 |
| Escrituras ordenadas del invitado | 55.375 |
| Operaciones VMAT | 726 |

## Requisitos de hardware

- VRAM estimada: se ha verificado con un archivo GGUF de 4,03 GB y un pico de 4,73 GiB de VRAM dedicada al proceso en una GeForce GTX 1080 de 8 GiB.
- GPU recomendadas: GeForce GTX 1080 (8 GiB) como configuracion de referencia verificada; cualquier GPU NVIDIA con al menos 8 GB y drivers compatibles con CUDA 12.4; el modelo original con procesador completo requeria 40 GB y la demo solo de procesador cabia en 24 GB.
- Cabe en GPU de consumo: si, en una GTX 1080 de 8 GiB; no se han probado otras consumer GPU en la informacion disponible.
- Opciones de despliegue: build Prism de llama.cpp `prism-b12128-d7b2896` para Windows x64 CUDA 12.4 (archivos `llama-prism-b12128-d7b2896-bin-win-cuda-12.4-x64.zip` y `cudart-llama-bin-win-cuda-12.4-x64.zip`), mas Microsoft Visual C++ x64 Redistributable, `hf` CLI, Git y Python 3.11 x64 con NumPy 2.4.6 e ijson 3.4.0.post0. Las etiquetas mencionan `risc-v`, `qwenpu`, `cuda` y `windows`; no se documenta soporte de llama.cpp estandar, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponible. La unica medicion temporal es la duracion total de la captura (8 h 49 min), que corresponde a un proceso de verificacion, no a inferencia interactiva.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `millrace-ai/qwenpu-bonsai-4b-stock-prism` | 4.205.751.296 elementos en el host de lenguaje; 11.840.714.242 elementos de tensor en el GGUF | 262.144 tokens | Apache 2.0 | Hugging Face, 1.456 descargas, 0 likes | GGUF con circuito QwenPU embebido; verificado en GTX 1080 |
| `prism-ml/Ternary-Bonsai-2-4B-gguf` (base) | 4.205.751.296 elementos de tensor (444 tensores) | No disponible | No disponible | Hugging Face | Modelo base sin circuito; arquitectura `qwen35`, formato PQ2_0 |
| Modelo QwenPU original | No disponible | No disponible | No disponible | GitHub `divagr18/QwenPU` | Requiere 40 GB de VRAM para modelo y procesador juntos; demo de solo procesador en 24 GB |

La informacion disponible no permite comparar con otros modelos de 4B de proposito general, ya que no hay datos de benchmarks publicados para este checkpoint.

## Limitaciones y advertencias

- Es un checkpoint de investigacion: su proposito es reproducir y auditar un experimento, no servir como modelo generalista de produccion.
- El numero publicado de parametros del GGUF (11,84 mil millones de elementos de tensor) incluye padding neutro y el circuito compilado; no debe interpretarse como un modelo de 11B.
- No hay datos de entrenamiento, composicion del dataset ni proceso de alineacion (RLHF/DPO) del modelo base, por lo que el riesgo de alucinacion y los sesgos no estan caracterizados.
- Los idiomas soportados no estan documentados; no se puede asumir un rendimiento multilingue concreto.
- El flujo de reproduccion verificado es exclusivo de Windows x64 con CUDA 12.4 y el build Prism b12128; no se documentan rutas equivalentes en Linux ni con builds estandar de llama.cpp.
- La ejecucion requiere el entorno de desarrollo completo (Python 3.11, NumPy, ijson, QwenPU fijado en un commit concreto, DLL de Prism y Visual C++ Redistributable).
- La captura completa del invitado tardo 8 h 49 min en la GTX 1080: los tiempos de ejecucion son incompatibles con casos de uso interactivos.
- La licencia Apache 2.0 se declara a nivel de este repositorio; el modelo base (`prism-ml/Ternary-Bonsai-2-4B-gguf`) tiene licencia no disponible en la informacion proporcionada, por lo que conviene verificar sus terminos antes de uso comercial.
- Los datos de rendimiento son de una unica configuracion hardware y deben tratarse como anecdoticos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/millrace-ai/qwenpu-bonsai-4b-stock-prism
- Peso GGUF directo: https://huggingface.co/millrace-ai/qwenpu-bonsai-4b-stock-prism/resolve/main/Bonsai-2-4B-PQ2_0-QwenPU-Stock-Prism.gguf
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-4B-gguf
- GGUF base fijado: https://huggingface.co/prism-ml/Ternary-Bonsai-2-4B-gguf/blob/50ebba61be85e5be07e8083db468ace0fc1bac43/Ternary-Bonsai-2-4B-PQ2_0.gguf
- Preprint v1 y artefactos de reproduccion: https://research.millrace.ai/bonsai-qwenpu/
- Repositorio QwenPU: https://github.com/divagr18/QwenPU (commit fijado: `6e2767aaa59b69ea03300c0a5199d7b36debbe50`)
- Requisitos de hardware originales de QwenPU: https://github.com/divagr18/QwenPU/blob/6e2767aaa59b69ea03300c0a5199d7b36debbe50/README.md
- Releases del build Prism de llama.cpp: https://github.com/PrismML-Eng/llama.cpp/releases/tag/prism-b12128-d7b2896
- Aplicacion Prism para Windows CUDA 12.4: https://github.com/PrismML-Eng/llama.cpp/releases/download/prism-b12128-d7b2896/llama-prism-b12128-d7b2896-bin-win-cuda-12.4-x64.zip
- Runtime CUDA 12.4 para Prism: https://github.com/PrismML-Eng/llama.cpp/releases/download/prism-b12128-d7b2896/cudart-llama-bin-win-cuda-12.4-x64.zip
- Microsoft Visual C++ x64 Redistributable: https://learn.microsoft.com/en-us/cpp/windows/latest-supported-vc-redist
- Web del autor: https://timosterhus.com/
- Evidencia de auditoria citada en la model card: `evidence/checkpoint.json`, `evidence/4b-full-windows.json`, `evidence/4b-full-windows-verification.json` y `evidence/4b-full-windows-portable-replay.json` (rutas relativas al repositorio de Hugging Face)
