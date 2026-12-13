# exa-quants/Qwen4-35B-A3B-Dflash2-MLX-6bit

## Resumen

Qwen4-35B-A3B-Dflash2-MLX-6bit es una cuantizacion en 6 bits del drafter DFlash 2 de Inco AI para el modelo Qwen4-35B-A3B, empaquetada en formato MLX por el usuario exa-quants. No es un modelo de lenguaje autonomo: es un modelo auxiliar de decodificacion especulativa que predice los siguientes 7 tokens de golpe para que el modelo objetivo (Qwen4-35B-A3B y sus variantes cuantizadas) los verifique en una sola pasada. El resultado es una aceleracion de la decodificacion sin alterar las respuestas generadas.

El modelo base, incoai/Qwen4-35B-A3B-DFlash2, es un drafter entrenado a partir de RadixArk/Qwen4-35B-A3B-Dflash2 y refinado por Inco AI con datos de contexto largo, publicado bajo licencia Apache 2.0. Esta version concreta aplica cuantizacion afina de 6 bits con tamano de grupo 64 sobre las 47 capas lineales, manteniendo los codebooks del selector de candidatos y las normas en BF16, lo que reduce el peso de 790 MB (BF16) a 472 MB.

Su relevancia es practica: permite acelerar entre un 1,3x y un 1,7x la inferencia de Qwen4-35B-A3B en Apple Silicon mediante oMLX 0.8.6 o superior, con un peso minimo en memoria y sin degradar la calidad de la salida. Esta pensado especificamente para el ecosistema MLX y para emparejarse con las variantes cuantizadas oQ4e, oQ5e, oQ6e y oQ8e del modelo objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer drafter para decodificacion especulativa (DFlash 2), con selector de candidatos basado en codebooks |
| Parametros totales | 395.158.784 (segun safetensors) |
| Parametros activos | no disponible (no es MoE; el modelo objetivo Qwen4-35B-A3B si lo es) |
| Longitud de contexto | no disponible de forma explicita; entrenado con datos de contexto largo segun la model card |
| Tipos de cuantizacion | Afina 6 bits, tamano de grupo 64; codebooks del selector y normas en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El drafter sigue el esquema DFlash 2: un modelo pequeno que genera especulativamente 7 tokens candidatos por paso, los cuales son verificados en una unica pasada por el modelo objetivo. La arquitectura interna incluye 47 capas lineales (proyecciones fc, atencion q/k/v/o, MLP gate/up/down, proyecciones del kernel de convolucion y proyeccion del selector), ademas de dos codebooks de seleccion de candidatos de dimension 2 x 248.320 x 256 que se mantienen en BF16. Esos codebooks representan 254 MB del total y explican por que el tamano del checkpoint apenas varia entre niveles de cuantizacion.

El entrenamiento parte del drafter de RadixArk y fue continuado por Inco AI con datos de contexto largo, manteniendo la misma arquitectura y velocidad que la version original segun las pruebas del autor de la cuantizacion. El drafter se entreno sobre el Qwen4-35B-A3B original; funciona tambien con fine-tunes del mismo (como las variantes uncensored), aunque la tasa de aceptacion puede ser inferior. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Prediccion especulativa de los siguientes 7 tokens para acelerar la decodificacion del modelo objetivo Qwen4-35B-A3B.
- Verificacion en una sola pasada por parte del modelo objetivo, preservando exactamente las respuestas originales (salida identica palabra por palabra).
- Compatibilidad con las variantes cuantizadas del objetivo: oQ4e, oQ5e, oQ6e y oQ8e, asi como sus equivalentes oQh.
- Integracion con oMLX 0.8.6 o superior mediante el modo DFlash (requiere desactivar MTP, ya que oMLX ejecuta un solo metodo de especulacion a la vez).
- Compatibilidad con mlx-vlm segun la model card.
- No soporta tool calling, agentes, vision ni audio por si mismo: hereda las capacidades del modelo objetivo al que acompana.

## Casos de uso

