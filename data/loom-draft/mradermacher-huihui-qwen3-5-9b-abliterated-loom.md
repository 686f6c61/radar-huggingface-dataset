# loom-draft/mradermacher-Huihui-Qwen3.5-9B-abliterated-loom

## Resumen

`loom-draft/mradermacher-Huihui-Qwen3.5-9B-abliterated-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF sin modificar `mradermacher/Huihui-Qwen3.5-9B-abliterated-GGUF`, en concreto la cuantizacion `Huihui-Qwen3.5-9B-abliterated.Q4_K_M.gguf`. El modelo subyacente es una variante "abliterated" (eliminacion de rechazos mediante intervencion en pesos) de Qwen3.5-9B, derivada a su vez del trabajo de huihui-ai sobre la familia Qwen3.5 de Alibaba. El paquete lo genera `loom-port` a partir del repositorio `ROCm/hrx-system`, sin bucle de LLM en la generacion.

Su relevancia es de infraestructura mas que de modelado: demuestra la ejecucion de un GGUF de 9B en GPUs AMD Strix Halo mediante el runtime Loom, con comparativas medidas frente a llama.cpp ROCm. No es un modelo nuevo ni un fine-tuning: es un artefacto de portabilidad y rendimiento para hardware AMD.

El paquete se publica bajo licencia MIT, con 108 descargas y sin likes en el momento de la consulta. El repositorio ocupa 0,0 GB segun los metadatos de Hugging Face, lo que sugiere que los pesos se resuelven por referencia al repo base en lugar de almacenarse duplicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 9B (segun el nombre del modelo; no confirmado en la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado en formato Loom (`.loom` + `model.json`) |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-compatible `/v1/chat/completions` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base. Por el nombre y la procedencia (`Huihui-Qwen3.5-9B-abliterated`, derivado de Qwen3.5 de Alibaba y procesado por huihui-ai y mradermacher) se trata de un transformer de la familia Qwen3.5 con aproximadamente 9.000 millones de parametros, cuantizado a Q4_K_M en GGUF. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas del modelo original.

El elemento diferencial del paquete es el runtime, no el entrenamiento. `loom-port` (commit `c78994a957`) genera programas `.loom` contra `ROCm/hrx-system` (commit `4804a0259e`) con backports de runtime propios. El paquete esta marcado explicitamente como "draft runtime": las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade aun no pueden servirlo, y es necesario compilar `loom-serve` desde el mismo commit de `loom-port` con Bazel (`bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`). El preset usa `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, con consumo de CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elastico).

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, con salida maxima de 4.096 tokens.
- Concurrencia limitada a una peticion simultanea.
- Tool calling: estado "not determined" en la model card; no confirmado.
- Razonamiento / modo thinking: estado "not determined"; no confirmado. Si el modelo base emplea etiquetas think, el paquete no documenta su manejo.
- Sampling: estado "not determined".
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la soporta.
- Entrada/salida de audio: no aplicable.
- Decodificacion especulativa: no aplicable (sin cabeza MTP en el GGUF y sin drafter publicado para este modelo exacto).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- La variante "abliterated" implica que se han atenuado los mecanismos de rechazo del modelo original; no es una capacidad adicional verificada en la model card.

## Casos de uso

