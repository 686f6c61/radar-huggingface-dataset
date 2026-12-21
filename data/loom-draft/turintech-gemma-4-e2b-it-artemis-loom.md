# loom-draft/turintech-gemma-4-E2B-it-Artemis-loom

## Resumen

`loom-draft/turintech-gemma-4-E2B-it-Artemis-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `turintech/gemma-4-E2B-it-Artemis-GGUF`, en su variante cuantizada `Q3_K_L`. Lo publica el usuario `loom-draft` y el modelo base es un fine-tune de la familia Gemma 4 E2B en version instruct, empaquetado por Turintech con el nombre Artemis. El paquete no contiene pesos en el repositorio (tamano del repo 0.0 GB): es una receta de ejecucion que apunta al GGUF upstream.

El valor del artefacto no es el modelo en si, sino el runtime: Loom es una pila de ejecucion orientada a GPUs AMD (en concreto Strix Halo, via ROCm/hrx-system) que compila kernels especificos para el grafo del modelo. El autor publica mediciones comparativas frente a llama.cpp ROCm en el mismo hardware, con decodificacion de 99,5 tok/s en prompt corto y 80,0 tok/s con contexto de 32k, y prefill de 3061 tok/s en documentos de 1k.

Es relevante ahora porque documenta una alternativa de inferencia para hardware AMD integrado de gran ancho de memoria (Strix Halo) con API compatible OpenAI, aunque se trata de un runtime en estado de borrador (draft) que la version publicada de hrx-loom 0.3.0 y Lemonade todavia no pueden servir sin compilar desde un commit concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4 E2B; el paquete es un artefacto de despliegue Loom, no una arquitectura nueva) |
| Parametros totales | no disponible (la nomenclatura E2B del modelo base sugiere ~2B efectivos, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom); el modelo base declara soporte hasta 32k en las pruebas de rendimiento |
| Tipos de cuantizacion | Q3_K_L (GGUF); el preset se sirve con el identificador `gemma-4-E2B-it-qat-q4_0-unquantized` |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (referenciado, no incluido en el repo); paquete Loom (`.loom` + `model.json`) |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | `/v1/chat/completions` estilo OpenAI |

## Arquitectura y entrenamiento

No se proporciona informacion sobre la arquitectura interna ni sobre el entrenamiento del modelo base `turintech/gemma-4-E2B-it-Artemis-GGUF` en la informacion disponible. Por la nomenclatura, se trata de un fine-tune instruct de Gemma 4 E2B, pero no constan datos de tokens de entrenamiento, composicion del dataset ni si hubo RLHF, DPO o QAT (el identificador del preset menciona `qat-q4_0`, lo que sugiere cuantizacion consciente del entrenamiento en el modelo original, sin confirmacion en esta ficha).

Lo que si describe el paquete es la pila de ejecucion. Loom genera programas `.loom` especificos para el grafo del modelo mediante `loom-port` (commit `85a695125d`), compilados contra ROCm/hrx-system (commit `cffb8e5e85`) y orientados a la GPU AMD Strix Halo. El servidor `loom-serve` expone una API compatible con OpenAI y permite dos ajustes relevantes: `completion_spin_ns=4294967295` para espera activa de finalizacion en GPU (consume CPU mientras hay trabajo en vuelo, y es la configuracion usada en las mediciones) y `--pool_backing=fixed` para reservar el pool de memoria de forma anticipada en lugar de crecimiento elastico. No hay decodificacion especulativa: el GGUF no incluye cabeza MTP y no se ha publicado drafter para este modelo exacto.

## Capacidades

- Generacion de texto conversacional mediante API estilo OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion segun el preset, con pruebas de rendimiento hasta 32k.
- Salida maxima de 4.096 tokens.
- Concurrencia limitada a 1 peticion simultanea.
- Tool calling: no determinado en la model card.
- Razonamiento / modo thinking: no determinado en la model card.
- Esfuerzo de razonamiento: no aplicable.
- Decodificacion especulativa: no aplicable (sin cabeza MTP ni drafter).
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la soporta.
- Entrada y salida de audio: no soportadas por Loom, aunque el modelo upstream si las soporta.
- Muestreo: no determinado.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Asistente conversacional local en equipos con GPU AMD Strix Halo: el paquete se sirve con `loom-serve` o Lemonade y expone un endpoint compatible con OpenAI, por lo que se puede conectar a cualquier cliente que hable ese protocolo sin adaptar codigo.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto por peticion y un prefill medido de 2092 tok/s en documentos de 32k, es viable resumir o extraer informacion de contratos, informes o expedientes sin salir del equipo.
- Evaluacion de rendimiento de runtimes alternativos: el paquete incluye metodologia completa (mediana de 6 sesiones, comparacion contra llama.cpp ROCm b1413 con los mismos prompts y runner) y enlaces a los runs de CI, lo que permite reproducir la comparativa en un entorno propio.
- Prototipado de agentes conversacionales de un solo hilo: la limitacion a 1 peticion concurrente lo hace adecuado para asistentes personales o de escritorio, no para servicios multi-usuario.
- Integracion en pipelines de desarrollo con API OpenAI: al aceptar el esquema estandar de chat completions, se puede sustituir un endpoint remoto por el local en pruebas de integracion, siempre que no se dependa de tool calling ni de razonamiento explicito (no determinados).
- Investigacion sobre compilacion de grafos para ROCm: el artefacto sirve como caso de estudio de generacion automatica de kernels (loom-port) y de las puertas de correccion pendientes (`kernel_tests`, `golden`, `compare`, `kl`), util para quien trabaje en la pila hrx-system.

## Benchmarks y rendimiento

Mediciones del autor en AMD DevLab Dispatch Strix Halo (runner X2-LA03-S01-D04), limite de potencia 85 W, Loom frente a llama.cpp ROCm `b1413`, mismo GGUF y mismos prompts. La decodificacion se mide sin drafting en ambos motores.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 99,5 | -8 % |
| Decode tok/s, contexto 2k | 96,7 | -8 % |
| Decode tok/s, contexto 32k | 80,0 | +1 % |
| Prefill tok/s, documento 1k | 3061,0 | -68 % |
| Prefill tok/s, documento 2k | 2941,8 | -71 % |
| Prefill tok/s, documento 8k | 2772,9 | -69 % |
| Prefill tok/s, documento 16k | 2505,4 | -61 % |
| Prefill tok/s, documento 32k | 2092,2 | -54 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplicable | no aplicable |

Notas de metodologia: valores medianos de 6 sesiones por fila (mediana de 3 muestras para decode_32k y prefill_8k, 4 muestras para decode_2k, una muestra para el resto); margen calculado como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`; un margen dentro de ±3 % se considera empate. La roofline no se calculo. No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- GPU objetivo: AMD Strix Halo (APU con memoria unificada de gran ancho de banda), mediante ROCm/hrx-system. Las mediciones se hicieron en runners AMD DevLab Dispatch a 85 W.
- VRAM estimada: no disponible. El GGUF es Q3_K_L de un modelo de la clase E2B, por lo que el peso en memoria es pequeno, pero el pool de memoria lo fija el preset Loom y no se publica su tamano.
- GPU recomendadas: Strix Halo es el unico hardware validado en la informacion disponible. No hay datos para A100, H100 ni RTX 4090.
- GPU consumer: no hay confirmacion de soporte en GPUs consumer NVIDIA; el backend es ROCm y el paquete esta etiquetado `strix-halo`.
- Despliegue: `loom-serve` (paquete `hrx-loom[hf]==0.3.0`, con la salvedad de que las versiones publicadas no sirven estos programas y hay que compilar desde el commit `85a695125d` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) o Lemonade mediante `lemonade pull loom-draft/turintech-gemma-4-E2B-it-Artemis-loom`. No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI para este paquete concreto.
- Latencia y throughput: ver tabla de benchmarks; 99,5 tok/s de decode en prompt corto y 2092 tok/s de prefill en 32k como valores de referencia en Strix Halo a 85 W.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La unica comparacion publicada es de motor de inferencia, no de modelo: Loom frente a llama.cpp ROCm `b1413` sobre el mismo GGUF, con los resultados de la tabla de benchmarks (Loom pierde entre un 54 % y un 71 % en prefill y empata o pierde ligeramente en decode, con +1 % en contexto de 32k).

