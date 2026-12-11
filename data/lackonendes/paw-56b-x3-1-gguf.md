# lackonendes/PAW-56B-X3.1-GGUF

## Resumen

PAW-56B-X3.1 es una cuantización GGUF del modelo Qwen4-35B-A3B (Qwen), publicada por el usuario lackonendes. Se trata de un empaquetado que divide los pesos en un tronco denso (base) y un conjunto de superposiciones de expertos en distintos regímenes de bits por peso (bpw), de modo que el modelo pueda ejecutarse en una única GPU de consumo. El autor declara que el objetivo es correr el modelo completo con contexto de 262.144 tokens en una RTX 3090 de 24 GB.

La innovación principal es el uso de un códec de cuantización basado en retículas (trellis-codec) para los tensores de expertos enrutados, junto con una tabla de n-gramas PLE (20.500 millones de parámetros) que se suma al recuento de parámetros. El modelo base Qwen4-35B-A3B es una arquitectura MoE con 35.500 millones de parámetros activos; el paquete completo declara 56.000 millones contando la tabla PLE.

El modelo requiere un motor de inferencia específico, TRUSS (rama `q4lite`), ya que llama.cpp estándar no puede leer los tensores de expertos `m3_trellis`. El autor reporta 155 tok/s de generación con el borrador MTP adjunto y unos 3.900 tok/s de prefill en una RTX 3090 con contexto completo. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (modelo base Qwen4-35B-A3B) con códec trellis para expertos |
| Parámetros totales | 56.000 millones (según model card, incluyendo tabla PLE de 20.500 millones); 4.105.236.480 según safetensors del repo |
| Parámetros activos | 35.500 millones (modelo base) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantización | 2.0, 2.5, 3.0, 3.5, 4.0, 6.0 y 8.0 bpw (superposiciones de expertos); base en Q8_0 + tabla PLE int8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (base + superposición de expertos + borrador MTP opcional) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) de 35.500 millones de parámetros activos. La model card no detalla la composición del dataset de entrenamiento, el número de tokens ni si hubo fases de RLHF o DPO; esos datos no están disponibles en la información proporcionada.

La contribución técnica del paquete PAW-56B-X3.1 es el códec de cuantización trellis (`m3_trellis`) aplicado a los tensores de expertos enrutados, con decodificadores K1–K4 en la rama pública de TRUSS y K5–K8 en un parche no publicado. El paquete separa un tronco denso (Q8_0) y una tabla PLE int8 de 20.500 millones de parámetros, que se abren junto con una superposición de expertos. Incluye además un bloque MTP (multi-token prediction) opcional que actúa como borrador especulativo: el modelo objetivo verifica cada token propuesto, por lo que la salida es exacta. El autor reporta que el borrador acelera la decodificación entre 1,3 y 1,5 veces.

## Capacidades

- Generación de texto y razonamiento con contexto largo de hasta 262.144 tokens.
- Generación de código: el autor reporta demos de escenas three.js/WebGL generadas en un solo paso a partir de un prompt de texto.
- Decodificación especulativa mediante bloque MTP opcional (borrador de 3 tokens, min-p 0,5).
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; la model card menciona tráfico real de agentes (respuestas de 100–2.000 tokens) en las mediciones de rendimiento.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Generación de código en producción: el modelo puede integrarse en pipelines que requieran contexto largo (hasta 262.144 tokens) para analizar repositorios completos o ficheros extensos, con decodificación especulativa que acelera la generación en una sola RTX 3090.
- Generación de escenas 3D y WebGL: el autor demuestra la generación de escenas three.js de 100.000 y 200.000 vóxeles en un solo paso, útil para prototipado rápido de visualizaciones interactivas.
- Asistentes de código con ventana de contexto extensa: gracias al contexto completo en una GPU de 24 GB, se pueden mantener conversaciones multi-turno con ficheros de gran tamaño sin truncar.
- Despliegue en hardware de consumo: investigadores con una RTX 3090 pueden ejecutar un MoE de 35.500 millones de parámetros activos con todos los expertos enrutados residentes en GPU, sin necesidad de clústeres multi-GPU.
- Procesamiento de documentos largos: la ventana de 262.144 tokens permite analizar informes, libros o bases de código completas en una sola pasada.
- Experimentación con cuantización trellis: el paquete sirve como banco de pruebas para evaluar el compromiso calidad/tamaño de las distintas superposiciones (de 2,0 a 8,0 bpw) mediante métricas KL y top-1 frente al modelo BF16.
- Servicio de inferencia de baja latencia: con 155 tok/s de generación y unos 3.900 tok/s de prefill en una 3090, es adecuado para servicios interactivos con requisitos moderados de throughput.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de cuantización (KL medio y top-1 frente al modelo BF16 sobre 4.088 tokens de código reservados, 8 × 1.024, contexto 1.024) y de velocidad en una RTX 3090 con TRUSS.