- Evaluacion de runtimes AMD: el paquete sirve para medir el rendimiento de Loom frente a llama.cpp ROCm sobre el mismo GGUF y el mismo hardware Strix Halo, con datos de decode y prefill por tamano de contexto.
- Despliegue local en equipos con GPU AMD Strix Halo: permite servir un modelo de 9B en Q4_K_M con API OpenAI-compatible usando `loom-serve` o Lemonade, una vez compilado el runtime del commit indicado.
- Procesamiento de documentos largos: el contexto de 40.960 tokens permite prefill de documentos de hasta 32k tokens (medido a 1.198,4 tok/s en Loom) para tareas de resumen o extraccion.
- Integracion en pipelines de desarrollo con API OpenAI: al exponer `/v1/chat/completions`, puede conectarse a clientes y frameworks que ya hablan ese protocolo, sin adaptadores especificos.
- Prototipado de asistentes conversacionales sin censura: la variante abliterated se orienta a casos donde se requiere menor tasa de rechazo, aunque con las advertencias de seguridad correspondientes.
- Banco de pruebas de portabilidad GGUF: util para validar que un GGUF cuantizado Q4_K_M se ejecuta correctamente en el runtime Loom antes de portar otros modelos.
- Comparacion de motores de inferencia en CI: los jobs de DevLab Dispatch (run 50195382746) muestran un flujo reproducible de benchmarking automatizado que puede replicarse para regresiones de rendimiento.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo (runner X2-LA03-S01-D08, limite de potencia de 85 W, Linux) el 2026-12-18, con `loom-serve` del commit `c78994a957` de `loom-port` y `hrx-system` `4804a02`. Comparativa frente a llama.cpp ROCm `llamacpp-rocm/b1411` con los mismos prompts y argumentos `-ngl 99 -cram 0 -c 65536 -np 1`. Medianas de 3 sesiones.

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decode, prompt corto | 39,7 | +2 % |
| Decode, contexto 2k | 38,8 | +0 % |
| Decode, contexto 32k | 32,5 | +0 % |
| Prefill, documento 1k | 1.531,6 | +47 % |
| Prefill, documento 2k | 1.560,9 | +43 % |
| Prefill, documento 8k | 1.486,9 | +36 % |
| Prefill, documento 16k | 1.397,2 | +32 % |
| Prefill, documento 32k | 1.198,4 | +24 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Notas de metodologia: margen calculado como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`; un margen dentro de ±3 % se considera empate (ruido del mismo runner). Sin tuning en ninguno de los dos motores. Sin drafting en ninguna fila de un stream. Roofline no calculado. Los runners varian entre sesiones. Los datos brutos de throughput y techos de roofline estan en `info.json` del repositorio.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

Estado de correctitud del paquete: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la model card; es decir, no hay evidencia publicada de validacion numerica frente a la referencia de llama.cpp.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Un GGUF Q4_K_M de 9B ocupa del orden de 5-6 GB de pesos, mas overhead de contexto y pool; el preset usa `--pool_backing=fixed`, que reserva el pool por adelantado.
- GPU objetivo documentada: AMD Strix Halo (APU con memoria unificada), en runners DevLab Dispatch con limite de 85 W.
- Compatibilidad con GPU consumer: el runtime Loom esta orientado a AMD (`amdgpu://`); no se documenta soporte para NVIDIA ni para GPUs consumer discretas concretas.
- Opciones de despliegue: `loom-serve` (compilado desde el commit indicado de `loom-port`) o Lemonade (`lemonade pull loom-draft/mradermacher-Huihui-Qwen3.5-9B-abliterated-loom`), con la salvedad de que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade aun no sirven este paquete.
- Throughput estimado en Strix Halo: 39,7 tok/s de decode en prompt corto, 32,5 tok/s a 32k de contexto, y prefill entre 1.198 y 1.561 tok/s segun el tamano del documento.
- Latencia: no disponible como metrica separada; puede inferirse de los valores de throughput anteriores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| loom-draft/mradermacher-Huihui-Qwen3.5-9B-abliterated-loom | 9B (segun nombre) | 40.960 tokens | Loom (`.loom` + `model.json`) | MIT | Draft runtime; solo AMD Strix Halo documentado; sin validacion de correctitud publicada |
| mradermacher/Huihui-Qwen3.5-9B-abliterated-GGUF | 9B (segun nombre) | no disponible | GGUF | MIT (heredada) | Checkpoint base exacto del paquete Loom; ejecutable en llama.cpp y otros motores GGUF |
| huihui-ai/Huihui-Qwen3.5-9B-abliterated | 9B (segun nombre) | no disponible | safetensors (presumible) | no disponible en la informacion | Modelo upstream abliterated antes de la cuantizacion de mradermacher |

La comparativa se limita a la cadena de derivacion del propio modelo; no se dispone de datos de benchmarks de calidad para comparar con alternativas de otros autores.

## Limitaciones y advertencias

- Runtime en estado draft: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir el paquete; requiere compilar `loom-serve` desde el commit `c78994a957` de `loom-port`.
- Sin evidencia de correctitud: las puertas `kernel_tests`, `golden`, `compare` y `kl` no tienen evidencia publicada, por lo que no hay garantia de equivalencia numerica frente a llama.cpp.
- Concurrencia de una sola peticion: no apto para cargas con multiples usuarios simultaneos sin escalado horizontal.
- Sin soporte de imagen en Loom, pese a que el modelo upstream si la soporta.
- Tool calling, modo thinking y sampling sin determinar en la model card.
- La variante abliterated reduce los rechazos del modelo original, lo que incrementa el riesgo de generar contenido inapropiado o inseguro; requiere filtros y politicas de uso adicionales en produccion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; aplican las limitaciones habituales de un modelo de 9B cuantizado a Q4_K_M.
- Idiomas soportados no documentados; no se puede asumir cobertura multilingue sin verificacion.
- Licencia MIT declarada en el paquete; conviene verificar las condiciones de la licencia del modelo upstream Qwen3.5 antes de uso comercial.
- Hardware restringido: el paquete esta orientado a AMD (`amdgpu://`) y medido solo en Strix Halo; el rendimiento en otras GPUs no esta documentado.
- Los runners de benchmark varian entre sesiones, por lo que las cifras tienen variabilidad no cuantificada mas alla del ±3 % declarado.
- El repositorio ocupa 0,0 GB segun metadatos, lo que puede implicar dependencia de descarga del repo base y no un paquete autocontenido.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/mradermacher-Huihui-Qwen3.5-9B-abliterated-loom
- Modelo base GGUF: https://huggingface.co/mradermacher/Huihui-Qwen3.5-9B-abliterated-GGUF
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de benchmark DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50195382746
- Los resultados de busqueda web devueltos corresponden a Loom (la plataforma de grabacion de video) y a Loom (marca de ropa), sin relacion con este paquete; se descartan.
