# loom-draft/mradermacher-DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-i1-loom

## Resumen

`loom-draft/mradermacher-DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-i1-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por la herramienta `loom-port` a partir del checkpoint GGUF cuantizado en Q4_K_M `mradermacher/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-i1-GGUF`. No es un modelo entrenado desde cero ni un fine-tune nuevo: es una conversión de pesos existentes a un runtime alternativo orientado a GPUs AMD, en concreto a los aceleradores Strix Halo (APUs de AMD con memoria unificada).

El interes practico del paquete es que ofrece un servidor compatible con la API OpenAI (`/v1/chat/completions`) ejecutado sobre el stack `hrx-loom`/`hrx-system`, con mediciones publicadas frente a llama.cpp ROCm en el mismo hardware. El nombre del checkpoint base sugiere una variante de 4B de parametros derivada de la familia Qwen3.5, con un ajuste "uncensored/heretic" que elimina o reduce los filtros de rechazo del modelo original; el autor del paquete no documenta la procedencia exacta de esos pesos.

Se trata de un artefacto experimental y de borrador ("draft runtime"): el propio autor advierte de que la version publicada de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlo, y que es necesario compilar `loom-serve` desde un commit concreto de `loom-port`. Su relevancia actual es acotada: sirve para evaluar el rendimiento de Loom en Strix Halo, no como modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre del checkpoint sugiere familia Qwen3.5; no se documenta en la model card) |
| Parametros totales | 4B (segun el nombre del checkpoint; no confirmado en la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset de Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen; empaquetado como programas `.loom` + `model.json` |
| Tamano del repo | 0,0 GB (segun metadatos de Hugging Face) |
| Concurrencia | 1 peticion concurrente |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Backend | `hrx-loom` / `hrx-system` sobre ROCm, dispositivo `amdgpu://` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base. El identificador indica un checkpoint de 4B de parametros de la familia Qwen3.5, sobre el que se ha aplicado un ajuste de tipo "uncensored/heretic" (eliminacion de comportamiento de rechazo) y una cuantizacion Q4_K_M en GGUF realizada por `mradermacher`. No hay informacion sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas del modelo original.

Lo que si esta documentado es el proceso de empaquetado: `loom-port` (commit `85a695125d`) genera los programas `.loom` a partir del GGUF sin modificar los pesos, compilando contra `ROCm/hrx-system` (commit `cffb8e5e85`) con backports de runtime. El paquete no incluye cabecera MTP ni drafter, por lo que la decodificacion especulativa no esta disponible. El preset usa `completion_spin_ns=4294967295` (espera activa de finalizacion en GPU) y `--pool_backing=fixed` (pool de memoria reservado por adelantado).

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, con 1 peticion concurrente y hasta 4.096 tokens de salida.
- Soporte de tool calling: no determinado en la model card.
- Razonamiento / modo thinking: no determinado en la model card.
- Entrada de imagen: no soportada por Loom, aunque el modelo original si la admite.
- Entrada/salida de audio: no aplicable.
- Decodificacion especulativa: no aplicable (sin cabecera MTP ni drafter).
- Multilingue: no disponible; no se documentan idiomas.

## Casos de uso

- Evaluacion de rendimiento de Loom frente a llama.cpp: el paquete incluye un benchmark reproducible en Strix Halo a 85 W, con metricas de decode y prefill en contextos de 1k a 32k tokens, util para decidir si migrar cargas de inferencia a `hrx-loom`.
- Pruebas de integracion con la API OpenAI: al exponer `/v1/chat/completions`, permite validar clientes y pipelines existentes contra un backend AMD alternativo sin cambiar el codigo de la aplicacion.
- Prototipado de asistentes conversacionales de contexto largo en hardware de consumo: los 40.960 tokens de ventana permiten procesar documentos extensos (informes, transcripciones) en una APU Strix Halo con memoria unificada.
- Investigacion sobre modelos sin filtros de rechazo: la variante "uncensored/heretic" sirve para estudiar el comportamiento de modelos alineados frente a no alineados en tareas de red teaming y evaluacion de seguridad.
- Desarrollo de kernels y runtime: los programas `.loom` generados son un caso de prueba real para quienes trabajan en `hrx-system` o en el compilador de `loom-port`.
- Experimentos de cuantizacion Q4_K_M: permite medir la degradacion de calidad y la ganancia de velocidad de Q4_K_M frente a precisiones mayores en el mismo modelo.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en AMD DevLab Dispatch Strix Halo a 85 W, comparando Loom con llama.cpp ROCm `llamacpp-rocm/b1412` sobre el mismo GGUF. Valores en tokens por segundo:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode, prompt corto | 69,9 | +5 % |
| Decode, contexto 2k | 67,0 | +3 % |
| Decode, contexto 32k | 50,3 | +2 % |
| Prefill, documento 1k | 2801,4 | +63 % |
| Prefill, documento 2k | 2854,0 | +57 % |
| Prefill, documento 8k | 2586,8 | +40 % |
| Prefill, documento 16k | 2035,9 | +19 % |
| Prefill, documento 32k | 1385,9 | -7 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplicable | no aplicable |

