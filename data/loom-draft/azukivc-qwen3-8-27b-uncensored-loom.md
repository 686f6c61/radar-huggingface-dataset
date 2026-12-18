# loom-draft/azukivc-Qwen3.8-27B-Uncensored-loom

## Resumen

`loom-draft/azukivc-Qwen3.8-27B-Uncensored-loom` es un paquete de despliegue para el runtime Loom (ecosistema AMD/ROCm) que empaqueta el checkpoint GGUF `Qwen3.8-27B-Uncensored-Q4_K_M.gguf`, publicado por el usuario `azukivc`. No se trata de un modelo entrenado de nuevo: el autor del paquete, `loom-draft`, ha generado programas `.loom` y una tarjeta `model.json` a partir del GGUF original mediante la herramienta `loom-port`, sin intervencion de ningun LLM en el proceso.

El modelo subyacente es una variante "uncensored" de la familia Qwen3.8 de 27.000 millones de parametros, es decir, un ajuste fino orientado a eliminar o relajar los filtros de rechazo del modelo base. El paquete esta pensado para ejecutarse sobre GPUs AMD Strix Halo (APU con memoria unificada) usando `loom-serve` o el servidor Lemonade, y expone una API compatible con OpenAI en `/v1/chat/completions`.

Su relevancia es acotada pero concreta: demuestra la portabilidad de un GGUF cuantizado a un runtime alternativo a llama.cpp en hardware AMD, con mejoras medidas de hasta el 45 % en velocidad de prefill y un rendimiento de decodificacion practicamente identico. No obstante, el propio autor lo etiqueta como "draft runtime" y reconoce que las puertas de correccion (kernel tests, golden, compare, KL) no tienen evidencia registrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.8; detalles de capas y atencion no disponibles) |
| Parametros totales | 27.000 millones (segun denominacion "27B") |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom; contexto nativo del modelo base no disponible) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` + `model.json`) |

Otros datos del repositorio: tamano del repo 0,0 GB, 56 descargas, 0 likes, creado el 2026-12-15 y actualizado el 2026-12-17. Modelo base declarado: `azukivc/Qwen3.8-27B-Uncensored-GGUF`.

## Arquitectura y entrenamiento

La arquitectura del modelo subyacente corresponde a la familia Qwen3.8 en configuracion densa de 27.000 millones de parametros, segun la nomenclatura del checkpoint. No se dispone de informacion sobre numero de capas, dimensiones de atencion, tipo de atencion (completa o lineal), ni sobre el proceso de entrenamiento (tokens totales, composicion del dataset, uso de RLHF, DPO o ajuste fino adicional para la variante "uncensored").

Lo que si esta documentado es la capa de despliegue: `loom-port` (commit `c78994a957`) genera programas `.loom` a partir del GGUF sin modificar sus pesos, compilados contra ROCm/hrx-system (`4804a0259e`) con backports de runtime. El paquete incluye un preset de memoria con `--pool_backing=fixed` (reserva fija del pool en lugar de crecimiento elastico) y la opcion `completion_spin_ns=4294967295` para espera activa de finalizaciones de GPU. No se menciona decodificacion especulativa: el GGUF no tiene cabeza MTP y no hay drafter publicado para este modelo exacto, por lo que la funcion aparece como "not applicable".

## Capacidades

- Generacion de texto conversacional mediante API OpenAI-style (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, con salida maxima de 4.096 tokens (valor del preset `max_tokens`).
- Concurrencia limitada a 1 peticion simultanea en el preset publicado.
- Tool calling / function calling: estado "not determined" en la tabla de caracteristicas del paquete.
- Razonamiento / modo thinking: estado "not determined"; no se documenta soporte de etiquetas think ni de control de esfuerzo de razonamiento.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la soporta segun la propia model card.
- Entrada/salida de audio: no aplicable.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no determinadas.

## Casos de uso

- Servicio de chat local en APU AMD Strix Halo: el paquete esta optimizado para ejecutarse en GPU integrada con memoria unificada mediante `loom-serve` o Lemonade, lo que permite desplegar un modelo de 27B cuantizado en Q4_K_M sin GPU discreta. El prefill medido de 373 a 500 tok/s lo hace viable para documentos de hasta 32k tokens.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto por peticion, el modelo puede resumir, extraer informacion o responder preguntas sobre contratos, informes o codigo de hasta ~32k tokens en una sola pasada, con un prefill de 373,2 tok/s medido a 32k.
- Generacion de texto sin filtros editoriales: al tratarse de una variante "uncensored", encaja en flujos de escritura creativa, guiones o analisis de contenido sensible donde los modelos alineados rechazan peticiones legitimas. Requiere revision humana por la ausencia de controles.
- Prototipado de aplicaciones con API compatible OpenAI: el endpoint `/v1/chat/completions` permite sustituir un cliente de OpenAI por el servidor local sin reescribir el codigo, util para desarrolladores que quieren probar prompts contra un modelo de 27B en su propia maquina.
- Evaluacion de runtimes alternativos a llama.cpp: investigadores de inferencia pueden comparar el rendimiento de Loom frente a llama.cpp ROCm con el mismo GGUF y las mismas condiciones, usando los datos de benchmark publicados (13,4 tok/s de decodificacion en prompt corto, 475,7 tok/s de prefill a 1k).
- Analisis por lotes de baja concurrencia: con 1 peticion concurrente y decodificacion de ~10,9 a 13,4 tok/s, es adecuado para tareas offline como clasificacion, etiquetado o generacion de resumenes donde la latencia no es critica pero si el coste por token (hardware local, sin API de pago).

## Benchmarks y rendimiento

El autor publica una comparativa de rendimiento frente a llama.cpp ROCm (`llamacpp-rocm/b1410`) en runners AMD DevLab Dispatch Strix Halo a 85 W de limite de potencia, con el mismo GGUF y los mismos prompts. Valores medianos de 3 sesiones:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 13,4 | +2 % |
| Decode tok/s, contexto 2k | 13,1 | +1 % |
| Decode tok/s, contexto 32k | 10,9 | -5 % |
| Prefill tok/s, documento 1k | 475,7 | +43 % |
| Prefill tok/s, documento 2k | 496,0 | +45 % |
| Prefill tok/s, documento 8k | 500,5 | +45 % |
| Prefill tok/s, documento 16k | 442,5 | +32 % |
| Prefill tok/s, documento 32k | 373,2 | +21 % |
| 4 streams, decode agregado tok/s | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Notas de metodologia: margen calculado como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`; un margen dentro de ±3 % se considera empate. llama.cpp ejecutado con `-ngl 99 -cram 0 -c 65536 -np 1`. Los valores de decodificacion son medianas de 4 muestras para `decode_2k` y de una muestra para el resto. Medido el 2026-12-17 en un runner X2-LA03-S04-D05. Roofline no calculado.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Un GGUF Q4_K_M de 27B ocupa tipicamente en torno a 16-17 GB de pesos, mas overhead de contexto KV para 40.960 tokens; el paquete esta disenado para memoria unificada de Strix Halo, no para VRAM discreta.
- GPU recomendadas: AMD Strix Halo (APU con memoria unificada), unico hardware validado en los benchmarks publicados (runner DevLab Dispatch X2-LA03-S04-D05 a 85 W).
- Compatibilidad con GPU consumer: no consta soporte para NVIDIA ni para GPUs AMD discretas en esta documentacion; el runtime es especifico de ROCm/hrx-system.
- Opciones de despliegue: `loom-serve` (instalado via `pipx install "hrx-loom[hf]==0.3.0"`), Lemonade (`lemonade pull loom-draft/azukivc-Qwen3.8-27B-Uncensored-loom`), o compilacion manual de `loom-serve` desde el commit `c78994a957` de `loom-port` con Bazel. No compatible con vLLM, llama.cpp, Ollama ni TGI en el formato `.loom` publicado.
- Latencia y throughput: 13,4 tok/s de decodificacion en prompt corto y 475,7 a 500,5 tok/s de prefill segun longitud del documento; 10,9 tok/s de decodificacion tras 32k de contexto.
- Limitaciones de runtime: version publicada de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavia segun el propio autor; hay que compilar desde el commit indicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| azukivc-Qwen3.8-27B-Uncensored-loom (este) | 27B | 40.960 tokens (preset Loom) | 13,4 tok/s decode, 475,7 tok/s prefill (Strix Halo) | MIT | Paquete `.loom` para Loom/Lemonade |
| azukivc/Qwen3.8-27B-Uncensored-GGUF (modelo base) | 27B | no disponible | no disponible | MIT (segun este paquete) | GGUF en Hugging Face |
| llama.cpp ROCm b1410 con el mismo GGUF | 27B | 65.536 tokens (`-c 65536`) | ~13,1 tok/s decode corto, ~332 tok/s prefill 1k (inferido del margen +43 %) | MIT (runtime) | Binario ROCm |

