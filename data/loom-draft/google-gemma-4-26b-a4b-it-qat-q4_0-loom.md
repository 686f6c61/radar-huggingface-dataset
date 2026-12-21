# loom-draft/google-gemma-4-26B-A4B-it-qat-q4_0-loom

## Resumen

`loom-draft/google-gemma-4-26B-A4B-it-qat-q4_0-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF sin modificar `google/gemma-4-26B-A4B-it-qat-q4_0-gguf` de Google. Lo publica el usuario `loom-draft` y se genera con la herramienta `loom-port` (solo el generador, sin LLM en el bucle), orientada al runtime `hrx-system` de ROCm sobre GPUs AMD, en concreto Strix Halo.

El modelo subyacente es Gemma 4 26B-A4B, una variante MoE (26B de parametros totales y 4B activos, segun la nomenclatura A4B) en version instruct y con cuantizacion QAT en `q4_0`. Este paquete no cambia los pesos: lo que aporta es la compilacion del grafo a programas Loom ejecutables por `loom-serve`, con soporte de API compatible con OpenAI en `/v1/chat/completions`.

Es relevante porque demuestra la ejecucion de un modelo MoE de 26B en hardware AMD integrado (Strix Halo) con un rendimiento de decodificacion cercano al de llama.cpp ROCm (60,7 tok/s en prompt corto, 56,6 tok/s con 2k de contexto, 42,9 tok/s con 32k), aunque con un prefill entre un 77 % y un 83 % inferior. Se trata de un runtime en estado de borrador, no de un lanzamiento estable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (Gemma 4 26B-A4B; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 26B (segun nomenclatura del modelo base) |
| Parametros activos | 4B (segun nomenclatura A4B) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom); llama.cpp se ejecuto con `-c 65536` |
| Tipos de cuantizacion | Q4_0 con QAT (quantization-aware training) en el checkpoint base; el paquete Loom no recuantiza |
| Idiomas soportados | no disponible |
| Licencia | MIT (segun metadatos del repo Loom); la licencia del checkpoint Gemma subyacente no se detalla en la informacion proporcionada |
| Formato de pesos | GGUF (`gemma-4-26B_q4_0-it.gguf`), empaquetado como programas `.loom` + `model.json` |

## Arquitectura y entrenamiento

El modelo base es un Gemma 4 en configuracion MoE con 26B de parametros totales y 4B activos por token, en variante instruct y con cuantizacion consciente del entrenamiento (QAT) a `q4_0`. No se dispone en la informacion proporcionada de datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas especificas de la arquitectura interna (tipos de atencion, normalizacion, etc.).

El paquete Loom en si no entrena ni modifica el modelo: `loom-port` (commit `85a695125d`, compilado contra ROCm/hrx-system `cffb8e5e85`) traduce el grafo del GGUF a programas `.loom` ejecutables por `loom-serve`. El runtime no soporta por ahora decodificacion especulativa (no hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto), ni entrada de imagen o audio, aunque el modelo upstream si las tenga. El preset fija `max_tokens` a 4096 y permite 1 peticion concurrente.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 40.960 tokens por peticion, con rendimiento medido hasta 32k tokens de contexto.
- Capacidades multilingues: no determinadas en la informacion proporcionada.
- Tool calling / function calling: no determinado (marcado como `?` en la tabla de features del autor).
- Razonamiento / modo thinking: no determinado; el autor indica "not determined" y "reasoning effort: not applicable".
- Entrada de imagen: no soportada por Loom (el modelo upstream si la tiene).
- Entrada/salida de audio: no soportada por Loom (el modelo upstream si la tiene).
- Decodificacion especulativa: no aplicable en este paquete.
- Muestreo: no determinado.

## Casos de uso

- Inferencia local en equipos AMD Strix Halo: el paquete esta pensado para ejecutar un MoE de 26B en un APU con memoria unificada, con 60,7 tok/s de decodificacion en prompt corto y 42,9 tok/s con 32k de contexto, suficiente para asistentes interactivos locales.
- Procesado de documentos largos en local: con 40.960 tokens de contexto por peticion se pueden resumir o extraer informacion de documentos extensos (hasta 32k tokens medidos con 231,9 tok/s de prefill), aunque el prefill es el punto debil del runtime.
- Backend compatible con OpenAI para prototipos: al exponer `/v1/chat/completions`, se puede conectar a clientes y frameworks existentes sin adaptar el codigo, util para validar flujos antes de migrar a otro motor.
- Evaluacion comparativa de runtimes en AMD: el paquete incluye metodologia y datos frente a llama.cpp ROCm (`llamacpp-rocm/b1412`), por lo que sirve como banco de pruebas reproducible de `loom-serve` en Strix Halo.
- Asistente de codigo o chat de un solo usuario: con concurrencia de 1 peticion y 4096 tokens de salida maxima, encaja en escenarios de un unico usuario interactivo, no en servicios multiusuario.
- Integracion via Lemonade: el flujo `lemonade pull loom-draft/google-gemma-4-26B-A4B-it-qat-q4_0-loom` permite desplegar el paquete en entornos que ya usan Lemonade como gestor de modelos, una vez que la version de `hrx-loom` incluya el commit requerido.

## Benchmarks y rendimiento

Datos medidos por el autor en AMD DevLab Dispatch Strix Halo (runner X2-LA03-S01-D08, limite de 85 W, Linux) el 2026-12-20, comparando Loom con llama.cpp ROCm `llamacpp-rocm/b1412` sobre el mismo GGUF y los mismos prompts:

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decode, prompt corto | 60,7 | -6 % |
| Decode, contexto 2k | 56,6 | +3 % |
| Decode, contexto 32k | 42,9 | -6 % |
| Prefill, documento 1k | 273,8 | -80 % |
| Prefill, documento 2k | 275,2 | -82 % |
| Prefill, documento 8k | 259,3 | -83 % |
| Prefill, documento 16k | 248,8 | -81 % |
| Prefill, documento 32k | 231,9 | -77 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplicable | no aplicable |

Metodologia: mediana de 3 sesiones; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; sin drafting en ninguno de los dos motores; margen calculado como `(Loom / max(ROCm, Vulkan) - 1) x 100 %`. Un margen dentro de +-3 % se considera empate. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- GPU objetivo: AMD Strix Halo (APU con memoria unificada); el paquete esta compilado para `amdgpu` via ROCm/hrx-system.
- VRAM estimada: no disponible de forma explicita; un MoE de 26B en Q4_0 ronda aproximadamente 14-15 GB de pesos, pero la informacion proporcionada no confirma el consumo real del runtime.
- GPU recomendadas: Strix Halo (medido); no hay datos para A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: si, en Strix Halo; no hay datos para GPUs NVIDIA.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0 o superior con el commit `85a695125d`), Lemonade (`lemonade pull ...`); llama.cpp solo como referencia comparativa, no como runtime del paquete.
- Ajustes recomendados: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa, usa CPU mientras hay trabajo en GPU) y `--pool_backing=fixed` (reserva fija de memoria).
- Latencia y throughput: 60,7 tok/s de decode en prompt corto, 42,9 tok/s a 32k de contexto, 231,9-275,2 tok/s de prefill segun longitud; limite de 1 peticion concurrente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Runtime | Licencia | Estado |
|---|---|---|---|---|---|
| Este paquete (Loom + Gemma 4 26B-A4B Q4_0) | 26B totales / 4B activos | 40.960 tokens (preset Loom) | loom-serve (AMD ROCm) | MIT (paquete); base no detallada | Borrador (`loom-draft`) |
| Gemma 4 26B-A4B-it-qat-q4_0 en llama.cpp ROCm | 26B / 4B | 65.536 tokens (configuracion medida) | llama.cpp ROCm b1412 | la del checkpoint base | Estable |
| Gemma 4 26B-A4B-it-qat-q4_0-gguf (checkpoint original) | 26B / 4B | no disponible | Cualquiera compatible con GGUF | la del checkpoint base | Publicado por Google |

Frente a llama.cpp, Loom empata en decodificacion (entre -6 % y +3 %) pero pierde claramente en prefill (-77 % a -83 %). No se dispone de comparativas con otros MoE de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron con loom-port `85a695125d` y no funcionan con hrx-loom 0.3.0 publicado ni con Lemonade sin recompilar `loom-serve` desde ese commit.
- Prefill muy inferior a llama.cpp (hasta un 83 % menos), lo que penaliza cargas con prompts largos o documentos extensos.
- Sin evidencia de correctitud: las puertas `kernel_tests`, `golden`, `compare` y `kl` aparecen como "no evidence" en la model card; no hay verificacion publicada frente a la referencia de llama.cpp.
- Concurrencia limitada a 1 peticion simultanea y 4096 tokens de salida maxima en el preset.
- Sin soporte de imagen ni audio en Loom, aunque el modelo upstream si las tenga.
- Tool calling, razonamiento y muestreo sin determinar: no se puede asumir su funcionamiento en produccion.
- Sin decodificacion especulativa (no hay cabeza MTP en el GGUF ni drafter para este modelo).
- Licencia: el paquete declara MIT, pero la licencia del checkpoint Gemma subyacente no se detalla en la informacion proporcionada; conviene verificar los terminos de uso comercial del modelo base antes de desplegarlo.
- Riesgo de alucinacion, sesgos y cobertura idiomatica: no documentados en la informacion disponible.
- El repo ocupa 0,0 GB segun los metadatos, lo que sugiere que los pesos no se alojan en el propio repo (se descargan via `loom-fetch`); verificar la disponibilidad del checkpoint base.

## Enlaces

- Repo en Hugging Face: https://huggingface.co/loom-draft/google-gemma-4-26B-A4B-it-qat-q4_0-loom
- Checkpoint base: https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-gguf
- Runtime hrx-system (ROCm): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (GitHub Actions): https://github.com/loom-fun/loom-port/actions/runs/50561250779
