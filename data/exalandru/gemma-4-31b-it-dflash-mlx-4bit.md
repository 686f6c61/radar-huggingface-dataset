# exalandru/Gemma-4-31B-IT-DFlash-MLX-4bit

## Resumen

Gemma-4-31B-IT-DFlash-MLX-4bit es una cuantizacion en 4 bits del drafter DFlash de z-lab para el modelo Gemma-4-31B-IT de Google. No es un modelo generativo autonomo, sino un modelo auxiliar de decodificacion especulativa (speculative decoding) que acelera la inferencia del modelo objetivo sin alterar sus respuestas. El autor de esta version cuantizada es exalandru, y el checkpoint esta empaquetado en formato MLX para ejecutarse en oMLX sobre hardware Apple Silicon.

El drafter original cuenta con 1.540 millones de parametros distribuidos en 5 capas (4 de ventana deslizante y 1 de atencion completa) y propone bloques de 16 tokens que el modelo grande verifica en una sola pasada. Esta version reduce el peso de 3.072 MB (BF16) a 864 MB mediante cuantizacion afina de 4 bits con grupo de tamano 64, manteniendo las capas de normalizacion en BF16.

La relevancia actual reside en que permite obtener aceleraciones de entre 1,5x y 3,6x en decodificacion sobre Gemma-4-31B-IT en equipos con Apple Silicon, con una huella de memoria reducida y sin modificar la salida del modelo objetivo. La licencia Apache 2.0 facilita su integracion en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash block-diffusion drafter (5 capas: 4 sliding-window, 1 full attention) |
| Parametros totales | 1.540 millones (modelo base original) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Afina 4 bits, grupo 64 (36 capas lineales); normas en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 864 MB |

## Arquitectura y entrenamiento

El modelo es un drafter de difusion por bloques (block-diffusion) disenado para decodificacion especulativa sobre Gemma-4-31B-IT. Consta de 5 capas que leen las activaciones de las capas 1, 12, 23, 35, 46 y 57 del modelo objetivo, y reutiliza los embeddings, la cabeza de salida y el tokenizador de Gemma-4-31B-IT. Propone bloques de 16 tokens por paso de especulacion, que el modelo grande verifica en una unica pasada y acepta o rechaza segun coincidencia.

El drafter original fue entrenado por z-lab sobre el Gemma-4-31B-IT original. Esta version cuantizada conserva el mismo layout que oMLX genera al cuantizar el drafter en tiempo de carga, pero guardado con antelacion. Casi todo el peso del modelo reside en capas lineales, por lo que el tamano escala de forma casi lineal con el nivel de bits. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Decodificacion especulativa: propone bloques de 16 tokens que el modelo objetivo verifica en una sola pasada.
- Aceleracion de inferencia sin alterar la salida: las respuestas son identicas a las de Gemma-4-31B-IT sin especulacion.
- Compatibilidad con cualquier cuantizacion de google/gemma-4-31B-it y de sus fine-tunes (incluidas versiones abliterated o uncensored).
- Integracion con oMLX 0.8.6 o superior en hardware Apple Silicon.
- No soporta generacion autonoma de texto: requiere siempre un modelo objetivo.
- No dispone de tool calling, agentes, vision ni audio por si mismo.

## Casos de uso

- Aceleracion de inferencia local en Mac: desplegar Gemma-4-31B-IT en oMLX con DFlash activado para reducir el tiempo de decodificacion entre 2,1x y 2,7x segun el nivel de cuantizacion del objetivo, manteniendo respuestas identicas.
- Generacion de codigo interactiva: en prompts de codigo se observan aceleraciones de hasta 3,6x, lo que mejora la experiencia en asistentes de programacion locales sobre Apple Silicon.
- Razonamiento matematico: el drafter alcanza longitudes de aceptacion de hasta 8,6 tokens por paso en MATH-500, adecuado para flujos de resolucion de problemas con verificacion paso a paso.
- Servicio de chat en produccion sobre Mac Studio o Mac Pro: combinar el drafter 4 bits (864 MB) con el objetivo cuantizado oQ4e para maximizar throughput con memoria limitada.
- Evaluacion comparativa de metodos de especulacion: usar el drafter como referencia frente al assistant drafter de Google (VLM MTP) en experimentos de latencia.
- Prototipado de pipelines de inferencia acelerada: integrar en oMLX para validar la viabilidad de decodificacion especulativa antes de migrar a vLLM en GPU NVIDIA.
- Fine-tunes especializados: emparejar con versiones abliterated o uncensored de Gemma-4-31B-IT, asumiendo una tasa de aceptacion potencialmente inferior a la reportada por z-lab.

## Benchmarks y rendimiento

Aceleracion medida en oMLX 0.8.6rc1 sobre M3 Ultra, peticion unica, decoding greedy, 3 prompts (codigo, explicacion, matematicas), promedio sobre 448 tokens, una ejecucion por configuracion. Objetivo: Gemma-4-31B-IT-Heretic-ARA en cuantizaciones oQe.

