# loom-draft/tracinginsights-tif1-lfm3-runs-loom

## Resumen

`tracinginsights-tif1-lfm3-runs-loom` es un paquete de inferencia en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por `loom-port` a partir del checkpoint GGUF sin modificar `tracinginsights/tif1-lfm3-runs`, un fine-tuning del modelo LFM3 de Liquid AI cuantizado en Q4_0. No es un modelo nuevo: es un artefacto de portabilidad que traduce los pesos GGUF a programas ejecutables sobre el runtime `hrx-system` de AMD (ROCm), orientado especificamente a GPUs Strix Halo (APU con memoria unificada).

El paquete se publica como borrador experimental y su interes es doble: por un lado, permite ejecutar el modelo base en hardware AMD Strix Halo mediante `loom-serve` o Lemonade; por otro, documenta una comparativa de rendimiento frente a llama.cpp ROCm en el mismo GGUF y el mismo runner, con margenes negativos de entre el 12 % y el 75 % segun la fase (decode o prefill). La licencia es MIT y la longitud de contexto servida es de 40.960 tokens por peticion, con una sola peticion concurrente y un maximo de 4.096 tokens de salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM3; el paquete Loom no documenta la arquitectura interna) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_0 (GGUF `ablit/ABL-own/model-Q4_0.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado en programas `.loom` + `model.json` |

## Arquitectura y entrenamiento

El modelo subyacente es `tracinginsights/tif1-lfm3-runs`, un fine-tuning de la familia LFM3 de Liquid AI, segun indica la etiqueta `base_model` de Hugging Face. La model card de este paquete no describe la arquitectura del modelo base, ni el numero de tokens de entrenamiento, ni si hubo RLHF, DPO u otras etapas de alineamiento; toda esa informacion queda fuera del alcance de la documentacion disponible.

La innovacion tecnica del paquete no esta en el modelo sino en el runtime: `loom-port` (commit `85a695125d`) genera programas `.loom` a partir del GGUF sin modificar y los ejecuta sobre `hrx-system` (ROCm) con `loom-serve`. El paquete es un borrador: la version publicada de `hrx-loom` 0.3.0 y Lemonade no pueden servirlo todavia, y hay que compilar `loom-serve` desde el mismo commit de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`. No hay cabecera MTP en el GGUF ni drafter publicado para este modelo, por lo que la decodificacion especulativa no esta disponible.

## Capacidades

- Generacion de texto en formato chat mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, suficiente para documentos largos y conversaciones multi-turno extensas.
- Concurrencia de 1 peticion simultanea; no hay soporte documentado de batching ni de multiples streams en el preset publicado.
- Maximo de 4.096 tokens de salida por peticion (preset `max_tokens`).
- Tool calling: no determinado.
- Razonamiento / modo thinking: no determinado.
- Entrada de imagen: no determinada.
- Entrada o salida de audio: no determinada.
- Muestreo: no determinado.
- Idiomas: no disponibles.

## Casos de uso

- Servicio de chat local en APU AMD Strix Halo: el paquete se sirve con `loom-serve` sobre `amdgpu://` y expone un endpoint OpenAI-compatible en `127.0.0.1:8080`, lo que permite integrarlo con clientes que ya hablan ese protocolo sin adaptadores adicionales.
- Analisis de documentos largos de hasta 40.960 tokens: el contexto servido permite pasar informes, trazas o expedientes completos en una sola peticion, con la salvedad de que el prefill a 16k–32k tokens cae a 1.842,5 y 1.038,8 tok/s respectivamente frente a llama.cpp.
- Evaluacion comparativa de runtimes en hardware AMD: el paquete incluye `info.json` con los datos brutos de throughput y la metodologia, lo que lo convierte en un banco de pruebas reproducible para medir Loom frente a llama.cpp ROCm sobre el mismo GGUF.
- Generacion de codigo o texto tecnico en entornos sin GPU NVIDIA: al depender solo de ROCm y de memoria unificada, es una alternativa para estaciones de trabajo con APU Strix Halo donde no hay CUDA disponible.
- Prototipado de pipelines de agentes con contexto largo: la ventana de 40.960 tokens permite mantener historial de herramientas y estado de tarea, aunque el soporte de tool calling no esta verificado y habria que validarlo antes de produccion.
- Despliegue en Lemonade: el paquete se instala con `lemonade pull loom-draft/tracinginsights-tif1-lfm3-runs-loom`, pensado para usuarios que ya gestionan modelos locales desde esa interfaz, con la limitacion de que la version publicada de Lemonade aun no puede servirlo.

## Benchmarks y rendimiento

Rendimiento medido en runners AMD DevLab Dispatch Strix Halo a 85 W, comparado con llama.cpp ROCm `llamacpp-rocm/b1413` sobre el mismo GGUF, los mismos prompts y el mismo runner. Valores en tokens por segundo; margen calculado como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 129,8 | -12 % |
| Decode tok/s, contexto 2k | 125,9 | -13 % |
| Decode tok/s, contexto 32k | 100,4 | -12 % |
| Prefill tok/s, documento 1k | 5.240,0 | -14 % |
| Prefill tok/s, documento 2k | 4.512,7 | -27 % |
| Prefill tok/s, documento 8k | 2.902,3 | -50 % |
| Prefill tok/s, documento 16k | 1.842,5 | -62 % |
| Prefill tok/s, documento 32k | 1.038,8 | -75 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplica | no aplica |

Metodologia: mediana de 6 sesiones (mediana de 3 muestras para `decode_32k` y `prefill_8k`, 4 muestras para `decode_2k`, una muestra para el resto). Loom servido con espera activa (`completion_spin_ns=4294967295`) y `--pool_backing=fixed`; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`. Sin barrido de ajuste en ninguno de los dos motores. El margen de ±3 % se considera empate. Medicion del 2026-12-20 en un runner X2-LA03-S04-D07. El roofline no se calculo.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el paquete esta orientado a Strix Halo, que usa memoria unificada en lugar de VRAM dedicada, y la model card no publica el consumo de memoria del preset.
- GPU recomendadas: AMD Strix Halo (APU con memoria unificada) es el unico hardware documentado en las mediciones.
- Compatibilidad con GPU de consumo: no disponible; no hay datos para RTX 4090, A100, H100 ni otras GPU.
- Opciones de despliegue: `loom-serve` (compilado desde `loom-port` commit `85a695125d` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), `loom-fetch` para descargar el paquete (`pipx install "hrx-loom[hf]==0.3.0"`) y Lemonade (`lemonade pull loom-draft/tracinginsights-tif1-lfm3-runs-loom`). La version publicada de `hrx-loom` 0.3.0 y Lemonade no pueden servirlo todavia.
- Latencia y throughput: decode de 129,8 tok/s con prompt corto, 125,9 tok/s a 2k de contexto y 100,4 tok/s a 32k; prefill de 5.240 tok/s con 1k y 1.038,8 tok/s con 32k, todo a 85 W en Strix Halo.
- Concurrencia: 1 peticion simultanea; el rendimiento con 4 streams no se midio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `loom-draft/tracinginsights-tif1-lfm3-runs-loom` | no disponible | 40.960 | MIT | `.loom` + `model.json` | Paquete Loom para Strix Halo; 12–75 % por debajo de llama.cpp ROCm |
| `tracinginsights/tif1-lfm3-runs` (base) | no disponible | no disponible | no disponible | GGUF | Checkpoint original del que deriva este paquete |
| llama.cpp ROCm b1413 sobre el mismo GGUF | no disponible | 65.536 (`-c 65536`) | no disponible | GGUF | Referencia de rendimiento en la comparativa; sirve el mismo modelo |
| LFM3 (familia de Liquid AI) | no disponible | no disponible | no disponible | no disponible | Familia base del fine-tuning; sin datos concretos en la informacion disponible |

## Limitaciones y advertencias

- Es un borrador de runtime: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir el paquete; hay que compilar `loom-serve` desde un commit concreto de `loom-port`.
- Rendimiento inferior a llama.cpp ROCm en todas las filas medidas, con la brecha creciendo con la longitud del prompt: -14 % en prefill de 1k frente a -75 % en prefill de 32k.
- Correctness sin evidencia: las puertas `kernel_tests`, `golden`, `compare` y `kl` aparecen como "no evidence" en la model card, por lo que no hay verificacion publicada de que los kernels generados reproduzcan fielmente la matematica del modelo.
- Concurrencia limitada a 1 peticion simultanea en el preset publicado; el rendimiento con 4 streams no se midio.
- Sin decodificacion especulativa: el GGUF no tiene cabecera MTP y no hay drafter publicado para este modelo.
- Tool calling, razonamiento, vision, audio y muestreo figuran como "not determined"; no deben asumirse en produccion sin validacion previa.
- Idiomas soportados no disponibles: no hay informacion sobre cobertura multilingue.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Licencia MIT declarada en los metadatos, pero la licencia del modelo base no aparece en la informacion proporcionada; conviene verificarla antes de uso comercial.
- Mediciones realizadas en runners DevLab que varian entre sesiones, a 85 W y sin barrido de ajuste; los margenes de ±3 % se consideran empate.
- La fecha de creacion del repositorio (2026-12-15) y la de las mediciones (2026-12-20) son posteriores a la fecha actual, lo que sugiere que los metadatos pueden ser inconsistentes o que el paquete es muy reciente; conviene comprobar la vigencia de los enlaces.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/tracinginsights-tif1-lfm3-runs-loom
- Modelo base: https://huggingface.co/tracinginsights/tif1-lfm3-runs
- Repositorio `loom-port`: https://github.com/loom-fun/loom-port
- Commit de `loom-port` usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Runtime `hrx-system` (ROCm): https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50648823197
