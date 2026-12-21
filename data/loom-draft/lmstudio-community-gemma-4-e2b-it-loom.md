# loom-draft/lmstudio-community-gemma-4-E2B-it-loom

## Resumen

`loom-draft/lmstudio-community-gemma-4-E2B-it-loom` es un paquete de despliegue para el runtime Loom (ecosistema ROCm/hrx-system) que empaqueta el checkpoint GGUF ya existente `lmstudio-community/gemma-4-E2B-it-GGUF`, en su variante cuantizada `gemma-4-E2B-it-Q4_K_M.gguf`. No es un modelo nuevo ni un fine-tune: es una conversión del GGUF original a un formato de programas `.loom` más una tarjeta `model.json`, generada automáticamente con la herramienta `loom-port` (sin intervención de un LLM en el proceso).

El paquete está orientado a la GPU AMD Strix Halo (APU con memoria unificada) y su interés está en el rendimiento: según las mediciones del autor, Loom alcanza 111,4 tok/s de decodificación en prompt corto y 86,1 tok/s con contexto de 32k, lo que supone entre un 12 % y un 18 % más que la mejor configuración de llama.cpp ROCm/Vulkan sobre el mismo GGUF, a costa de un prefill entre un 35 % y un 48 % más lento.

Se trata de un artefacto en estado de borrador ("draft runtime"): requiere una revisión concreta de `loom-port` (`85a695125d`) y no funciona con las versiones publicadas de hrx-loom 0.3.0 ni con Lemonade sin recompilar `loom-serve`. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del GGUF base; el paquete solo contiene programas `.loom` y `model.json`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (unica variante empaquetada) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M) empaquetado como programas `.loom` + `model.json` |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | `/v1/chat/completions` compatible con OpenAI |
| Tamano del repositorio | 0,0 GB (segun metadatos de Hugging Face) |
| Modelo base | `lmstudio-community/gemma-4-E2B-it-GGUF` |

## Arquitectura y entrenamiento

La arquitectura del modelo subyacente no se detalla en la informacion disponible; el paquete no incluye pesos propios, sino una representacion ejecutable derivada del GGUF `gemma-4-E2B-it-Q4_K_M.gguf` de `lmstudio-community`. La generacion se realizo con `loom-port` (commit `85a695125d`), compilado contra ROCm/hrx-system `cffb8e5e85` con backports de runtime propios, y sin bucle de LLM en el proceso de conversion.

Los datos de entrenamiento, la composicion del dataset y si hubo RLHF/DPO no estan disponibles en esta ficha. Tampoco hay informacion sobre innovaciones tecnicas del modelo base. Lo relevante tecnicamente del paquete es la capa de ejecucion: kernels generados para AMD Strix Halo, espera activa de finalizacion de GPU (`completion_spin_ns=4294967295`) y pool de memoria fijo (`--pool_backing=fixed`), que son los ajustes usados en las mediciones de rendimiento publicadas.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, con salida maxima de 4.096 tokens.
- Procesamiento de prompts largos (prefill medido hasta 32k tokens).
- Tool calling / function calling: estado "no determinado" segun la model card.
- Razonamiento / modo thinking: estado "no determinado" segun la model card.
- Entrada de imagen: no soportada por Loom (el modelo upstream si la soporta).
- Entrada y salida de audio: no soportada por Loom (el modelo upstream si la soporta).
- Decodificacion especulativa: no aplicable (sin cabeza MTP en el GGUF y sin drafter publicado para este modelo exacto).
- Concurrencia: limitada a 1 peticion simultanea.

## Casos de uso

