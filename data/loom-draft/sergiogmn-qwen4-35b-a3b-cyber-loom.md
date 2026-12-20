# loom-draft/sergiogmn-Qwen4-35B-A3B-Cyber-loom

## Resumen

`loom-draft/sergiogmn-Qwen4-35B-A3B-Cyber-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF sin modificar `sergiogmn/Qwen4-35B-A3B-Cyber-GGUF`, en su cuantizacion `Q4_K_M`. Lo publica el usuario `loom-draft` y se genera con la herramienta `loom-port` (sin ningun LLM en el bucle), a partir del runtime ROCm `hrx-system`. No es, por tanto, un modelo entrenado desde cero, sino un artefacto de empaquetado y compilacion de kernels para ejecutar un modelo Qwen de arquitectura MoE (35B totales, 3B activos) sobre GPUs AMD.

Su relevancia es acotada pero tecnica: demuestra la viabilidad de servir un GGUF MoE de 35B en un APU AMD Strix Halo con un runtime alternativo a llama.cpp, con margenes de decodificacion de entre +9 % y +15 % frente al mejor backend de llama.cpp ROCm en el mismo hardware, a costa de un prefill entre un 77 % y un 79 % mas lento. El paquete esta marcado explicitamente como runtime en borrador: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlo sin compilar `loom-serve` desde el commit concreto de `loom-port`.

La informacion disponible sobre el modelo subyacente es escasa: la model card del paquete Loom no documenta datos de entrenamiento, idiomas, benchmarks de calidad ni capacidades de razonamiento del checkpoint Qwen original. Todo lo relativo a arquitectura interna del modelo base queda como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (inferida del nombre `35B-A3B`; detalles de capas y atencion no disponibles) |
| Parametros totales | 35B (segun nomenclatura del checkpoint) |
| Parametros activos | 3B (segun nomenclatura del checkpoint) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` + `model.json` |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Estilo OpenAI `/v1/chat/completions` |
| Decodificacion especulativa | No aplicable (sin cabeza MTP en el GGUF ni drafter publicado) |
| Entrada de imagen | No soportada por Loom (el modelo upstream si la tiene) |
| Entrada/salida de audio | No aplicable |
| Tool calling | No determinado |
| Razonamiento / thinking | No determinado |
| Esfuerzo de razonamiento | No determinado |
| Muestreo | No determinado |

## Arquitectura y entrenamiento

El objeto publicado es un artefacto de compilacion, no un entrenamiento. `loom-port` (commit `85a695125d`) traduce el GGUF `Qwen4-35B-A3B-Cyber-Q4_K_M.gguf` a programas `.loom` y una tarjeta `model.json`, compilados contra `ROCm/hrx-system` (commit `cffb8e5e85`) con backports de runtime propios. El modelo subyacente es un transformer de mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos por token, segun la nomenclatura del identificador; no hay informacion en la model card sobre numero de capas, dimension de atencion, tipo de atencion (completa o lineal), composicion del dataset de entrenamiento, numero de tokens vistos ni si se aplico RLHF o DPO.

La innovacion tecnica del paquete es de runtime: ejecucion de kernels generados sobre AMDGPU con espera activa de finalizacion (`completion_spin_ns=4294967295`, que consume CPU mientras hay trabajo en GPU en vuelo) y un pool de memoria de respaldo fijo (`--pool_backing=fixed`) que reserva la memoria del preset por adelantado en lugar de crecer de forma elastica. El paquete no incluye cabeza MTP ni drafter, por lo que la decodificacion especulativa no esta habilitada en ninguna de las mediciones.

## Capacidades

- Generacion de texto conversacional a traves de una API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, con salida limitada a 4.096 tokens por el preset.
- Procesamiento de documentos largos: la model card reporta mediciones de prefill con prompts de 1k, 2k, 8k, 16k y 32k tokens.
- Concurrencia limitada a una unica peticion simultanea.
- Tool calling: no determinado en la informacion disponible.
- Razonamiento y modo thinking: no determinado; la model card no confirma soporte ni etiquetas think.
- Entrada de imagen: el modelo upstream la soporta, pero Loom no la implementa.
- Audio: no aplicable.
- Capacidades multilingues: no disponibles; el paquete no declara idiomas.
- Decodificacion especulativa: no aplicable en este empaquetado.

