# exalandru/Qwen4-35B-A3B-Dflash2-MLX-8bit

## Resumen

Qwen4-35B-A3B-Dflash2-MLX-8bit es un modelo borrador (drafter) para decodificacion especulativa, no un modelo de lenguaje autonomo. Lo publica el usuario exalandru en Hugging Face y deriva del drafter original RadixArk/Qwen4-35B-A3B-Dflash2, un DFlash2 disenado para acelerar la inferencia de Qwen4-35B-A3B. Su funcion es proponer bloques de 8 tokens (un ancla mas 7 propuestas) que el modelo objetivo verifica en una sola pasada, manteniendo exactamente las mismas respuestas que la inferencia sin especulacion.

El checkpoint esta cuantizado en MLX con cuantizacion afina de 8 bits y grupo de 64, lo que reduce el peso de 790 MB (BF16) a 539 MB. Segun el autor, el modelo esta pensado para usarse con oMLX 0.8.6 o superior junto a los modelos objetivo de la familia Qwen4-35B-A3B-Uncensored en sus variantes oQ8h, oQ6h, oQ5h y oQ4h, o sus equivalentes oQe. La aceleracion medida en Apple Silicon va de 1,3x en prosa a 2,9x en matematicas.

Es relevante porque la decodificacion especulativa es una de las tecnicas mas eficaces para reducir la latencia de inferencia sin degradar la calidad, y este checkpoint permite desplegarla en hardware Apple Silicon sin tener que cuantizar el drafter en tiempo de carga. El repositorio tiene 775 descargas y 3 likes, con licencia no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2 drafter: 5 capas GQA con ventana deslizante |
| Parametros totales | 395.158.784 (395M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Afina 8 bits, grupo 64; codebooks y normas en BF16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento

El modelo es un drafter DFlash2 de 395M parametros compuesto por 5 capas GQA con ventana deslizante que leen las capas 19, 23, 27, 31 y 35 del modelo objetivo Qwen4-35B-A3B. Toma prestados los embeddings, la cabeza de salida y el tokenizador del modelo objetivo, de modo que no necesita vocabulario propio. Propone bloques de 8 tokens: un token ancla mas 7 propuestas que el modelo grande verifica en una unica pasada y acepta o rechaza.

La cuantizacion afecta a las 47 capas lineales (fc, atencion q/k/v/o, gate/up/down del MLP, proyecciones del kernel de convolucion y proyeccion del selector) en afina 8 bits con grupo 64. Los dos codebooks del selector de candidatos (2 x 248.320 x 256) y las normas y kernels base de convolucion se mantienen en BF16; por eso el tamano apenas baja entre niveles de cuantizacion. El autor no detalla el dataset de entrenamiento ni si hubo RLHF o DPO. Segun el modelo original de RadixArk, la longitud media de aceptacion es de 4,35 tokens por paso de verificacion a T=1,0 y 4,66 en modo greedy, medida sobre GSM8K, MATH-500, AIME 2026, HumanEval, MBPP y MT-Bench en SGLang.

## Capacidades

- Decodificacion especulativa: propone 8 tokens por paso (ancla mas 7) para que el modelo objetivo los verifique.
- Aceleracion de inferencia sin cambios en la salida: el autor afirma que las respuestas son identicas a las de Qwen4 solo.
- Compatibilidad con oMLX 0.8.6 o superior, con soporte DFlash2.
- Integracion con los objetivos oQ8h, oQ6h, oQ5h, oQ4h y sus equivalentes oQe.
- No es un modelo de generacion autonoma: no responde prompts por si mismo, solo asiste al modelo objetivo.
- No dispone de tool calling, agentes, vision ni audio propios; esas capacidades dependen del modelo objetivo.

## Casos de uso

- Aceleracion de chat en local con Apple Silicon: desplegar oMLX con Qwen4-35B-A3B-Uncensored-oQ8h-mtp como objetivo y este drafter para reducir la latencia de respuestas largas, con ganancias de hasta 2,1x en decode segun el autor.
- Generacion de codigo interactiva: en prompts de programacion, el drafter mantiene la coherencia de las respuestas y acelera la salida de bloques de codigo, util en editores con autocompletado asistido.
- Razonamiento matematico: es donde el autor reporta las mayores ganancias (hasta 2,9x), por lo que resulta adecuado para pipelines de resolucion de problemas paso a paso.
- Servicio de inferencia con presupuesto de latencia ajustado: al reducir el tiempo por token sin cambiar la salida, permite cumplir objetivos de tiempo de respuesta en APIs internas.
- Evaluacion comparativa de tecnicas de especulacion: sirve para medir DFlash2 frente a MTP integrado en el mismo objetivo, ya que oMLX solo ejecuta un metodo a la vez.
- Prototipado en equipos con Mac: permite probar la aceleracion en estaciones de trabajo Apple antes de migrar a infraestructura con SGLang u otros motores.

## Benchmarks y rendimiento

El autor publica velocidades de decodificacion (tok/s, greedy, media sobre 448 tokens, 3 prompts de codigo, explicacion y matematicas) en oMLX 0.8.6rc1 sobre Apple Silicon:

| Configuracion | oQ8e | oQ8h | oQ6e | oQ6h | oQ4e | oQ4h |
|---|---:|---:|---:|---:|---:|---:|
| Sin especulacion | 97 (1,0x) | 64 (1,0x) | 90 (1,0x) | 81 (1,0x) | 109 (1,0x) | 85 (1,0x) |
| MTP integrado | 130 (1,35x) | 99 (1,55x) | 122 (1,35x) | 112 (1,4x) | 157 (1,45x) | 129 (1,5x) |
| DFlash, drafter BF16 | 151 (1,55x) | 117 (1,8x) | 145 (1,6x) | 140 (1,7x) | 179 (1,65x) | 156 (1,8x) |
| DFlash, drafter 8 bits | 155 (1,6x) | 132 (2,1x) | 154 (1,7x) | 148 (1,8x) | 177 (1,6x) | 157 (1,85x) |
| DFlash, drafter 6 bits | 158 (1,6x) | 139 (2,2x) | 166 (1,85x) | 139 (1,7x) | 176 (1,6x) | 154 (1,8x) |
| DFlash, drafter 5 bits | 163 (1,7x) | 140 (2,2x) | 165 (1,8x) | 134 (1,65x) | 178 (1,65x) | 157 (1,85x) |
| DFlash, drafter 4 bits | 162 (1,65x) | 143 (2,2x) | 169 (1,85x) | 135 (1,65x) | 175 (1,6x) | 158 (1,85x) |

Las diferencias entre niveles del drafter estan dentro del ruido entre ejecuciones. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) para este checkpoint cuantizado en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada: el checkpoint ocupa 539 MB (0,5 GB de repositorio); el modelo objetivo Qwen4-35B-A3B necesita su propio presupuesto, no incluido en esta cifra.
- Hardware objetivo: Apple Silicon con MLX; el autor mide en oMLX 0.8.6rc1 sobre Mac.
- GPU dedicadas: no disponible; el formato MLX esta pensado para memoria unificada de Apple, no para CUDA.
- Cabe en consumer GPU: no aplica en el sentido habitual; en Mac con memoria unificada suficiente para el objetivo de 35B (A3B) mas el drafter.
- Despliegue: oMLX 0.8.6 o superior con soporte DFlash2; requiere desactivar MTP en el objetivo y activar DFlash apuntando a esta carpeta.
- Latencia y throughput: 132 tok/s con oQ8h y drafter de 8 bits frente a 64 tok/s sin especulacion (2,1x); 157 tok/s con oQ4h (1,85x).

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Cuantizacion | Licencia | Uso |
|---|---|---|---|---|---|
| Este checkpoint | 395M | DFlash2 drafter | Afina 8 bits (MLX) | no disponible | oMLX en Apple Silicon |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 395M | DFlash2 drafter | BF16 | no disponible | SGLang y otros motores |
| MTP integrado de Qwen4-35B-A3B | no disponible | Multi-token prediction | segun objetivo | no disponible | Integrado en el objetivo |

