# loom-draft/prism-ml-Ternary-Bonsai-8B-loom

## Resumen

`loom-draft/prism-ml-Ternary-Bonsai-8B-loom` es un paquete de despliegue para el runtime Loom (ecosistema de ejecucion sobre ROCm/hrx-system) del checkpoint GGUF `prism-ml/Ternary-Bonsai-8B-gguf` en precision F16. No es un modelo nuevo ni un fine-tune: es una conversion generada automaticamente con la herramienta `loom-port` (commit `85a695125d`) que produce programas `.loom` y una tarjeta `model.json` a partir del GGUF original sin modificar sus pesos. El modelo subyacente, Ternary-Bonsai-8B, es un modelo de 8.000 millones de parametros con pesos ternarios, orientado a inferencia de bajo coste en hardware AMD.

Su relevancia es fundamentalmente de infraestructura: permite servir el checkpoint con `loom-serve` y con Lemonade sobre GPU AMD Strix Halo (APU con memoria unificada), compitiendo directamente con llama.cpp ROCm en velocidad de decodificacion y prefill. El paquete esta marcado explicitamente como "draft runtime": requiere compilar `loom-serve` desde un commit concreto de `loom-port`, porque las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade aun no pueden servirlo.

La ficha describe tanto el paquete Loom como el modelo base, indicando que datos provienen de cada uno y marcando como "no disponible" todo lo que la model card no documenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base con pesos ternarios; arquitectura interna no documentada en la model card) |
| Parametros totales | 8B (segun el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom); llama.cpp de referencia configurado con `-c 65536` |
| Tipos de cuantizacion | F16 (checkpoint `Ternary-Bonsai-8B-F16.gguf`); no se documentan otras variantes |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (origen) y paquete Loom (`.loom` + `model.json`) |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Hardware objetivo | AMD Strix Halo (ROCm / hrx-system) |
| Tamano del repo | 0,0 GB (sin datos de pesos en el repo de Hugging Face) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo base (tipo de transformer, atencion, capas, dimensiones) ni los datos de entrenamiento, el numero de tokens vistos o si se aplico RLHF o DPO. Lo unico deducible del identificador es que se trata de un modelo de 8.000 millones de parametros con pesos ternarios (de ahi "Ternary"), lo que reduce el ancho de banda de memoria necesario para la inferencia y explica su encaje en APUs con memoria unificada como Strix Halo.

La contribucion tecnica de este repositorio es el pipeline de portado: `loom-port` genera kernels y programas `.loom` a partir del GGUF sin pasar por un LLM en el bucle, y `loom-serve` los ejecuta sobre ROCm/hrx-system. La model card indica que el GGUF no incluye cabeza MTP y que no hay drafter publicado para este modelo exacto, por lo que la decodificacion especulativa no aplica en ninguna de las dos comparaciones.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion en el preset Loom.
- Salida limitada a 4.096 tokens por peticion en el preset.
- Tool calling: no determinado en la model card.
- Modo de razonamiento / thinking: no determinado en la model card.
- Esfuerzo de razonamiento (reasoning effort): no aplicable.
- Decodificacion especulativa: no aplicable (sin cabeza MTP y sin drafter publicado).
- Entrada de imagen: no aplicable.
- Entrada o salida de audio: no aplicable.
- Multilingue: no disponible.
- Concurrencia: 1 peticion simultanea.

## Casos de uso

- Evaluacion de rendimiento en AMD Strix Halo: el paquete sirve para reproducir los benchmarks publicados (decode y prefill con prompts de 1k a 32k) y comparar Loom frente a llama.cpp ROCm con el mismo GGUF y el mismo runner.
- Asistente conversacional local en APU: con 40.960 tokens de contexto y una API compatible con OpenAI, puede atender chat multi-turno en un equipo con memoria unificada sin GPU discreta.
- Procesamiento de documentos largos: el prefill de 32k tokens (90,7 tok/s en Loom) permite resumir o consultar documentos extensos en una sola peticion, aunque con coste de prefill notable.
- Integracion en Lemonade: `lemonade pull loom-draft/prism-ml-Ternary-Bonsai-8B-loom` permite desplegar el modelo desde el gestor de modelos de Lemonade una vez que la version de `hrx-loom` incluya el commit necesario.
- Desarrollo de kernels y runtime: el paquete es un caso de prueba real para `loom-port` y `loom-serve`, util para validar la generacion de kernels contra el GGUF original.
- Servicio local de baja concurrencia: con 1 peticion concurrente y 4.096 tokens de salida maxima, encaja en escenarios de un solo usuario o prototipos, no en servidores multiusuario.
- Comparativa de backends ROCm frente a Vulkan: la metodologia de la model card usa el mejor backend de llama.cpp disponible en cada fila, lo que permite reutilizar el paquete para estudios de rendimiento por backend.

## Benchmarks y rendimiento

