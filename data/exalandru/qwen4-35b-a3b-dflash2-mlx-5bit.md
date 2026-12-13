# exalandru/Qwen4-35B-A3B-Dflash2-MLX-5bit

## Resumen

Qwen4-35B-A3B-Dflash2-MLX-5bit es una cuantizacion en 5 bits del drafter DFlash 2 para el modelo Qwen4-35B-A3B, publicada por el usuario exalandru para su uso con el motor de inferencia oMLX sobre Apple Silicon. No se trata de un modelo generativo autonomo, sino de un modelo auxiliar de decodificacion especulativa: predice los siguientes 7 tokens de golpe y el modelo objetivo Qwen4-35B-A3B los verifica en una sola pasada, aceptando los que coinciden. El resultado es una aceleracion de la decodificacion sin alterar la salida final del modelo grande.

El checkpoint deriva de incoai/Qwen4-35B-A3B-DFlash2, un drafter entrenado por Inco AI a partir del trabajo original de RadixArk y afinado adicionalmente con datos de contexto largo bajo licencia Apache 2.0. La cuantizacion aplica precision afina de 5 bits con tamano de grupo 64 a las 47 capas lineales, manteniendo en BF16 los codebooks del selector de candidatos y las proyecciones de normalizacion, lo que da un repositorio de aproximadamente 0,9 GB.

Es relevante para desarrolladores que ejecutan Qwen4-35B-A3B en Mac con oMLX 0.8.6 o superior y quieren reducir la latencia de decodificacion sin sacrificar exactitud. Segun las mediciones del autor, la mejora alcanza hasta 1,70x en prompts cortos con el objetivo cuantizado a 4 bits y se mantiene en torno a 1,50x con prompts de 125K tokens, con una salida identica a la del modelo sin especulacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter de decodificacion especulativa DFlash 2 (modelo auxiliar de prediccion de tokens para Qwen4-35B-A3B) |
| Parametros totales | 395.158.784 (dato de safetensors) |
| Parametros activos | no disponible (no es MoE; el modelo objetivo Qwen4-35B-A3B si lo es) |
| Longitud de contexto | no disponible de forma explicita; entrenado con datos de contexto largo y probado con prompts de 124.776 tokens |
| Tipos de cuantizacion | Afina 5 bits, group size 64 en las 47 capas lineales; BF16 en codebooks del selector y en normas y kernels de convolucion base |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificacion especulativa, no un transformer generativo completo. Su funcion es proponer hasta 7 tokens candidatos por paso, que el modelo objetivo Qwen4-35B-A3B verifica en una unica pasada; los tokens aceptados se conservan y los rechazados se descartan, garantizando que la salida sea identica a la del modelo sin especulacion. La arquitectura incluye 47 capas lineales (proyecciones fc, atencion q/k/v/o, MLP gate/up/down, proyecciones del kernel de convolucion y proyeccion del selector) y dos codebooks de seleccion de candidatos de dimensiones 2 x 248.320 x 256, que se mantienen en BF16.

El entrenamiento parte del drafter original de RadixArk, que Inco AI volvio a entrenar con datos de contexto largo y publico bajo Apache 2.0. El autor de esta cuantizacion indica que el drafter se entreno sobre el Qwen4-35B-A3B original y que, al emparejarse con fine-tunes de ese modelo, la tasa de aceptacion puede ser inferior. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Prediccion especulativa de hasta 7 tokens por paso para acelerar la decodificacion de Qwen4-35B-A3B.
- Verificacion en una sola pasada por parte del modelo objetivo, con salida identica a la del modelo sin especulacion.
- Funcionamiento con prompts cortos y con contextos largos (probado con un prompt de 124.776 tokens).
- Compatibilidad con los cuantizados objetivo oQ4e, oQ5e, oQ6e y oQ8e, asi como sus equivalentes oQh.
- Soporte de multiples peticiones concurrentes (medido con 2 y 4 peticiones simultaneas).
- No genera texto de forma autonoma, no soporta tool calling ni agentes por si mismo y no tiene capacidades de vision o audio.