| Configuracion | oQ8e (tok/s) | oQ6e (tok/s) | oQ4e (tok/s) |
|---|---:|---:|---:|
| Sin especulacion | 18 (1,0x) | 21 (1,0x) | 26 (1,0x) |
| Sin especulacion, KV cache sin comprimir | 19 | 23 | 29 |
| Assistant drafter de Google (VLM MTP) | 45 (2,35x) | 50 (2,2x) | 53 (1,8x) |
| DFlash, drafter BF16 | 50 (2,85x) | 57 (2,7x) | 62 (2,4x) |
| DFlash, drafter 8 bits | 48 (2,75x) | 51 (2,4x) | 57 (2,2x) |
| DFlash, drafter 6 bits | 49 (2,75x) | 48 (2,25x) | 56 (2,15x) |
| DFlash, drafter 4 bits | 48 (2,7x) | 49 (2,35x) | 54 (2,1x) |

Datos reportados por z-lab para el drafter original: longitud de aceptacion de 4,2 (MT-Bench) a 8,6 (MATH-500) tokens por paso de verificacion y hasta 5,8x de aceleracion con concurrencia 1, medido en vLLM sobre NVIDIA B300.

## Requisitos de hardware

- VRAM o memoria unificada: 864 MB para el drafter en 4 bits, adicionales al modelo objetivo Gemma-4-31B-IT.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro, Max y Ultra). Las mediciones se realizaron en un M3 Ultra.
- No esta disenado para GPU NVIDIA ni consumer GPU tipo RTX 4090; para ese hardware debe usarse el drafter original en vLLM.
- Despliegue: exclusivamente mediante oMLX 0.8.6 o superior. No compatible con llama.cpp, Ollama, TGI ni vLLM en este formato MLX.
- Latencia y throughput: 48-54 tok/s con drafter 4 bits sobre objetivo oQ4e, oQ6e y oQ8e respectivamente, frente a 18-26 tok/s sin especulacion.
- Requiere desactivar VLM MTP en el modelo objetivo y dejar la cuantizacion del drafter desactivada (ya viene cuantizado).

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Aceleracion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DFlash MLX 4 bits (este) | 1,54B | MLX safetensors | 2,1x-2,7x en M3 Ultra | Apache 2.0 | Hugging Face |
| DFlash BF16 (z-lab) | 1,54B | safetensors | 2,4x-2,85x en M3 Ultra; hasta 5,8x en B300 | no disponible | Hugging Face |
| Assistant drafter de Google (VLM MTP) | no disponible | no disponible | 1,8x-2,35x en M3 Ultra | no disponible | integrado en oMLX |
| Drafter Qwen4 (mencionado en la card) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo autonomo: requiere siempre un modelo objetivo Gemma-4-31B-IT y no genera respuestas por si mismo.
- La cuantizacion a 4 bits reduce el rendimiento entre un 3 % y un 17 % frente al drafter BF16, a cambio de 1,4 a 2,2 GB menos de memoria.
- La tasa de aceptacion puede ser inferior a las cifras de z-lab cuando se empareja con fine-tunes (abliterated, uncensored u otros).
- La aceleracion depende fuertemente del prompt: aproximadamente 1,5x-2x en prosa y hasta 3,6x en codigo y matematicas.
- Solo funciona en oMLX sobre Apple Silicon; no hay soporte para GPU NVIDIA, AMD ni otros runtimes.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion o idiomas soportados del drafter, ya que su comportamiento esta determinado por el modelo objetivo.
- La licencia Apache 2.0 permite uso comercial, pero el modelo objetivo Gemma-4-31B-IT se rige por su propia licencia, que debe verificarse por separado.
- El recuento de parametros del repo no esta verificado por Hugging Face; el tamano del repo (0,9 GB) corresponde al checkpoint cuantizado, no al modelo completo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/exalandru/Gemma-4-31B-IT-DFlash-MLX-4bit
- Modelo base original: https://huggingface.co/z-lab/gemma-4-31B-it-DFlash
- Modelo objetivo Gemma-4-31B-IT: https://huggingface.co/google/gemma-4-31B-it
- Cuantizacion objetivo oQ4e: https://huggingface.co/exa-quants/Gemma-4-31B-IT-Heretic-ARA-oQ4e
- Cuantizacion objetivo oQ6e: https://huggingface.co/exa-quants/Gemma-4-31B-IT-Heretic-ARA-oQ6e
- Cuantizacion objetivo oQ8e: https://huggingface.co/exa-quants/Gemma-4-31B-IT-Heretic-ARA-oQ8e
- Repositorio oMLX: https://github.com/jundot/omlx
- Paper DFlash: https://arxiv.org/abs/2602.06036
