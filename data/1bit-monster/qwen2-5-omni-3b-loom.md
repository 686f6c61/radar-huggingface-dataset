# 1bit-MONSTER/qwen2.5-omni-3b-loom

## Resumen

Qwen2.5-Omni-3B-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por el usuario 1bit-MONSTER a partir del checkpoint GGUF sin modificar `Qwen2.5-Omni-3B-Q4_K_M.gguf` publicado por `ggml-org`. No se trata de un modelo nuevo ni de un fine-tune: es un artefacto de empaquetado que permite servir el modelo base Qwen2.5-Omni-3B de Alibaba sobre la pila de inferencia Loom, orientada especificamente a GPUs AMD (en este caso, la iGPU Radeon 8060S del SoC Strix Halo, gfx1151).

El modelo subyacente, Qwen2.5-Omni-3B, es un transformer multimodal de 3 mil millones de parametros de la familia Qwen2.5-Omni, disenado para entrada de texto, imagen y audio, y salida de texto y audio. Sin embargo, la capa Loom que anade este paquete solo expone la ruta de texto: la model card indica explicitamente que la entrada de imagen y la entrada/salida de audio no estan soportadas por Loom aunque el modelo original si las tenga.

La relevancia de este paquete es acotada pero concreta: demuestra el rendimiento de Loom frente a llama.cpp ROCm sobre el mismo GGUF y el mismo hardware, con mejoras medidas de hasta el 74 % en prefill de documentos largos y del 6-14 % en decodificacion de contexto corto y medio, a costa de una ligera perdida (-7 %) en decodificacion con 32k de contexto. Es un artefacto de nicho para quien quiera evaluar el ecosistema Loom en hardware AMD Strix Halo, no un modelo para uso general en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen2.5-Omni); empaquetado Loom sobre GGUF |
| Parametros totales | 3B (modelo base Qwen2.5-Omni-3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens por peticion (preset Loom) |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Qwen2.5-Omni-3B-Q4_K_M.gguf) empaquetado como programas `.loom` + `model.json` |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-Omni-3B, un transformer multimodal de Alibaba con torre de vision, encoder de audio y salida de audio, entrenado por el equipo de Qwen. Este paquete no modifica ni reentrena el modelo: toma el GGUF Q4_K_M publicado por `ggml-org` y lo envuelve en el formato Loom mediante el flujo `loom-skills`, generando kernels y una tarjeta de modelo para servirlo sobre ROCm.