## Casos de uso

- Aceleracion de inferencia local en Mac: se coloca junto al modelo objetivo Qwen4-35B-A3B en oMLX y se activa DFlash para reducir la latencia de decodificacion en prompts cortos, con ganancias de hasta 1,70x.
- Revision de codigo sobre repositorios grandes: con prompts de unos 125K tokens, el drafter mantiene ganancias de 1,50x a 1,54x, lo que resulta util para tareas de analisis de fuentes extensas.
- Despliegue con cuantizacion agresiva: al combinarse con el objetivo oQ4e, ofrece la mayor aceleracion medida (1,70x en prompts cortos), adecuada para equipos con memoria unificada limitada.
- Servicio de multiples peticiones: con 2 peticiones concurrentes mantiene ganancias de 1,20x a 1,33x, util para entornos de desarrollo con varios usuarios.
- Generacion de matematicas y explicaciones: el autor senala que las matematicas son el tipo de prompt que mas se beneficia, por lo que encaja en asistentes tecnicos de resolucion de problemas.
- Evaluacion de pipelines de decodificacion especulativa: sirve para comparar DFlash frente al MTP integrado en oMLX sin cambiar la salida del modelo.
- Experimentacion con fine-tunes: puede emparejarse con variantes del Qwen4-35B-A3B, aunque con posible menor tasa de aceptacion.

## Benchmarks y rendimiento

Mediciones del autor en oMLX 0.8.6rc1 sobre un M3 Ultra, modo greedy, cache KV cuantizada a afina 8 bits y PLE SSD offload activado. Prompts cortos: 3 prompts de 512 tokens (codigo, explicacion, matematicas). Prompt largo: revision de codigo de 124.776 tokens con 1.024 tokens de salida, solo velocidad de decodificacion.

| Configuracion | oQ8e, prompts cortos | oQ4e, prompts cortos | oQ8e, prompt de 125K | oQ4e, prompt de 125K |
|---|---:|---:|---:|---:|
| Sin especulacion | 100 (1,0x) | 109 (1,0x) | 70 (1,0x) | 75 (1,0x) |
| MTP integrado | 155 (1,55x) | 167 (1,53x) | 91 (1,30x) | 110 (1,47x) |
| DFlash, drafter BF16 | 156 (1,56x) | 177 (1,62x) | 95 (1,35x) | 110 (1,46x) |
| DFlash, drafter 8 bits | 156 (1,56x) | 183 (1,68x) | 96 (1,37x) | 114 (1,52x) |
| DFlash, drafter 6 bits | 160 (1,60x) | 185 (1,70x) | 96 (1,38x) | 115 (1,54x) |
| DFlash, drafter 5 bits | 160 (1,60x) | 178 (1,63x) | 96 (1,38x) | 113 (1,50x) |
| DFlash, drafter 4 bits | 158 (1,58x) | 184 (1,68x) | 94 (1,34x) | 113 (1,51x) |

Peticiones concurrentes (tokens por segundo combinados, 512 tokens cada una):

| Configuracion | oQ8e, 2 peticiones | oQ8e, 4 peticiones | oQ4e, 2 peticiones | oQ4e, 4 peticiones |
|---|---:|---:|---:|---:|
| Sin especulacion | 144 (1,00x) | 210 (1,00x) | 167 (1,00x) | 241 (1,00x) |
| MTP integrado | 173 (1,20x) | 210 (1,00x) | 189 (1,13x) | 235 (0,97x) |
| DFlash, drafter BF16 | 187 (1,30x) | 208 (0,99x) | 202 (1,21x) | 239 (0,99x) |
| DFlash, drafter 8 bits | 187 (1,30x) | 207 (0,99x) | 201 (1,20x) | 241 (1,00x) |
| DFlash, drafter 6 bits | 189 (1,31x) | 217 (1,03x) | 203 (1,22x) | 240 (1,00x) |
| DFlash, drafter 5 bits | 190 (1,33x) | 209 (1,00x) | 201 (1,20x) | 236 (0,98x) |
| DFlash, drafter 4 bits | 189 (1,31x) | 212 (1,01x) | 203 (1,21x) | 244 (1,01x) |

