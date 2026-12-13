# minus40ju/Qwen4-35B-A3B-Heretic-v3-GB10-256K-Recipe

## Resumen

Qwen4-35B-A3B-Heretic-v3-GB10-256K-Recipe es un kit de despliegue e inferencia publicado por el usuario independiente minus40ju, no un modelo de pesos. Empaqueta un lanzador de llama.cpp, un benchmark sintético, sumas de comprobación y registros de ejecución pensados para servir el modelo Qwen4-35B-A3B en su variante Heretic v3 (una versión sin censura publicada por OS-Software) sobre hardware NVIDIA GB10, concretamente una ASUS Ascent GX10 con Ubuntu 24.04.5 ARM64.

El problema que aborda es la optimización del procesamiento de prompts largos en un equipo compacto. Según las mediciones del autor, ajustar los parámetros de servicio de llama.cpp redujo el tiempo medio para leer 104.191 tokens de entrada y redactar un informe de incidente de 80,80 a 61,85 segundos, manteniendo la generación en torno a 50-51 tokens por segundo. La mejora se concentra en el prefill, no en la decodificación.

El modelo subyacente es Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) de 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos, con una ventana de contexto de 262.144 tokens. Este repositorio no contiene pesos ni binarios: solo la receta de servicio y los artefactos de medición. Es relevante para quienes despliegan modelos grandes en estaciones de trabajo ARM con GPU GB10 y necesitan exprimir el throughput de prefill sin sacrificar contexto largo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), según el modelo base Qwen4-35B-A3B; el repositorio en sí es un kit de servicio, no un modelo |
| Parámetros totales | 35.000 millones (modelo base referenciado) |
| Parámetros activos | aproximadamente 3.000 millones (modelo base referenciado) |
| Longitud de contexto | 262.144 tokens por slot (configuración de servicio) |
| Tipos de cuantización | UD-Q8_K_XL (GGUF) para los pesos de destino; el kit no incluye pesos |
| Idiomas soportados | inglés (según la model card) |
| Licencia | no disponible |
| Formato de pesos | GGUF (los pesos se descargan por separado); el kit contiene scripts, CSV, JSON y sumas SHA-256 |

## Arquitectura y entrenamiento

El repositorio no entrena ni publica pesos: es una receta de inferencia. El modelo servido es Qwen4-35B-A3B en su variante Heretic v3 de OS-Software, un GGUF cuantizado en UD-Q8_K_XL distribuido en dos fragmentos más un proyector de visión, con un total de 63,19 GB. La arquitectura subyacente es un transformer MoE con 35.000 millones de parámetros totales y unos 3.000 millones activos por token, lo que permite contexto de 262.144 tokens con un coste de cómputo por token relativamente bajo.

La innovación técnica del kit está en la configuración de llama.cpp: se activa CUDA con Flash Attention, un solo slot, offload completo de capas a GPU (`-ngl 99`), batch lógico y microbatch físico de 4.096, y decodificación especulativa con borrador MTP nativo (`--spec-type draft-mtp --spec-draft-n-max 3`). El autor probó primero un perfil base (batch 2.048, microbatch 512, borrador MTP de 2) y luego el perfil ajustado. No se documentan datos de entrenamiento, composición del dataset ni etapas de RLHF o DPO en la información disponible.

## Capacidades

- Generación de texto y razonamiento sobre entradas de hasta 262.144 tokens, orientada a tareas de lectura y síntesis de documentos largos.
- Reconstrucción de hechos a partir de telemetría y registros: el benchmark simula un fallo de firma de modelo enterrado en telemetría de workers y exige identificar el artefacto autorizado, el nodo afectado, sus recuentos de peticiones y el estado de recuperación.
- Redacción de informes estructurados (incident brief) a partir de datos dispersos.
- Procesamiento de visión, ya que la receta incluye un proyector de visión entre los tres ficheros descargados.
- Decodificación especulativa con borrador MTP nativo para acelerar la generación.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: solo se declara inglés.
- Modo de razonamiento extendido (etiquetas think): el benchmark se ejecutó con thinking desactivado, pero no se detalla el comportamiento del modo thinking.

## Casos de uso

- Análisis de incidentes en producción: el modelo recibe telemetría de workers, identifica el artefacto autorizado, el nodo afectado y el estado de recuperación, y redacta un informe de incidente. La ventana de 262.144 tokens permite incluir logs extensos sin truncar.
- Procesamiento de documentos largos en estación de trabajo: contratos, expedientes o transcripciones de más de 100.000 tokens que deben resumirse o consultarse; el perfil ajustado reduce el tiempo de prefill de 80,80 a 61,85 segundos en esa longitud.
- Servicio de inferencia local en ASUS Ascent GX10 o DGX Spark: el kit incluye `serve.sh` con perfiles base y ajustado, útil para equipos que quieren un punto de partida reproducible en ARM64 con CUDA 13.5.
- Evaluación de configuraciones de llama.cpp: el benchmark sintético y `measurements.csv` permiten comparar throughput de prefill y decodificación entre perfiles sin depender de datos de terceros.
- Procesamiento por lotes de prompts largos: con un throughput de prefill de 2.085 tokens/s agregados, es adecuado para tareas donde el coste dominante es la lectura de entrada y no la generación.
- Despliegue privado en bucle local: el lanzador se enlaza solo a loopback y usa una clave generada con OpenSSL, lo que encaja en entornos de investigación con requisitos de confidencialidad.
- Prototipado con visión: al incluir el proyector de visión, permite experimentar con entradas multimodales sobre el mismo motor llama.cpp.

## Benchmarks y rendimiento

El autor publica mediciones propias sobre hardware GB10 con prompts sintéticos. La tabla siguiente recoge los resultados emparejados por longitud de entrada:

