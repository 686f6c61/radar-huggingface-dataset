# exalandru/Qwen4-35B-A3B-Dflash2-MLX-6bit

## Resumen

Qwen4-35B-A3B-Dflash2-MLX-6bit es una cuantizacion en formato MLX de 6 bits del drafter DFlash 2 de Inco AI para el modelo Qwen4-35B-A3B. No es un modelo generativo autonomo, sino un modelo auxiliar de decodificacion especulativa: predice los siguientes 7 tokens de golpe y el modelo objetivo (Qwen4-35B-A3B) los verifica en una sola pasada, aceptando los que coinciden. El resultado es una aceleracion de la inferencia sin alterar la salida final.

El autor de la cuantizacion es exalandru, que publica esta version para su uso con el motor oMLX (a partir de la version 0.8.6) en hardware Apple Silicon. El checkpoint esta pensado para emparejarse con las variantes cuantizadas del modelo objetivo publicadas por el mismo autor (oQ8e, oQ6e, oQ5e, oQ4e y sus equivalentes oQh).

La relevancia de esta ficha es practica: documenta como exprimir un 1,3x a 1,7x de velocidad de decodificacion en Macs con M-series al ejecutar Qwen4-35B-A3B, con pesos ya cuantizados que evitan el coste de cuantizar el drafter en tiempo de carga. El repo ocupa 0,9 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter de decodificacion especulativa (DFlash 2) sobre transformer; 47 capas lineales, proyecciones de atencion q/k/v/o y MLP gate/up/down, proyecciones de kernel de convolucion y proyeccion de selector |
| Parametros totales | 395.158.784 (dato real de safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrenado por Inco AI con datos de contexto largo, sin cifra publicada) |
| Tipos de cuantizacion | Affine 6 bits, group size 64 (capas lineales); codebooks del selector y normas en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificacion especulativa de tipo DFlash 2. Su funcion es proponer 7 tokens candidatos que el modelo objetivo verifica en una unica pasada; los tokens aceptados se conservan y los rechazados se descartan, de modo que la distribucion de salida es identica a la del modelo objetivo sin especulacion. La arquitectura interna incluye 47 capas lineales, proyecciones de atencion y MLP, proyecciones de kernel de convolucion y una proyeccion de selector, ademas de dos codebooks de seleccion de candidatos de 248.320 x 256 elementos que permanecen en BF16.

El entrenamiento original corresponde a Inco AI, que partio del drafter de RadixArk (RadixArk/Qwen4-35B-A3B-Dflash2) y lo entreno adicionalmente con datos de contexto largo, publicando el resultado bajo Apache 2.0 en la revision c5a91526. El drafter se entreno sobre el Qwen4-35B-A3B original; funciona con fine-tunes derivados, aunque la tasa de aceptacion puede ser menor. Esta version concreta es una cuantizacion affine de 6 bits con group size 64 aplicada por exalandru sobre las 47 capas lineales, guardada de antemano con el mismo layout que oMLX genera al cuantizar en tiempo de carga. El resultado pesa 472 MB frente a los 790 MB del original en BF16.

## Capacidades

- Prediccion especulativa de los siguientes 7 tokens para acelerar la decodificacion de Qwen4-35B-A3B.
- Verificacion en una sola pasada por parte del modelo objetivo, con salida identica a la de ejecutar Qwen4-35B-A3B sin especulacion.
- Compatibilidad con los cuantizados oQ8e, oQ6e, oQ5e, oQ4e y sus equivalentes oQh del modelo objetivo.
- Funcionamiento en peticiones cortas (codigo, explicacion, matematicas) y en prompts largos de hasta 124.776 tokens.
- Soporte de decodificacion concurrente de 2 y 4 peticiones simultaneas.
- No soporta generacion autonoma, tool calling ni razonamiento multi-paso por si mismo: es un componente auxiliar del pipeline de inferencia.

## Casos de uso

