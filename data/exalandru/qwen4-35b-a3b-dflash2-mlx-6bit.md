# exalandru/Qwen4-35B-A3B-Dflash2-MLX-6bit

## Resumen

`exalandru/Qwen4-35B-A3B-Dflash2-MLX-6bit` es una cuantizacion en 6 bits del drafter DFlash 2 de Inco AI para el modelo Qwen4-35B-A3B, empaquetada en formato MLX para su uso en Apple Silicon. No es un modelo generativo autonomo: es un modelo auxiliar de decodificacion especulativa que predice hasta 7 tokens futuros de golpe, que el modelo objetivo (Qwen4-35B-A3B) verifica en una sola pasada. El resultado es una aceleracion de la inferencia sin alterar la salida del modelo principal.

El checkpoint deriva de `incoai/Qwen4-35B-A3B-DFlash2` (revision `c5a91526`), a su vez ajustado desde `RadixArk/Qwen4-35B-A3B-Dflash2` y reentrenado por Inco AI con datos de contexto largo bajo licencia Apache 2.0. Esta version concreta aplica cuantizacion afin de 6 bits con group size 64 a las 47 capas lineales del drafter, manteniendo en BF16 los codebooks del selector de candidatos y las normas. El repositorio ocupa 0,9 GB.

Su relevancia es practica: permite reducir la latencia de generacion de Qwen4-35B-A3B en equipos Apple Silicon mediante oMLX (version 0.8.6 o superior) o mlx-vlm, con ganancias medidas de hasta 1,70x en decodificacion con prompts cortos y de hasta 1,54x con prompts de 125K tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter de decodificacion especulativa DFlash 2 (modelo auxiliar, no generativo autonomo) |
| Parametros totales | No disponible (el recuento de parametros del Hub no esta verificado; el nombre del modelo base sugiere 35B-A3B, pero corresponde al modelo objetivo, no al drafter) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible de forma explicita; el drafter fue reentrenado con datos de contexto largo y se ha probado con prompts de 124.776 tokens |
| Tipos de cuantizacion | Afin 6-bit, group size 64 (47 capas lineales); codebooks del selector y normas en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), libreria `mlx` |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificacion especulativa basado en la arquitectura DFlash 2. Su funcion es predecir hasta 7 tokens candidatos en paralelo; el modelo objetivo Qwen4-35B-A3B los verifica en una unica pasada hacia adelante y acepta los que coinciden con su propia distribucion. Al ser un esquema de verificacion exacta, la salida final es identica a la del modelo objetivo sin especulacion, segun indica la model card.

El drafter original fue desarrollado por RadixArk y posteriormente reentrenado por Inco AI con datos de contexto largo, publicandose bajo Apache 2.0. La cuantizacion de este repositorio aplica 6 bits afines con group size 64 a las 47 capas lineales (proyecciones `fc`, atencion q/k/v/o, MLP gate/up/down, proyecciones del kernel de convolucion y proyeccion del selector), mientras que los dos codebooks del selector de candidatos (2 x 248.320 x 256, 254 MB en total) y las normas y kernels base de convolucion permanecen en BF16. Por eso el tamano apenas varia entre niveles de cuantizacion: 472 MB en 6 bits frente a 790 MB en BF16. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Decodificacion especulativa: predice hasta 7 tokens candidatos por paso para acelerar la generacion del modelo objetivo Qwen4-35B-A3B.
- Verificacion exacta: la salida es identica a la del modelo objetivo sin especulacion, segun la model card.
- Compatibilidad con contexto largo: entrenado con datos de contexto largo y validado con prompts de 124.776 tokens.
- Compatibilidad con cuantizaciones del modelo objetivo: disenado para emparejarse con oQ6e, oQ8e, oQ5e, oQ4e y sus equivalentes oQh de Qwen4-35B-A3B.
- Compatibilidad con fine-tunes: funciona con ajustes del modelo base (por ejemplo, variantes uncensored), aunque la tasa de aceptacion puede ser menor que con el modelo original.
- No es un modelo de generacion de texto autonomo: no soporta tool calling, agentes, vision ni capacidades multilingues por si mismo.

## Casos de uso

