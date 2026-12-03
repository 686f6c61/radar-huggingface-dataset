# loom-fun/RecursiveSI-flint-v1.1-int4-loom

## Resumen

RecursiveSI-flint-v1.1-int4-loom es un paquete de despliegue para el checkpoint de pesos `RecursiveSI/flint-v1.1-int4`, publicado por el usuario `loom-fun` bajo licencia MIT. No se trata de un modelo entrenado desde cero, sino de una distribucion en formato Loom (programas `.loom` y una tarjeta `model.json`) que permite servir el checkpoint original sin modificarlo en GPUs AMD mediante el runtime `hrx-loom`. El paquete se genero con el flujo de trabajo `loom-skills` sobre una AMD Radeon AI PRO R9700.

El checkpoint subyacente es un modelo de mezcla de expertos (MoE), segun se deduce de la metodologia de roofline del autor, cuantizado a int4 y con una longitud de contexto nativa de 262.144 tokens. El paquete Loom limita el servicio a 36.864 tokens por peticion cuando se ejecuta con un presupuesto de memoria de 34.000.000.000 bytes en la R9700, y admite hasta 4 peticiones concurrentes con un maximo de 4.096 tokens de salida por defecto.

La relevancia de esta publicacion es fundamentalmente de infraestructura: demuestra un camino de despliegue alternativo a llama.cpp para hardware AMD ROCm, con mejoras declaradas de hasta el 98 % en prefill y del 70 % en decodificacion en prompts cortos frente a llama.cpp ROCm. No se publican datos sobre el entrenamiento del modelo base, su composicion de datos ni sus benchmarks de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), segun la metodologia de roofline del autor; detalles del transformer no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens nativos; 36.864 tokens por peticion en la configuracion de servicio publicada (R9700, 34 GB de presupuesto) |
| Tipos de cuantizacion | int4 (checkpoint base `flint-v1.1-int4`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`model-00000.safetensors`) empaquetado como programa Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

El paquete no incluye informacion sobre la arquitectura interna del checkpoint base mas alla de que es un modelo de mezcla de expertos: la seccion de roofline del autor menciona explicitamente que el techo de 4 streams "asume que los cuatro streams enrutan a los mismos expertos". El checkpoint esta cuantizado a int4 y el paquete Loom no altera los pesos, solo los empaqueta con kernels generados para el backend AMD (gfx1201, RDNA4). No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones de atencion.

El valor tecnico anadido esta en el runtime: `hrx-loom` 0.2.0 genera kernels especificos para la GPU y los valida contra implementaciones de referencia (51/51 tests de kernel superados) y contra una referencia de llama.cpp sobre el mismo GGUF, con comparacion token a token y verificacion de consistencia bajo concurrencia. El paquete declara soporte de espera activa de completaciones GPU (`completion_spin_ns=4294967295`), que es la configuracion usada en las mediciones de rendimiento.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Razonamiento con modo "thinking" siempre activo (etiquetas think en la salida); no existe control de esfuerzo de razonamiento.
- Tool calling estilo OpenAI: acepta `tools` y devuelve `tool_calls`.
- Muestreo configurable: `temperature`, `top_p`, `top_k` y `seed`.
- Concurrencia de hasta 4 peticiones simultaneas con consistencia verificada frente a ejecuciones aisladas.
- Procesamiento de documentos largos de hasta 32k tokens en prefill (medido) y contexto de peticion de 36.864 tokens.
- Sin soporte de vision, audio ni decodificacion especulativa (no hay cabeza MTP en el GGUF ni drafter publicado para este modelo).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue de inferencia en GPUs AMD Radeon AI PRO R9700: el paquete esta pensado para servir el checkpoint en hardware ROCm con un presupuesto de memoria acotado (34 GB) y un comando de arranque reproducible, lo que facilita entornos con GPUs AMD en lugar de NVIDIA.
- Asistentes conversacionales con contexto largo: con 36.864 tokens por peticion y prefill medido de 4.479 tok/s a 32k, es adecuado para resumir o consultar documentos extensos en una sola pasada.
- Agentes con tool calling: la API expone `tools` y `tool_calls` estilo OpenAI, de modo que se puede integrar en frameworks de agentes existentes sin adaptadores propietarios.
- Razonamiento multi-paso con modo thinking: util para tareas de analisis donde se quiere traza de razonamiento, aunque sin control de esfuerzo (siempre activo, con coste de tokens asociado).
- Servicio multi-usuario ligero: 4 streams concurrentes con 424,4 tok/s agregados permiten atender un pequeno equipo o un backend de prototipado sin colas largas.
- Evaluacion comparativa de runtimes: el paquete incluye mediciones frente a llama.cpp ROCm con la misma maquina y prompts, por lo que sirve como banco de pruebas para decidir motor de inferencia en AMD.
- Prototipado de pipelines RAG: el prefill de 6.923 tok/s a 2k y 6.946 tok/s a 8k hace viable inyectar contextos recuperados de tamano medio en cada consulta.

