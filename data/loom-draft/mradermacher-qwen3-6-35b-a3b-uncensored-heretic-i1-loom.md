# loom-draft/mradermacher-Qwen3.6-35B-A3B-uncensored-heretic-i1-loom

## Resumen

`loom-draft/mradermacher-Qwen3.6-35B-A3B-uncensored-heretic-i1-loom` es un paquete de despliegue en formato Loom (`.loom` y `model.json`) generado con `loom-port` a partir del checkpoint GGUF cuantizado en Q4_K_M de `mradermacher/Qwen3.6-35B-A3B-uncensored-heretic-i1-GGUF`. No es un modelo entrenado desde cero ni un fine-tune nuevo: es un artefacto de empaquetado que traduce el GGUF original (derivado de la familia Qwen3.6-35B-A3B, con nomenclatura MoE de 35B totales y 3B activos) a un formato ejecutable por el runtime `hrx-loom` sobre GPUs AMD, con foco declarado en Strix Halo.

Su relevancia es acotada pero concreta: permite ejecutar un modelo de ~35B en cuantización Q4_K_M sobre hardware AMD Strix Halo con un servidor compatible con la API de OpenAI (`/v1/chat/completions`), y publica mediciones frente a llama.cpp ROCm en el mismo runner. El paquete se marca explícitamente como *draft runtime*: requiere compilar `loom-serve` desde un commit concreto de `loom-port`, porque las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servirlo. El repo pesa 0,1 GB, lo que indica que el GGUF real se descarga aparte mediante `loom-fetch`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el GGUF base pertenece a la familia Qwen3.6-35B-A3B; la model card no detalla la arquitectura) |
| Parametros totales | 35B (segun el nombre del modelo base) |
| Parametros activos | 3B (segun el nombre del modelo base, nomenclatura A3B) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (unica incluida en este paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programa `.loom` + `model.json` para el runtime hrx-loom) |

## Arquitectura y entrenamiento

La model card de este repositorio no documenta arquitectura ni proceso de entrenamiento: describe únicamente el empaquetado. El artefacto se genera con `loom-port` (commit `85a695125d`) compilado contra `ROCm/hrx-system` (`cffb8e5e85`), y el generador declarado es "the generator alone, no LLM in the loop", es decir, una conversión mecánica del GGUF sin intervención de un modelo generativo. El checkpoint de origen es `Qwen3.6-35B-A3B-uncensored-heretic.i1-Q4_K_M.gguf`, producido por mradermacher a partir de un modelo Qwen3.6-35B-A3B con fine-tune "uncensored/heretic" y cuantizado en formato i1.

El único detalle técnico relevante documentado es el runtime: `loom-serve` con `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de completados en GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elástico). No hay datos sobre número de tokens de entrenamiento, composición del dataset, RLHF/DPO ni innovaciones como decodificación especulativa: la propia card indica que no hay cabecera MTP en el GGUF ni drafter publicado para este modelo exacto, y marca la decodificación especulativa como "not applicable".

## Capacidades

- Generación de texto conversacional mediante API estilo OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición y hasta 4.096 tokens de salida (límite `max_tokens` del preset).
- Concurrencia de 1 petición simultánea.
- Tool calling: estado "not determined" en la card, no verificado.
- Razonamiento / thinking: estado "not determined"; no se confirma soporte de etiquetas think.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la tiene.
- Entrada/salida de audio: no aplicable.
- Muestreo (sampling): estado "not determined".
- Multilingüismo: no disponible.

## Casos de uso

- Asistente conversacional local sobre GPU AMD: el paquete expone `/v1/chat/completions` con 40.960 tokens de contexto, suficiente para sesiones multi-turno con historial largo en un equipo Strix Halo sin depender de servicios en la nube.
- Procesamiento de documentos largos en local: los benchmarks de prefill muestran 1.225,9 tok/s con prompts de 32k tokens, lo que permite resumir o consultar documentos extensos en una sola pasada de contexto.
- Evaluación de runtimes alternativos a llama.cpp: el repo incluye metodología y mediciones frente a llama.cpp ROCm b1412, por lo que sirve como banco de pruebas reproducible para comparar motores de inferencia en el mismo hardware.
- Prototipado de aplicaciones con API compatible OpenAI: al usar el esquema estándar de chat completions, se puede apuntar un cliente existente a `http://127.0.0.1:8080` cambiando solo la URL base.
- Experimentación con modelos "uncensored": el checkpoint base es un fine-tune heretic de Qwen3.6-35B-A3B, útil para investigar comportamiento de modelos con alineamiento reducido, siempre con las cautelas de la sección de limitaciones.
- Integración en flujos Lemonade: el paquete se puede traer con `lemonade pull`, aunque la card advierte que Lemonade no puede servirlo todavía con las versiones publicadas; es un caso de uso condicionado a compilar `loom-serve` desde el commit indicado.
- Inferencia en un solo stream con latencia baja: 77,7 tok/s de decode en prompt corto y 75,4 tok/s tras 2k de contexto permiten uso interactivo de un modelo de 35B en hardware de consumo profesional.

