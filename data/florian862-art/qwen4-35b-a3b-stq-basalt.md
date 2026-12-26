# florian862-art/Qwen4-35B-A3B-STQ-Basalt

## Resumen

Qwen4-35B-A3B-STQ-Basalt es una coleccion de cuantizaciones de alta compresion del modelo MoE Qwen4-35B-A3B (desarrollado por Qwen/Alibaba), publicada por el usuario florian862-art sobre la libreria Basalt. El modelo original es un transformer de mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos por token, orientado a tareas multimodales de imagen-texto. Esta publicacion no es un modelo nuevo, sino una re-cuantizacion completa (denominada v3) mediante el formato propietario STQ PAIR1 con codificacion trellis sobre tiles de pesos rotados con transformada de Hadamard.

La relevancia actual de esta ficha radica en que permite ejecutar un modelo de 35.000 millones de parametros en GPUs consumer de 6 a 24 GB de VRAM gracias a la asignacion de precision por experto y a la ubicacion integra de los expertos en memoria. La version insignia de 4,000 bpw para 24 GB reporta un KLD respecto a BF16 de 0,0628 y un Top-1 del 94,03 %, frente a 0,0721 y 93,71 % del pack oficial NVFP4, con 1,7 GiB menos de memoria.

La ficha se actualiza periodicamente: la version v3 se publico en diciembre de 2026 con mejoras de hasta el 22 % en KLD a igual tamano de fichero, y el repositorio acumula mas de un millon de descargas. Requiere Basalt 0.7.3 o superior para cargar los ficheros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), cuantizado con STQ PAIR1 / trellis |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (segun el identificador A3B del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | STQ PAIR1 con trellis y rotacion Hadamard; tiers de 2,000 bpw (6-8 GB), 2,500 bpw (8 GB), 2,750 bpw (12 GB), 3,000 bpw (16 GB) y 4,000 bpw (24 GB) |
| Idiomas soportados | Ingles, aleman, chino y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | STQ PAIR1 (nativo de Basalt), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos, capacitado para imagen-texto segun la etiqueta de pipeline `image-text-to-text`. El proceso de cuantizacion emplea codificacion trellis estructurada sobre tiles de pesos rotados con transformada de Hadamard, asignacion de bitrate mixta por experto (mayor precision en expertos de alto impacto y menor en expertos frios) y compensacion de error sensible a activaciones. El autor afirma que este enfoque se aproxima al limite teorico de compresion de Shannon.

No se dispone de datos sobre el entrenamiento original del modelo base: ni volumen de tokens, ni composicion del dataset, ni uso de RLHF o DPO, ni detalles de la atencion. La cuantizacion v3 se calibro de nuevo con un pipeline de calibracion STQ de nueva generacion, y las mejoras reportadas son de hasta un 22 % menos de KLD a igual tamano. La integracion del formato STQ PAIR1 en Basalt incluye kernels CUDA y AVX2 de decodificacion ancha.

## Capacidades

- Generacion de texto multilingue en ingles, aleman y chino, con soporte adicional multilingue.
- Procesamiento multimodal de imagen y texto (`image-text-to-text`).
- Razonamiento, codigo y matematicas por procedencia del modelo base Qwen4-35B-A3B, aunque no se detallan en la informacion disponible.
- Soporte de herramientas en paralelo (el autor indica "Parallel Tools verified" en el tier de 6-8 GB).
- Vision verificada en el tier de 6-8 GB.
- Modo de pensamiento y decodificacion especulativa: no se confirma su disponibilidad en la informacion proporcionada.
- Ejecucion completa en GPU consumer mediante asignacion de expertos a VRAM por tiers.

## Casos de uso

- Inferencia local en workstation con GPU de 24 GB: el pack 4,000bpw-24GB mantiene el 100 % de los expertos en VRAM con un KLD de 0,0628 respecto a BF16, utilizandose en tareas de apoyo a la escritura, analisis y generacion de codigo sin latencia de red.
- Despliegue en portatiles con GPU de 16 GB: el tier 3,000bpw-16GB ubica el 100 % de los expertos en VRAM y admite 32 GB de RAM de sistema, ideal para inferencia interactiva en local.
- Prototipado de modelos multimodales en estaciones de trabajo de 12 GB y 8 GB: el tier 2,750bpw-12GB y el 2,500bpw-8GB permiten evaluar capacidades imagen-texto con un coste de hardware bajo y con la misma licencia Apache 2.0.
- Analisis de documentos multipagina: el contexto largo del modelo base y la naturaleza MoE reducen el coste de computo por token activo, adecuado para resumen y extraccion de entidades.
- Automatizacion con herramientas paralelas: el modelo verificado con tool calling en paralelo se integra en agentes que consultan APIs externas y ejecutan cadenas multi-paso.
- Entorno de pruebas de cuantizacion: las metricas publicadas (KLD, Top-1 y estabilidad de bucle a 16k) sirven como referencia para comparar pipelines de cuantizacion sobre modelos MoE.
- Uso educativo e investigacion: la licencia Apache 2.0 permite redistribuir y modificar los pesos para experimentos dentro de una institucion sin restricciones adicionales.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion respecto a BF16 en funcion del tier (KLD y Top-1), medidas sobre 417 conversaciones, y estabilidad en bucle a 16k, aunque esta ultima no se desglosa numericamente.

| Tier STQ | bpw | KLD vs BF16 | Top-1 | Memoria | Referencia comparada |
|---|---|---|---|---|---|
| 4,000bpw-24GB | 4,000 | 0,0628 | 94,03 % | ~1,7 GiB menos que NVFP4 | NVFP4 oficial: KLD 0,0721, Top-1 93,71 % |
| 3,000bpw-16GB | 3,000 | 0,1117 | 91,95 % | 100 % expertos en 16 GB | v2: KLD 0,1330, Top-1 91,22 % |
| 2,750bpw-12GB | 2,750 | No disponible (mejora del 21,8 % frente a v2) | No disponible | 12 GB | v2 3,000bpw como referencia |
| 2,500bpw-8GB | 2,500 | No disponible (mejora del 21,8 % frente a v2) | No disponible | 8 GB | v2 2,750bpw |
| 2,000bpw-6GB-8GB | 2,000 | 0,2624 | 87,32 % | 7,65 GiB de expertos enrutados | - |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 6-8 GB para el tier 2,000bpw; 8 GB para 2,500bpw; 12 GB para 2,750bpw; 16 GB para 3,000bpw (100 % en VRAM); 24 GB para 4,000bpw (100 % en VRAM). Tambien funciona en 16 GB de GPU con 32 GB de RAM de sistema.
- GPU recomendadas: cualquier GPU NVIDIA consumer con al menos 6 GB de VRAM; el autor menciona el soporte de modo multi-GPU `--gpu-mode peer` con slots compactos.
- Cabe en GPU consumer: si, con GPU de 6 GB o superior (tiers concretos segun VRAM).
- Opciones de despliegue: Basalt 0.7.3 o superior (obligatorio; versiones 0.7.2 o anteriores no pueden cargar estos ficheros). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor indica que la reduccion de expertos alivia el cuello de botella de ancho de banda de memoria en MoE y reduce el trafico PCIe en GPUs de 8-12 GB.
- RAM de sistema: 32 GB recomendados para el funcionamiento por defecto de Basalt (`--ple-io direct`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-STQ-Basalt (4,000bpw) | 35B totales, 3B activos | No disponible | STQ PAIR1 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (NVFP4 oficial) | 35B totales, 3B activos | No disponible | NVFP4 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-STQ-Basalt v2 | 35B totales, 3B activos | No disponible | STQ PAIR1 v2 | Apache 2.0 | Etiqueta `v2` del repo |

Frente al pack NVFP4 oficial, la variante 4,000bpw de STQ reduce el KLD un 13,0 % (0,0628 frente a 0,0721) y mejora el Top-1 en 0,32 puntos porcentuales (94,03 % frente a 93,71 %), ocupando 1,7 GiB menos de memoria. Frente al v2, la version v3 reduce el KLD un 16 % en el tier de 16 GB (0,1330 a 0,1117) y sube el Top-1 de 91,22 % a 91,95 %. No se dispone de datos de modelos similares de otros autores.

## Limitaciones y advertencias

- Dependencia estricta de Basalt 0.7.3 o superior; las versiones anteriores no cargan los ficheros STQ PAIR1.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual del modelo base en la informacion disponible; las metricas del autor son de distancia a BF16, no de calidad factual.
- Sesgos conocidos: no disponibles.
- Limitaciones de idioma: solo ingles, aleman y chino con cobertura confirmada; el castellano no aparece explicitamente soportado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la obligacion de atribucion y el aviso de cambios aplican; se desconoce si el modelo base impone condiciones adicionales.
- Contexto y estabilidad: no se especifica la longitud de contexto maxima; el autor menciona pruebas de estabilidad de bucle a 16k sin valores publicados.
- Disponibilidad de kernels: las optimizaciones de decodificacion CUDA y AVX2 estan ligadas a Basalt, por lo que el rendimiento fuera de esa libreria no esta garantizado.
- Formato propietario: los pesos no son safetensors ni GGUF, lo que impide usarlos con herramientas estandar como llama.cpp, vLLM o Ollama sin conversion adicional.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/florian862-art/Qwen4-35B-A3B-STQ-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de Basalt: https://github.com/jesdga95/basalt
- Release Basalt 0.7.3: https://github.com/jesdga95/basalt/releases/tag/v0.7.3
- PR 1887 (soporte STQ): https://github.com/jesdga95/basalt/pull/1887
- PR 1793 (integracion STQ PAIR1): https://github.com/jesdga95/basalt/pull/1793
- PR 2215 (multi-GPU peer): https://github.com/jesdga95/basalt/pull/2215
- PR 2422 (kernels AVX2 y tiers de VRAM): https://github.com/jesdga95/basalt/pull/2422
- Pesos archivados v2: https://huggingface.co/florian862-art/Qwen4-35B-A3B-STQ-Basalt/tree/v2
- Licencia: https://huggingface.co/florian862-art/Qwen4-35B-A3B-STQ-Basalt/blob/main/LICENSE
- Apoyo al autor (Ko-fi): https://ko-fi.com/florian862art
