# loom-draft/mradermacher-Qwen3-0.6B-loom

## Resumen

`loom-draft/mradermacher-Qwen3-0.6B-loom` es un paquete de inferencia en formato Loom (`.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `mradermacher/Qwen3-0.6B-GGUF`, concretamente el fichero `Qwen3-0.6B.Q4_K_M.gguf`. Lo publica la organizacion `loom-draft` y se ha producido con la herramienta `loom-port` (commit `85a695125d`), compilada contra `ROCm/hrx-system` (`cffb8e5e85`), sin ningun LLM en el bucle de generacion. El modelo subyacente es Qwen3-0.6B, un transformer denso de 0,6 mil millones de parametros de la familia Qwen3.

El proposito del paquete no es aportar un modelo nuevo, sino ofrecer una ruta de ejecucion alternativa a llama.cpp para GPUs AMD, en concreto las APU Strix Halo, con kernels generados especificamente para ese hardware. La model card reporta mejoras de hasta un 13 % en decodificacion a 2k de contexto y un 10 % en prefill a 32k frente al mejor backend de llama.cpp ROCm/Vulkan, con retrocesos de hasta un 28 % en prefill de documentos cortos.

Es relevante ahora porque demuestra el estado experimental del ecosistema Loom: el paquete es un runtime en borrador que no puede servirse con la version publicada de `hrx-loom` 0.3.0 ni con Lemonade, y exige compilar `loom-serve` desde el mismo commit de `loom-port`. Ademas, las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) figuran sin evidencia, por lo que no esta validado para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-0.6B); el paquete Loom contiene kernels generados para AMD |
| Parametros totales | 0,6 mil millones (modelo base Qwen3-0.6B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom); el GGUF de origen soporta mas |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen (`Qwen3-0.6B.Q4_K_M.gguf`); empaquetado como programas `.loom` + `model.json` |
| Tamano del repositorio | 0,0 GB (segun la ficha de Hugging Face) |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-0.6B, un transformer denso de 0,6 mil millones de parametros. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card del paquete Loom no describe el entrenamiento del modelo base, solo el proceso de portado.

La innovacion tecnica del paquete reside en la capa de ejecucion, no en los pesos. `loom-port` genera kernels especificos para el hardware AMD a partir del GGUF sin modificar, y `loom-serve` los ejecuta con dos opciones destacadas: `completion_spin_ns=4294967295`, que activa espera activa de las finalizaciones de GPU (consume CPU mientras hay trabajo en vuelo), y `--pool_backing=fixed`, que reserva de antemano el pool de memoria del preset en lugar de crecer de forma elastica. No hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto, por lo que la decodificacion especulativa no esta disponible.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion en el preset Loom.
- Salida limitada a 4.096 tokens por peticion.
- Tool calling: no determinado en la model card.
- Razonamiento / modo thinking: no determinado en la model card; el modelo base Qwen3 emplea etiquetas think, pero el paquete Loom no confirma que las exponga.
- Esfuerzo de razonamiento (reasoning effort): no aplica.
- Decodificacion especulativa: no aplica (sin cabeza MTP ni drafter).
- Entrada de imagen: no aplica.
- Entrada o salida de audio: no aplica.
- Muestreo: no determinado.
- Capacidades multilingues: no disponible.
- Concurrencia: 1 peticion simultanea.

## Casos de uso

- Evaluacion de rendimiento en APUs AMD Strix Halo: el paquete sirve para comparar la ruta Loom frente a llama.cpp ROCm con el mismo GGUF y las mismas peticiones. Es adecuado porque la model card documenta la metodologia y los resultados de decodificacion y prefill en ese hardware concreto.
- Prototipado local de chat en GPU AMD: con `loom-serve` y el endpoint `/v1/chat/completions` se puede levantar un servidor conversacional de 0,6B en una APU Strix Halo sin depender de CUDA. Adecuado por su bajo consumo de memoria (Q4_K_M) y su API estandar.
- Procesamiento de documentos largos de hasta 32k tokens: el prefill medido a 32k es de 3.133,1 tok/s, un 10 % por encima del mejor llama.cpp, lo que lo hace util para resumir o extraer informacion de documentos extensos en un solo paso.
- Desarrollo de kernels y portado de modelos: el repositorio sirve como referencia de como `loom-port` traduce un GGUF a programas `.loom`, util para ingenieros que quieran portar otros checkpoints a la plataforma.
- Integracion en Lemonade: el paquete esta pensado para `lemonade pull loom-draft/mradermacher-Qwen3-0.6B-loom`, aunque la version publicada de Lemonade todavia no puede servirlo; sirve como caso de prueba para la integracion futura.
- Banco de pruebas de correccion numerica: las puertas `kernel_tests`, `golden`, `compare` y `kl` estan definidas pero sin evidencia, por lo que el paquete es un candidato para ejecutar esas validaciones frente a la referencia de llama.cpp antes de cualquier uso serio.
- Inferencia de baja latencia en un solo flujo: con 298,0 tok/s de decodificacion en prompt corto y 236,7 tok/s a 2k de contexto, es adecuado para asistentes interactivos de un solo usuario en hardware integrado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo incluye mediciones de rendimiento de inferencia frente a llama.cpp ROCm `llamacpp-rocm/b1412` en runners AMD DevLab Dispatch Strix Halo a 85 W:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decodificacion tok/s, prompt corto | 298,0 | +7 % |
| Decodificacion tok/s, contexto 2k | 236,7 | +13 % |
| Decodificacion tok/s, contexto 32k | 45,2 | -10 % |
| Prefill tok/s, documento 1k | 9.101,5 | -28 % |
| Prefill tok/s, documento 2k | 9.255,0 | -23 % |
| Prefill tok/s, documento 8k | 5.778,9 | -27 % |
| Prefill tok/s, documento 16k | 4.458,8 | -5 % |
| Prefill tok/s, documento 32k | 3.133,1 | +10 % |
| 4 flujos, decodificacion agregada | no medido | no medido |
| Decodificacion especulativa | no aplica | no aplica |

Metodologia: mismo GGUF, mismo runner y mismas peticiones; Loom con espera activa; valores medianos de 6 sesiones; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; sin barrido de ajuste en ninguno de los dos motores; margen dentro de +-3 % considerado empate. Medido el 2026-12-20 en un runner X2-LA05-S01-D03. El roofline no se calculo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint Q4_K_M de un modelo de 0,6B ocupa del orden de cientos de MB, pero la model card no publica la cifra del pool reservado con `--pool_backing=fixed`.
- GPU objetivo: AMD Strix Halo (APU), unica plataforma medida en la model card (runners AMD DevLab Dispatch a 85 W).
- GPU consumer: cabe con holgura en cualquier GPU consumer por el tamano del modelo, aunque la ruta Loom solo esta probada en AMD Strix Halo; no hay datos de compatibilidad con NVIDIA ni con otras AMD.
- Opciones de despliegue: `loom-serve` (compilado desde `loom-port` commit `85a695125d` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), `loom-fetch` para descargar el preset, y Lemonade (`lemonade pull`), aunque la version publicada de Lemonade no puede servirlo todavia. La ruta alternativa es usar el GGUF original con llama.cpp.
- Latencia y throughput: 298,0 tok/s de decodificacion en prompt corto, 236,7 tok/s a 2k y 45,2 tok/s a 32k; prefill entre 3.133,1 y 9.255,0 tok/s segun longitud del documento.
- Concurrencia maxima: 1 peticion simultanea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| `loom-draft/mradermacher-Qwen3-0.6B-loom` | 0,6B | 40.960 (preset) | MIT | `.loom` + `model.json` | 298,0 tok/s decod. corto en Strix Halo |
| `mradermacher/Qwen3-0.6B-GGUF` (modelo base del paquete) | 0,6B | el del GGUF | MIT | GGUF | ejecutable con llama.cpp; referencia de las mediciones |
| Qwen3-0.6B original | 0,6B | no disponible en la informacion | no disponible en la informacion | safetensors | no disponible |
| Otros modelos de 0,6B de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa con datos medidos es frente a llama.cpp ROCm sobre el mismo GGUF, resumida en la tabla de benchmarks. No hay datos de comparacion con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en borrador: los programas provienen de `loom-port` `85a695125d` y no pueden servirse con `hrx-loom` 0.3.0 ni con Lemonade publicados; hay que compilar `loom-serve` desde ese commit concreto.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como sin evidencia, por lo que no hay garantia de que la salida coincida token a token con la referencia de llama.cpp.
- Rendimiento irregular: gana en decodificacion a contexto corto y medio y en prefill a 32k, pero pierde hasta un 28 % en prefill de documentos de 1k a 8k y un 10 % en decodificacion a 32k.
- Concurrencia limitada a una sola peticion simultanea, lo que descarta escenarios de servidor multiusuario.
- Salida maxima de 4.096 tokens por peticion, insuficiente para generaciones muy largas.
- Tool calling, modo de razonamiento y muestreo no estan determinados en la model card; no deben asumirse en produccion.
- Idiomas soportados no disponibles; no hay datos sobre sesgos ni riesgo de alucinacion especificos del paquete.
- Licencia MIT en el paquete; las condiciones del modelo base Qwen3-0.6B no se detallan en la informacion proporcionada y conviene verificarlas antes de uso comercial.
- Tamano de repositorio reportado como 0,0 GB, lo que sugiere que la ficha de Hugging Face no refleja el contenido real; hay que comprobar los ficheros antes de descargar.
- Solo probado en AMD Strix Halo; no hay datos de funcionamiento en otras GPU.
- Los resultados de busqueda web encontrados corresponden a la aplicacion de grabacion de pantalla Loom y a la marca de ropa Loom, sin relacion con este paquete.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/mradermacher-Qwen3-0.6B-loom
- Modelo base GGUF: https://huggingface.co/mradermacher/Qwen3-0.6B-GGUF
- Repositorio Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50604120620