## Benchmarks y rendimiento

Mediciones publicadas en la model card, sobre AMD DevLab Dispatch Strix Halo a 85 W, comparando Loom frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF, runner y prompts (mediana de 3 sesiones):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 77,7 | +9 % |
| Decode tok/s, contexto 2k | 75,4 | +10 % |
| Decode tok/s, contexto 32k | no medido | no medido |
| Prefill tok/s, documento 1k | 1.483,4 | +16 % |
| Prefill tok/s, documento 2k | 1.711,1 | +24 % |
| Prefill tok/s, documento 8k | 1.720,5 | +21 % |
| Prefill tok/s, documento 16k | 1.498,0 | +14 % |
| Prefill tok/s, documento 32k | 1.225,9 | +7 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplicable | no aplicable |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La sección de correctitud de la card marca como "no evidence" las puertas `kernel_tests`, `golden`, `compare` y `kl`, es decir, no hay verificación publicada de que la salida de Loom coincida con la referencia de llama.cpp.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; un GGUF Q4_K_M de 35B ocupa del orden de 20 GB de pesos, pero la card no publica la cifra.
- GPU objetivo: AMD Strix Halo (medido en runners DevLab Dispatch, modelo X2-LA03-S01-D06) con límite de potencia de 85 W.
- Compatibilidad con GPU de consumo: el runtime es específico de AMD (`amdgpu://`); no hay soporte documentado para NVIDIA ni para GPUs consumer discretas.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`, pero la card exige compilar desde el commit `85a695125d` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), descarga con `loom-fetch` y, condicionado, `lemonade pull`.
- Latencia y throughput: 77,7 tok/s decode en prompt corto y 1.225,9–1.720,5 tok/s de prefill según longitud del documento, en Strix Halo a 85 W.
- Nota de rendimiento: el modo de espera activa (`completion_spin_ns=4294967295`) consume CPU mientras hay trabajo en GPU; es el ajuste usado en las mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Qwen3.6-35B-A3B uncensored heretic, Q4_K_M, Loom) | 35B totales / 3B activos | 40.960 tokens | 77,7 tok/s decode, 1.720,5 tok/s prefill (Strix Halo, 85 W) | MIT | Solo AMD con `loom-serve` compilado desde commit concreto |
| GGUF original `mradermacher/Qwen3.6-35B-A3B-uncensored-heretic-i1-GGUF` | 35B totales / 3B activos | no disponible | Referencia de comparación en los benchmarks (+7 % a +24 % a favor de Loom) | MIT | GGUF estándar, ejecutable con llama.cpp |
| llama.cpp ROCm `b1412` sirviendo el mismo GGUF | 35B totales / 3B activos | 65.536 configurado en la comparación (`-c 65536`) | Base de comparación, entre un 7 % y un 24 % por debajo de Loom | MIT | Amplia, multiplataforma |

No se dispone de comparativas con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Runtime en estado draft: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir este paquete; hay que compilar `loom-serve` desde el commit `85a695125d` de `loom-port`.
- Sin evidencia de correctitud: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence", por lo que no está verificado que las salidas coincidan token a token con la referencia de llama.cpp.
- Concurrencia limitada a 1 petición simultánea, lo que descarta cargas de servicio multiusuario.
- Sin soporte de imagen en Loom aunque el modelo upstream sí la tenga; sin audio.
- Tool calling, razonamiento y muestreo sin determinar: no se deben asumir en producción sin pruebas propias.
- Licencia MIT declarada, pero el modelo base es un fine-tune "uncensored/heretic": el alineamiento reducido aumenta el riesgo de generar contenido inapropiado o sesgado y exige filtros propios si se expone a usuarios.
- Riesgo de alucinación no cuantificado: no hay benchmarks de calidad publicados en la información disponible.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingüe verificada.
- Dependencia de hardware AMD: el backend es `amdgpu://`; no hay ruta documentada para NVIDIA.
- El repositorio pesa 0,1 GB: los pesos no están incluidos y requieren descarga adicional con `loom-fetch`.
- La medición de 4 streams aparece como "no medido" y la de decode a 32k como no medida; el rendimiento en esos escenarios es desconocido.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/mradermacher-Qwen3.6-35B-A3B-uncensored-heretic-i1-loom
- Modelo base GGUF: https://huggingface.co/mradermacher/Qwen3.6-35B-A3B-uncensored-heretic-i1-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de referencia (DevLab Dispatch run 50607012548): https://github.com/loom-fun/loom-port/actions/runs/50607012548
