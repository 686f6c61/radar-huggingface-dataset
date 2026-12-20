# loom-draft/synthetic0x-Qwen4-35B-A3B-Heretic-loom

## Resumen

`loom-draft/synthetic0x-Qwen4-35B-A3B-Heretic-loom` es un paquete de ejecución en formato Loom (`.loom` y un `model.json`) generado a partir del checkpoint GGUF `synthetic0x/Qwen4-35B-A3B-Heretic-GGUF` en cuantización Q4_K_M. Lo publica el usuario `loom-draft` y no contiene pesos nuevos: es un artefacto de portabilidad que traduce un GGUF existente a un formato consumible por el runtime Loom, orientado a GPUs AMD (en concreto Strix Halo). La generación se realizó con la herramienta `loom-port` en modo automático, sin intervención de un LLM en el bucle.

El modelo subyacente, por nomenclatura, es un Qwen4 de 35B de parámetros totales con 3B activos (variante MoE), afinado por `synthetic0x` bajo el nombre "Heretic". La ficha se centra en el paquete Loom, ya que la model card publicada no documenta arquitectura, datos de entrenamiento ni capacidades del modelo base más allá de lo inferible del nombre y de la tabla de features del runtime.

Su relevancia es acotada pero concreta: demuestra una alternativa de inferencia para hardware AMD con decodificación entre un 13 % y un 19 % más rápida que llama.cpp ROCm en el mismo GGUF, a costa de un prefill aproximadamente 5 veces más lento. Es un runtime en estado de borrador, con dependencias de commits concretos y sin evidencia de corrección publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base MoE segun nomenclatura 35B-A3B) |
| Parametros totales | 35B (segun nombre del checkpoint base) |
| Parametros activos | 3B (segun nombre del checkpoint base) |
| Longitud de contexto | 40.960 tokens por peticion (preset Loom); llama.cpp comparado con `-c 65536` |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen, empaquetado como `.loom` + `model.json` |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | `/v1/chat/completions` estilo OpenAI |
| Entrada de imagen | no soportada por Loom (el modelo upstream si la soporta) |
| Decodificacion especulativa | no aplicable (sin cabezal MTP en el GGUF ni drafter publicado) |

## Arquitectura y entrenamiento

No hay informacion disponible sobre la arquitectura del modelo base en la documentacion proporcionada. El nombre del checkpoint (`Qwen4-35B-A3B-Heretic`) indica una familia Qwen4 con 35.000 millones de parametros totales y 3.000 millones activos, lo que corresponde a un transformer con mezcla de expertos (MoE), pero la model card del paquete Loom no detalla numero de capas, dimension de atencion, numero de expertos, funcion de activacion ni mecanismo de enrutamiento.

Tampoco se documentan datos de entrenamiento, numero de tokens, composicion del dataset, ni si hubo RLHF, DPO u otro ajuste por preferencias. El sufijo "Heretic" no se explica en la informacion disponible. Lo unico verificable es el proceso de empaquetado: `loom-port` en el commit `85a695125d`, compilado contra `ROCm/hrx-system` en el commit `cffb8e5e85`, con backports de runtime propios. El paquete no modifica el GGUF de origen.

## Capacidades

- Generacion de texto conversacional mediante API compatible con `/v1/chat/completions` de OpenAI.
- Contexto de hasta 40.960 tokens por peticion en el preset incluido.
- Salida limitada a 4.096 tokens por defecto.
- Tool calling: estado "not determined" (sin verificar).
- Razonamiento y modo de pensamiento: estado "not determined"; la model card no indica si el modelo base usa etiquetas think.
- Razonamiento con esfuerzo configurable: estado "not determined".
- Entrada de imagen: no soportada por el runtime Loom, aunque el modelo upstream si la tiene.
- Entrada y salida de audio: no aplicable.
- Multilingue: no documentado.
- Concurrencia: un unico flujo simultaneo.
- Decodificacion especulativa: no disponible.

## Casos de uso

- Inferencia local en GPUs AMD Strix Halo: el paquete esta optimizado para `amdgpu://` con `--pool_backing=fixed` y espera activa de finalizacion (`completion_spin_ns=4294967295`), lo que resulta adecuado para estaciones de trabajo con memoria unificada donde no hay GPU NVIDIA disponible.
- Despliegue de un MoE de 35B en un solo dispositivo con 64 GB o mas de memoria unificada: la cuantizacion Q4_K_M reduce el peso a un rango manejable para Strix Halo, y el preset de Loom reserva el pool de memoria por adelantado para evitar crecimiento elastico en produccion.
- Servicio de chat con contexto largo: con 40.960 tokens por peticion, el modelo puede gestionar conversaciones multi-turno extensas o analisis de documentos de decenas de miles de tokens, aunque con un unico flujo concurrente.
- Comparativa de motores de inferencia para AMD: el paquete incluye mediciones frente a llama.cpp ROCm en el mismo GGUF, por lo que sirve como banco de pruebas reproducible de decodificacion y prefill en hardware AMD.
- Integracion con Lemonade: `lemonade pull loom-draft/synthetic0x-Qwen4-35B-A3B-Heretic-loom` permite desplegar el modelo en entornos que ya usan el gestor de Lemonade, sin configurar llama.cpp manualmente.
- Evaluacion de un runtime en borrador: util para equipos que quieran medir la viabilidad de Loom antes de que hrx-loom 0.3.0 publique el soporte definitivo, siempre que compilen `loom-serve` desde el commit indicado.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en AMD DevLab Dispatch Strix Halo, limite de potencia de 85 W, frente a llama.cpp ROCm `llamacpp-rocm/b1413` con los mismos prompts y el mismo GGUF. Valores medianos de 3 sesiones.

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp | % de roofline |
|---|---|---|---|
| Decode, prompt corto | 52,8 | +14 % | no calculado |
| Decode, contexto 2k | 51,8 | +13 % | no calculado |
| Decode, contexto 32k | 51,5 | +19 % | no calculado |
| Prefill, documento 1k | 171,9 | -83 % | no calculado |
| Prefill, documento 2k | 170,9 | -84 % | no calculado |
| Prefill, documento 8k | 169,5 | -85 % | no calculado |
| Prefill, documento 16k | 168,1 | -84 % | no calculado |
| Prefill, documento 32k | 167,2 | -84 % | no calculado |
| 4 flujos, decode agregado | no medido | no medido | no calculado |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable | no calculado |