El autor senala que las diferencias entre niveles de cuantizacion del drafter estan dentro del ruido entre ejecuciones, que DFlash es la opcion mas rapida sobre oQ4e y empata con MTP sobre oQ8e con una sola peticion, y que con cuatro peticiones la GPU ya esta saturada y ningun metodo de especulacion aporta ganancia.

## Requisitos de hardware

- El drafter cuantizado ocupa 438 MB (frente a 790 MB del original en BF16); el repositorio completo es de aproximadamente 0,9 GB.
- Requiere Apple Silicon y el motor oMLX 0.8.6 o superior (soporte de DFlash2); no esta pensado para CUDA.
- Las mediciones del autor se realizaron en un M3 Ultra; no se dispone de datos para otros chips.
- La memoria adicional necesaria es reducida en comparacion con el modelo objetivo Qwen4-35B-A3B, que es el que determina los requisitos reales de VRAM o memoria unificada.
- Opciones de despliegue: oMLX (principal) y mlx-vlm. El motor Splash de Inco descarga su propio drafter, por lo que estas copias cuantizadas no se usan alli.
- Configuracion necesaria en el modelo objetivo: desactivar MTP (oMLX ejecuta un solo metodo de especulacion a la vez), activar DFlash y desactivar la cuantizacion del drafter, ya que este checkpoint ya esta cuantizado.
- No se dispone de datos de latencia absoluta ni de throughput fuera de las tablas relativas anteriores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Dflash2-MLX-5bit (este) | 395.158.784 | no disponible | Drafter DFlash 2, 5 bits, para oMLX | Apache 2.0 | Hugging Face |
| incoai/Qwen4-35B-A3B-DFlash2 | no disponible | no disponible | Drafter DFlash 2 original en BF16 | Apache 2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | no disponible | Drafter DFlash 2 original de RadixArk | no disponible | Hugging Face |
| MTP integrado en oMLX | no disponible | no disponible | Especulacion nativa del objetivo | no disponible | Incluido en oMLX |

No se dispone de datos de benchmarks estandar (MMLU, HumanEval, GSM8K) para este drafter, ya que su funcion es acelerar la decodificacion sin alterar la salida del modelo objetivo.

## Limitaciones y advertencias

- No es un modelo generativo autonomo: solo funciona como drafter junto a Qwen4-35B-A3B en oMLX o mlx-vlm.
- Requiere oMLX 0.8.6 o superior; versiones anteriores no soportan DFlash2.
- No puede usarse simultaneamente con MTP, ya que oMLX ejecuta un unico metodo de especulacion a la vez.
- La tasa de aceptacion puede ser menor cuando se empareja con fine-tunes del Qwen4-35B-A3B en lugar del modelo original.
- Las ganancias dependen del tipo de prompt; las matematicas se benefician mas y con cuatro peticiones concurrentes la aceleracion desaparece.
- Las diferencias entre niveles de cuantizacion del drafter (4, 5, 6 y 8 bits) estan dentro del ruido entre ejecuciones, por lo que la eleccion de nivel no es critica.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion o limitaciones idiomaticas propias del drafter; al no generar texto de forma autonoma, estos riesgos recaen en el modelo objetivo.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo objetivo y del drafter original de RadixArk.
- Los datos de rendimiento proceden de un unico hardware (M3 Ultra) y no se han verificado de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/exalandru/Qwen4-35B-A3B-Dflash2-MLX-5bit
- Modelo base: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Drafter original de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor oMLX: https://github.com/jundot/omlx
- Motor Splash de Inco AI: https://github.com/incoai/splash
- Objetivo oQ5e: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ5e-mtp
- Objetivo oQ8e: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ8e-mtp
- Objetivo oQ6e: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ6e-mtp
- Objetivo oQ4e: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ4e-mtp