| Tokens de entrada | Pares emparejados | Media baseline | Media ajustada |
|---|---:|---:|---:|
| 26.941 | 2 | 26,35 s | 22,49 s |
| 52.694 | 2 | 45,02 s | 35,36 s |
| 104.191 | 2 | 80,80 s | 61,85 s |

Configuración y throughput agregado:

| Métrica | Baseline | Ajustado |
|---|---:|---:|
| Contexto por slot | 262.144 | 262.144 |
| Batch lógico | 2.048 | 4.096 |
| Microbatch físico | 512 | 4.096 |
| Límite de borrador MTP nativo | 2 | 3 |
| Throughput de prompt | 1.508 tok/s | 2.085 tok/s |
| Throughput de generación | 51,1 tok/s | 50,6 tok/s |

En los seis prompts, la suma de tiempos de pared del cliente bajó de 304,35 a 239,39 segundos, y el tiempo hasta el primer contenido visible pasó de 245,58 a 178,11 segundos en suma. Todos los prompts terminaron antes con el perfil ajustado. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El propio autor advierte que es un estudio pequeño sobre datos sintéticos con selección sobre las mismas tareas.

## Requisitos de hardware

- GPU: NVIDIA GB10 integrada en ASUS Ascent GX10; el autor indica que los propietarios de DGX Spark pueden usar los mismos ajustes como punto de partida, sin mediciones propias.
- Memoria: los dos fragmentos UD-Q8_K_XL más el proyector de visión suman 63,19 GB, por lo que se necesita un equipo con al menos esa capacidad disponible para pesos, más margen para el contexto de 262.144 tokens.
- Sistema operativo: Ubuntu 24.04.5 ARM64 con driver 580.196.07 y CUDA 13.5 ARM64.
- Motor: llama.cpp build b13171, binario `llama-b13171-bin-ubuntu-cuda-13.5-arm64.tar.gz` con SHA-256 `8d541a7fdb7d6fc4eda2a460a8b0caadf6739deabe4e6e7b949bdb6127404932`.
- No cabe en GPU de consumo convencional: la cuantización Q8_K_XL de 63,19 GB excede la VRAM de tarjetas como RTX 4090. No se documentan opciones para GPU de consumo.
- Despliegue: llama.cpp con CUDA y Flash Attention; un solo proceso de inferencia a la vez en un GB10 en reposo.
- Latencia y throughput: prefill agregado de 2.085 tokens/s y generación de 50,6 tokens/s con el perfil ajustado; 61,85 segundos para leer 104.191 tokens y redactar el informe en el benchmark del autor.
- Cliente: Python 3.10 o superior con la librería `requests`; el cliente medido se ejecutó en un PC Windows separado a través de un router autenticado.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estándar ni de comparaciones publicadas con modelos alternativos en la información proporcionada. La comparación disponible es interna, entre el perfil base y el perfil ajustado de la propia receta:

| Aspecto | Perfil base | Perfil ajustado |
|---|---|---|
| Contexto por slot | 262.144 | 262.144 |
| Batch lógico / microbatch | 2.048 / 512 | 4.096 / 4.096 |
| Borrador MTP | 2 | 3 |
| Prefill (tok/s) | 1.508 | 2.085 |
| Generación (tok/s) | 51,1 | 50,6 |
| Tiempo a 104.191 tokens | 80,80 s | 61,85 s |

Como alternativas de la misma categoría (kits de servicio para modelos MoE de ~35B en hardware compacto) no se identifican en la información disponible.

## Limitaciones y advertencias

- El repositorio no contiene pesos, adaptadores ni binarios de inferencia; hay que descargar los GGUF de forma separada desde OS-Software y verificar las sumas SHA-256.
- La licencia no está disponible en la información proporcionada; el autor remite a las directrices de uso de investigación del publicador original, lo que condiciona el uso comercial.
- Solo se declara soporte de inglés.
- El benchmark es un estudio pequeño: seis prompts sintéticos, dos pares emparejados por longitud, selección sobre las mismas tareas y sin mediciones de referencia externas. Los resultados no son extrapolables a otras cargas.
- El autor no midió en DGX Spark; los ajustes se ofrecen solo como punto de partida para ese hardware.
- El modelo servido es una variante "Heretic" sin censura, con los riesgos de contenido y de cumplimiento que ello implica en producción.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; el benchmark usó temperatura cero, thinking desactivado y un límite de 650 tokens de respuesta.
- El lanzador se enlaza solo a loopback y requiere una clave privada; hay que ejecutar un único proceso de inferencia en un GB10 en reposo para reproducir las mediciones.
- El cliente medido se ejecutó en un PC Windows separado; la sobrecarga del cliente puede variar y el cliente portátil se conecta a localhost.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/minus40ju/Qwen4-35B-A3B-Heretic-v3-GB10-256K-Recipe
- Descarga de la receta (ZIP): https://huggingface.co/minus40ju/Qwen4-35B-A3B-Heretic-v3-GB10-256K-Recipe/resolve/main/Heretic-v3-GB10-recipe.zip?download=true
- Pesos originales Q8 (OS-Software): https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3-GGUF
- Mediciones (CSV): https://huggingface.co/minus40ju/Qwen4-35B-A3B-Heretic-v3-GB10-256K-Recipe/blob/main/measurements.csv
- Resultados en bruto (JSON): https://huggingface.co/minus40ju/Qwen4-35B-A3B-Heretic-v3-GB10-256K-Recipe/resolve/main/receipts.json
- Release fijada de Heretic v3: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3-GGUF/tree/a31d2884817f3a887bf3df014d9ac4106a287b18
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp build b13171: https://github.com/ggml-org/llama.cpp/releases/tag/b13171