## Benchmarks y rendimiento

Rendimiento de inferencia medido en Intel Core i9-14900KF + AMD Radeon AI PRO R9700, Ubuntu 26.04, frente a llama.cpp ROCm b1396 con el mismo GGUF:

| Metrica | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 167,2 | +70 % | 45 % |
| Decode tok/s, contexto 2k | 152,8 | +64 % | 44 % |
| Decode tok/s, contexto 32k | 111,7 | +34 % | 48 % |
| Prefill tok/s, documento 1k | 5.062,6 | +50 % | 11 % |
| Prefill tok/s, documento 2k | 6.923,0 | +95 % | 16 % |
| Prefill tok/s, documento 8k | 6.946,6 | +93 % | 18 % |
| Prefill tok/s, documento 16k | 6.298,1 | +98 % | 19 % |
| Prefill tok/s, documento 32k | 4.479,1 | +67 % | 18 % |
| 4 streams, decode agregado | 424,4 | +46 % | 30 % |
| Decodificacion especulativa, tokens aceptados | n/a | n/a | n/a |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el paquete se probo con un presupuesto de 34.000.000.000 bytes (34 GB) en una Radeon AI PRO R9700 de 32 GB; el checkpoint int4 completo no se detalla, pero el limite de contexto por peticion depende del presupuesto configurado.
- GPU objetivo: AMD Radeon AI PRO R9700 (gfx1201, RDNA4, 32 GB, 2,35 GHz, 613 GB/s, 214 TFLOP/s segun el roofline del autor). No se documenta compatibilidad con otras GPUs AMD ni con NVIDIA.
- GPU de consumo: no hay datos de que quepa en GPUs de consumo; el paquete esta generado y validado para una GPU de estacion de trabajo AMD.
- Despliegue: `pipx install "hrx-loom[hf]==0.2.0"`, seguido de `loom-fetch` para materializar el paquete y `loom-serve` con `--device=amdgpu://`, `--memory_bytes`, `--state_slab_bytes` y `--weight_slab_bytes`. Expone API compatible con OpenAI en el puerto 8080. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Throughput y latencia: 167,2 tok/s en decodificacion de prompt corto, 111,7 tok/s a 32k de contexto y 424,4 tok/s agregados con 4 streams; prefill entre 4.479 y 6.946 tok/s segun tamano del documento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato/despliegue | Notas |
|---|---|---|---|---|---|
| RecursiveSI-flint-v1.1-int4-loom | no disponible (MoE, int4) | 262.144 nativos; 36.864 por peticion en R9700 | MIT | Loom (`.loom` + safetensors) sobre `hrx-loom` | Optimizado para AMD R9700; +34 % a +98 % vs llama.cpp ROCm en las metricas medidas |
| RecursiveSI/flint-v1.1-int4 (checkpoint base) | no disponible (MoE, int4) | 262.144 | MIT (heredada) | safetensors | Mismos pesos sin empaquetar; requiere otro motor de inferencia |
| llama.cpp ROCm b1396 con el mismo GGUF | no disponible | 35.024 configurados en la prueba (`-c 35024`) | MIT | GGUF | Referencia de comparacion del autor; menor throughput en todas las filas medidas |

No se dispone de datos de benchmarks de calidad que permitan comparar frente a modelos de la misma categoria por capacidad.

## Limitaciones y advertencias

- El paquete no documenta sesgos conocidos, riesgos de alucinacion ni evaluaciones de seguridad del checkpoint base; se desconoce su comportamiento en dominios sensibles.
- Idiomas soportados no disponibles: no se puede garantizar calidad fuera del idioma o idiomas con los que se entreno el modelo original.
- El contexto efectivo en produccion queda limitado a 36.864 tokens por peticion con el presupuesto de 34 GB en la R9700, muy por debajo de los 262.144 nativos; ampliarlo exige mas memoria.
- El modo thinking esta siempre activo y no hay control de esfuerzo: incrementa tokens de salida y latencia sin posibilidad de desactivarlo por peticion.
- Sin vision, audio ni decodificacion especulativa; el maximo de salida por defecto es 4.096 tokens.
- Solo se valida en AMD Radeon AI PRO R9700 con `hrx-loom` 0.2.0; el soporte en otras GPUs AMD o en NVIDIA no esta documentado.
- Las mediciones de rendimiento son medianas de 1-2 sesiones (1 en el caso de 4 streams) en una maquina concreta, sin barrido de ajustes en ninguno de los dos motores; los margenes deben tomarse como orientativos.
- Licencia MIT permite uso comercial, pero la responsabilidad sobre el checkpoint base y su procedencia recae en el usuario; verificar la licencia del modelo original antes de desplegar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/loom-fun/RecursiveSI-flint-v1.1-int4-loom
- Checkpoint base: https://huggingface.co/RecursiveSI/flint-v1.1-int4
- Runtime Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Resultados de busqueda web: no relevantes (corresponden a Loom Inc. y a la marca de ropa Loom, sin relacion con este modelo).