- Aceleracion de inferencia local en Mac: emparejar este drafter con Qwen4-35B-A3B en oMLX 0.8.6 o superior para obtener entre 1,60x y 1,70x de velocidad de decodificacion en peticiones cortas con oQ8e y oQ4e respectivamente, manteniendo la salida identica.
- Revision de codigo sobre repositorios grandes: con un prompt de 124.776 tokens (fuentes Swift mas peticion de revision) el drafter aporta de 1,35x a 1,54x de velocidad de decodificacion, lo que reduce el tiempo de espera en tareas de analisis de codigo extenso.
- Despliegue de asistentes de codigo en Apple Silicon: al integrarse en oMLX sobre un M3 Ultra, permite servir respuestas de 512 tokens en menos tiempo sin cambiar la calidad del modelo objetivo, util para entornos de desarrollo con un unico equipo.
- Servicio concurrente de baja concurrencia: con 2 peticiones simultaneas el drafter mejora el throughput combinado hasta 1,33x en oQ8e y 1,22x en oQ4e; adecuado para equipos pequenos que comparten una estacion de trabajo.
- Experimentacion con decodificacion especulativa: sirve como banco de pruebas para comparar DFlash 2 frente al MTP integrado de oMLX y frente a distintas precisiones del drafter, ya que las diferencias entre niveles de cuantizacion quedan dentro del ruido entre ejecuciones.
- Evaluacion de fine-tunes: permite acelerar la generacion sobre variantes no censuradas de Qwen4-35B-A3B publicadas por el mismo autor, aunque con posible menor tasa de aceptacion que sobre el modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos publicados son de velocidad, medidos en oMLX 0.8.6rc1 sobre un M3 Ultra, decodificacion greedy, cache KV cuantizada a affine 8 bits y PLE SSD offload activado.

Peticiones cortas (3 prompts de 512 tokens: codigo, explicacion, matematicas), tokens por segundo y factor de aceleracion:

| Configuracion | oQ8e | oQ4e |
|---|---:|---:|
| Sin especulacion | 100 (1,0x) | 109 (1,0x) |
| MTP integrado | 155 (1,55x) | 167 (1,53x) |
| DFlash, drafter BF16 | 156 (1,56x) | 177 (1,62x) |
| DFlash, drafter 8 bits | 156 (1,56x) | 183 (1,68x) |
| DFlash, drafter 6 bits | 160 (1,60x) | 185 (1,70x) |
| DFlash, drafter 5 bits | 160 (1,60x) | 178 (1,63x) |
| DFlash, drafter 4 bits | 158 (1,58x) | 184 (1,68x) |
| DFlash, drafter BF16 de RadixArk (antes del reentrenamiento) | 154 (1,54x) | 182 (1,67x) |

Prompt largo (124.776 tokens, revision de codigo, 1.024 tokens de salida, solo decodificacion):

| Configuracion | oQ8e | oQ4e |
|---|---:|---:|
| Sin especulacion | 70 (1,0x) | 75 (1,0x) |
| MTP integrado | 91 (1,30x) | 110 (1,47x) |
| DFlash, drafter BF16 | 95 (1,35x) | 110 (1,46x) |
| DFlash, drafter 8 bits | 96 (1,37x) | 114 (1,52x) |
| DFlash, drafter 6 bits | 96 (1,38x) | 115 (1,54x) |
| DFlash, drafter 5 bits | 96 (1,38x) | 113 (1,50x) |
| DFlash, drafter 4 bits | 94 (1,34x) | 113 (1,51x) |

Varias peticiones simultaneas (throughput combinado en tokens por segundo):

| Configuracion | oQ8e, 2 pet. | oQ8e, 4 pet. | oQ4e, 2 pet. | oQ4e, 4 pet. |
|---|---:|---:|---:|---:|
| Sin especulacion | 144 (1,00x) | 210 (1,00x) | 167 (1,00x) | 241 (1,00x) |
| MTP integrado | 173 (1,20x) | 210 (1,00x) | 189 (1,13x) | 235 (0,97x) |
| DFlash, drafter BF16 | 187 (1,30x) | 208 (0,99x) | 202 (1,21x) | 239 (0,99x) |
| DFlash, drafter 8 bits | 187 (1,30x) | 207 (0,99x) | 201 (1,20x) | 241 (1,00x) |
| DFlash, drafter 6 bits | 189 (1,31x) | 217 (1,03x) | 203 (1,22x) | 240 (1,00x) |
| DFlash, drafter 5 bits | 190 (1,33x) | 209 (1,00x) | 201 (1,20x) | 236 (0,98x) |
| DFlash, drafter 4 bits | 189 (1,31x) | 212 (1,01x) | 203 (1,21x) | 244 (1,01x) |