No se dispone de datos de licencia ni de benchmarks de calidad comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin un objetivo Qwen4-35B-A3B cargado en oMLX no genera respuestas utiles.
- La aceptacion puede ser menor con fine-tunes del objetivo (por ejemplo, las variantes uncensored) que con el Qwen4-35B-A3B original sobre el que se entreno el drafter.
- Requiere oMLX 0.8.6 o superior; versiones anteriores no soportan DFlash2.
- Hay que desactivar MTP en el objetivo y la cuantizacion del drafter en carga, porque oMLX solo ejecuta un metodo de especulacion a la vez y este checkpoint ya viene cuantizado.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor y al modelo base.
- Idiomas no declarados; el comportamiento multilingue depende del modelo objetivo.
- Las cifras de velocidad son de una sola ejecucion por configuracion y dependen del prompt; el autor advierte que las diferencias entre niveles estan dentro del ruido.
- No hay datos publicados de sesgos, alucinacion o calidad en benchmarks para este checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/exalandru/Qwen4-35B-A3B-Dflash2-MLX-8bit
- Modelo base: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Objetivo oQ8h: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ8h-mtp
- Objetivo oQ6h: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ6h-mtp
- Objetivo oQ5h: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ5h-mtp
- Objetivo oQ4h: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ4h-mtp
- Repositorio oMLX: https://github.com/jundot/omlx