| Aspecto | Loom (este paquete) | llama.cpp ROCm b1413 |
|---|---|---|
| Modelo | mismo GGUF Q3_K_L | mismo GGUF Q3_K_L |
| Hardware | Strix Halo, 85 W | Strix Halo, 85 W |
| Decode, prompt corto | 99,5 tok/s | ~8 % superior |
| Decode, 32k | 80,0 tok/s | ~1 % inferior |
| Prefill, 1k | 3061 tok/s | ~68 % superior |
| Prefill, 32k | 2092 tok/s | ~54 % superior |
| API | OpenAI compatible | servidor propio |

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron con loom-port `85a695125d` y las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia; es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la model card, por lo que no hay garantia publicada de que la salida coincida con la referencia de llama.cpp.
- El repositorio no contiene pesos (0.0 GB): depende del GGUF upstream `turintech/gemma-4-E2B-it-Artemis-GGUF`, cuya disponibilidad y condiciones deben verificarse por separado.
- Concurrencia de 1 peticion: no apto para servicios con varios usuarios simultaneos sin escalado horizontal.
- Capacidades no determinadas: tool calling, razonamiento y muestreo no estan confirmados, lo que impide usarlo con fiabilidad en flujos de agentes o function calling.
- Modalidades perdidas: vision y audio existen en el modelo upstream pero Loom no las soporta.
- Idiomas no disponibles en la informacion; no se puede asumir calidad multilingue.
- Licencia MIT declarada en el paquete, pero el modelo base es un fine-tune de Gemma 4: deben revisarse los terminos de la licencia de Gemma aplicables al modelo derivado antes de uso comercial.
- Rendimiento inferior a llama.cpp en prefill (hasta un 71 % menos), lo que penaliza cargas con prompts largos.
- Mediciones realizadas en runners DevLab que varian entre sesiones; no hay roofline calculado ni datos de 4 streams.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/turintech-gemma-4-E2B-it-Artemis-loom
- Modelo base GGUF: https://huggingface.co/turintech/gemma-4-E2B-it-Artemis-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de medicion en CI (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50652850097
- `info.json` con throughput y fuentes de medida: https://huggingface.co/loom-draft/turintech-gemma-4-E2B-it-Artemis-loom/blob/main/info.json