## Requisitos de hardware

- VRAM o memoria unificada: el drafter ocupa 472 MB en 6 bits; el modelo objetivo Qwen4-35B-A3B debe residir ademas en memoria, con las variantes oQ8e, oQ6e, oQ5e u oQ4e segun la precision elegida.
- Hardware objetivo: Apple Silicon; las mediciones se realizaron en un M3 Ultra. No hay datos publicados para GPU NVIDIA ni AMD.
- Cabe en consumer GPU: no aplica en el sentido habitual; esta pensado para Macs con memoria unificada. No se dispone de datos para GPUs de consumo como la RTX 4090.
- Opciones de despliegue: oMLX 0.8.6 o superior (soporte de DFlash 2) y mlx-vlm. El motor Splash de Inco AI descarga su propio drafter de Qwen4 y no usa estos pesos.
- Configuracion requerida: desactivar MTP en el modelo objetivo (oMLX ejecuta un solo metodo de especulacion a la vez), activar DFlash, apuntar el draft model a esta carpeta y dejar la cuantizacion del drafter desactivada, ya que el checkpoint viene cuantizado.
- Latencia y throughput: 160-185 tok/s en peticiones cortas (1,60x-1,70x sobre sin especulacion) y 96-115 tok/s en prompts de 125K tokens (1,38x-1,54x) en M3 Ultra.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Velocidad relativa | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| exalandru/Qwen4-35B-A3B-Dflash2-MLX-6bit | Drafter DFlash 2, 6 bits | 395 M | no disponible | 1,60x (oQ8e) / 1,70x (oQ4e) en peticiones cortas | Apache 2.0 | Hugging Face, formato MLX |
| incoai/Qwen4-35B-A3B-DFlash2 | Drafter DFlash 2, BF16 | no disponible | no disponible | 1,56x (oQ8e) / 1,62x (oQ4e) en peticiones cortas | Apache 2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Drafter DFlash 2, BF16 (original) | no disponible | no disponible | 1,54x (oQ8e) / 1,67x (oQ4e) en peticiones cortas | no disponible | Hugging Face |
| MTP integrado en oMLX | Metodo de especulacion nativo | no disponible | no disponible | 1,55x (oQ8e) / 1,53x (oQ4e) en peticiones cortas | no disponible | Integrado en oMLX |

## Limitaciones y advertencias

- No es un modelo autonomo: sin el modelo objetivo Qwen4-35B-A3B no genera texto util; su unica funcion es acelerar la decodificacion.
- El drafter se entreno sobre el Qwen4-35B-A3B original; con fine-tunes como las variantes no censuradas la tasa de aceptacion puede ser menor y la aceleracion, inferior.
- Las diferencias de velocidad entre niveles de cuantizacion del drafter (4, 5, 6 y 8 bits) quedan dentro del ruido entre ejecuciones; no se debe esperar una mejora sistematica al bajar de bits.
- Con 4 peticiones simultaneas la GPU ya esta saturada y ningun metodo de especulacion aporta ganancia (factores de 0,97x a 1,03x).
- La ganancia depende del prompt; las matematicas son el caso que mas se beneficia, segun el autor.
- Requiere oMLX 0.8.6 o superior y desactivar MTP; no es compatible con el motor Splash, que usa su propio drafter.
- Los codebooks del selector (254 MB) permanecen en BF16, por lo que el tamano apenas baja entre niveles de cuantizacion.
- No hay datos publicados de sesgos, riesgo de alucinacion ni cobertura idiomatica; al heredar la salida del modelo objetivo, estos riesgos dependen de Qwen4-35B-A3B y no del drafter.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo objetivo y del drafter original de RadixArk.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/exalandru/Qwen4-35B-A3B-Dflash2-MLX-6bit
- Modelo base: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Drafter original de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo objetivo oQ6e: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ6e-mtp
- Modelo objetivo oQ8e: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ8e-mtp
- Modelo objetivo oQ5e: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ5e-mtp
- Modelo objetivo oQ4e: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ4e-mtp
- Motor oMLX: https://github.com/jundot/omlx
- Motor Splash de Inco AI: https://github.com/incoai/splash
