# loom-draft/soyaakinohara-Qwen4-35B-A3B-Uncensored-ja-fixed-MXFP4-loom

## Resumen

`soyaakinohara-Qwen4-35B-A3B-Uncensored-ja-fixed-MXFP4-loom` es un paquete de inferencia en formato Loom (`.loom` y `model.json`) publicado por `loom-draft` para ejecutar el checkpoint GGUF `soyaakinohara/Qwen4-35B-A3B-Uncensored-ja-fixed-MXFP4-GGUF` sobre GPUs AMD, concretamente el APU Strix Halo. No es un modelo entrenado desde cero ni un fine-tune nuevo: es una reempaquetado generado automaticamente con la herramienta `loom-port` (sin LLM en el bucle) que traduce los pesos GGUF a programas `.loom` compatibles con el runtime `hrx-loom`/`hrx-system` de ROCm.

El modelo subyacente es un Qwen4 de 35B de parametros totales con 3B activos (arquitectura MoE, segun la nomenclatura A3B) en una variante "Uncensored" y con ajuste para japones ("ja-fixed"), cuantizada en MXFP4. La relevancia de este paquete reside en que demuestra la ejecucion de un MoE de 35B en un APU AMD Strix Halo a 85 W con velocidades de decodificacion en torno a 45 tokens/s, superando a llama.cpp ROCm en decodificacion aunque con un prefill mucho mas lento.

El estado del proyecto es de borrador: el runtime necesario no esta incluido en la version publicada de `hrx-loom` 0.3.0 ni en Lemonade, y el propio autor indica que hay que compilar `loom-serve` desde un commit concreto de `loom-port`. Las pruebas de correccion (`kernel_tests`, `golden`, `compare`) no presentan evidencia en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (nomenclatura Qwen4-35B-A3B; detalles internos no disponibles) |
| Parametros totales | 35B (segun nombre del checkpoint) |
| Parametros activos | 3B (segun nombre del checkpoint, sufijo A3B) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | MXFP4 (GGUF de origen) |
| Idiomas soportados | no disponible (el sufijo "ja" sugiere ajuste para japones, sin detalle) |
| Licencia | MIT |
| Formato de pesos | GGUF de origen; empaquetado como programas `.loom` + `model.json` |
| Concurrencia | 1 peticion concurrente |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| API | Compatible OpenAI `/v1/chat/completions` |

## Arquitectura y entrenamiento

No hay informacion en la model card sobre la arquitectura interna del checkpoint Qwen4-35B-A3B (numero de capas, dimension de atencion, mecanismo de enrutamiento del MoE, ni si emplea atencion lineal o hibrida). El nombre indica una mezcla de expertos con 35B totales y 3B activos, lo que encaja con la familia Qwen de modelos MoE dispersos. Tampoco hay datos sobre el dataset de entrenamiento, numero de tokens, proceso de RLHF/DPO ni sobre el procedimiento de "uncensoring" o el ajuste japones ("ja-fixed") aplicado por el autor del checkpoint base.

El paquete Loom en si no modifica los pesos: `loom-port` genera codigo de ejecucion (kernels y programas `.loom`) a partir del GGUF original. Las innovaciones relevantes son de runtime: espera activa de finalizacion GPU (`completion_spin_ns=4294967295`) y pool de memoria fijo (`--pool_backing=fixed`) para reducir latencia de decodificacion. La model card indica que no hay cabeza MTP en el GGUF ni drafter publicado, por lo que la decodificacion especulativa no aplica.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI.
- Contexto de hasta 40.960 tokens por peticion, adecuado para documentos largos.
- Soporte de tool calling: no determinado.
- Razonamiento / modo thinking: no determinado.
- Esfuerzo de razonamiento configurable: no determinado.
- Entrada de imagen: no soportada en Loom (aunque el modelo upstream la soporta).
- Entrada/salida de audio: no determinado.
- Capacidades multilingues: no disponibles; el sufijo "ja" del checkpoint sugiere enfasis en japones.
- Concurrencia: 1 peticion simultanea.
- Salida maxima: 4.096 tokens.
- Decodificacion especulativa: no aplicable.

## Casos de uso

- Inferencia local en APU AMD Strix Halo: el paquete esta disenado para ejecutar un MoE de 35B en un APU de 85 W con decodificacion de ~45 tokens/s, util para prototipos y desarrollo en portatiles o mini-PCs con GPU integrada AMD.
- Asistentes conversacionales con contexto largo: con 40.960 tokens por peticion se pueden mantener conversaciones multi-turno extensas o procesar documentos de hasta ~32k tokens, aunque el prefill medido (~265-269 tokens/s) penaliza la carga inicial.
- Generacion de texto en japones: el checkpoint base incluye ajuste "ja-fixed", por lo que es la opcion natural para tareas en japones dentro de este ecosistema.
- Evaluacion de runtimes alternativos a llama.cpp: el paquete sirve como banco de pruebas para comparar Loom frente a llama.cpp ROCm en el mismo GGUF y hardware (decodificacion +13-19 %, prefill -74/-77 %).
- Experimentacion con modelos sin censura: la variante "Uncensored" del checkpoint base permite explorar respuestas sin filtros en entornos de investigacion controlados, sujeto a la licencia MIT.
- Integracion via API OpenAI: al exponer `/v1/chat/completions`, se puede conectar a clientes y frameworks que hablen este protocolo una vez compilado `loom-serve`.
- Servicio de un solo usuario: con concurrencia 1, encaja en escenarios de escritorio o estacion de trabajo individual mas que en servicios multiusuario.

