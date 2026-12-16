# exalandru/Qwen4-35B-A3B-Dflash2-MLX-5bit

## Resumen

Qwen4-35B-A3B-Dflash2-MLX-5bit es una cuantizacion en 5 bits, en formato MLX, de un modelo borrador (*drafter*) para decodificacion especulativa sobre el modelo objetivo Qwen4-35B-A3B. Lo publica el usuario exalandru a partir del checkpoint original de Inco AI (incoai/Qwen4-35B-A3B-DFlash2), que a su vez deriva del drafter de RadixArk reentrenado con datos de contexto largo. No es un modelo generativo autonomo: es un componente auxiliar que predice hasta 7 tokens de golpe para que el modelo grande los verifique en una sola pasada.

La relevancia practica es el ahorro de latencia sin alterar la salida. Segun las mediciones del autor en oMLX 0.8.6rc1 sobre un M3 Ultra, el drafter en 5 bits acelera la decodificacion entre 1,38x y 1,60x con un unico request y entre 1,20x y 1,33x con dos requests simultaneos, manteniendo una salida identica bit a bit a la del modelo objetivo sin especulacion. El checkpoint ocupa 438 MB en pesos cuantizados (790 MB en BF16 original) y esta pensado para emparejarse con las cuantizaciones oQ4e a oQ8e de Qwen4-35B-A3B.