La innovacion tecnica del paquete no esta en el modelo sino en la pila de inferencia: Loom ejecuta kernels generados especificamente para la iGPU gfx1151 del Ryzen AI Max+ 395, con un preset que fija el pool de memoria por adelantado (`--pool_backing=fixed`) y espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`). No hay decodificacion especulativa: la model card confirma que el GGUF no incluye cabeza MTP ni drafter para este modelo exacto. No se documentan datos de entrenamiento, tokens, composicion del dataset ni fases de RLHF/DPO en la informacion disponible.

## Capacidades

- Generacion de texto en una unica ruta: la API expone `/v1/chat/completions` con estilo OpenAI.
- Contexto de 32.768 tokens por peticion.
- Concurrencia de hasta 4 peticiones simultaneas.
- Limite de salida de 4.096 tokens por respuesta (preset `max_tokens`).
- Sin tool calling: la model card lo marca como "not applicable".
- Sin modo de razonamiento ni thinking: no aplicable en esta pila.
- Sin decodificacion especulativa.
- Entrada de imagen: no soportada por Loom (el modelo upstream si la tiene).
- Entrada/salida de audio: no soportada por Loom (el modelo upstream si la tiene).
- Muestreo: estado "not determined" en la model card.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion comparativa de motores de inferencia en AMD Strix Halo: servir este paquete con `loom-serve` y medir decode y prefill frente a llama.cpp ROCm sobre el mismo GGUF, usando las cifras de la model card como referencia.
- Procesamiento de documentos largos en local: con 32k de contexto y un prefill medido de 3.514 tok/s en documentos de 1k y 1.860 tok/s en 32k, encaja en tareas de resumen o extraccion sobre documentos extensos en una maquina de sobremesa con iGPU.
- Chat de texto en prototipos sobre hardware AMD consumer: la API compatible con OpenAI permite conectar clientes existentes sin adaptadores, con 4 peticiones concurrentes y 4.096 tokens de salida.
- Pruebas de integracion de la pila Loom: validar el flujo `loom-fetch` + `loom-serve`, el formato `.loom` y la tarjeta `model.json` antes de portar modelos mayores al ecosistema.
- Benchmarking de kernels generados para gfx1151: usar las metricas de roofline incluidas (228 GB/s, 44 TFLOP/s sostenidos a 85 W) para medir la eficiencia de los kernels Loom en esta iGPU.
- Laboratorio de investigacion sobre serving de bajo consumo: el SoC Strix Halo con TDP contenido permite desplegar un modelo de 3B en Q4_K_M en un equipo compacto para experimentos de latencia y concurrencia.

## Benchmarks y rendimiento

Rendimiento medido en AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151), Puppy 26.04, comparando Loom frente a llama.cpp ROCm con el mismo GGUF y las mismas prompts. Los valores son la mediana de una sesion; la carga del equipo era de 2,96 al inicio y 4,23 al final sobre 32 nucleos, por lo que las cifras son un suelo.

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | Loom % del roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 91,4 | 97,3 | +6 % | 118,5 | 82 % |
| Decode tok/s, contexto 2k | 76,6 | 87,5 | +14 % | 114,1 | 77 % |
| Decode tok/s, contexto 32k | 58,4 | 54,5 | -7 % | 73,5 | 74 % |
| Prefill tok/s, documento 1k | 2.636,4 | 3.514,4 | +33 % | 7.688,9 | 46 % |
| Prefill tok/s, documento 2k | 2.266,2 | 3.726,9 | +64 % | 7.494,9 | 50 % |
| Prefill tok/s, documento 8k | 2.126,6 | 3.421,9 | +61 % | 6.509,4 | 53 % |
| Prefill tok/s, documento 16k | 1.662,2 | 2.886,1 | +74 % | 5.538,4 | 52 % |
| Prefill tok/s, documento 32k | 1.249,3 | 1.860,6 | +49 % | 4.265,8 | 44 % |
| 4 streams, decode agregado tok/s | 258,7 | 355,7 | +37 % | 465,8 | 76 % |
| Decodificacion especulativa, tokens aceptados | n/a | n/a | n/a | n/a | n/a |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las puertas de correctitud de la model card (`kernel_tests`, `golden`, `compare`, `consistency`) figuran como "no evidence", es decir, sin evidencia registrada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el GGUF Q4_K_M de un modelo de 3B ocupa aproximadamente 2 GB de pesos, mas overhead de contexto y pool de memoria fijo.
- GPU objetivo: AMD Radeon 8060S integrada en el Ryzen AI Max+ 395 (gfx1151). La pila Loom esta orientada a ROCm y a esta iGPU en concreto.
- Soporte en GPU consumer NVIDIA: no documentado; el paquete esta generado y medido exclusivamente para AMD Strix Halo.
- Despliegue: `pipx install "hrx-loom[hf]==0.3.0"`, seguido de `loom-fetch` y `loom-serve` con `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`.
- Throughput: 97,3 tok/s en decode de prompt corto, 54,5 tok/s a 32k de contexto, 3.514 tok/s de prefill en 1k y 355,7 tok/s agregados con 4 streams.
- Latencia: no reportada de forma explicita; la espera activa de GPU consume CPU mientras hay trabajo en vuelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen2.5-Omni-3B-loom (este paquete) | 3B | 32.768 | MIT | Hugging Face, 25 descargas | Solo texto via Loom; sin tool calling ni audio/imagen |
| Qwen2.5-Omni-3B (GGUF original de ggml-org) | 3B | Limitado por el runtime | MIT (modelo base Qwen) | Hugging Face | Multimodal completo en llama.cpp; base de este paquete |
| Qwen2.5-Omni-3B (pesos oficiales) | 3B | No disponible | MIT | Hugging Face | Entrada y salida de audio e imagen; requiere transformers |
| Llama.cpp ROCm sobre el mismo GGUF | 3B | Configurable | MIT | Codigo abierto | Referencia de rendimiento en la model card; sin kernels especificos para gfx1151 |

## Limitaciones y advertencias

- No es un modelo nuevo: es un empaquetado de despliegue. Cualquier evaluacion de calidad debe hacerse sobre Qwen2.5-Omni-3B, no sobre este artefacto.
- Las capacidades multimodales del modelo base (imagen, audio de entrada y salida) no estan disponibles en esta pila; la model card lo marca explicitamente como no soportado.
- Sin tool calling ni function calling, lo que descarta su uso en pipelines de agentes que dependan de herramientas.
- Sin modo de razonamiento ni decodificacion especulativa.
- Las puertas de correctitud (`kernel_tests`, `golden`, `compare`, `consistency`) no tienen evidencia registrada, por lo que no hay garantia documentada de equivalencia con llama.cpp token a token.
- Los benchmarks se midieron en una unica sesion con carga de fondo (load average 2,96-4,23 sobre 32 nucleos); las cifras son un suelo y no un resultado en maquina en reposo.
- El margen frente a llama.cpp se calcula contra el mejor backend disponible, pero los argumentos del servidor llama.cpp ROCm no se registraron, lo que limita la reproducibilidad.
- Limitado al hardware AMD Strix Halo (gfx1151); no hay evidencia de funcionamiento en otras GPUs.
- Sin datos de idiomas soportados ni de sesgos conocidos en la informacion disponible.
- Riesgo de alucinacion: no documentado en la model card; aplica el comportamiento del modelo base Qwen2.5-Omni-3B.
- La licencia MIT del paquete no sustituye a la licencia del modelo base; conviene verificar los terminos de Qwen2.5-Omni-3B para uso comercial.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/1bit-MONSTER/qwen2.5-omni-3b-loom
- Modelo base GGUF: https://huggingface.co/ggml-org/Qwen2.5-Omni-3B-GGUF
- Repositorio de Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