| Superposición | bpw | Tamaño | KL medio | Top-1 |
|---|---:|---:|---:|---:|
| 8.0 | 8,000 | 30,15 GiB | 0,0314 | 96,23 % |
| 6.0 | 6,000 | 22,65 GiB | 0,0288 | 96,45 % |
| 4.0 (recomendada) | 4,000 | 15,15 GiB | 0,0303 | 95,74 % |
| 3.5 | 3,500 | 13,27 GiB | 0,0367 | 95,87 % |
| 3.0 | 3,000 | 11,40 GiB | 0,0432 | 95,69 % |
| 2.5 | 2,500 | 9,52 GiB | 0,0486 | 95,11 % |
| 2.0 | 2,000 | 7,65 GiB | 0,0788 | 92,98 % |

Rendimiento en una RTX 3090 (24 GB) con TRUSS, contexto 262.144:

| Configuración | Generación (tok/s) | Prefill (tok/s) |
|---|---:|---:|
| 4.0 bpw sin borrador | 100,9 | ~3.900 |
| 4.0 bpw con borrador MTP | 155,3 | ~3.900 |
| 4.0 bpw, respuestas 100–2.000 tokens, con borrador | 134,8 | no disponible |
| 4.0 bpw, respuestas ≥2.000 tokens, con borrador | 94,8 | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: la superposición de 4,0 bpw (15,15 GiB) más la base (22,24 GiB) requiere seleccionar el punto de calidad; con 4,0 bpw el autor reporta 1,2 GiB de VRAM libre a contexto completo en una RTX 3090. La superposición de 2,0 bpw deja 4,1 GiB libres a 262.144 tokens.
- GPU recomendadas: RTX 3090 (24 GB) es el objetivo declarado y medida de referencia. Las superposiciones de 6,0 y 8,0 bpw no caben en 24 GB y requieren una GPU más RAM de host.
- Cabe en GPU de consumo: sí, en RTX 3090 con las superposiciones de 2,0 a 4,0 bpw. Las de 6,0 y 8,0 bpw requieren GPU + RAM de host y el parche K5–K8 de TRUSS, no publicado.
- Opciones de despliegue: TRUSS (rama `q4lite`), requerido para leer los tensores `m3_trellis`. llama.cpp estándar no es compatible. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 155 tok/s de generación con borrador MTP y 100,9 tok/s sin él; prefill de ~3.900 tok/s a 4,0 bpw. Con 6,0 bpw en GPU + host: 64,7 tok/s de generación y 1.939 tok/s de prefill a 4K. Con 8,0 bpw: 47,3 tok/s de generación y 1.204 tok/s de prefill a 4K.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PAW-56B-X3.1 (este) | 56.000 M (35.500 M activos) | 262.144 | Apache 2.0 | GGUF, requiere TRUSS |
| Qwen4-35B-A3B (base) | 35.500 M activos | no disponible | no disponible | Hugging Face |
| K4fit (referencia interna del autor, ≈3,7 bpw) | no disponible | 262.144 | no disponible | GGUF, TRUSS |

No se dispone de datos de benchmarks estándar que permitan comparar el rendimiento con alternativas de la misma categoría; la model card solo ofrece comparaciones internas entre superposiciones del propio modelo.

## Limitaciones y advertencias

- Requiere un motor de inferencia específico (TRUSS, rama `q4lite`); llama.cpp estándar no puede leer los tensores de expertos.
- Las superposiciones de 6,0 y 8,0 bpw necesitan el decodificador K5–K8, que no está en la rama pública de TRUSS; esos ficheros no cargan con la compilación actual.
- La cuantización introduce degradación: el KL medio de 4,0 bpw es 0,0303 y el top-1 95,74 %; el 90–99 % del KL restante se debe a inversiones de enrutamiento top-8 de 256 cerca de empates, por lo que la calidad mejora lentamente al subir el régimen de bits.
- Las métricas de calidad se midieron solo sobre tokens de código; no hay datos sobre otros dominios.
- El recuento de parámetros es ambiguo: la model card declara 56.000 millones (incluyendo tabla PLE) mientras que los safetensors del repo indican 4.105.236.480.
- No hay información sobre sesgos, riesgo de alucinación ni limitaciones idiomáticas.
- La licencia Apache 2.0 permite uso comercial, pero la dependencia de un motor no estándar y de parches no publicados condiciona el despliegue en producción.
- El rendimiento reportado corresponde a una única RTX 3090; no hay datos de otras GPU ni de despliegues multi-GPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lackonendes/PAW-56B-X3.1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor TRUSS: https://github.com/irawanw/truss
- Demo pagoda garden: https://huggingface.co/lackonendes/PAW-56B-X3.1-GGUF/resolve/main/assets/pagoda_100k.webm
- Demo Eiffel garden: https://huggingface.co/lackonendes/PAW-56B-X3.1-GGUF/resolve/main/assets/eiffel_200k.mp4
