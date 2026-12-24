# loom-draft/harvardok-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom

## Resumen

`loom-draft/harvardok-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom` es un paquete de despliegue en formato Loom (programas `.loom` y tarjeta `model.json`) generado automaticamente con `loom-port` a partir del checkpoint GGUF cuantizado en Q4_K_M de `harvardok/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF`. No es un modelo entrenado desde cero: es un artefacto de empaquetado que permite ejecutar ese GGUF concreto sobre la pila runtime de AMD ROCm/hrx-system (Loom), orientada a hardware Strix Halo.

El modelo subyacente se presenta como una variante de 27B de la familia Qwen3.8, con supuestas modificaciones de "abliteración" para eliminar rechazos (uncensored), aunque la model card del paquete no documenta el proceso de entrenamiento ni la arquitectura original. El interés actual del repositorio es de infraestructura: demuestra la generacion automatica de presets Loom para GGUF y publica cifras comparativas frente a llama.cpp ROCm en<｜place▁holder▁no▁289｜> AMD Strix Halo a 85 W.

El paquete es un borrador de runtime: la model card advierte de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo y hay que compilar `loom-serve` desde un commit concreto de `loom-port`. El uso real esta limitado a entornos de pruebas y a validacion de la ruta GGUF-a-Loom.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el modelo base se presenta como Qwen3.8-27B; la model card del paquete no detalla si es transformer denso o MoE) |
| Parametros totales | 27B (segun la denominacion del modelo base) |
| Parametros activos | No disponible |
| Longitud de contexto | 40.960 tokens por peticion (preset Loom) |
| Tipos de cuantizacion | Q4_K_M (fichero `RVN-Q4_K_M.gguf`) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programas `.loom` + `model.json` |

## Arquitectura y entrenamiento

La model card del repositorio no describe la arquitectura del modelo base: no indica si es un transformer denso, MoE, hibrido o SSM, ni proporciona numero de capas, dimensiones, tipo de atencion o cabezas. Tampoco hay informacion sobre el dataset de entrenamiento, numero de tokens, composicion del corpus, ni si hubo etapas de RLHF, DPO o post-entrenamiento. El prefijo "Heretic-Abliterated-Uncensored" sugiere una edicion orientada a eliminar comportamientos de rechazo, pero el procedimiento concreto (abliteracion de pesos, fine-tuning adversario u otro) no esta documentado.

Lo unico tecnico verificable es el empaquetado: `loom-port` (commit `85a695125d5336f3c8181ad08d9732ee4263f94f`) ha generado los programas `.loom` contra ROCm/hrx-system `cffb8e5e85` a partir del GGUF `RVN-Q4_K_M.gguf`, sin bucle de LLM en el proceso. La ejecucion se hace con `loom-serve --device=amdgpu://` y `--pool_backing=fixed`, con espera activa (`completion_spin_ns=4294967295`) para las finalizaciones de GPU. No hay decodificacion especulativa: el GGUF no incluye cabecera MTP ni drafter publicado.

## Capacidades

- Generacion de texto conversacional mediante endpoint OpenAI-compatible `/v1/chat/completions`.
- Contexto de hasta 40.960 tokens por peticion, con 1 peticion concurrente y maximo de 4.096 tokens de salida configurados en el preset.
- Tool calling, modo razonamiento (thinking) y ajuste de esfuerzo de razonamiento: estado "no determinado" en la model card.
- Entrada de imagen: no soportada por Loom, pese a que, segun la model card, el modelo upstream la soporta.
- Entrada y salida de audio: no aplicable.
- Muestreo: no determinado.
- Segun el autor del modelo base, es una variante "uncensored", es decir, sin las mitigaciones de rechazo habituales.

## Casos de uso

- Validacion de la ruta de conversion GGUF-a-Loom: comprobar que `loom-port` genera presets funcionales para un GGUF cuantizado Q4_K_M y que `loom-serve` carga el modelo y responde en `/v1/chat/completions`.
- Benchmark de motores de inferencia en AMD Strix Halo: reproducir la comparativa Loom frente a llama.cpp ROCm usando el mismo GGUF, el mismo runner y las mismas metricas de decode y prefill.
- Prototipado de asistentes locales sin censura en un nodo Strix Halo unico: el preset cabe en un equipo Strix Halo a 85 W y ofrece 13,5 tok/s de decodificacion en prompt corto, suficiente para pruebas interactivas de una sola sesion.
- Procesamiento de documentos largos en local: el prefill de 513,2 tok/s con documentos de 2k tokens y el contexto de 40.960 tokens permiten resumir o extraer informacion de documentos extensos en un solo paso de prefill.
- Integracion en Lemonade como provider AMD: el paquete se puede traer con `lemonade pull`, aunque la propia model card advierte de que hacen falta las versiones publicadas que soporten el preset; sirve para validar el flujo de incorporacion de presets Loom a la distribucion.
- Pruebas de regresion de kernels generados: ejecutar los tests `kernel_tests`, `golden`, `compare` y `kl` contra la referencia de llama.cpp en el mismo GGUF, cuando esten disponibles (actualmente "no evidence").

