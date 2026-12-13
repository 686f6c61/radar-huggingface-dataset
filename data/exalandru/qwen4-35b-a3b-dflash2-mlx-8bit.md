# exalandru/Qwen4-35B-A3B-Dflash2-MLX-8bit

## Resumen

Qwen4-35B-A3B-Dflash2-MLX-8bit es una cuantizacion en 8 bits del drafter DFlash 2 de Inco AI para el modelo Qwen4-35B-A3B, empaquetada en formato MLX por el usuario exalandru para su uso con el motor de inferencia oMLX en hardware Apple Silicon. No es un modelo generativo autonomo: es un modelo auxiliar de decodificacion especulativa que predice los siguientes 7 tokens de golpe para que el modelo objetivo grande los verifique en una sola pasada, acelerando la generacion sin alterar la salida.

El modelo base (incoai/Qwen4-35B-A3B-DFlash2) deriva del drafter original de RadixArk, reentrenado por Inco AI sobre datos de contexto largo y publicado bajo licencia Apache 2.0. Esta version concreta aplica cuantizacion afina de 8 bits con tamano de grupo 64 sobre las 47 capas lineales, manteniendo los codebooks del selector de candidatos y las normas en BF16. El resultado ocupa 539 MB frente a los 790 MB del original en BF16.

Es relevante para desarrolladores que ejecutan Qwen4-35B-A3B en Macs con chip M-series y quieren reducir la latencia de decodificacion sin sacrificar la fidelidad de las respuestas. Segun las mediciones del autor, ofrece ganancias de hasta 1,68x en velocidad de decodificacion con prompts cortos y de hasta 1,52x con prompts de 125K tokens, manteniendo la salida identica bit a bit respecto a la ejecucion sin especulacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer drafter para decodificacion especulativa (DFlash 2) |
| Parametros totales | 395.158.784 |
| Parametros activos | no disponible (no es MoE; el 35B-A3B del nombre corresponde al modelo objetivo) |
| Longitud de contexto | no disponible (entrenado con datos de contexto largo segun el autor) |
| Tipos de cuantizacion | Afina 8 bits, group size 64 (capas lineales); BF16 para codebooks y normas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificacion especulativa basado en la arquitectura DFlash 2 de Inco AI. Incorpora 47 capas lineales que incluyen proyecciones `fc`, atencion q/k/v/o, MLP gate/up/down, proyecciones del kernel de convolucion y una proyeccion selectora. Dispone de dos codebooks de seleccion de candidatos de dimensiones 2 x 248.320 x 256, que se mantienen en BF16 y representan 254 MB del total del checkpoint. El drafter predice 7 tokens por paso, que el modelo objetivo Qwen4-35B-A3B verifica en una unica pasada.

El entrenamiento parte del drafter original de RadixArk y fue continuado por Inco AI con datos adicionales de contexto largo. La model card indica que el reentrenamiento no muestra diferencias de velocidad frente al original de RadixArk en el prompt de revision de codigo probado, aunque si mejora la cobertura de contexto. La cuantizacion a 8 bits la realiza el autor de esta ficha (exalandru) replicando el esquema que oMLX aplica en tiempo de carga, pero guardado de antemano para evitar ese coste en cada arranque.

## Capacidades

- Prediccion especulativa de los siguientes 7 tokens para el modelo objetivo Qwen4-35B-A3B.
- Aceleracion de la decodificacion sin modificar la salida: las respuestas son identicas a las del modelo objetivo sin especulacion.
- Compatible con las cuantizaciones oQ8e, oQ6e, oQ5e, oQ4e y sus equivalentes oQh del modelo objetivo.
- Funciona con prompts cortos y con contextos largos (probado con 124.776 tokens).
- Integracion con oMLX 0.8.6 o superior y con mlx-vlm.
- No soporta generacion autonoma, tool calling, vision ni agentes: es exclusivamente un componente de aceleracion.

## Casos de uso

- Aceleracion de inferencia local en Mac: se descarga junto al modelo objetivo Qwen4-35B-A3B en oMLX, se activa DFlash y se obtiene hasta 1,68x mas velocidad de decodificacion en prompts cortos con la cuantizacion oQ4e.
- Revision de codigo sobre repositorios grandes: con un prompt de 125K tokens, el drafter mantiene una ganancia de 1,52x en decodificacion, lo que reduce el tiempo de espera en tareas de analisis de codigo extenso.
- Despliegue en produccion con multiples peticiones concurrentes: con 2 peticiones simultaneas lidera frente a MTP (1,30x en oQ8e), util para servidores ligeros en Apple Silicon.
- Sustitucion de MTP integrado: cuando el modelo objetivo tiene MTP activado, se desactiva y se usa DFlash en su lugar; oMLX solo ejecuta un metodo de especulacion a la vez.
- Reduccion de coste energetico en inferencia: al generar mas tokens por pasada del modelo grande, se reduce el numero de pasadas completas y por tanto el consumo en portatiles y estaciones Mac.
- Pruebas de fidelidad de decodificacion especulativa: sirve como referencia para comparar aceptacion del drafter sobre fine-tunes del modelo objetivo (por ejemplo, variantes uncensored), donde la aceptacion puede ser menor que sobre el modelo original.

## Benchmarks y rendimiento

Mediciones del autor en oMLX 0.8.6rc1 sobre un M3 Ultra, decodificacion greedy, KV cache cuantizada a afina 8 bits y PLE SSD offload activado. Cada cifra promedia dos rondas en orden inverso.

Una peticion, prompts cortos (3 prompts de 512 tokens: codigo, explicacion, matematicas):