- **Asistente conversacional local en equipos AMD Strix Halo**: el paquete esta optimizado para esta APU y sirve un endpoint OpenAI-compatible, por lo que puede integrarse en clientes existentes (Lemonade, scripts con `curl`) sin adaptar el codigo de aplicacion.
- **Generacion de texto interactiva en portatiles o mini-PC con memoria unificada**: con 107,7 tok/s de decodificacion a 2k de contexto y 86,1 tok/s a 32k, es adecuado para chat interactivo y redaccion asistida donde la latencia percibida importa.
- **Procesamiento de documentos largos en local**: la ventana de 40.960 tokens permite resumir o consultar documentos de decenas de miles de tokens; conviene tener en cuenta que el prefill es entre un 35 % y un 48 % mas lento que llama.cpp (2.924,4 tok/s a 32k), por lo que el coste inicial de ingesta es mayor.
- **Prototipado de pipelines de IA generativa en ROCm**: util para desarrolladores que quieran evaluar el runtime Loom frente a llama.cpp con el mismo GGUF y los mismos prompts, usando las cifras publicadas como linea base.
- **Despliegue en entornos con requisito de licencia permisiva**: la licencia MIT del paquete facilita su redistribucion y uso comercial interno, siempre que se respeten las condiciones del modelo base.
- **Evaluacion comparativa de motores de inferencia**: el repositorio incluye metodologia detallada (mediana de 3 sesiones, mismos prompts, mismos runners) que sirve como plantilla para reproducir benchmarks de decode y prefill en hardware AMD.
- **Uso en aplicaciones de un solo usuario**: la limitacion a 1 peticion concurrente lo hace apto para herramientas de escritorio o asistentes personales, no para servicios multiusuario.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en AMD DevLab Dispatch Strix Halo (runner X2-LA03-S02-D04), limite de potencia de 85 W, comparando Loom con llama.cpp ROCm `llamacpp-rocm/b1412` sobre el mismo GGUF:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 111,4 | +16 % |
| Decode tok/s, contexto 2k | 107,7 | +12 % |
| Decode tok/s, contexto 32k | 86,1 | +18 % |
| Prefill tok/s, documento 1k | 4.731,8 | -44 % |
| Prefill tok/s, documento 2k | 4.673,1 | -48 % |
| Prefill tok/s, documento 8k | 4.714,3 | -41 % |
| Prefill tok/s, documento 16k | 3.847,5 | -43 % |
| Prefill tok/s, documento 32k | 2.924,4 | -35 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Metodologia: mediana de 3 sesiones, sin barrido de ajustes en ninguno de los dos motores, sin drafting en las filas de un stream, argumentos de llama.cpp `-ngl 99 -cram 0 -c 65536 -np 1`. El margen se calcula como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`. Medicion realizada el 2026-12-20; fuente: DevLab Dispatch run 50581708566.

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "sin evidencia" en la model card.

## Requisitos de hardware

- **GPU objetivo**: AMD Strix Halo (APU con memoria unificada); las mediciones se hicieron en runners DevLab Dispatch con limite de 85 W.
- **VRAM estimada**: no disponible en la informacion proporcionada; al ser un GGUF Q4_K_M de un modelo E2B, el peso del checkpoint es reducido, pero no se publica la cifra exacta.
- **GPU recomendadas**: AMD Strix Halo. No hay datos de funcionamiento en GPU NVIDIA ni en GPU AMD discretas.
- **Consumer GPU**: no disponible; el paquete esta construido contra ROCm/hrx-system y no se documenta compatibilidad con otras plataformas.
- **Opciones de despliegue**: `loom-serve` (instalado via `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch`), o Lemonade con `lemonade pull`. Es obligatorio compilar `loom-serve` desde el commit `85a695125d` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`, porque las versiones publicadas de hrx-loom 0.3.0 y Lemonade aun no pueden servir estos programas.
- **Latencia y throughput**: decode de 111,4 tok/s en prompt corto, 107,7 tok/s a 2k y 86,1 tok/s a 32k; prefill de 4.731,8 tok/s a 1k y 2.924,4 tok/s a 32k.
- **Ajustes de ejecucion**: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa, consume CPU mientras hay trabajo en GPU) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/lmstudio-community-gemma-4-E2B-it-loom` | no disponible | 40.960 | 111,4 tok/s decode (Strix Halo, 85 W); prefill 4.731,8 tok/s a 1k | MIT | Hugging Face, runtime Loom en borrador |
| `lmstudio-community/gemma-4-E2B-it-GGUF` (modelo base) | no disponible | no disponible | Referencia de comparacion en los benchmarks del autor | no disponible | Hugging Face |
| llama.cpp ROCm `llamacpp-rocm/b1412` sobre el mismo GGUF | no disponible | 65.536 (configuracion `-c 65536`) | Decode entre un 12 % y un 18 % inferior a Loom; prefill entre un 35 % y un 48 % superior | no disponible | Disponible y estable |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- **Runtime en borrador**: los programas provienen de una revision no publicada de `loom-port`; hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia sin recompilar `loom-serve`. No es apto para produccion sin validar esa compilacion.
- **Sin evidencia de correccion**: las puertas `kernel_tests`, `golden`, `compare` y `kl` aparecen como "sin evidencia" en la model card, por lo que no hay garantia publicada de que la salida coincida token a token con la referencia de llama.cpp.
- **Capacidades no determinadas**: tool calling, razonamiento/thinking y muestreo figuran como "no determinado"; no deben asumirse en produccion.
- **Modalidades perdidas**: Loom no soporta entrada de imagen ni audio, aunque el modelo upstream si las tiene.
- **Concurrencia nula**: solo 1 peticion concurrente, lo que descarta su uso como servidor multiusuario.
- **Prefill mas lento**: entre un 35 % y un 48 % por debajo de llama.cpp en procesamiento de prompts, lo que penaliza cargas con documentos largos.
- **Hardware muy especifico**: las mediciones y la compilacion estan ligadas a AMD Strix Halo y ROCm; no hay datos de otros aceleradores.
- **Riesgo de alucinacion y sesgos**: no disponible; no se publican evaluaciones de sesgo ni de fidelidad factual.
- **Idiomas**: no disponibles; no se documenta cobertura multilingue.
- **Licencia**: el paquete declara MIT, pero el modelo base es `gemma-4-E2B-it` de Google; conviene revisar los terminos del modelo upstream antes de uso comercial.
- **Repositorio vacio en metadatos**: el tamano reportado es 0,0 GB, lo que sugiere que los artefactos pueden no estar completamente subidos o que Hugging Face no los contabiliza.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/lmstudio-community-gemma-4-E2B-it-loom
- Modelo base GGUF: https://huggingface.co/lmstudio-community/gemma-4-E2B-it-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50581708566