## Benchmarks y rendimiento

La model card incluye mediciones del runtime Loom frente a llama.cpp ROCm `b1413` sobre AMD DevLab Dispatch Strix Halo a 85 W, con el mismo GGUF y los mismos prompts (mediana de 3 sesiones):

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decode, prompt corto | 45,7 | +14 % |
| Decode, contexto 2k | 45,1 | +13 % |
| Decode, contexto 32k | 45,1 | +19 % |
| Prefill, documento 1k | 265,3 | -74 % |
| Prefill, documento 2k | 267,0 | -75 % |
| Prefill, documento 8k | 265,0 | -77 % |
| Prefill, documento 16k | 269,1 | -76 % |
| Prefill, documento 32k | 268,4 | -75 % |
| 4 streams, decode agregado | no medido | no aplica |
| Decodificacion especulativa | no aplica | no aplica |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las puertas de correccion (`kernel_tests`, `golden`, `compare`) figuran sin evidencia en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es un MoE de 35B en MXFP4 (~4 bits por peso, del orden de 18-20 GB de pesos, estimacion no confirmada por el autor). El preset esta disenado para Strix Halo, que comparte memoria unificada entre CPU y GPU.
- GPU recomendadas: AMD Strix Halo (APU con memoria unificada) es el unico hardware validado en la model card. No se reportan pruebas en A100, H100 ni RTX 4090.
- Compatibilidad con GPU consumer: no hay datos para NVIDIA; el runtime Loom es especifico de AMD/ROCm y el paquete esta etiquetado `strix-halo`.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `85a695125d` de `loom-port`), Lemonade (`lemonade pull`), y `loom-fetch` para descarga. La version publicada de `hrx-loom` 0.3.0 no sirve estos programas.
- Latencia y throughput: decodificacion ~45 tokens/s y prefill ~265-269 tokens/s en Strix Halo a 85 W segun la tabla anterior; con concurrencia 1 y salida maxima de 4.096 tokens.

## Comparativa con modelos similares

| Aspecto | Este paquete (Qwen4-35B-A3B MXFP4 Loom) | llama.cpp ROCm sobre el mismo GGUF | Modelos Qwen MoE de la misma familia |
|---|---|---|---|
| Parametros | 35B totales / 3B activos | 35B totales / 3B activos | no disponible |
| Contexto | 40.960 tokens (preset) | 65.536 tokens (`-c 65536` en la comparativa) | no disponible |
| Decode (Strix Halo 85 W) | 45,1-45,7 tok/s | 13-19 % inferior | no disponible |
| Prefill (Strix Halo 85 W) | 265-269 tok/s | 74-77 % superior | no disponible |
| Licencia | MIT | MIT (mismo checkpoint) | no disponible |
| Disponibilidad | Borrador; requiere compilar `loom-serve` | Estable (`llamacpp-rocm/b1413`) | no disponible |

No se dispone de datos comparativos frente a otros modelos de 35B o MoE de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Estado de borrador: el runtime necesario no esta en `hrx-loom` 0.3.0 ni en Lemonade; hay que compilar `loom-serve` desde un commit concreto de `loom-port`.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden` y `compare` no tienen resultados publicados, por lo que no hay garantia de que la salida coincida con llama.cpp.
- Prefill muy lento: entre 74 % y 77 % inferior a llama.cpp, lo que penaliza cargas de contexto largo y aplicaciones interactivas con documentos extensos.
- Concurrencia limitada a 1 peticion; no apto para servicios multiusuario sin cambios.
- Salida maxima de 4.096 tokens por peticion en el preset.
- Sin soporte de imagen en Loom, pese a que el modelo upstream la soporta.
- Tool calling, modo thinking y sampling no determinados; no asumir compatibilidad con pipelines de agentes.
- Variante "Uncensored": puede generar contenido sensible; requiere filtros o politicas de uso en produccion.
- Licencia MIT del empaquetado; la licencia del checkpoint base debe verificarse en su propia ficha.
- Idiomas y sesgos no documentados.
- Hardware validado unicamente en AMD Strix Halo; sin datos para NVIDIA u otras GPUs AMD.
- Riesgo de alucinacion no evaluado (sin benchmarks de calidad publicados).

## Enlaces

- Paquete Loom en Hugging Face: https://huggingface.co/loom-draft/soyaakinohara-Qwen4-35B-A3B-Uncensored-ja-fixed-MXFP4-loom
- Checkpoint GGUF base: https://huggingface.co/soyaakinohara/Qwen4-35B-A3B-Uncensored-ja-fixed-MXFP4-GGUF
- Repositorio `loom-port`: https://github.com/loom-fun/loom-port
- Commit usado (`85a695125d`): https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Repositorio `hrx-system` (ROCm): https://github.com/ROCm/hrx-system
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade Server: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50643430474
- `info.json` con datos brutos de rendimiento: https://huggingface.co/loom-draft/soyaakinohara-Qwen4-35B-A3B-Uncensored-ja-fixed-MXFP4-loom/blob/main/info.json
