# millrace-ai/qwenpu-bonsai-27b-stock-prism

## Resumen

Bonsai-QwenPU 27B on stock Prism es un checkpoint de investigación publicado por millrace-ai, un proyecto independiente de Tim Osterhus, que integra en un único archivo GGUF el modelo de lenguaje Bonsai-27B cuantizado en Q1_0 y el circuito compilado RISC-V y vectorial de QwenPU. El resultado permite ejecutar código real sobre un procesador embebido en el propio fichero del modelo utilizando Prism sin modificaciones y un launcher de investigación, reduciendo el requisito de memoria de GPU de 40 GB (modelo y procesador originales juntos) o 24 GB (demo solo del procesador) a 8 GB.

El checkpoint declara una arquitectura `qwen35` con anchura oculta de 5.120, 21.248 filas de FFN por bloque y una disposición de 64 bloques de lenguaje más un bloque MTP de QwenPU. La longitud de contexto declarada en la cabecera GGUF es de 262.144 tokens. El huésped (guest) se ejecuta a través del grafo de predicción multi-token (MTP) ya existente en Prism, mientras que el launcher carga el programa invitado y retransmite las acciones seleccionadas por el modelo mediante las API de Prism.

Es relevante ahora porque demuestra una vía poco convencional de acoplamiento entre un LLM cuantizado agresivamente (Q1_0) y un procesador simulado dentro del propio peso del modelo, con verificación offline mediante una referencia en CPU. El paquete incluye verificador de referencia, programas invitados, sumas de comprobación y avisos de licencia, y se han publicado dos checkpoints: uno para Prism b9596 (6,920 GB) y otro para Prism b12128 (6,047 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen35` (transformer con bloque MTP de QwenPU); 64 bloques de lenguaje + 1 bloque MTP; anchura oculta 5.120; FFN 21.248 filas por bloque |
| Parametros totales | 32.428.584.450 elementos de tensor en el GGUF combinado (metadatos del Hub); 26.895.998.464 elementos en el GGUF base del modelo de lenguaje |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (declarada en la cabecera GGUF) |
| Tipos de cuantizacion | Q1_0 (modelo de lenguaje empaquetado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería `gguf`) |

Datos adicionales del checkpoint:

| Checkpoint | Elementos de tensor GGUF combinados | Tensores | Tamano de fichero (bytes) |
|---|---:|---:|---:|
| Prism b9596 | 33.697.350.656 | 868 | 6.920.450.208 |
| Prism b12128 | 32.428.584.450 | 869 | 6.047.231.872 |

El Hub cuenta los elementos de todos los tensores GGUF, incluido el relleno a cero y el circuito compilado; el recuento base describe solo el modelo de lenguaje anfitrión. Tamano del repositorio: 13,0 GB.

## Arquitectura y entrenamiento

El modelo anfitrión es Bonsai-27B en cuantización Q1_0, empaquetado junto con el circuito RISC-V y vectorial compilado de QwenPU en un único GGUF. La arquitectura declarada en la cabecera es `qwen35`, con 64 bloques de lenguaje y un bloque adicional de predicción multi-token (MTP) que aloja el circuito de QwenPU. El programa invitado se ejecuta a través del grafo MTP existente en Prism; el launcher carga el programa y retransmite las acciones seleccionadas por el modelo a través de las API de Prism. La verificación se realiza offline con una referencia separada en CPU que compara la traza de ejecución.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. El checkpoint es de investigación y se distribuye con un launcher de Windows, un verificador de referencia, programas invitados (incluido el programa `stories260K` de tres tokens), sumas de comprobación y avisos de licencia. La innovación técnica destacable es el acoplamiento del procesador emulado al grafo MTP del runtime de inferencia sin modificar Prism, lo que permite ejecutar instrucciones RISC-V y vectoriales con un presupuesto de VRAM de 8 GiB.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational` en el Hub) sobre el modelo anfitrión Bonsai-27B.
- Ejecución de programas invitados compilados para RISC-V y operaciones vectoriales a través del bloque MTP de QwenPU.
- Verificación de trazas de ejecución: la referencia en CPU comprueba offline los registros arquitectónicos y las transferencias de control.
- Retransmisión de acciones seleccionadas por el modelo a través de las API de Prism (handoff entre el huésped y el modelo de lenguaje).
- Compatible con endpoints (etiqueta `endpoints_compatible`).
- Soporte de contexto largo declarado: 262.144 tokens en la cabecera GGUF.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación en cómputo acoplado a modelos: reproducir la ejecución del invitado `stories260K` de tres tokens sobre una GPU de 8 GiB y comparar los 37.080 registros arquitectónicos frente a la referencia en CPU.
- Validación de runtimes de inferencia: usar el paquete b9596 o b12128 para comprobar que el grafo MTP de Prism ejecuta correctamente el circuito compilado sin parches.
- Experimentación con cuantización extrema: evaluar el comportamiento de un modelo de 27B en Q1_0 como anfitrión de un procesador emulado, midiendo el impacto de la cuantización en el control de flujo del invitado.
- Reproducibilidad de artefactos de investigación: el paquete incluye sumas de comprobación, manifiestos y resultados de validación en Linux (RTX 3070) y Windows (GTX 1080), lo que permite replicar las ejecuciones registradas.
- Docencia y divulgación sobre arquitecturas híbridas: demostrar cómo un procesador simulado puede residir dentro de los pesos de un LLM y comunicarse mediante un bloque MTP.
- Pruebas de portabilidad entre hosts empaquetados: el mismo invitado se ha validado sobre Bonsai 2 9B, Bonsai 2 4B y Qwen3.5-4B UD-IQ2_M en Windows, útil para estudiar la independencia del huésped respecto al anfitrión.
- Evaluación de la fidelidad de la traza: comparar los registros arquitectónicos del checkpoint b12128 con los del modelo empaquetado original en historiales de texto concretos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los únicos datos de rendimiento publicados corresponden a ejecuciones de validación del invitado:

