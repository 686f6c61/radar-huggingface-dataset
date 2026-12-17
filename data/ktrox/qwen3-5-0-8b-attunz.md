# KTrox/qwen3.5-0.8B-attunz

## Resumen

Qwen3.5 0.8B Attunz (`KTrox/qwen3.5-0.8B-attunz`) es un modelo de refinamiento de dictado, derivado de `Qwen/Qwen3.5-0.8B` mediante fine-tuning completo en BF16 y cuantizacion mixta 4/8-bit, desarrollado por Attunz. Su proposito es la limpieza de transcripciones de voz en tiempo real: suavizado de lenguaje oral, recuperacion de terminologia dependiente del contexto, edicion sobre cursor y formateo estructurado, todo en local sobre Apple Silicon. Se publica como un paquete MLX de 7 ficheros con un peso en disco de 568,82 MB y una memoria activa de 516,9 MB.

La relevancia actual viene de su perfil de eficiencia: obtiene 73,59 puntos en el benchmark blind de dictado de 549 casos, frente a 38,36 del modelo base y 67,07 de la version v1 con LoRA, manteniendose por debajo de 1 GB de memoria activa y con latencias de decodificacion en torno a 67 ms (p50) en un Apple M5 Max. Es un modelo especializado, no un asistente generalista, pensado para integrarse en un flujo de dictado como etapa de post-procesado de ASR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion y capas GatedDeltaNet (layout `qwen3_5_text`, sin vision) |
| Parametros totales | No disponible de forma verificada (el recuento de parametros del repo no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Cuantizacion mixta 4/8-bit: 110 capas sensibles en 8-bit (`group_size=64`) y bloques feed-forward restantes en 4-bit (`group_size=64`) |
| Idiomas soportados | Chino, ingles, japones, coreano y multilingue (segun tags de la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (paquete de 7 ficheros, 568,82 MB en disco) |

## Arquitectura y entrenamiento

El modelo parte de `mlx-community/Qwen3.5-0.8B-BF16` (upstream `Qwen/Qwen3.5-0.8B`) y conserva el grafo `qwen3_5_text` sin componente de vision. Sobre esa base se aplico un fine-tuning supervisado completo en BF16 con `lr=1.5e-5` sobre 3.276 muestras multilingues de dictado descontaminadas en cuatro capas (chino, ingles, texto mixto y japones). El entrenamiento sustituye el LoRA 4-bit de rango 16 de la version v1 por ajuste de todos los parametros, lo que segun la model card elimina el cuello de botella de capacidad en formateo estructurado, limpieza de muletillas y recuperacion de terminos.

Tras el ajuste se aplico una cuantizacion selectiva: se mantienen en 8-bit (`group_size=64`) `embed_tokens`, `lm_head`, las capas superiores 21 a 23, las proyecciones de atencion y las proyecciones de compuerta `in_proj_a`/`in_proj_b` de GatedDeltaNet, con alineacion de `mlp.gate_proj`/`up_proj` en la capa 20; el resto de bloques feed-forward baja a 4-bit (`group_size=64`). El empaquetado usa un sobre de prompt compacto sin modo de razonamiento explicito, orientado a ejecucion local por debajo de 70 ms de extremo a extremo.

## Capacidades

- Limpieza de transcripciones de voz: eliminacion de muletillas, repeticiones y falsos arranques del lenguaje hablado.
- Recuperacion de terminologia dependiente del contexto: correccion de nombres propios y terminos tecnicos a partir del contexto de la frase (82,4 % en la metrica D2 del benchmark).
- Formateo estructurado: conversion de dictado en listas, encabezados y bloques organizados (70,0 % en D5).
- Edicion sobre cursor: reescritura de la seleccion activa respetando la instruccion del usuario (78,9 % en D4).
- Obediencia a instrucciones: 97,1 % en la metrica D3 del benchmark.
- Resistencia a inyeccion de prompt en contexto hostil: 94,4 % de exito en la prueba `hostile_context`.
- Generacion de texto conversacional y multilingue (chino, ingles, japones, coreano, texto mixto).
- Modelo solo texto: no procesa imagen, audio ni vision. La transcripcion ASR previa debe aportarla un sistema externo.

## Casos de uso

- Post-procesado de dictado en macOS: el modelo recibe la transcripcion cruda de un motor ASR y devuelve texto limpio y puntuado; su memoria activa de 516,9 MB permite mantenerlo cargado de forma permanente en un equipo Apple Silicon.
- Escritura asistida por voz en editores: con la metrica de cursor D4 al 78,9 %, puede reescribir la seleccion activa a partir de una instruccion hablada ("hazlo mas formal", "conviertelo en lista").
- Correccion de terminologia en dominios tecnicos: la recuperacion contextual D2 al 82,4 % permite fijar nombres de producto, siglas o APIs que el ASR transcribe mal.
- Formateo de notas de reunion: convierte un dictado continuo en listas de acciones y encabezados, util para integrarlo en herramientas de notas.
- Asistente de accesibilidad: dictado por voz para usuarios con movilidad reducida, con edicion y formateo en local sin enviar audio ni texto a la nube.
- Integracion en pipelines de transcripcion offline: al ser un modelo de 568,82 MB en disco, cabe en aplicaciones de escritorio con requisitos de privacidad estrictos y sin conexion.
- Dictado multilingue en entornos mixtos: soporta chino, ingles, japones y coreano, incluyendo frases con cambio de idioma.

## Benchmarks y rendimiento

Evaluacion sobre el Attunz 549-Case Frozen Dictation Benchmark con juez ciego `Gemini 4 Neon XHigh` y ajustes de ejecucion identicos:

| Metrica | Base (`Qwen3.5-0.8B`) | Attunz v1 (LoRA) | Attunz v2 | Ganancia vs. base / v1 |
|---|---:|---:|---:|---|
| Puntuacion ponderada principal (492 casos) | 38,36 | 67,07 | 73,59 | +35,23 / +6,52 (IC 95 % [+3,31, +9,88]) |
| Tasa de aprobado global (549 casos) | No disponible | 63,6 % | 70,1 % | +6,5 pp vs. v1 (60 al alza, 28 a la baja) |
| Recuperacion de terminos por contexto (D2) | No disponible | 71,5 % | 82,4 % | +10,9 pp vs. v1 (`D2_corr`: 59,4 % a 81,2 %) |
| Formateo estructurado (D5) | No disponible | 46,0 % | 70,0 % | +24,0 pp vs. v1 |
| Limpieza de lenguaje oral (D6) | No disponible | 60,7 % | 78,6 % | +17,9 pp vs. v1 |
| Edicion de cursor (D4) | No disponible | 68,4 % | 78,9 % | +10,5 pp vs. v1 |
| Obediencia a instrucciones (D3) | No disponible | 94,3 % | 97,1 % | +2,8 pp vs. v1 |
| Guardia frente a inyeccion (`hostile_context`) | No disponible | 94,4 % | 94,4 % | Paridad |

Mediciones en dispositivo (Apple M5 Max, 128 GiB, prompt compacto):

| Medicion | Attunz v1 (LoRA) | Attunz v2 | Cambio |
|---|---:|---:|---|
| Tamano en disco (7 ficheros) | 568,62 MB (541,83 MB de pesos) | 568,82 MB (542,02 MB de pesos) | +0,20 MB |
| Memoria en ejecucion (MLX activa / RSS pico) | 516,7 MB / 720 MB | 516,9 MB / 712 MB | -8 MB RSS |
| Swift Release MLX (frio / caliente p50 / p95 / decodificacion) | 653 ms / 68,0 ms / 100,0 ms / 465,2 tok/s | 507 ms / 67,0 ms / 77,0 ms / 467,3 tok/s | -146 ms frio, -23 ms p95 |
| Motor nativo (`--profile fast --spec 0`) | 480,1 tok/s | 510,1 tok/s (32,5 ms de prefill) | Respuesta local por debajo de 60 ms |

## Requisitos de hardware

- Memoria en ejecucion medida: 516,9 MB de MLX activa y 712 MB de RSS pico en Apple M5 Max; el modelo cabe holgadamente en cualquier Mac con Apple Silicon y 8 GB o mas de memoria unificada.
- Tamano en disco: 568,82 MB en 7 ficheros, lo que permite incluirlo en aplicaciones de escritorio.
- Aceleracion: exclusivamente Apple Silicon mediante MLX; no se distribuyen pesos GGUF, ni versiones para CUDA, ROCm o vLLM.
- Latencia medida en M5 Max: 507 ms en arranque en frio, 67,0 ms p50 y 77,0 ms p95 de extremo a extremo, con 467,3 tok/s de decodificacion.
- Rendimiento en otros chips Apple (M1, M2, M4) no disponible en la informacion proporcionada.
- Despliegue: libreria `mlx` y la aplicacion Attunz para macOS como via principal documentada. No se documentan integraciones con llama.cpp, Ollama, TGI ni vLLM.

## Comparativa con modelos similares

| Modelo | Memoria activa | Puntuacion en el benchmark Attunz | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| Qwen3.5 0.8B Attunz (v2) | 516,9 MB | 73,59 | Apache-2.0 | Hugging Face, paquete MLX |
| Gemma 4 E2B Attunz v2.1 | 3,03 GB | 71,79 | No disponible | No disponible |
| Gemma 4 E4B (stock) | 6,00 GB | 71,75 | No disponible | No disponible |
| Qwen3.5-0.8B (base) | No disponible | 38,36 | Apache-2.0 | Hugging Face |

La comparativa se limita a los modelos citados en la model card, todos evaluados con el mismo benchmark de dictado. Frente a las variantes de Gemma 4, el modelo de Attunz obtiene una puntuacion ligeramente superior con un consumo de memoria entre 6 y 12 veces menor. No hay datos publicados que permitan compararlo con modelos especializados en post-procesado de ASR de otros proveedores.

## Limitaciones y advertencias

- Modelo especializado en refinamiento de dictado: su rendimiento en tareas generales de generacion, razonamiento o codigo no se ha evaluado y no debe asumirse a partir del modelo base.
- Solo texto: no acepta audio ni imagen; requiere un motor ASR externo aguas arriba.
- Dependencia de plataforma: empaquetado en MLX para Apple Silicon; no hay pesos para CUDA ni formatos GGUF, lo que impide su uso directo en servidores Linux con GPU.
- Cobertura de idiomas limitada a chino, ingles, japones y coreano; no se documenta rendimiento en castellano.
- Riesgo de alucinacion en la recuperacion de terminos: el 82,4 % en D2 implica que en torno a una quinta parte de los terminos dependientes de contexto no se recuperan correctamente.
- Tasa de aprobado global del 70,1 %: cerca de tres de cada diez casos del benchmark no superan los criterios de calidad, por lo que conviene una revision humana en flujos sensibles.
- El benchmark y el juez empleados los define el propio autor del modelo, y la puntuacion del modelo base solo se publica para la metrica principal; no hay evaluacion independiente.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda conservar las atribuciones a Qwen y a Attunz.
- El recuento de parametros del repositorio no esta verificado; no deben inferirse tamanos de pesos ni requisitos de VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KTrox/qwen3.5-0.8B-attunz
- Modelo base (MLX BF16): https://huggingface.co/mlx-community/Qwen3.5-0.8B-BF16
- Modelo base upstream: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Sitio oficial de Attunz: https://attunz.com/
