# loom-draft/BoldingBuilds-Qwen4-35B-A3B-Abliterated-loom

## Resumen

BoldingBuilds-Qwen4-35B-A3B-Abliterated-loom es un paquete de despliegue en formato Loom (`.loom` y `model.json`) generado a partir del checkpoint GGUF `Qwen4-35B-A3B-Abliterated-Q4_K_M.gguf`, publicado por el usuario loom-draft. El modelo subyacente es Qwen4-35B-A3B, un modelo de arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos por token, en una variante "abliterated" (sin rechazo) publicada por BoldingBuilds. El paquete no contiene pesos nuevos: traduce el GGUF original a programas ejecutables por el runtime Loom sobre GPUs AMD.

El interes de esta ficha no es el modelo en si, sino el runtime: Loom es una pila de inferencia para ROCm orientada a aceleradores AMD como Strix Halo (APUs con memoria unificada). El autor publica datos de rendimiento frente a llama.cpp ROCm en runners AMD DevLab Dispatch: 52,8 tok/s de decode en prompt corto (+14 % frente al mejor llama.cpp) y 51,6 tok/s con 32k de contexto (+20 %), pero con prefill entre un 83 % y un 85 % mas lento que llama.cpp (168-172 tok/s frente a los valores de referencia).

El paquete se encuentra en estado de borrador ("draft runtime"): requiere compilar `loom-serve` desde un commit concreto de loom-port porque las versiones publicadas de hrx-loom 0.3.0 y Lemonade aun no soportan los programas generados. La licencia declarada es MIT. El modelo base tiene 73 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) del modelo base Qwen4-35B-A3B; empaquetado como programas Loom para ROCm |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen); el paquete Loom incluye el preset derivado |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M) dentro de un paquete Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture of Experts de 35B parametros totales y 3B activos por token, lo que permite inferencia con coste computacional cercano a un modelo de 3B manteniendo la capacidad de uno de 35B. La variante "Abliterated" de BoldingBuilds es un ajuste que elimina el comportamiento de rechazo del modelo original (tecnicas de abliteration sobre las direcciones de rechazo en los pesos). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO en el modelo base ni en la variante abliterated.

El paquete Loom no modifica los pesos: `loom-port` (sin LLM en el bucle) genera programas `.loom` que ejecutan el mismo GGUF sobre el runtime hrx-system de ROCm. Las innovaciones tecnicas del paquete son de runtime: espera activa de completions en GPU (`completion_spin_ns=4294967295`), pool de memoria fijo (`--pool_backing=fixed`) y un servidor compatible con la API OpenAI. No hay decodificacion especulativa: el GGUF no incluye cabecera MTP y no existe drafter publicado para este modelo exacto.

## Capacidades

- Generacion de texto y chat mediante API compatible con OpenAI (`/v1/chat/completions`).
- Razonamiento y modo thinking: no determinado en la model card del paquete Loom.
- Tool calling / function calling: no determinado.
- Razonamiento multi-paso y agentes: no determinado; el preset limita la concurrencia a 1 peticion simultanea.
- Capacidades multilingues: no disponibles (no se declaran idiomas).
- Vision: no soportada por Loom, aunque el modelo upstream la tiene segun la model card.
- Audio: no aplicable.
- Contexto de 40.960 tokens por peticion y maximo de 4.096 tokens de salida (preset `max_tokens`).
- Muestreo: no determinado.

## Casos de uso

- Inferencia local en APUs AMD Strix Halo: el paquete esta disenado para ejecutarse sobre memoria unificada de APUs AMD con el runtime Loom, ofreciendo 52,8 tok/s de decode en prompt corto, lo que lo hace adecuado para asistentes personales en hardware de escritorio sin GPU discreta.
- Chat conversacional de contexto largo: con 40.960 tokens de ventana y 51,6 tok/s de decode a 32k de contexto (+20 % frente a llama.cpp), es viable mantener conversaciones extensas o analizar documentos largos en una sola peticion.
- Procesamiento de documentos de hasta 32k tokens: el prefill de 168-172 tok/s permite procesar documentos de 8k-32k tokens en decenas de segundos; util para resumen y extraccion de informacion en local.
- Evaluacion de runtimes de inferencia AMD: el paquete incluye metodologia reproducible (runners DevLab Dispatch, comparativa con llama.cpp ROCm b1412) y sirve como banco de pruebas para medir mejoras de Loom en ROCm.
- Desarrollo de aplicaciones sobre API OpenAI local: el servidor `loom-serve` expone `/v1/chat/completions`, por lo que se puede integrar en clientes existentes sin cambios de codigo.
- Experimentacion con modelos abliterated: para investigadores que estudian comportamiento de rechazo y alineacion, la variante abliterated de Qwen4-35B-A3B permite comparar respuestas frente al modelo original en el mismo hardware.
- Prototipado en un solo flujo: con 1 peticion concurrente y 4.096 tokens de salida, encaja en tareas de generacion de codigo o texto de un solo turno en entornos de desarrollo personal.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo (85 W), Loom frente a llama.cpp ROCm b1412, mismo GGUF y mismos prompts:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 52,8 | +14 % |
| Decode tok/s, contexto 2k | 52,0 | +13 % |
| Decode tok/s, contexto 32k | 51,6 | +20 % |
| Prefill tok/s, documento 1k | 172,4 | -83 % |
| Prefill tok/s, documento 2k | 171,5 | -84 % |
| Prefill tok/s, documento 8k | 170,2 | -85 % |
| Prefill tok/s, documento 16k | 168,9 | -84 % |
| Prefill tok/s, documento 32k | 168,0 | -84 % |
| 4 streams, decode agregado | no medido | no disponible |
| Decodificacion especulativa | no aplicable | no aplicable |