## Casos de uso

- Inferencia local en APU AMD Strix Halo: el paquete esta medido y optimizado para runners AMD DevLab Dispatch Strix Halo a 85 W, con 46,0 tokens/s de decodificacion en prompt corto y 45,0 tokens/s tras 32k de contexto. Es el escenario principal y el unico validado por el autor.
- Asistente conversacional de un solo usuario: con concurrencia de 1 peticion y 40.960 tokens de contexto, encaja en estaciones de trabajo individuales donde no se necesita servir a varios clientes a la vez.
- Analisis de documentos largos en local: el prefill se mantiene estable entre 242,4 y 246,5 tokens/s desde 1k hasta 32k tokens, lo que permite cargar contratos, informes o codigo de decenas de miles de tokens sin degradacion apreciable del coste de prefill.
- Evaluacion comparativa de runtimes: el paquete incluye metodologia reproducible (mediana de 3 sesiones, mismo GGUF, mismas prompts, mismo runner) frente a llama.cpp ROCm `llamacpp-rocm/b1413`, util para equipos que evaluan alternativas de serving en hardware AMD.
- Pruebas de compilacion de kernels: los programas `.loom` generados permiten validar el pipeline `loom-port` sobre un MoE de 35B cuantizado en Q4_K_M, aunque las puertas de correctitud (`kernel_tests`, `golden`, `compare`, `kl`) figuran sin evidencia en la model card.
- Integracion en Lemonade: el flujo documentado (`lemonade pull loom-draft/sergiogmn-Qwen4-35B-A3B-Cyber-loom`) permite desplegar el paquete en entornos que ya usan Lemonade como servidor local, siempre que se resuelva la dependencia del runtime en borrador.
- Desarrollo de aplicaciones con API OpenAI local: al exponer `/v1/chat/completions`, se puede apuntar un cliente existente a `http://127.0.0.1:8080` sin adaptar el codigo, con la limitacion de una sola peticion concurrente.

## Benchmarks y rendimiento

Las unicas mediciones disponibles son de rendimiento del runtime, no de calidad del modelo. Se tomaron el 2026-12-20 en runners AMD DevLab Dispatch Strix Halo (runner X2-LA03-S01-D03), Linux, a 85 W, con `loom-serve` del commit `85a695125d` de `loom-port` sobre `hrx-system` `cffb8e5`, y se comparan con llama.cpp ROCm `llamacpp-rocm/b1413` usando el mismo GGUF y las mismas prompts.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decodificacion tok/s, prompt corto | 46,0 | +10 % |
| Decodificacion tok/s, contexto 2k | 45,5 | +9 % |
| Decodificacion tok/s, contexto 32k | 45,0 | +15 % |
| Prefill tok/s, documento 1k | 242,9 | -77 % |
| Prefill tok/s, documento 2k | 243,9 | -77 % |
| Prefill tok/s, documento 8k | 242,4 | -79 % |
| Prefill tok/s, documento 16k | 246,5 | -78 % |
| Prefill tok/s, documento 32k | 246,0 | -77 % |
| 4 flujos, decodificacion agregada tok/s | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las puertas de correctitud del paquete (`kernel_tests`, `golden`, `compare`, `kl`) aparecen marcadas como sin evidencia en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El checkpoint es un MoE de 35B en Q4_K_M y el preset reserva un pool de memoria fijo, pero la model card no publica la cifra de memoria comprometida.
- GPU validadas: AMD Strix Halo en runners AMD DevLab Dispatch, a 85 W de limite de potencia. Es el unico hardware con mediciones.
- GPU recomendadas: no disponible; el runtime es especifico de AMDGPU (`--device=amdgpu://`), por lo que no hay soporte documentado para NVIDIA ni para GPUs de consumo AMD discretas.
- Cabe en GPU de consumo: no disponible. Strix Halo es un APU con memoria unificada, no una GPU de consumo con VRAM dedicada.
- Opciones de despliegue: `loom-serve` desde `hrx-loom[hf]==0.3.0` (con la salvedad de que la version publicada no sirve estos programas y hay que compilar `loom-serve` desde el commit `85a695125d` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), o Lemonade mediante `lemonade pull`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI con este paquete.
- Latencia y throughput: 46,0 tokens/s de decodificacion en prompt corto, 45,0 tokens/s tras 32k de contexto, y entre 242,4 y 246,5 tokens/s de prefill para documentos de 1k a 32k tokens, con espera activa de GPU habilitada.
- Nota de consumo de CPU: la opcion `completion_spin_ns=4294967295` mantiene la CPU ocupada mientras hay trabajo en GPU en vuelo; todas las cifras de rendimiento de la model card usan esa configuracion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sergiogmn-Qwen4-35B-A3B-Cyber-loom (este) | 35B totales / 3B activos | 40.960 tokens | 46,0 tok/s decodificacion y 242-247 tok/s prefill en Strix Halo (runtime Loom) | MIT | Paquete Loom en Hugging Face, runtime en borrador |
| sergiogmn/Qwen4-35B-A3B-Cyber-GGUF | 35B totales / 3B activos | no disponible | Referencia de comparacion en llama.cpp ROCm; Loom le saca +9 % a +15 % en decodificacion y pierde 77-79 % en prefill | MIT (heredada) | GGUF publico en Hugging Face |
| llama.cpp ROCm `llamacpp-rocm/b1413` sirviendo el mismo GGUF | 35B totales / 3B activos | 65.536 tokens configurados (`-c 65536`) | Base de comparacion; mejor prefill, peor decodificacion que Loom en Strix Halo | MIT (runtime) | Publico |