La licencia es Apache 2.0 y el formato es safetensors para la libreria MLX, por lo que su uso queda restringido al ecosistema Apple Silicon (oMLX y mlx-vlm).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer borrador para decodificacion especulativa (DFlash 2); 47 capas lineales con proyecciones `fc`, atencion q/k/v/o, MLP gate/up/down, proyecciones de kernel de convolucion y proyeccion de selector |
| Parametros totales | no disponible (el ID del repo indica 35B-A3B para el modelo objetivo; el recuento de parametros del drafter no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible de forma explicita; el drafter fue reentrenado con datos de contexto largo y se evalua con prompts de 124.776 tokens |
| Tipos de cuantizacion | Afina 5 bits con group size 64 en las 47 capas lineales; codebooks del selector (2 x 248.320 x 256) y normas/kernels base en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa de tipo DFlash 2. Su funcion es proponer hasta 7 tokens candidatos por paso; el modelo objetivo Qwen4-35B-A3B los verifica en una unica pasada hacia adelante y conserva los que acepta, de modo que la distribucion de salida no cambia respecto a la decodificacion autoregresiva estandar. La arquitectura interna consta de 47 capas lineales con proyecciones `fc`, atencion q/k/v/o, MLP gate/up/down, proyecciones de kernel de convolucion y una proyeccion de selector, mas dos codebooks de seleccion de candidatos de 248.320 x 256 elementos.

El entrenamiento procede de una cadena de derivacion: RadixArk publico el drafter original y Inco AI lo reentreno con datos de contexto largo, publicando el resultado como incoai/Qwen4-35B-A3B-DFlash2 (revision `c5a91526`) bajo Apache 2.0. Esta cuantizacion parte de ese checkpoint. El autor indica que el drafter se entreno sobre el Qwen4-35B-A3B original, por lo que empareja tambien con fine-tunes del mismo (como las variantes uncensored de exa-quants), aunque la tasa de aceptacion puede ser inferior. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Prediccion especulativa de hasta 7 tokens por paso para acelerar la decodificacion del modelo objetivo Qwen4-35B-A3B.
- Verificacion en una sola pasada por parte del modelo objetivo, con salida identica a la decodificacion sin especulacion.
- Funcionamiento con prompts cortos (codigo, explicacion, matematicas) y con prompts de contexto largo (evaluado con 124.776 tokens en una revision de codigo en Swift).
- Compatibilidad con las cuantizaciones oQ4e, oQ5e, oQ6e y oQ8e del modelo objetivo, y con sus equivalentes oQh.
- Soporte en oMLX 0.8.6 o superior (con soporte DFlash2) y en mlx-vlm.
- No es un modelo de proposito general: no genera respuestas por si mismo, no tiene tool calling ni capacidades de agente propias, y no se documentan capacidades multilingues ni de vision.

## Casos de uso

- Aceleracion de inferencia local en Apple Silicon: emparejar este drafter con Qwen4-35B-A3B en oMLX para reducir la latencia de decodificacion entre 1,38x y 1,60x con un solo request, sin modificar la salida del modelo.
- Revision de codigo sobre repositorios extensos: con prompts de hasta 124.776 tokens, el drafter mantiene una ganancia de 1,38x a 1,54x en velocidad de decodificacion, adecuado para analisis de fuentes completas en Swift u otros lenguajes.
- Asistentes de programacion en local: en tareas de generacion de codigo con prompts cortos, la ganancia medida es de 1,60x a 1,70x sobre el modelo objetivo cuantizado, lo que reduce el tiempo de respuesta percibido.
- Servicio con dos peticiones concurrentes: con dos requests simultaneos la ganancia se mantiene en 1,20x a 1,33x, util para entornos de desarrollo con varios usuarios o procesos.
- Evaluacion de matematicas y explicaciones tecnicas: el autor senala que las matematicas son el tipo de prompt donde mas se nota la ganancia, por lo que encaja en pipelines de resolucion de problemas paso a paso.
- Despliegue con modelo objetivo fine-tuneado: funciona con variantes uncensored oQ4e a oQ8e, aunque con tasa de aceptacion potencialmente menor que sobre el Qwen4-35B-A3B original.
- Banco de pruebas de decodificacion especulativa: permite comparar DFlash frente a MTP integrado en oMLX con las mismas condiciones de cache KV cuantizada a 8 bits affine y offload PLE en SSD.

## Benchmarks y rendimiento

El autor publica mediciones de velocidad (no de calidad) en oMLX 0.8.6rc1 sobre un M3 Ultra, decodificacion greedy, cache KV cuantizada a affine 8 bits y PLE SSD offload activado. Cada cifra promedia dos rondas en orden inverso. La salida es identica en todas las configuraciones.

Un request, prompts cortos (3 prompts de 512 tokens) y prompt largo de 124.776 tokens (1.024 tokens, solo decodificacion):

| Configuracion | oQ8e, cortos | oQ4e, cortos | oQ8e, 125K | oQ4e, 125K |
|---|---:|---:|---:|---:|
| Sin especulacion | 100 (1,0x) | 109 (1,0x) | 70 (1,0x) | 75 (1,0x) |
| MTP integrado | 155 (1,55x) | 167 (1,53x) | 91 (1,30x) | 110 (1,47x) |
| DFlash, drafter BF16 | 156 (1,56x) | 177 (1,62x) | 95 (1,35x) | 110 (1,46x) |
| DFlash, drafter 8 bits | 156 (1,56x) | 183 (1,68x) | 96 (1,37x) | 114 (1,52x) |
| DFlash, drafter 6 bits | 160 (1,60x) | 185 (1,70x) | 96 (1,38x) | 115 (1,54x) |
| DFlash, drafter 5 bits | 160 (1,60x) | 178 (1,63x) | 96 (1,38x) | 113 (1,50x) |
| DFlash, drafter 4 bits | 158 (1,58x) | 184 (1,68x) | 94 (1,34x) | 113 (1,51x) |
| DFlash, drafter BF16 de RadixArk (antes del reentrenamiento) | 154 (1,54x) | 182 (1,67x) | 94 (1,34x) | 111 (1,48x) |

Varios requests simultaneos (tokens/s combinados, 512 tokens cada uno):

| Configuracion | oQ8e, 2 req | oQ8e, 4 req | oQ4e, 2 req | oQ4e, 4 req |
|---|---:|---:|---:|---:|
| Sin especulacion | 144 (1,00x) | 210 (1,00x) | 167 (1,00x) | 241 (1,00x) |
| MTP integrado | 173 (1,20x) | 210 (1,00x) | 189 (1,13x) | 235 (0,97x) |
| DFlash, drafter BF16 | 187 (1,30x) | 208 (0,99x) | 202 (1,21x) | 239 (0,99x) |
| DFlash, drafter 8 bits | 187 (1,30x) | 207 (0,99x) | 201 (1,20x) | 241 (1,00x) |
| DFlash, drafter 6 bits | 189 (1,31x) | 217 (1,03x) | 203 (1,22x) | 240 (1,00x) |
| DFlash, drafter 5 bits | 190 (1,33x) | 209 (1,00x) | 201 (1,20x) | 236 (0,98x) |
| DFlash, drafter 4 bits | 189 (1,31x) | 212 (1,01x) | 203 (1,21x) | 244 (1,01x) |

Notas del autor: DFlash es la opcion mas rapida sobre oQ4e y empata con MTP integrado sobre oQ8e con un request; con dos requests lidera en ambos. Con cuatro requests la GPU ya esta saturada y ninguna tecnica de especulacion aporta ganancia. Las diferencias entre niveles de cuantizacion del drafter estan dentro del ruido entre ejecuciones. El drafter reentrenado por Inco y el original de RadixArk corren a la misma velocidad en esta prueba.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa; el checkpoint del drafter pesa 438 MB en su version 5 bits (790 MB en BF16 original), a lo que se suma el modelo objetivo Qwen4-35B-A3B en la cuantizacion elegida (oQ4e a oQ8e).
- GPU recomendadas: no disponible. Las mediciones se realizaron en un Apple M3 Ultra; el formato MLX esta orientado a Apple Silicon.
- Cabe en GPU consumer: no disponible; el ecosistema MLX no esta pensado para GPU NVIDIA de consumo.
- Opciones de despliegue: oMLX 0.8.6 o superior (con soporte DFlash2) y mlx-vlm. El motor Splash de Inco descarga su propio drafter de Qwen4, por lo que estas copias cuantizadas no estan destinadas a el. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en M3 Ultra con oQ8e y 5 bits, 160 tokens/s en prompts cortos (1,60x sobre 100 sin especulacion) y 96 tokens/s en prompt de 125K (1,38x sobre 70). Con oQ4e, 178 tokens/s en cortos (1,63x) y 113 tokens/s en 125K (1,50x). Con dos requests simultaneos, 190 tokens/s combinados en oQ8e (1,33x) y 201 en oQ4e (1,20x).
- Configuracion requerida: desactivar MTP en el modelo objetivo (oMLX ejecuta un solo metodo de especulacion a la vez), activar DFlash, apuntar el drafter a esta carpeta y dejar la cuantizacion del drafter desactivada porque el checkpoint ya viene cuantizado.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Ecosistema |
|---|---|---|---|---|---|
| exalandru/Qwen4-35B-A3B-Dflash2-MLX-5bit | Drafter DFlash 2, 5 bits | 438 MB | no disponible (evaluado a 125K) | Apache 2.0 | MLX (oMLX, mlx-vlm) |
| incoai/Qwen4-35B-A3B-DFlash2 | Drafter DFlash 2, BF16 | 790 MB | no disponible | Apache 2.0 | no disponible |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Drafter DFlash 2 original | no disponible | no disponible | no disponible | no disponible |
| MTP integrado en oMLX | Prediccion multi-token nativa | incluido en el modelo objetivo | depende del modelo objetivo | Apache 2.0 | MLX (oMLX) |

Rendimiento relativo segun las tablas del autor: frente al MTP integrado, DFlash con drafter de 5 bits rinde 160 frente a 155 en oQ8e con prompts cortos (1,60x frente a 1,55x) y 178 frente a 167 en oQ4e (1,63x frente a 1,53x). Con dos requests, 190 frente a 173 en oQ8e y 201 frente a 189 en oQ4e. Frente al drafter BF16 de RadixArk, la version 5 bits de Inco rinde 160 frente a 154 en oQ8e con prompts cortos.

## Limitaciones y advertencias

- No es un modelo autonomo: sin un modelo objetivo Qwen4-35B-A3B emparejado en oMLX o mlx-vlm no produce respuestas utiles.
- Exclusivo de Apple Silicon: el formato MLX no es portable a vLLM, llama.cpp, Ollama ni TGI.
- Requiere oMLX 0.8.6 o superior; versiones anteriores no soportan DFlash2.
- La tasa de aceptacion puede ser inferior cuando se empareja con fine-tunes del Qwen4-35B-A3B original (como las variantes uncensored de exa-quants).
- Las ganancias de velocidad dependen del prompt; el autor senala que las matematicas son el caso con mayor mejora y que con cuatro requests concurrentes no hay ganancia alguna.
- Las diferencias entre niveles de cuantizacion del drafter (4, 5, 6, 8 bits) estan dentro del ruido entre ejecuciones, por lo que no puede garantizarse una ventaja concreta del nivel 5.
- Las dos codebooks del selector (254 MB) permanecen en BF16, de modo que el ahorro de tamano entre niveles de cuantizacion es limitado.
- El reentrenamiento con contexto largo de Inco no mostro mejoria en el prompt de revision de codigo de 125K tokens evaluado.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinacion especificos del drafter; al no alterar la salida del modelo objetivo, estos dependen integramente de Qwen4-35B-A3B.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir tamano de pesos ni requisitos de VRAM.
- El checkpoint se actualizo el 2026-12-10 con nuevos pesos basados en Inco AI; las copias anteriores deben volver a descargarse.

## Enlaces

- Hugging Face: https://huggingface.co/exalandru/Qwen4-35B-A3B-Dflash2-MLX-5bit
- Modelo base: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Drafter original de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- oMLX: https://github.com/jundot/omlx
- Splash (motor de Inco para Apple Silicon): https://github.com/incoai/splash
- Cuantizacion oQ5e del modelo objetivo: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ5e-mtp
- Cuantizacion oQ8e: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ8e-mtp
- Cuantizacion oQ6e: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ6e-mtp
- Cuantizacion oQ4e: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ4e-mtp