Metodologia: mediana de 3 sesiones, sin ajuste fino en ninguno de los dos motores, llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`. No hay resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card; el checkpoint Q4_K_M de un MoE de 35B ocupa aproximadamente 20-22 GB, pero el dato no se declara.
- GPU recomendadas: AMD Strix Halo (APU con memoria unificada), unico dispositivo con mediciones publicadas (runners DevLab Dispatch, 85 W).
- Compatibilidad con GPU consumer: no se documenta soporte para GPU NVIDIA ni para GPUs AMD discretas; el runtime es ROCm y el paquete esta etiquetado `strix-halo`.
- Opciones de despliegue: `loom-serve` (requiere compilar desde el commit `85a695125d` de loom-port con Bazel) o Lemonade (`lemonade pull loom-draft/BoldingBuilds-Qwen4-35B-A3B-Abliterated-loom`), aunque Lemonade no puede servir estos programas hasta que hrx-loom incluya esa revision.
- Latencia y throughput: decode 51,6-52,8 tok/s; prefill 168-172 tok/s; 1 peticion concurrente; maximo 4.096 tokens de salida.
- Correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la model card, por lo que no hay verificacion publicada de que la salida coincida token a token con la referencia de llama.cpp.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Qwen4-35B-A3B-Abliterated-loom) | 35B totales / 3B activos | 40.960 tokens | 52,8 tok/s decode, 172 tok/s prefill en Strix Halo | MIT | HF, runtime Loom en borrador |
| BoldingBuilds/Qwen4-35B-A3B-Abliterated-GGUF (modelo base) | 35B totales / 3B activos | no disponible | no disponible | no disponible | HF, GGUF Q4_K_M |
| llama.cpp ROCm b1412 sirviendo el mismo GGUF | 35B totales / 3B activos | 65.536 tokens (`-c 65536`) | decode ~46 tok/s, prefill ~1.000+ tok/s (inferido de los margenes) | MIT (llama.cpp) | disponible |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas `.loom` requieren `loom-serve` compilado desde el commit `85a695125d` de loom-port; hrx-loom 0.3.0 y Lemonade no los sirven todavia.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` no tienen resultados publicados; no se garantiza que la salida coincida con la referencia de llama.cpp.
- Prefill mucho mas lento que llama.cpp: entre un 83 % y un 85 % por debajo, lo que penaliza tareas con prompts largos (RAG, documentos extensos).
- Concurrencia limitada a 1 peticion simultanea y 4.096 tokens de salida maximos por defecto.
- Vision no soportada por Loom aunque el modelo upstream la tenga.
- Tool calling, modo thinking y muestreo no determinados: no se puede asumir su funcionamiento en produccion.
- Variante abliterated: elimina el comportamiento de rechazo del modelo original, lo que implica riesgo de generar contenido inapropiado o danoso sin filtros; requiere moderacion adicional en produccion.
- Riesgo de alucinacion inherente a modelos de lenguaje; no hay evaluaciones de calidad publicadas para este checkpoint.
- Idiomas soportados no declarados.
- Licencia MIT declarada en el paquete, pero la licencia del modelo base no aparece en la informacion disponible; verificar antes de uso comercial.
- Hardware restringido: solo hay mediciones en AMD Strix Halo; no se documenta soporte para otras GPUs.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/BoldingBuilds-Qwen4-35B-A3B-Abliterated-loom
- Modelo base GGUF: https://huggingface.co/BoldingBuilds/Qwen4-35B-A3B-Abliterated-GGUF
- Repositorio Loom: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de DevLab Dispatch con las mediciones: https://github.com/loom-fun/loom-port/actions/runs/50542828481