Metodologia: Loom servido con espera activa y preset del paquete; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1` y valores por defecto del build, sin barrido de ajustes en ninguno de los dos motores. Un margen dentro de +-3 % se considera empate. Medicion del 20 de diciembre de 2026 en el runner X2-LA03-S02-D03.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada: no se indica cifra explicita en la model card. Con 35B de parametros totales en Q4_K_M, el peso del GGUF ronda los 20 GB, por lo que se requiere un dispositivo con al menos 24 GB de memoria disponible para inferencia, aunque el dato exacto no esta publicado.
- GPU recomendadas: AMD Strix Halo (memoria unificada), unico hardware con mediciones publicadas. No hay datos para A100, H100 ni RTX 4090.
- GPU de consumo: no hay evidencia de ejecucion en GPUs de consumo; el runtime Loom apunta a `amdgpu://` y el paquete se etiqueta como `strix-halo`.
- Opciones de despliegue: Lemonade (`lemonade pull`), o `loom-serve` directamente con `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch`. Las versiones publicadas de hrx-loom 0.3.0 y Lemonade no sirven estos programas todavia: hay que compilar `loom-serve` desde el commit `85a695125d` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: decode de 51,5 a 52,8 tok/s y prefill de 167,2 a 171,9 tok/s en Strix Halo a 85 W, segun la tabla anterior.

## Comparativa con modelos similares

| Aspecto | Este paquete (Loom) | Mismo GGUF en llama.cpp ROCm | Mismo GGUF en llama.cpp Vulkan |
|---|---|---|---|
| Parametros | 35B totales / 3B activos | 35B totales / 3B activos | 35B totales / 3B activos |
| Contexto | 40.960 tokens por peticion | 65.536 tokens (`-c 65536`) | no disponible |
| Decode, prompt corto | 52,8 tok/s | 14 % por debajo | no disponible |
| Prefill, documento 1k | 171,9 tok/s | 83 % por encima | no disponible |
| Licencia | MIT | MIT | MIT |
| Disponibilidad | Paquete `.loom` en HF; runtime en borrador | Build publico `llamacpp-rocm/b1413` | Build publico de llama.cpp |
| Concurrencia | 1 peticion | configurable con `-np` | configurable con `-np` |

La comparativa con otros modelos de la misma categoria (MoE de 35B con 3B activos, como variantes de Mixtral o Qwen) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron con `loom-port` en el commit `85a695125d` y requieren compilar `loom-serve` manualmente; hrx-loom 0.3.0 y Lemonade publicados no los sirven.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` aparecen como "no evidence" en la model card. No hay verificacion de que la salida coincida con la referencia de llama.cpp ni de que las probabilidades se aproximen al calculo exacto en f32.
- Prefill mucho mas lento: entre un 83 % y un 85 % por debajo de llama.cpp en procesamiento de prompts, lo que penaliza cargas con documentos largos o muchos turnos con contexto creciente.
- Concurrencia limitada a una peticion: no apto para servir varios usuarios simultaneos sin escalado horizontal.
- Sin decodificacion especulativa: no hay cabezal MTP en el GGUF ni drafter publicado para este modelo exacto.
- Entrada de imagen no soportada por Loom, pese a que el modelo upstream si la tiene.
- Tool calling y modo de razonamiento sin determinar: no se puede asumir soporte en produccion.
- Sin datos de idiomas, sesgos ni alucinacion del modelo base en la informacion disponible.
- Licencia MIT declarada en el paquete; conviene verificar la licencia del checkpoint base `synthetic0x/Qwen4-35B-A3B-Heretic-GGUF` antes de uso comercial, ya que la model card no la detalla.
- Mediciones en un unico tipo de hardware (Strix Halo a 85 W) y con runners que varian entre sesiones; no hay datos para otras GPUs.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/synthetic0x-Qwen4-35B-A3B-Heretic-loom
- Checkpoint base GGUF: https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic-GGUF
- Repositorio de Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de DevLab Dispatch con las mediciones: https://github.com/loom-fun/loom-port/actions/runs/50646657573