Notas de metodologia: medianas de 3 sesiones; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; sin barrido de ajustes en ninguno de los dos motores; margen dentro de +-3 % considerado empate; medicion del 2026-12-20 en runner X2-LA05-S01-D04. El roofline no se calculo. No hay resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; un checkpoint de 4B en Q4_K_M ocupa aproximadamente 2,5-3 GB de pesos, pero la model card no publica la cifra ni el consumo del pool fijo.
- Hardware objetivo: AMD Strix Halo (APU con memoria unificada), ejecutado en runners AMD DevLab Dispatch a 85 W de limite de potencia.
- GPU recomendadas: el paquete esta generado especificamente para `amdgpu://` con ROCm; no se documenta compatibilidad con NVIDIA ni con GPU de consumo discretas.
- Cabe en GPU de consumo: si, en el sentido de que Strix Halo es hardware de consumo; no hay datos para RTX 4090, A100 o H100.
- Opciones de despliegue: `loom-serve` compilado desde el commit `85a695125d` de `loom-port` (con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), o `loom-fetch` + `loom-serve` via `pipx install "hrx-loom[hf]==0.3.0"`. Lemonade y la version publicada de `hrx-loom` 0.3.0 no pueden servirlo todavia.
- Latencia y throughput: ver tabla de benchmarks (69,9 tok/s en decode de prompt corto, hasta 2854 tok/s en prefill de 2k).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Loom, Q4_K_M) | 4B (segun nombre) | 40.960 tokens | 69,9 tok/s decode, 2854 tok/s prefill (Strix Halo, 85 W) | MIT | Hugging Face, runtime en borrador |
| Mismo GGUF en llama.cpp ROCm b1412 | 4B | 65.536 tokens (flag `-c`) | Inferior a Loom en prefill (hasta -63 % en 1k) y ligeramente inferior en decode | MIT | Publico, estable |
| Mismo GGUF en llama.cpp Vulkan | 4B | no disponible | Usado como segundo backend en el margen vs mejor llama.cpp | MIT | Publico, estable |

No se dispone de datos para comparar con otros modelos de 4B de la misma categoria (por ejemplo, variantes de Qwen3.5 sin ajuste "uncensored"), ya que la model card no incluye benchmarks de calidad.

## Limitaciones y advertencias

- Runtime en estado de borrador: el autor indica explicitamente que `hrx-loom` 0.3.0 y Lemonade no pueden servir el paquete; requiere compilar `loom-serve` desde un commit concreto.
- Sin evidencia de correccion: la puerta `kernel_tests` figura como "no evidence" y la puerta `golden` (comparacion de tokens greedy y top-5 log-probs frente a llama.cpp) aparece truncada en la informacion disponible; no hay garantia documentada de que la salida coincida con la referencia.
- Concurrencia limitada a 1 peticion simultanea, lo que descarta cargas de servidor con varios usuarios.
- Sin soporte de imagen en Loom, aunque el modelo original la admite; sin audio.
- Tool calling, razonamiento/thinking y muestreo figuran como "not determined".
- El ajuste "uncensored/heretic" implica que el modelo puede producir contenido que los modelos alineados rechazan; no es apto para aplicaciones orientadas al publico sin moderacion adicional.
- Sesgos conocidos, riesgo de alucinacion e idiomas soportados: no documentados en la informacion disponible.
- Licencia MIT en el paquete y en el checkpoint base; conviene verificar la licencia del modelo Qwen3.5 subyacente antes de uso comercial, ya que no se detalla en la model card.
- El margen frente a llama.cpp en prefill a 32k es negativo (-7 %), por lo que Loom no es mejor en todos los regimenes.
- Tamano de repo de 0,0 GB en los metadatos de Hugging Face, lo que sugiere que los ficheros pueden no estar completamente subidos o que el calculo de tamano no es fiable.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/mradermacher-DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-i1-loom
- Checkpoint GGUF base: https://huggingface.co/mradermacher/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-i1-GGUF
- Repositorio hrx-system (ROCm): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor local): https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch run 50593258169): https://github.com/loom-fun/loom-port/actions/runs/50593258169

Nota: los resultados de busqueda web devueltos corresponden a Loom (la herramienta de grabacion de pantalla) y a la marca de ropa Loom, y no guardan relacion con este paquete de modelos; se han descartado.