- Aceleracion de inferencia local en Apple Silicon: integrado en oMLX 0.8.6 o superior, el drafter se carga junto al modelo objetivo Qwen4-35B-A3B y reduce la latencia de decodificacion entre 1,56x y 1,70x con prompts cortos, segun las mediciones de la model card en un M3 Ultra.
- Revision de codigo con contexto largo: con prompts de 124.776 tokens (fuentes Swift seguidas de una peticion de revision), el drafter mantiene ganancias de 1,35x a 1,54x en velocidad de decodificacion, lo que lo hace adecuado para tareas de analisis de repositorios completos.
- Servicio con peticiones concurrentes moderadas: con 2 peticiones simultaneas de 512 tokens, DFlash logra hasta 1,33x sobre oQ8e y 1,22x sobre oQ4e; con 4 peticiones la GPU ya esta saturada y no hay ganancia, por lo que el caso de uso realista es carga baja o media.
- Despliegue de bajo consumo de memoria: el checkpoint ocupa 472 MB en 6 bits, lo que permite anadir especulacion a un despliegue existente de Qwen4-35B-A3B con un coste de memoria reducido.
- Pipeline de generacion de codigo y matematicas: la model card senala que las ganancias dependen del prompt y que matematicas es el ambito donde mas se beneficia, por lo que encaja en tareas de resolucion de problemas numericos.
- Experimentacion con decodificacion especulativa: util para investigadores que quieran comparar DFlash 2 frente al MTP integrado en oMLX sin reentrenar ni cuantizar el drafter por su cuenta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card si incluye mediciones de velocidad en oMLX 0.8.6rc1 sobre un M3 Ultra, con cache KV cuantizada a afin 8-bit y PLE SSD offload activado, promediando dos rondas en orden inverso. La salida es identica en todas las configuraciones.

Una peticion, prompts cortos (3 prompts de codigo, explicacion y matematicas, 512 tokens cada uno):

| Configuracion | oQ8e, cortos | oQ4e, cortos | oQ8e, prompt 125K | oQ4e, prompt 125K |
|---|---:|---:|---:|---:|
| Sin especulacion | 100 (1,0x) | 109 (1,0x) | 70 (1,0x) | 75 (1,0x) |
| MTP integrado | 155 (1,55x) | 167 (1,53x) | 91 (1,30x) | 110 (1,47x) |
| DFlash, drafter BF16 | 156 (1,56x) | 177 (1,62x) | 95 (1,35x) | 110 (1,46x) |
| DFlash, drafter 8-bit | 156 (1,56x) | 183 (1,68x) | 96 (1,37x) | 114 (1,52x) |
| DFlash, drafter 6-bit | 160 (1,60x) | 185 (1,70x) | 96 (1,38x) | 115 (1,54x) |
| DFlash, drafter 5-bit | 160 (1,60x) | 178 (1,63x) | 96 (1,38x) | 113 (1,50x) |
| DFlash, drafter 4-bit | 158 (1,58x) | 184 (1,68x) | 94 (1,34x) | 113 (1,51x) |
| DFlash, drafter BF16 de RadixArk (antes del reentrenamiento) | 154 (1,54x) | 182 (1,67x) | 94 (1,34x) | 111 (1,48x) |

Varias peticiones simultaneas, tokens/s combinados:

| Configuracion | oQ8e, 2 pet. | oQ8e, 4 pet. | oQ4e, 2 pet. | oQ4e, 4 pet. |
|---|---:|---:|---:|---:|
| Sin especulacion | 144 (1,00x) | 210 (1,00x) | 167 (1,00x) | 241 (1,00x) |
| MTP integrado | 173 (1,20x) | 210 (1,00x) | 189 (1,13x) | 235 (0,97x) |
| DFlash, drafter BF16 | 187 (1,30x) | 208 (0,99x) | 202 (1,21x) | 239 (0,99x) |
| DFlash, drafter 8-bit | 187 (1,30x) | 207 (0,99x) | 201 (1,20x) | 241 (1,00x) |
| DFlash, drafter 6-bit | 189 (1,31x) | 217 (1,03x) | 203 (1,22x) | 240 (1,00x) |
| DFlash, drafter 5-bit | 190 (1,33x) | 209 (1,00x) | 201 (1,20x) | 236 (0,98x) |
| DFlash, drafter 4-bit | 189 (1,31x) | 212 (1,01x) | 203 (1,21x) | 244 (1,01x) |

Conclusiones declaradas por el autor: DFlash es la opcion mas rapida sobre oQ4e y empata con el MTP integrado sobre oQ8e con una peticion; con dos peticiones lidera en ambos; con cuatro la GPU ya esta ocupada y ningun metodo de especulacion aporta ganancia. Las diferencias entre niveles de cuantizacion del drafter estan dentro del ruido entre ejecuciones. El drafter reentrenado por Inco y el original de RadixArk rinden a la misma velocidad en esta prueba.

