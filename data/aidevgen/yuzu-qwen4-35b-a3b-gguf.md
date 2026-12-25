# aidevgen/Yuzu-Qwen4-35B-A3B-GGUF

## Resumen

Yuzu es una cuantizacion GGUF de dos particiones del modelo Qwen4-35B-A3B (arquitectura `qwen4exp`, clasificada como MoE segun los tags del repositorio), publicada por aidevgen el 15 de diciembre de 2026. El modelo base es Qwen/Qwen4-35B-A3B, con 56.376.690.560 parametros de pesos completos segun los metadatos del Hub, aunque la nomenclatura del repositorio se refiere a el como 35B-A3B (el sufijo A3B sugiere aproximadamente 3.000 millones de parametros activos, dato no confirmado en la informacion disponible). El repo ocupa 34,1 GB y se distribuye en dos shards de 22,53 GB y 11,52 GB.

La caracteristica principal de esta variante es que cuantiza uniformemente a Q4_K los seis grupos de tensores densos que el modelo lee siempre (`dn_in`/DeltaNet in-projection, `ssm_out`, `hc`/hyper-connection mixers, `attn`/attention, `shexp`/shared expert y `head`/output head), mientras que los expertos enrutados se mantienen sin cambios respecto a la publicacion original de Unsloth. Esto es mas agresivo que Mango, la variante hermana que protege el grupo `hc` en Q5_K.