| Configuracion | oQ8e (tok/s) | oQ4e (tok/s) |
|---|---:|---:|
| Sin especulacion | 100 (1,0x) | 109 (1,0x) |
| MTP integrado | 155 (1,55x) | 167 (1,53x) |
| DFlash, drafter BF16 | 156 (1,56x) | 177 (1,62x) |
| DFlash, drafter 8 bits | 156 (1,56x) | 183 (1,68x) |
| DFlash, drafter 6 bits | 160 (1,60x) | 185 (1,70x) |
| DFlash, drafter 5 bits | 160 (1,60x) | 178 (1,63x) |
| DFlash, drafter 4 bits | 158 (1,58x) | 184 (1,68x) |

Una peticion, prompt de 125K tokens (solo decodificacion):

| Configuracion | oQ8e (tok/s) | oQ4e (tok/s) |
|---|---:|---:|
| Sin especulacion | 70 (1,0x) | 75 (1,0x) |
| MTP integrado | 91 (1,30x) | 110 (1,47x) |
| DFlash, drafter 8 bits | 96 (1,37x) | 114 (1,52x) |
| DFlash, drafter 6 bits | 96 (1,38x) | 115 (1,54x) |

Multiples peticiones simultaneas (2 y 4 peticiones cortas de 512 tokens):

| Configuracion | oQ8e, 2 pet. | oQ8e, 4 pet. | oQ4e, 2 pet. | oQ4e, 4 pet. |
|---|---:|---:|---:|---:|
| Sin especulacion | 144 (1,00x) | 210 (1,00x) | 167 (1,00x) | 241 (1,00x) |
| MTP integrado | 173 (1,20x) | 210 (1,00x) | 189 (1,13x) | 235 (0,97x) |
| DFlash, drafter 8 bits | 187 (1,30x) | 207 (0,99x) | 201 (1,20x) | 241 (1,00x) |

Las diferencias entre niveles de cuantizacion del drafter estan dentro del ruido entre ejecuciones. Con 4 peticiones simultaneas la GPU ya esta saturada y ningun metodo de especulacion aporta ganancia. Las ganancias dependen del prompt, siendo matematicas el que mas se beneficia.

## Requisitos de hardware

- VRAM/unificada: el checkpoint ocupa 539 MB en disco; en memoria se suma al modelo objetivo Qwen4-35B-A3B (varios GB segun cuantizacion).
- Hardware objetivo: Apple Silicon con MLX. Las mediciones se realizaron en un M3 Ultra; no hay datos para otros chips.
- No esta pensado para GPUs NVIDIA ni para CUDA; requiere el stack MLX.
- Despliegue: oMLX 0.8.6 o superior (con soporte DFlash2) y mlx-vlm. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Configuracion: desactivar MTP en el modelo objetivo, activar DFlash, apuntar el drafter a esta carpeta y dejar la cuantizacion del drafter desactivada (ya viene cuantizado).
- Throughput medido: entre 156 y 185 tok/s en prompts cortos y entre 96 y 115 tok/s con prompts de 125K tokens, segun cuantizacion del objetivo.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Cuantizacion | Licencia | Uso |
|---|---|---|---|---|---|
| Este modelo (exalandru, MLX 8 bits) | 395 M | safetensors MLX | Afina 8 bits, group 64 | Apache 2.0 | oMLX / mlx-vlm |
| incoai/Qwen4-35B-A3B-DFlash2 | no disponible | safetensors | BF16 | Apache 2.0 | oMLX, Splash |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | safetensors | BF16 | no disponible | oMLX |
| MTP integrado en Qwen4-35B-A3B | no disponible | integrado en el objetivo | n/a | Apache 2.0 | oMLX |

Frente al drafter BF16 de Inco, esta version ocupa un 32% menos (539 MB frente a 790 MB) con velocidad practicamente identica. Frente a MTP integrado, DFlash lidera en oQ4e con una peticion y con dos peticiones en ambas cuantizaciones, y empata en oQ8e con una peticion.

## Limitaciones y advertencias

- No es un modelo autonomo: solo funciona como drafter junto a un modelo objetivo Qwen4-35B-A3B en oMLX; no genera respuestas por si mismo.
- La aceptacion del drafter puede ser menor sobre fine-tunes del modelo objetivo (por ejemplo, variantes uncensored) que sobre el Qwen4-35B-A3B original.
- Solo compatible con Apple Silicon y MLX; no hay soporte para CUDA ni para motores de inferencia habituales en servidores.
- Requiere oMLX 0.8.6 o superior; versiones anteriores no soportan DFlash2.
- Con 4 peticiones concurrentes la ganancia desaparece (0,99x-1,01x) porque la GPU ya esta saturada.
- Las diferencias entre niveles de cuantizacion del drafter estan dentro del ruido; no se debe esperar una mejora monotona al bajar bits.
- No hay datos publicados de sesgos, idiomas soportados ni longitud de contexto del drafter.
- Licencia Apache 2.0 permite uso comercial, pero el modelo objetivo con el que se combina puede tener su propia licencia que debe verificarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/exalandru/Qwen4-35B-A3B-Dflash2-MLX-8bit
- Modelo base: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Drafter original de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- oMLX: https://github.com/jundot/omlx
- Splash (motor de Inco AI para Apple Silicon): https://github.com/incoai/splash
- Modelo objetivo oQ8e: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ8e-mtp
- Modelo objetivo oQ6e: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ6e-mtp
- Modelo objetivo oQ5e: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ5e-mtp
- Modelo objetivo oQ4e: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ4e-mtp