No se dispone de datos para comparar con otros modelos de la misma categoria (por ejemplo, otros MoE de 30-40B) porque la informacion proporcionada no incluye benchmarks de calidad ni mediciones en otro hardware.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron con `loom-port` `85a695125d` contra `hrx-system` `cffb8e5e85` y sus backports; las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos todavia. Es necesario compilar `loom-serve` desde ese commit concreto.
- Sin evidencia de correctitud: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como sin evidencia en la model card, por lo que no hay garantia publicada de que la salida coincida token a token con la referencia de llama.cpp.
- Prefill mucho mas lento: entre un 77 % y un 79 % por debajo del mejor llama.cpp en todas las longitudes de documento medidas, lo que penaliza cargas con prompts largos.
- Concurrencia de una sola peticion: el preset limita a 1 peticion concurrente; no es apto para servir a multiples usuarios sin cambios en el runtime.
- Salida limitada a 4.096 tokens por peticion, por debajo del contexto maximo de 40.960 tokens.
- Sin decodificacion especulativa: no hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto.
- Sin entrada de imagen: el modelo upstream soporta vision, pero Loom no la implementa.
- Tool calling, razonamiento y muestreo sin determinar: la model card los marca como "not determined", por lo que no deben asumirse en produccion.
- Idiomas no declarados: la model card no lista idiomas soportados; no hay garantia de cobertura multilingue.
- Hardware restringido: solo validado en AMD Strix Halo con runtime AMDGPU; no hay soporte documentado para NVIDIA ni para otras GPUs AMD.
- Consumo de CPU con espera activa: la configuracion usada para las mediciones mantiene la CPU ocupada durante el trabajo en GPU.
- Sesgos y riesgo de alucinacion: no hay informacion disponible sobre sesgos, datos de entrenamiento ni evaluaciones de alucinacion del checkpoint base.
- Licencia MIT declarada en el paquete, heredada del checkpoint base; no se documentan restricciones adicionales de uso comercial, pero tampoco se detalla la procedencia de los datos de entrenamiento del modelo original.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/sergiogmn-Qwen4-35B-A3B-Cyber-loom
- Checkpoint base GGUF: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-GGUF
- Repositorio `loom-port` (commit usado): https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Runtime `ROCm/hrx-system`: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia de DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50640146850
- Fichero `info.json` con throughput bruto y fuentes de medicion: incluido en el repositorio del paquete en Hugging Face
