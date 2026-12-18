# Avifenesh/Nemotron-3.5-Lightning-30B-A3B-Tether

## Resumen

Tether es un cabezal de decodificacion especulativa (draft head) de 85.157.376 parametros disenado para acelerar la inferencia del modelo objetivo NVIDIA Nemotron-3.5-Lightning-30B-A3B-BF16, un modelo MoE de 30B parametros totales. Lo desarrolla el usuario Avifenesh como entrada para la competicion White Circle Halo y se publica bajo licencia OpenMDW 1.1. No es un modelo autonomo: requiere el modelo base congelado de NVIDIA para funcionar.

La innovacion principal es que el drafter no mantiene un historial KV independiente por peticion. En su lugar, lee las claves y valores del modelo objetivo en las capas 19, 26, 33 y 42, y toma como segunda entrada el estado oculto final nueve capas despues de la ultima capa de atencion. Esto reduce el consumo de memoria asociado a la decodificacion especulativa y deja mas espacio para peticiones concurrentes en el servidor.

El cabezal se entreno con cuatro ejecuciones SFT en el framework Halo (semilla 42) sobre un dataset de replay de 18.494 filas fusionadas y 15.352 hashes de prompt distintos. En pruebas con K=6 fijo alcanzo 81,818 tok/s de decodificacion frente a 40,585 tok/s del modo Plain (2,016x), aunque el propio autor advierte que este resultado no establece equivalencia de salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezal de decodificacion especulativa sobre Nemotron-H (target MoE); 61 tensores, 4 capas lectoras |
| Parametros totales | 85.157.376 (solo el draft head; el target tiene 30B totales) |
| Parametros activos | 3B (corresponden al modelo base MoE A3B; el draft head es denso) |
| Longitud de contexto | no disponible (depende del modelo base) |
| Tipos de cuantizacion | no disponible (el target se distribuye en BF16; el head en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (bajo los terminos del modelo base de NVIDIA) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Tether es un draft head de decodificacion especulativa que opera sobre el modelo objetivo Nemotron-3.5-Lightning-30B-A3B-BF16. En lugar de mantener su propio historial KV por peticion, lee las claves y valores congelados del target en las capas 19, 26, 33 y 42, y recibe ademas el estado oculto final nueve capas despues de la ultima capa de atencion. El archivo `model.safetensors` contiene 61 tensores con 85.157.376 parametros. Existe un archivo opcional `arm2` que anade un lector SSM como ablacion separada.

El entrenamiento se realizo en el framework Halo con cuatro ejecuciones SFT, todas con semilla 42. El precursor de seis capas se entreno durante 350 y 1.100 actualizaciones; posteriormente se conservaron cuatro capas, se eliminaron los lectores SSM, se anadio feedback de tokens y se entreno durante 550 y 1.650 actualizaciones adicionales. El dataset de replay contiene 18.494 filas fusionadas y 15.352 hashes de prompt distintos. El autor declara que el cabezal se entreno por separado y que los pesos del target siguen siendo propiedad de NVIDIA.

## Capacidades

- Decodificacion especulativa sobre el modelo base Nemotron-3.5-Lightning-30B-A3B-BF16: acelera la generacion de tokens verificando propuestas del drafter contra el target congelado.
- Modo de verificacion con K fijo (por ejemplo K=2 o K=6) y modo dinamico en el barrido de serving con vLLM 0.32.0.
- Integracion con vLLM mediante el ejemplo de serving publicado en el Space del autor.
- Reutilizacion de las claves y valores del target en las capas 19, 26, 33 y 42, sin historial KV propio por peticion.
- Soporte de feedback de tokens en el drafter (anadido durante el entrenamiento).
- Capacidades de generacion de texto, razonamiento, codigo o multilingues: heredadas del modelo base, no documentadas de forma especifica para el cabezal.
- Tool calling, agentes y modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Serving de alta concurrencia con vLLM: el drafter no mantiene KV propio por peticion, por lo que libera bloques KV del target. En el barrido de 116 cargas de trabajo, el modo dinamico alcanzo 688,83 tok/s geometricos frente a 531,44 tok/s de Plain, lo que permite atender mas peticiones simultaneas en la misma GPU.
- Reduccion de coste por token en produccion: con K=6 fijo se midio 81,818 tok/s de decodificacion frente a 40,585 tok/s de Plain en tres ejecuciones emparejadas, un 2,016x que puede traducirse en menor coste por peticion en despliegues con GPU de 96 GB.
- Evaluacion de tecnicas de decodificacion especulativa: el codigo de reproduccion y el script `eval16.sh` permiten reproducir las mediciones con 16 prompts reservados y hasta 128 tokens nuevos, util para investigacion comparativa.
- Despliegue en una unica RTX PRO 6000 de 96 GB: el autor documenta la ejecucion en la imagen Halo 1.3.0 Blackwell con el target BF16 y el cabezal descargado y verificado por digest.
- Experimentacion con cabezales de draft alternativos: al ser un componente separado de 85M de parametros sobre un target congelado, sirve como base para probar variantes de lector (por ejemplo el archivo `arm2` con lector SSM) sin reentrenar el modelo base.
- Benchmarking de servidores de inferencia: el barrido de 116 cargas de trabajo con vLLM 0.32.0 proporciona una referencia reproducible para comparar configuraciones de decodificacion especulativa (Tether dinamico, DSpark y Plain).

## Benchmarks y rendimiento

| Metrica | Tether | Referencia | Notas |
|---|---|---|---|
| Decodificacion, K=6 fijo | 81,818 ± 0,529 tok/s | Plain: 40,585 ± 0,158 tok/s | 3 ejecuciones emparejadas, 16 prompts reservados, hasta 128 tokens nuevos |
| Ratio de throughput | 2,016x | 1,0x | El autor advierte que no establece equivalencia de salida |
| Coincidencia de salida completa | 6 de 16 por ejecucion | no disponible | Con K=6 |
| Brecha maxima de log-prob en el primer split | 1,25 | umbral diagnostico 1,0 | Supera el umbral |
| Serving dinamico (116 cargas) | 688,83 tok/s geometricos | DSpark: 666,89; Plain: 531,44 | vLLM 0.32.0 |
| Bloques KV retenidos, K=2 fijo | 1.938 de 1.980 de Plain | 1.980 | Retencion del 97,9% |

## Requisitos de hardware

- El cabezal por si solo ocupa 85.157.376 parametros (repo de 0,4 GB en safetensors), pero no es funcional sin el target BF16 de NVIDIA.
- El autor documenta la ejecucion en una RTX PRO 6000 de 96 GB con la imagen Halo 1.3.0 Blackwell; no se proporcionan estimaciones de VRAM independientes para el target.
- GPU recomendadas: no disponible de forma explicita; el unico hardware verificado en la documentacion es la RTX PRO 6000 de 96 GB.
- Cabe en consumer GPU: no disponible; el target de 30B en BF16 no es viable en GPUs de consumo habituales sin cuantizacion, y no se documentan variantes cuantizadas.
- Opciones de despliegue: vLLM 0.32.0 (ejemplo de serving en el Space del autor) y el framework Halo para entrenamiento y evaluacion.
- Latencia y throughput: 81,818 tok/s de decodificacion con K=6 fijo y 688,83 tok/s geometricos en serving dinamico sobre 116 cargas de trabajo; no se publican latencias por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tether (draft head) | 85.157.376 (head) | no disponible | 2,016x frente a Plain con K=6; 688,83 tok/s dinamicos | OpenMDW 1.1 | Hugging Face, requiere target NVIDIA |
| DSpark | no disponible | no disponible | 666,89 tok/s geometricos en el mismo barrido | no disponible | no disponible |
| Plain (target sin drafter) | 30B totales / 3B activos | no disponible | 531,44 tok/s geometricos; 40,585 tok/s de decodificacion | Licencia de NVIDIA | Hugging Face (nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16) |

## Limitaciones y advertencias

- El resultado de 2,016x no establece equivalencia de salida: en el test con K=6 solo 6 de 16 salidas completas coincidieron en cada ejecucion y la brecha maxima de log-prob en el primer split fue de 1,25, por encima del umbral diagnostico de 1,0.
- El modelo no es autonomo: requiere descargar y verificar el target BF16 de NVIDIA; los pesos del target no se redistribuyen con este repositorio.
- Sesgos conocidos: no disponible; dependen del modelo base Nemotron-3.5-Lightning.
- Riesgo de alucinacion: no evaluado de forma especifica para el cabezal; la verificacion del target mitiga pero no elimina divergencias, como muestra la brecha de log-prob.
- Idiomas soportados: no disponible.
- Restricciones de licencia: OpenMDW 1.1 aplica bajo los terminos del modelo base de NVIDIA; el autor indica que el cabezal se entreno por separado, pero el uso comercial queda sujeto a las condiciones de la licencia del target.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el alcance del recuento de parametros no esta verificado; no se deben inferir tamanos de pesos ni VRAM a partir de el.
- No se documentan cuantizaciones ni despliegue en GPUs de consumo, lo que limita su uso fuera de entornos con GPU de gran memoria.
- El archivo `arm2` es una ablacion separada y no forma parte del cabezal principal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Avifenesh/Nemotron-3.5-Lightning-30B-A3B-Tether
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Dataset de replay: https://huggingface.co/datasets/Avifenesh/nemotron-tether-30b-replay
- Writeup y ejemplo de vLLM: https://huggingface.co/spaces/Avifenesh/nemotron-tether
- Notas de reproduccion: https://github.com/avifenesh/halo/blob/ft-nemotron-dualstate/competition/tether/README.md
- Envio de la competicion: https://github.com/avifenesh/halo/blob/ft-nemotron-dualstate/competition/submission.yaml
- Rama de envio: https://github.com/avifenesh/halo/tree/ft-nemotron-dualstate
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