El punto mas relevante ahora mismo es que Yuzu **no supero la puerta de calidad interna de aidevgen** y no se recomienda para produccion. El propio autor la mantiene publica por transparencia de investigacion, incluyendo la correccion de una lectura inicial demasiado optimista de sus resultados. Es, por tanto, un caso de estudio sobre el compromiso velocidad-calidad en cuantizacion de modelos MoE hibridos, no un artefacto listo para despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen4exp` (MoE hibrida con componentes DeltaNet y hyper-connections, segun los nombres de tensores descritos) |
| Parametros totales | 56.376.690.560 (metadatos del Hub); nomenclatura del repo: 35B-A3B |
| Parametros activos | No disponible (el sufijo A3B sugiere ~3B, sin confirmar) |
| Longitud de contexto | No disponible en la informacion del modelo; el ejemplo de ejecucion usa `-c 8192` |
| Tipos de cuantizacion | Q4_K en los seis grupos de tensores densos; expertos enrutados sin cambios respecto al release de Unsloth (formato no especificado) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | aidevgen-community-license-1.0 (etiquetada como `other`) |
| Formato de pesos | GGUF, dos shards (22,53 GB + 11,52 GB) |

## Arquitectura y entrenamiento

No hay informacion sobre el entrenamiento del modelo base Qwen/Qwen4-35B-A3B en los materiales proporcionados: ni numero de tokens, ni composicion del dataset, ni si hubo RLHF o DPO. Lo que si se deduce de la model card es que la arquitectura combina mecanismos propios de modelos hibridos: un in-projection de DeltaNet (`dn_in`), una proyeccion de salida de SSM (`ssm_out`), mixers de hyper-connection (`hc`), atencion clasica (`attn`), un experto compartido (`shexp`) y la cabeza de salida (`head`). Los expertos enrutados confirman el caracter MoE. aidevgen menciona tambien MTP (multi-token prediction) como mecanismo de decodificacion especulativa usado en sus comandos de ejecucion (`--spec-type draft-mtp --spec-draft-n-max 1`).

La innovacion de esta variante es puramente de cuantizacion: aplicar Q4_K de forma uniforme a los seis grupos densos en lugar de proteger selectivamente uno de ellos. El resultado medido es un aumento de velocidad en CPU de solo el 6,9 % (20,85 frente a 19,51 tok/s de Mango, sobre un Ryzen 9 5900X con ik_llama.cpp y MTP 1 ahead) a cambio de cruzar la linea de calidad: KLD medio de 0,1060 frente al presupuesto de trabajo de ~0,10, mismo token top 87,45 %, ratio de perplejidad 1,0065 y limite inferior del intervalo de confianza al 95 % de -2,67 en el delta de precision, frente a una regla pre-registrada que exige >= -2.

## Capacidades

- Generacion de texto conversacional, segun el tag `conversational` y el pipeline `text-generation`.
- Razonamiento y generacion de codigo: atribuibles al modelo base Qwen4, aunque no hay evaluaciones desglosadas en la informacion disponible.
- Decodificacion especulativa mediante MTP, con vocabulario de borrador de 65.536 tokens (`draft_vocab_65536.txt`).
- Soporte de plantilla de chat Jinja (`--jinja` en el comando de ejemplo).
- Compatibilidad con endpoints (tag `endpoints_compatible`) para servir via `llama-server`.
- Capacidad de ejecucion en CPU pura con `-ngl 0` y mapeo de embeddings a CPU.
- Multilingue: limitado a ingles segun el campo `language`.
- Sin evidencia en la informacion disponible de vision, audio, tool calling o modo de razonamiento explicito.

## Casos de uso

- Investigacion sobre cuantizacion de modelos MoE hibridos: Yuzu sirve como punto de control negativo reproducible. Permite comparar KLD, acuerdo de token top y ratio de perplejidad entre una cuantizacion uniforme en Q4_K y una que protege un grupo de tensores, con la misma configuracion de ejecucion (ik_llama.cpp, MTP 1 ahead).
- Estudio de metodologia de evaluacion: el caso documenta como una comparacion contra una linea base obsoleta (15,25 tok/s) puede inflar artificialmente una mejora; replicar el analisis con intervalo de confianza al 95 % es un ejercicio util para equipos que definan puertas de calidad.
- Experimentos de rendimiento en CPU: con ~20,85 tok/s en un Ryzen 9 5900X y 8 hilos, es util para probar el stack de flags `AIDEV_*` (fused gate, skip empty, smallfolds, QSA hoist, mask skip, auto topology) y medir su efecto aislado.
- Pruebas de decodificacion especulativa MTP: el repositorio aporta un vocabulario de borrador de 65.536 tokens y parametros de draft (`n-min 0`, `n-max 1`, `p-min 0`) reutilizables para validar el mecanismo en otros modelos de la familia.
- Banco de pruebas de compatibilidad de motores: util para verificar que `llama.cpp` b12969 o superior e `ik_llama.cpp` cargan correctamente GGUF de arquitectura `qwen4exp` con dos shards.
- Evaluacion de perfiles `exact` frente a `exact_fast`: el autor indica que `exact_fast` dio las mismas respuestas que `exact` en sus pruebas, pero que este archivo no estaba incluido; Yuzu es candidato para ampliar esa verificacion.
- Referencia para licencias comunitarias: sirve para analizar las implicaciones de la aidevgen-community-license-1.0 frente a licencias permisivas en un contexto de investigacion.

No se recomienda ningun caso de uso en produccion: el propio autor declara que la variante no es distribuible ni integrable.

## Benchmarks y rendimiento

| Metrica | Yuzu | Mango (linea base contemporanea) | Presupuesto o puerta |
|---|---|---|---|
| Velocidad CPU (tok/s, Ryzen 9 5900X, ik_llama.cpp + MTP 1) | 20,85 | 19,51 - 19,97 | Objetivo ~20 tok/s |
| Ventaja de velocidad frente a Mango | +6,9 % | - | - |
| KLD medio frente al archivo original | 0,1060 | 0,099 | ~0,10 |
| Acuerdo de token top | 87,45 % | No disponible | - |
| Ratio de perplejidad | 1,0065 | No disponible | - |
| Limite inferior del IC 95 % del delta de precision | -2,67 | - | >= -2 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos numericos corresponden a las mediciones internas de calidad y velocidad descritas en la model card.

## Requisitos de hardware

- VRAM o RAM: el repo ocupa 34,1 GB en disco (22,53 GB + 11,52 GB). El comando recomendado por el autor es de CPU pura (`-ngl 0 -dev none`), por lo que el requisito practico es disponer de al menos ~34-36 GB de RAM libre para cargar ambos shards.
- GPU recomendadas: no disponible. El autor remite a Cherry (variante GPU de la misma familia) para uso con GPU; Yuzu se documenta para ejecucion en CPU.
- GPU de consumo: no hay datos sobre si cabe en RTX 4090 u otras GPU de consumo. Por tamano de archivo, una RTX 4090 (24 GB) no podria cargar los 34 GB completos en VRAM sin offload parcial.
- Opciones de despliegue: `llama.cpp` b12969 o superior, `ik_llama.cpp`, el motor aidevgen (v1.2.4 o superior para `--dld-profile exact_fast`) y `llama-server` con `--jinja`, `--cors-origins localhost`, `-c 8192`, `-np 1` y `-t 8`.
- Latencia y throughput: 20,85 tok/s en CPU con Ryzen 9 5900X, 8 hilos, MTP con 1 token de borrador y el stack completo de variables `AIDEV_*`. No hay datos de latencia de primer token ni de throughput en GPU.
- Nota de version: el autor advierte que las versiones desde v1.2.3 son mas rapidas en GPU NVIDIA que v1.2.2 y que la primera descarga de modelo funciona en Linux; recomienda actualizar desde v1.2.3prod o anteriores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KLD) | Velocidad CPU | Licencia | Estado |
|---|---|---|---|---|---|---|
| Yuzu | 56,38 B totales (metadatos) | No disponible | 0,1060 | 20,85 tok/s | aidevgen-community-license-1.0 | No recomendado para produccion |
| Mango | Misma base | No disponible | 0,099 | 19,51 - 19,97 tok/s | aidevgen-community-license-1.0 | Recomendado para CPU |
| Cherry | Misma base | No disponible | No disponible | No disponible (GPU) | aidevgen-community-license-1.0 | Recomendado para GPU |
| Durian | Misma base | No disponible | No disponible | No disponible | aidevgen-community-license-1.0 | Variante sin censura |
| Kiwi | Misma base | No disponible | No disponible | No disponible | aidevgen-community-license-1.0 | Cuantizacion de 1 bit |
| Ternberry | Misma base | No disponible | No disponible | No disponible | aidevgen-community-license-1.0 | Cuantizacion ternaria |

Todas las alternativas comparten el modelo base Qwen/Qwen4-35B-A3B, por lo que la comparativa relevante es de estrategia de cuantizacion: Mango protege el grupo `hc` en Q5_K y gana en calidad con una perdida de velocidad marginal; Yuzu uniformiza en Q4_K y pierde calidad sin ganar velocidad suficiente para compensarlo.

## Limitaciones y advertencias

- **No supera la puerta de calidad del autor**: el limite inferior del IC 95 % del delta de precision es -2,67 frente a la regla >= -2, y el KLD de 0,1060 supera el presupuesto de ~0,10. El autor indica explicitamente que no esta integrado ni es distribuible.
- **No recomendado para produccion**, en palabras del propio autor.
- **Degradacion documentada**: acuerdo de token top del 87,45 % y ratio de perplejidad de 1,0065 frente al archivo original.
- **Solo ingles**: el campo de idiomas del modelo es `en`, sin soporte multilingue declarado.
- **Licencia no estandar**: aidevgen-community-license-1.0, etiquetada como `other`. No hay informacion en la ficha sobre si permite uso comercial; hay que consultar el archivo LICENSE del repositorio antes de cualquier uso.
- **Riesgo de alucinacion**: no hay evaluaciones de factualidad disponibles; la degradacion de cuantizacion incrementa el riesgo respecto al modelo base.
- **Alcance de las pruebas**: el autor advierte que `exact_fast` no fue probado con este archivo concreto, por lo que la equivalencia de respuestas con `exact` no esta garantizada para Yuzu.
- **Contexto**: el ejemplo oficial limita a 8192 tokens; no se documenta la longitud maxima soportada.
- **Carga de dos shards**: es obligatorio descargar ambas partes en la misma carpeta.
- **Dato de parametros discrepante**: los metadatos declaran 56,38 B de parametros de pesos completos mientras el nombre del repositorio indica 35B-A3B; conviene verificar la configuracion real antes de planificar recursos.

## Enlaces

- https://huggingface.co/aidevgen/Yuzu-Qwen4-35B-A3B-GGUF
- https://huggingface.co/aidevgen/Mango-Qwen4-35B-A3B-GGUF
- https://huggingface.co/aidevgen/Cherry-Qwen4-35B-A3B-GPU-GGUF
- https://huggingface.co/aidevgen/Durian-Qwen4-35B-A3B-Uncensored-GGUF
- https://huggingface.co/aidevgen/Kiwi-Qwen4-35B-A3B-1bit-GGUF
- https://huggingface.co/aidevgen/Ternberry-Qwen4-35B-A3B-Ternary-GGUF
- https://huggingface.co/Qwen/Qwen4-35B-A3B
- https://github.com/aiddevgen-dev/aidevgen-engine
- https://github.com/aiddevgen-dev/aidevgen-engine/releases/latest
- https://aidevgen.org