No se dispone de datos de benchmarks de calidad para comparar frente a otros modelos de 27B de la familia Qwen u otros competidores.

## Limitaciones y advertencias

- Estado de borrador: el propio autor califica el runtime como "draft" y advierte de que hrx-loom 0.3.0 y Lemonade no pueden servir estos programas sin compilar `loom-serve` desde el commit `c78994a957` de `loom-port`.
- Sin evidencia de correccion: las cuatro puertas de la tabla de correctitud (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "no evidence". No hay garantia publicada de que las salidas coincidan con la referencia de llama.cpp ni de que las probabilidades se aproximen al calculo exacto del modelo.
- Variante "uncensored": el ajuste fino del modelo base elimina o relaja los filtros de rechazo, lo que incrementa el riesgo de generar contenido inapropiado, sesgado o peligroso. Requiere moderacion externa en cualquier despliegue en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual; al ser un modelo de 27B cuantizado en Q4_K_M, la cuantizacion introduce degradacion adicional respecto al f32.
- Concurrencia limitada a 1 peticion simultanea en el preset publicado; no apto para servicio multi-usuario sin reconfiguracion.
- Contexto efectivo limitado a 40.960 tokens por peticion, inferior al contexto nativo del modelo base (no disponible) y al usado en la comparativa de llama.cpp (65.536).
- Tool calling y modo razonamiento sin determinar: no se puede asumir soporte en produccion sin pruebas propias.
- Entrada de imagen no soportada por Loom aunque el modelo upstream si la soporta.
- Dependencia de hardware: solo validado en AMD Strix Halo; no hay datos para otras GPUs.
- Licencia MIT declarada por el empaquetador; conviene verificar que la licencia del modelo base (`azukivc/Qwen3.8-27B-Uncensored-GGUF`) permite la redistribucion en este formato.
- Los resultados de busqueda web obtenidos no son relevantes: corresponden a Loom (herramienta de grabacion de video) y a una marca de ropa, no al runtime Loom de AMD.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/azukivc-Qwen3.8-27B-Uncensored-loom
- Modelo base GGUF: https://huggingface.co/azukivc/Qwen3.8-27B-Uncensored-GGUF
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch run 49990517685): https://github.com/loom-fun/loom-port/actions/runs/49990517685
