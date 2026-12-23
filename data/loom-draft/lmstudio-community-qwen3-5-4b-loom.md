# loom-draft/lmstudio-community-Qwen3.5-4B-loom

## Resumen

`loom-draft/lmstudio-community-Qwen3.5-4B-loom` es un paquete de despliegue para el runtime AMD Loom (ecosistema `hrx-system`/`hrx-loom`) que empaqueta el checkpoint GGUF `Qwen3.5-4B-Q4_K_M.gguf` de `lmstudio-community/Qwen3.5-4B-GGUF`. No es un modelo entrenado desde cero: es una conversion del GGUF original a un formato de programas `.loom` mas una tarjeta `model.json`, generada con la herramienta `loom-port` (sin LLM en el bucle) contra la revision `cffb8e5e85` de `ROCm/hrx-system`.

El objetivo es servir el modelo Qwen3.5 de 4B parametros cuantizado en Q4_K_M sobre GPUs AMD Strix Halo (APUs con memoria unificada) mediante `loom-serve` o Lemonade, con una API compatible con OpenAI (`/v1/chat/completions`). La relevancia actual es que el paquete incluye mediciones de rendimiento frente a llama.cpp ROCm en el mismo hardware, mostrando ventajas en prefill (hasta +56 % en documentos de 1k tokens) y paridad en decodificacion.