Rendimiento de Loom frente a llama.cpp ROCm `llamacpp-rocm/b1412` sobre AMD DevLab Dispatch Strix Halo a 85 W de limite de potencia (medido el 2026-12-20; mediana de 3 sesiones):

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decode, prompt corto | 10,7 | -9 % |
| Decode, contexto de 2k | 10,6 | -8 % |
| Decode, contexto de 32k | 8,6 | -9 % |
| Prefill, documento de 1k | 460,1 | -53 % |
| Prefill, documento de 2k | 437,2 | -57 % |
| Prefill, documento de 8k | 274,4 | -72 % |
| Prefill, documento de 16k | 174,5 | -80 % |
| Prefill, documento de 32k | 90,7 | -87 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Notas de metodologia relevantes: Loom se sirve con espera activa (`completion_spin_ns=4294967295`) y `--pool_backing=fixed`; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; ambos sin barrido de ajuste y sin drafting. Los margenes se calculan como (Loom / max(ROCm, Vulkan) - 1) x 100 %. El roofline no se calculo. La model card no reporta resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K ni similares); no se han publicado en la informacion disponible.

## Requisitos de hardware

- Hardware medido: AMD Strix Halo (APU con memoria unificada), runners AMD DevLab Dispatch, limite de potencia de 85 W.
- VRAM estimada: no disponible en la model card. Al ser un modelo de 8B en F16 con pesos ternarios, el checkpoint ocupa del orden de decenas de GB en F16; no se publica una cifra de memoria del preset Loom.
- GPU recomendadas: exclusivamente AMD con soporte ROCm/hrx-system; el paquete esta etiquetado para Strix Halo. No se documenta soporte para NVIDIA ni para GPU discretas AMD.
- GPU de consumo: no se confirma compatibilidad con RTX 4090 ni con GPUs NVIDIA; en AMD, el objetivo declarado es Strix Halo.
- Despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"` mas compilacion desde el commit `85a695125d` de `loom-port` mientras no haya release), o Lemonade con `lemonade pull`. llama.cpp se usa solo como referencia de comparacion.
- Latencia y throughput: 10,7 tok/s de decode con prompt corto, 8,6 tok/s con 32k de contexto; prefill de 460,1 tok/s en 1k y 90,7 tok/s en 32k. La decodificacion especulativa no esta disponible.
- Aviso: el paquete es un "draft runtime"; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlo todavia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary-Bonsai-8B via Loom (este) | 8B, pesos ternarios | 40.960 tokens (preset) | 10,7 tok/s decode; 460,1 tok/s prefill 1k en Strix Halo | MIT | Paquete Loom en HF; requiere build de `loom-serve` desde commit |
| Ternary-Bonsai-8B via llama.cpp ROCm | 8B, pesos ternarios | 65.536 tokens configurados | Aproximadamente 8-9 % mas rapido en decode y 53-87 % mas rapido en prefill que Loom | MIT (modelo base) | GGUF `prism-ml/Ternary-Bonsai-8B-gguf` en HF; runtime estable |
| Alternativas de 8B en precision reducida | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa con datos medidos es la del propio autor frente a llama.cpp ROCm y Vulkan sobre el mismo GGUF. No se dispone de datos de otros modelos de 8B con cuantizacion ternaria en la informacion proporcionada.

## Limitaciones y advertencias

- Paquete en estado draft: requiere compilar `loom-serve` desde el commit `85a695125d` de `loom-port`; hrx-loom 0.3.0 y Lemonade publicados no lo sirven.
- Rendimiento inferior a llama.cpp en todas las metricas medidas: entre un 8 % y un 9 % menos en decode y entre un 53 % y un 87 % menos en prefill, con la brecha creciendo con la longitud del documento.
- Correctness sin evidencia: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la model card; no hay validacion publicada de que la salida coincida con la referencia de llama.cpp.
- Concurrencia limitada a 1 peticion; no apto para servidores multiusuario sin cambios en el preset.
- Salida maxima de 4.096 tokens en el preset, inferior al contexto de 40.960 tokens.
- Tool calling, modo de razonamiento y muestreo figuran como "not determined": no conviene asumir su funcionamiento en produccion.
- Sin soporte de vision ni audio; decodificacion especulativa no aplicable.
- Idiomas soportados no documentados: no se puede garantizar calidad multilingue.
- Licencia MIT, permisiva para uso comercial, pero el modelo base y el runtime tienen repositorios y commits distintos que conviene verificar antes de desplegar.
- Dependencia de hardware AMD Strix Halo y ROCm; no hay evidencia de funcionamiento en NVIDIA.
- Sesgos y riesgo de alucinacion: no documentados en la model card; al ser un modelo de 8B en pesos ternarios, cabe esperar degradacion respecto a modelos de mayor precision, pero no hay mediciones publicadas.
- Los runners de benchmark difieren entre sesiones y la medicion se hizo con espera activa, que consume CPU mientras hay trabajo en GPU.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/prism-ml-Ternary-Bonsai-8B-loom
- Modelo base GGUF: https://huggingface.co/prism-ml/Ternary-Bonsai-8B-gguf
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch run 50626259175): https://github.com/loom-fun/loom-port/actions/runs/50626259175
- `info.json` con throughput y fuentes de medida: referenciado en la model card como `info.json` del propio repositorio