- Aceleracion de inferencia local en Apple Silicon: emparejado con Qwen4-35B-A3B en oMLX sobre un M3 Ultra, reduce el tiempo de generacion de respuestas de 512 tokens entre un 1,3x y un 1,7x segun el nivel de cuantizacion del objetivo, manteniendo la salida identica.
- Revision de codigo sobre contextos largos: en una prueba con un prompt de 124.776 tokens de codigo Swift, el drafter mantiene ganancias de 1,38x a 1,54x en velocidad de decodificacion, lo que lo hace util para tareas de analisis de repositorios extensos.
- Despliegue de asistentes conversacionales de baja latencia: al acelerar la decodificacion en un unico request, mejora el tiempo de primera respuesta percibido en aplicaciones interactivas que usan Qwen4-35B-A3B como motor.
- Servicio con concurrencia moderada: con 2 peticiones simultaneas de 512 tokens, DFlash aporta hasta 1,33x de mejora agregada en el objetivo oQ8e y 1,22x en el oQ4e, adecuado para entornos de pequeno equipo o demos publicas.
- Experimentacion con decodificacion especulativa: sirve como banco de pruebas para comparar DFlash frente a MTP integrado en distintos niveles de cuantizacion del drafter (4, 5, 6 y 8 bits) sin modificar el modelo objetivo.
- Fine-tunes especializados: al emparejarse con variantes uncensored o ajustadas del Qwen4-35B-A3B, permite mantener velocidad en despliegues con requisitos de contenido especificos, aceptando una posible bajada en la tasa de aceptacion.

## Benchmarks y rendimiento

Los datos disponibles miden velocidad de decodificacion en oMLX 0.8.6rc1 sobre un M3 Ultra con decodificacion greedy, cache KV cuantizada a 8 bits afines y PLE SSD offload activado. Las cifras son tokens por segundo normalizados respecto a la configuracion sin especulacion (1.0x). No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el drafter no altera la calidad del modelo objetivo.

| Configuracion | oQ8e, prompts cortos | oQ4e, prompts cortos | oQ8e, prompt de 125K | oQ4e, prompt de 125K |
|---|---:|---:|---:|---:|
| Sin especulacion | 100 (1.0x) | 109 (1.0x) | 70 (1.0x) | 75 (1.0x) |
| MTP integrado | 155 (1.55x) | 167 (1.53x) | 91 (1.30x) | 110 (1.47x) |
| DFlash, drafter BF16 | 156 (1.56x) | 177 (1.62x) | 95 (1.35x) | 110 (1.46x) |
| DFlash, drafter 8 bits | 156 (1.56x) | 183 (1.68x) | 96 (1.37x) | 114 (1.52x) |
| DFlash, drafter 6 bits | 160 (1.60x) | 185 (1.70x) | 96 (1.38x) | 115 (1.54x) |
| DFlash, drafter 5 bits | 160 (1.60x) | 178 (1.63x) | 96 (1.38x) | 113 (1.50x) |
| DFlash, drafter 4 bits | 158 (1.58x) | 184 (1.68x) | 94 (1.34x) | 113 (1.51x) |
| DFlash, drafter BF16 de RadixArk | 154 (1.54x) | 182 (1.67x) | 94 (1.34x) | 111 (1.48x) |

| Configuracion | oQ8e, 2 peticiones | oQ8e, 4 peticiones | oQ4e, 2 peticiones | oQ4e, 4 peticiones |
|---|---:|---:|---:|---:|
| Sin especulacion | 144 (1.00x) | 210 (1.00x) | 167 (1.00x) | 241 (1.00x) |
| MTP integrado | 173 (1.20x) | 210 (1.00x) | 189 (1.13x) | 235 (0.97x) |
| DFlash, drafter BF16 | 187 (1.30x) | 208 (0.99x) | 202 (1.21x) | 239 (0.99x) |
| DFlash, drafter 8 bits | 187 (1.30x) | 207 (0.99x) | 201 (1.20x) | 241 (1.00x) |
| DFlash, drafter 6 bits | 189 (1.31x) | 217 (1.03x) | 203 (1.22x) | 240 (1.00x) |
| DFlash, drafter 5 bits | 190 (1.33x) | 209 (1.00x) | 201 (1.20x) | 236 (0.98x) |
| DFlash, drafter 4 bits | 189 (1.31x) | 212 (1.01x) | 203 (1.21x) | 244 (1.01x) |