## Requisitos de hardware

- VRAM o memoria unificada: no disponible un calculo de VRAM para el modelo objetivo; el drafter cuantizado ocupa 472 MB en disco y en memoria (790 MB en BF16).
- Plataforma: disenado para Apple Silicon mediante MLX. Las mediciones de la model card se realizaron en un Mac con chip M3 Ultra.
- GPU recomendadas: no disponible para GPU NVIDIA o AMD; el formato MLX no es compatible con CUDA.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente para el modelo objetivo Qwen4-35B-A3B mas el drafter; no se especifica el minimo de memoria unificada.
- Opciones de despliegue: oMLX 0.8.6 o superior (soporte DFlash2), mlx-vlm. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en M3 Ultra con oQ8e y prompts cortos, 160 tokens/s con drafter 6-bit frente a 100 sin especulacion (1,60x); con oQ4e, 185 frente a 109 (1,70x). Con prompt de 125K tokens y oQ4e, 115 frente a 75 (1,54x). Con 2 peticiones simultaneas sobre oQ8e, 189 tokens/s combinados frente a 144 (1,31x).

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| exalandru/Qwen4-35B-A3B-Dflash2-MLX-6bit (este) | Drafter DFlash 2, MLX 6-bit | 472 MB | No disponible (probado a 125K) | 1,60x-1,70x en cortos; 1,38x-1,54x en 125K | Apache 2.0 | Hugging Face, oMLX, mlx-vlm |
| incoai/Qwen4-35B-A3B-DFlash2 | Drafter DFlash 2 original (BF16) | 790 MB | No disponible | Referencia del drafter BF16: 1,56x-1,62x en cortos | Apache 2.0 | Hugging Face, motor Splash de Inco |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Drafter DFlash 2 anterior al reentrenamiento | No disponible | No disponible | 1,54x-1,67x en cortos; 1,34x-1,48x en 125K | No disponible | Hugging Face |
| MTP integrado en oMLX | Metodo de especulacion nativo | No disponible | No disponible | 1,55x-1,53x en cortos; 1,30x-1,47x en 125K | No disponible | oMLX |

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo objetivo Qwen4-35B-A3B y no puede usarse para generar texto por si solo.
- Solo Apple Silicon: el formato MLX no es compatible con CUDA, vLLM, llama.cpp, Ollama ni TGI.
- Requiere oMLX 0.8.6 o superior para el soporte de DFlash2; en versiones anteriores no funciona.
- Incompatible con MTP simultaneo: oMLX ejecuta un solo metodo de especulacion a la vez, por lo que hay que desactivar MTP al activar DFlash.
- No aplicar cuantizacion adicional en carga: el checkpoint ya esta cuantizado y la opcion de cuantizacion del drafter debe quedar desactivada.
- Tasa de aceptacion reducida en fine-tunes: el drafter se entreno sobre el Qwen4-35B-A3B original, por lo que con variantes ajustadas (como las uncensored) la aceptacion puede ser menor.
- Ganancias dependientes del prompt: la model card indica que las mejoras varian segun el prompt, con matematicas como ambito mas beneficiado.
- Sin ganancia en concurrencia alta: con 4 peticiones simultaneas la GPU esta saturada y la especulacion no aporta mejora.
- Las diferencias entre niveles de cuantizacion del drafter (4, 5, 6, 8 bits) estan dentro del ruido entre ejecuciones.
- No hay datos publicados sobre sesgos, riesgo de alucinacion ni idiomas soportados; al heredar la salida del modelo objetivo, estos riesgos dependen de Qwen4-35B-A3B.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones de los modelos base y del modelo objetivo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/exalandru/Qwen4-35B-A3B-Dflash2-MLX-6bit
- Modelo base: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Modelo base anterior: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- oMLX: https://github.com/jundot/omlx
- Splash (motor de Inco AI para Apple Silicon): https://github.com/incoai/splash
- Cuantizaciones del modelo objetivo: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ6e-mtp
- Cuantizacion oQ8e del modelo objetivo: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ8e-mtp
- Cuantizacion oQ5e del modelo objetivo: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ5e-mtp
- Cuantizacion oQ4e del modelo objetivo: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ4e-mtp