El paquete esta marcado como runtime en borrador: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlo, y es necesario compilar `loom-serve` desde el commit concreto de `loom-port`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada del modelo base Qwen3.5-4B; detalles finos no disponibles) |
| Parametros totales | 4B (segun nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (configurado en el preset Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF empaquetado en formato `.loom`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF original empaquetado como programas `.loom` + `model.json` |
| Concurrencia | 1 peticion concurrente |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.5-4B, un transformer de 4.000 millones de parametros distribuido por el equipo Qwen y empaquetado en GGUF por `lmstudio-community`. La ficha no proporciona detalles sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO; esos datos corresponden a la model card del modelo base, no incluida aqui.

La innovacion tecnica de este repositorio no esta en el modelo sino en el runtime: `loom-port` genera programas `.loom` especificos para el backend ROCm/hrx-system que ejecutan el GGUF sin modificarlo. El paquete usa un pool de memoria fijo (`--pool_backing=fixed`) y espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`), ajustes que mejoran el rendimiento en Strix Halo a costa de consumo de CPU. No hay cabecera MTP ni drafter publicado para este modelo exacto, por lo que la decodificacion especulativa no esta disponible.

## Capacidades

- Generacion de texto conversacional via API OpenAI-style (`/v1/chat/completions`).
- Ventana de contexto de 40.960 tokens por peticion, adecuada para documentos largos.
- Capacidad multimodal de imagen: el modelo upstream la soporta, pero Loom no la expone (marcado como no soportado).
- Tool calling: estado no determinado en la documentacion del paquete.
- Razonamiento / modo thinking: estado no determinado (el modelo base Qwen3.5 usa etiquetas think, pero el paquete no confirma su exposicion).
- Sampling: no determinado.
- Concurrencia: limitada a 1 peticion simultanea en el preset.
- Audio: no aplica.

## Casos de uso

- Inferencia local en APUs AMD Strix Halo: el paquete esta optimizado para GPUs con memoria unificada de AMD, permitiendo ejecutar un modelo de 4B en Q4_K_M sin GPU dedicada, con `loom-serve` o Lemonade.
- Procesamiento de documentos largos: con 40.960 tokens de contexto y un prefill medido de 2.766,7 tok/s en documentos de 2k, es adecuado para resumir o extraer informacion de contratos, informes o articulos extensos en local.
- Asistentes conversacionales de un solo usuario: la API compatible con OpenAI permite integrarlo en clientes tipo chat sin adaptar codigo, aunque la concurrencia de 1 limita su uso a escenarios personales o de desarrollo.
- Prototipado de agentes en local: si el tool calling se confirma operativo (estado no determinado), podria usarse en pipelines de agentes de un solo hilo para tareas de codigo o consultas estructuradas.
- Evaluacion comparativa de runtimes: el paquete sirve como banco de pruebas reproducible para comparar Loom frente a llama.cpp ROCm en el mismo GGUF y hardware, con metricas de decode y prefill publicadas.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia MIT del paquete facilita su integracion en productos internos o comerciales, siempre que se respete la licencia del modelo base.
- Educacion e investigacion sobre compilacion de kernels: los programas `.loom` generados por `loom-port` son un ejemplo practico de portabilidad de GGUF a un runtime especifico de GPU AMD.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo (runner X2-LA03-S03-D01, limite de 85 W) frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF y los mismos prompts:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 70,0 | +3 % |
| Decode tok/s, contexto 2k | 67,0 | +3 % |
| Decode tok/s, contexto 32k | 50,4 | +2 % |
| Prefill tok/s, documento 1k | 2.718,4 | +56 % |
| Prefill tok/s, documento 2k | 2.766,7 | +50 % |
| Prefill tok/s, documento 8k | 2.551,5 | +37 % |
| Prefill tok/s, documento 16k | 2.005,0 | +16 % |
| Prefill tok/s, documento 32k | 1.365,2 | -9 % |
| 4 streams, decode agregado | no medido | no disponible |
| Decodificacion especulativa | no aplica | no aplica |

Metodologia: mediana de 3 sesiones, sin ajuste fino en ninguno de los dos motores, Loom con espera activa de GPU, llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`. Medicion del 2026-12-20. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; un modelo de 4B en Q4_K_M ocupa aproximadamente 2,5-3 GB de pesos, pero el paquete no publica cifra oficial.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), unica plataforma validada en las mediciones.
- Cabe en GPU consumer: si, en GPUs con al menos 4 GB de VRAM o en APUs con memoria unificada; no se han publicado pruebas en NVIDIA ni en GPUs AMD discretas.
- Opciones de despliegue: `loom-serve` (compilado desde `loom-port` commit `85a695125d`) o Lemonade (`lemonade pull loom-draft/lmstudio-community-Qwen3.5-4B-loom`). llama.cpp y Ollama no pueden servir el formato `.loom` directamente, aunque si el GGUF original.
- Throughput estimado: 70 tok/s de decode en prompt corto, 50,4 tok/s a 32k de contexto, 2.718 tok/s de prefill en documentos de 1k en Strix Halo a 85 W.
- Latencia: no disponible de forma explicita.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/lmstudio-community-Qwen3.5-4B-loom` | 4B | 40.960 | 70 tok/s decode en Strix Halo | MIT | Formato `.loom` para Loom/Lemonade |
| `lmstudio-community/Qwen3.5-4B-GGUF` | 4B | no disponible | Referencia llama.cpp en las mediciones | no disponible en esta ficha | GGUF estandar, compatible con llama.cpp, Ollama, LM Studio |
| llama.cpp ROCm `b1412` sirviendo el mismo GGUF | 4B | 65.536 en la configuracion medida | Base de comparacion (Loom +2-3 % en decode, hasta +56 % en prefill 1k) | MIT (llama.cpp) | Binario ROCm multiplataforma |

## Limitaciones y advertencias

- Runtime en borrador: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas; hay que compilar `loom-serve` desde el commit `85a695125d` de `loom-port`.
- Correctness sin evidencias: las puertas `kernel_tests`, `golden`, `compare` y `kl` aparecen como "no evidence" en la model card, por lo que no hay garantia publicada de que la salida coincida token a token con llama.cpp.
- Concurrencia de 1 peticion: no apto para cargas multiusuario sin multiples instancias.
- Sin soporte de imagen en Loom aunque el modelo base la soporte.
- Tool calling y modo thinking en estado no determinado.
- Solo validado en AMD Strix Halo; el rendimiento en otras GPUs no esta medido.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; son los tipicos de un modelo de 4B.
- Idiomas soportados no disponibles; no se garantiza calidad multilingue.
- Licencia MIT del paquete, pero conviene verificar la licencia del modelo base Qwen3.5-4B antes de uso comercial.
- El margen de -9 % en prefill de 32k indica que Loom pierde frente a llama.cpp en contextos muy largos.
- La cuantizacion Q4_K_M implica perdida de precision frente a pesos en f16/bf16; no hay evaluaciones de calidad publicadas para esta cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/lmstudio-community-Qwen3.5-4B-loom
- Modelo base GGUF: https://huggingface.co/lmstudio-community/Qwen3.5-4B-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50582935200
- Nota: los resultados de busqueda web devueltos corresponden a Loom (la plataforma de grabacion de video) y a la marca de ropa Loom, no relacionados con este runtime; se descartan como fuentes.