| Entorno | Resultado verificado |
|---|---|
| Linux, RTX 3070 de 8 GiB (b9596) | Invitado `stories260K` de tres tokens imprimió `Once upon a` y un salto de línea, y se detuvo. Coincidieron los 37.080 retiros arquitectónicos y el handoff a Bonsai. Duración: 18 h 29 min. Pico de VRAM de dispositivo: 7,06 GiB. |
| Windows, GTX 1080 de 8 GiB (b9596) | Prueba de humo sobre descarga limpia: coincidencia de 40 retiros vectoriales y del handoff a Bonsai. El prefijo de la historia coincidió en 1.830 retiros hasta la primera multiplicación de matrices. |
| Windows, GTX 1080 de 8 GiB (b12128) | Invitado de tres tokens completado: imprimió `Once upon a` y un salto de línea, coincidió en los 37.080 retiros arquitectónicos y se detuvo tras 14 h 41 min. Picos muestreados: 7,26 GiB de VRAM de dispositivo y 6,64 GiB de RAM de proceso. |

## Requisitos de hardware

- VRAM de inferencia: el checkpoint b9596 requiere 8 GiB de VRAM de dispositivo en GPU (pico medido de 7,06 GiB en RTX 3070); el checkpoint b12128 tiene un pico medido de 7,26 GiB de VRAM y 6,64 GiB de RAM de proceso en GTX 1080.
- GPU recomendadas: RTX 3070 de 8 GiB (validada en Linux) y GTX 1080 de 8 GiB (validada en Windows) para el checkpoint de investigación. El modelo QwenPU original requería 40 GB de GPU para cargar modelo y procesador juntos, y 24 GB para la demo solo del procesador.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GiB como RTX 3070 y GTX 1080.
- Opciones de despliegue: requiere el runtime oficial Prism de llama.cpp (binarios b9596 y b12128) junto con el launcher de investigación incluido en el paquete. El paquete b9596 distribuye un launcher para Windows. No se documenta compatibilidad con vLLM, Ollama u otras herramientas estándar.
- Latencia y throughput: no hay medidas de tokens por segundo publicadas. Las ejecuciones del invitado de tres tokens tardaron 18 h 29 min (b9596, Linux, RTX 3070) y 14 h 41 min (b12128, Windows, GTX 1080), por lo que el caso de uso verificable no es de baja latencia.

## Comparativa con modelos similares

| Modelo | Parametros (elementos GGUF) | Contexto | Cuantizacion | Licencia | Disponibilidad | Notas |
|---|---:|---|---|---|---|---|
| millrace-ai/qwenpu-bonsai-27b-stock-prism | 32.428.584.450 (combinado) / 26.895.998.464 (base) | 262.144 tokens | Q1_0 | Apache 2.0 | Hugging Face, 3.138 descargas | Incluye circuito QwenPU compilado en el GGUF y verificación de trazas |
| prism-ml/Bonsai-27B-gguf | no disponible | no disponible | Q1_0 | no disponible en la información dada | Hugging Face (modelo base) | Modelo anfitrión sin el bloque de circuito combinado |
| Qwen3.5-4B UD-IQ2_M | no disponible | no disponible | UD-IQ2_M | no disponible en la información dada | Validado como host empaquetado en Windows con el mismo invitado | Mismo invitado de 37.080 retiros arquitectónicos verificado |
| Bonsai 2 9B y 4B | no disponible | no disponible | no disponible | no disponible en la información dada | Validados como hosts empaquetados en Windows | Mismos 37.080 registros arquitectónicos verificados |