## Benchmarks y rendimiento

Comparativa propia de rendimiento en AMD DevLab Dispatch Strix Halo (runner X2-LA03-S04-D03, Linux, limite de 85 W), Loom frente a llama.cpp ROCm `llamacpp-rocm/b1413`, mismo GGUF, mismos prompts, mediana de 3 sesiones:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 13,5 | +2 % |
| Decode tok/s, contexto 2k | 13,2 | +1 % |
| Decode tok/s, contexto 32k | 11,0 | -4 % |
| Prefill tok/s, documento 1k | 492,9 | +44 % |
| Prefill tok/s, documento 2k | 513,2 | +46 % |
| Prefill tok/s, documento 8k | 508,8 | +43 % |
| Prefill tok/s, documento 16k | 429,0 | +25 % |
| Prefill tok/s, documento 32k | 302,2 | -5 % |
| Decode agregado, 4 streams | No medido | No medido |
| Decodificacion especulativa | No aplicable | No aplicable |

No hay resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las puertas de correctitud (`kernel_tests`, `golden`, `compare`, `kl`) aparecen como "no evidence".

## Requisitos de hardware

- VRAM estimada: no disponible en la model card; el GGUF es Q4_K_M de un modelo de 27B, lo que situa el peso de los parametros en el orden de 15-16 GB, aunque este dato no esta publicado en el repositorio.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), medido en runners DevLab Dispatch a 85 W.
- Cabe en GPU consumer: no confirmado por el autor; el rendimiento publicado corresponde a Strix Halo, no a RTX 4090 ni similares.
- Backends de despliegue: `loom-serve` (hrx-loom 0.3.0 con backports de loom-port `85a695125d`), Lemonade (`lemonade pull`), y llama.cpp ROCm `b1413` como referencia. vLLM y Ollama no aparecen en la informacion disponible.
- Latencia y throughput: ver tabla de benchmarks; decode entre 11,0 y 13,5 tok/s segun contexto, prefill entre 302,2 y 513,2 tok/s segun longitud de documento.
- Configuracion obligatoria: `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`; concurrencia limitada a 1 peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loom-draft/Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom | 27B | 40.960 tokens | Decode 13,5 tok/s, prefill 492,9-513,2 tok/s en Strix Halo 85 W; sin benchmarks de calidad | MIT | Paquete `.loom` para Loom/AMD; borrador de runtime |
| harvardok/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF (modelo base) | 27B | No disponible | Referencia de comparacion (llama.cpp ROCm en el mismo GGUF) | MIT | GGUF publico en Hugging Face |
| llama.cpp ROCm b1413 con el mismo GGUF | 27B | 65.536 tokens (`-c 65536` en la configuracion del benchmark) | Base de la comparativa: Loom +44 a +46 % en prefill 1k-2k, -5 % en prefill 32k, -4 % en decode 32k | MIT | Cliente y servidor open source |

No hay datos de benchmarks de calidad ni de otros modelos de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- Runtime en borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit `85a695125d` de `loom-port`.
- Modelo "uncensored": el autor ha eliminado (o afirma haber eliminado) los mecanismos de rechazo, lo que incrementa el riesgo de generar contenido sensible o inapropiado en produccion.
- Riesgo de alucinacion no evaluado: no hay resultados de MMLU, HumanEval, GSM8K ni de evaluaciones de calidad; las puertas de correctitud de Loom figuran como "no evidence".
- Sin decodificacion especulativa: no hay cabecera MTP en el GGUF ni drafter publicado, por lo que el throughput decode queda limitado a unos 11-13,5 tok/s en Strix Halo.
- Concurrencia de 1 peticion y maximo de 4.096 tokens de salida en el preset: insuficiente para cargas de servicio multiusuario.
- Capacidad de vision desactivada en Loom aunque el modelo upstream la tenga.
- Idiomas soportados no documentados; el comportamiento multilingue es desconocido.
- Tool calling y modo razonamiento sin determinar.
- Licencia MIT en el paquete y en el modelo base, sin restricciones comerciales declaradas, pero el uso comercial de un modelo sin censura requiere revision propia de contenido.
- Rendimiento medido con un unico runner DevLab y con `completion_spin_ns=4294967295`, que consume CPU mientras hay trabajo en GPU; los runners varian entre sesiones.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/loom-draft/harvardok-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom
- Modelo base GGUF: https://huggingface.co/harvardok/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF
- Repositorio Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion del benchmark DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50738534398