Observaciones del autor: las diferencias entre niveles de cuantizacion del drafter estan dentro del ruido entre ejecuciones; con cuatro peticiones simultaneas la GPU ya esta saturada y ningun metodo de especulacion aporta ganancia; las mejoras dependen del prompt, con matematicas como el caso mas beneficiado.

## Requisitos de hardware

- VRAM o memoria unificada: 472 MB para este drafter en 6 bits (790 MB en BF16). Debe sumarse al peso del modelo objetivo Qwen4-35B-A3B y su cache KV.
- Plataforma: exclusivamente Apple Silicon mediante MLX. Las pruebas publicadas se hicieron en un M3 Ultra.
- GPU recomendadas: Apple M-series con memoria unificada suficiente para alojar el objetivo; no aplica a GPU NVIDIA o AMD en este formato.
- No cabe en GPU consumer de arquitectura x86 con CUDA en este formato; para esas plataformas habria que buscar equivalentes en GGUF o safetensors estandar del modelo base.
- Opciones de despliegue: oMLX 0.8.6 o superior (obligatorio para soporte DFlash2) y mlx-vlm. Splash, el motor de Inco AI para Apple Silicon, descarga su propio drafter Qwen4 y no usa estas copias cuantizadas.
- Configuracion requerida: desactivar MTP en el modelo objetivo, activar DFlash, apuntar al directorio de este drafter y dejar la cuantizacion del drafter desactivada porque ya viene cuantizado.
- Latencia y throughput: ver tabla de benchmarks; la mejora tipica es de 1,6x a 1,7x en un unico request con prompts cortos y de 1,3x a 1,5x con prompts de 125K tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Velocidad relativa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (DFlash2 MLX 6 bits) | 395 M | no disponible | 1,60x-1,70x (1 request) | Apache 2.0 | Hugging Face, formato MLX |
| incoai/Qwen4-35B-A3B-DFlash2 (BF16) | no disponible | no disponible | ~1,56x-1,62x | Apache 2.0 | Hugging Face, BF16 |
| RadixArk/Qwen4-35B-A3B-Dflash2 (BF16) | no disponible | no disponible | ~1,54x-1,67x | no disponible | Hugging Face |
| MTP integrado en el objetivo | integrado en Qwen4-35B-A3B | el del objetivo | 1,55x-1,53x (1 request) | la del objetivo | integrado en oMLX |

Las diferencias de velocidad entre el drafter en 6 bits y las alternativas estan dentro del ruido de ejecucion segun el autor. La ventaja principal de esta version es el menor consumo de memoria (472 MB frente a 790 MB) manteniendo el mismo rendimiento.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el modelo objetivo Qwen4-35B-A3B y oMLX 0.8.6 o superior no produce respuestas utiles.
- Exclusivo de Apple Silicon y del stack MLX; no es portable a vLLM, llama.cpp, Ollama ni TGI.
- Entrenado sobre el Qwen4-35B-A3B original; con fine-tunes (por ejemplo, variantes uncensored) la tasa de aceptacion puede ser menor y las ganancias de velocidad se reducen.
- No se puede combinar con MTP en oMLX, ya que el motor ejecuta un unico metodo de especulacion a la vez.
- Las ganancias de velocidad dependen del prompt; en escenarios con cuatro peticiones concurrentes la mejora es practicamente nula.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion propios del drafter; estas caracteristicas dependen del modelo objetivo.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo objetivo y del drafter base de RadixArk antes de desplegar en produccion.
- El checkpoint se actualizo el 2026-12-10; versiones anteriores descargadas antes de esa fecha deben volver a descargarse.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Dflash2-MLX-6bit
- Modelo base: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Drafter original de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Objetivo oQ6e: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ6e-mtp
- Objetivo oQ8e: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ8e-mtp
- Objetivo oQ5e: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ5e-mtp
- Objetivo oQ4e: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ4e-mtp
- Motor oMLX: https://github.com/jundot/omlx
- Motor Splash de Inco AI: https://github.com/incoai/splash