No se dispone de modelos directamente equivalentes fuera de la colección QwenPU; los datos de los modelos comparables no constan en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint de investigación: el launcher, la configuración y las API de Prism asociadas no forman parte de un flujo de producción estándar.
- Requiere el runtime oficial Prism en una versión concreta (b9596 o b12128) y, en el paquete b9596, un launcher específico para Windows; no se describe compatibilidad con runtimes estándar.
- Las latencias verificadas son de horas para un invitado de tres tokens, lo que descarta usos interactivos.
- La cuantización Q1_0 es extrema y puede afectar a la fidelidad del comportamiento del anfitrión; no hay benchmarks de calidad del modelo de lenguaje publicados.
- No hay información sobre idiomas soportados, sesgos conocidos ni tasas de alucinación.
- Aunque la licencia del artefacto es Apache 2.0, el paquete debe usarse respetando los avisos de licencia incluidos y la atribución a Bonsai (Prism ML) y a QwenPU.
- La reproducción del checkpoint b12128 exige el runtime b12128 y la configuración del launcher registrada en la evidencia de validación; usar otra combinación no garantiza la coincidencia de trazas.
- El tamaño del repositorio (13,0 GB) supera el de los checkpoints individuales porque incluye ambas variantes y artefactos complementarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/millrace-ai/qwenpu-bonsai-27b-stock-prism
- Modelo base: https://huggingface.co/prism-ml/Bonsai-27B-gguf
- GGUF base fijado: https://huggingface.co/prism-ml/Bonsai-27B-gguf/blob/f10afb355f104535e3e3e98cf7ab7795c72bd292/Bonsai-27B-Q1_0.gguf
- Preprint v1 y artefactos de reproducción: https://research.millrace.ai/bonsai-qwenpu/
- Repositorio QwenPU: https://github.com/divagr18/QwenPU
- Requisitos de hardware originales de QwenPU: https://github.com/divagr18/QwenPU/blob/6e2767aaa59b69ea03300c0a5199d7b36debbe50/README.md
- Documento técnico de la release: https://github.com/tim-osterhus/qwenpu-bonsai/blob/main/docs/STOCK-PRISM-RELEASE.md
- Binarios oficiales de Prism b9596: https://github.com/PrismML-Eng/llama.cpp/releases/tag/prism-b9596-9fcaed7
- Paquete b9596: https://huggingface.co/millrace-ai/qwenpu-bonsai-27b-stock-prism/tree/stock-prism-b9596/stock-prism
- GGUF b9596: https://huggingface.co/millrace-ai/qwenpu-bonsai-27b-stock-prism/resolve/stock-prism-b9596/stock-prism/Bonsai-27B-Q1_0-QwenPU-Stock-Prism-b9596.gguf
- Instrucciones de instalación y prueba: https://huggingface.co/millrace-ai/qwenpu-bonsai-27b-stock-prism/blob/stock-prism-b9596/stock-prism/README.md
- GGUF b12128: https://huggingface.co/millrace-ai/qwenpu-bonsai-27b-stock-prism/resolve/main/stock-prism-b12128/Bonsai-27B-Q1_0-QwenPU-Stock-Prism-b12128.gguf
- Ficheros y sumas de comprobación b12128: https://huggingface.co/millrace-ai/qwenpu-bonsai-27b-stock-prism/tree/main/stock-prism-b12128
- Informe de ejecución completa en Linux: https://huggingface.co/millrace-ai/qwenpu-bonsai-27b-stock-prism/blob/stock-prism-b9596/stock-prism/stock-mtp-vx-stories-three.json
- Informe de prueba de humo en Windows: https://github.com/tim-osterhus/qwenpu-bonsai/blob/aefc7d348a794926d8804feda2c363fdfb668db9/results/forward/standard-layer/stock-mtp-vx-package-smoke.json
- Informe de prefijo en Windows: https://github.com/tim-osterhus/qwenpu-bonsai/blob/aefc7d348a794926d8804feda2c363fdfb668db9/results/forward/standard-layer/stock-mtp-vx-research.json
- Validación completa en Windows y manifiesto: https://github.com/tim-osterhus/qwenpu-bonsai/blob/main/results/forward/standard-layer/windows-stories260k/README.md
- Mediciones y verificación en cuatro hosts: https://github.com/tim-osterhus/qwenpu-bonsai/blob/d1bdc3f10e405494ee59f0f05262d2f476ac1204/results/forward/standard-layer/evidence-snapshot.json
- Colección de modelos: https://huggingface.co/collections/millrace-ai/qwenputer-bonsai-6aeee4defe3d3d356acb4b6c
- Sitio del autor: https://timosterhus.com/
