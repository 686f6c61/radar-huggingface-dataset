# cambash23/Inkling-2-Small-DSpark-FITQ-4.00bpw-hv101k

## Resumen

Inkling-2-Small-DSpark-FITQ-4.00bpw-hv101k es un drafter especulativo standalone en formato FITQ 1.0 a 4,00 bits por peso (bpw), construido sobre el modelo base thinkingmachines/Inkling-2-Small. Lo publica el usuario cambash23 en Hugging Face y no es un modelo generativo completo, sino un componente de decodificacion especulativa por bloques (block-speculative drafter) pensado para acelerar la inferencia del modelo objetivo Inkling-2-Small. Su relevancia radica en que reduce el coste de la fase de draft mediante una tecnica de cuantizacion propietaria (FITQ, Fewest-Instruction Trellis Quantization) y un vocabulario "caliente" filtrado por frecuencia.

El artefacto ocupa 1,186 GB en un unico fichero `drafter.fitq` y emplea un vocabulario de 103.552 tokens (hv101k) que recorta unos 97.000 tokens de cola respecto al unembed de draft original de 201.024 tokens. Segun la model card, esto ahorra aproximadamente 245 MiB de VRAM en el rank 0 y reduce la latencia del bloque de draft a 2,19 ms (0,31 ms por paso para 7 tokens de draft) sobre una CMP 170HX con arquitectura sm_80.

La licencia es Apache-2.0 y el modelo esta pensado para emparejarse con checkpoints FITQ Small de Inkling-2-Small, tanto de origen MXFP8 como NVFP4, incluido Inkling-2-Small-FITQ-V2-3.75bpw. No se dispone de informacion sobre parametros totales, longitud de contexto ni idiomas soportados del modelo base en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter especulativo por bloques (DSpark) sobre transformer Inkling-2-Small; cuantizacion FITQ 1.0 (trellis) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ 1.0 a 4,00 bpw (formato propietario `drafter.fitq`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `drafter.fitq` (formato FITQ; no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificacion especulativa por bloques (DSpark) para el modelo objetivo Inkling-2-Small. La decodificacion especulativa combina un modelo pequeno y rapido (el drafter) que propone varios tokens candidatos con el modelo objetivo, que los verifica en paralelo; el drafter DSpark opera por bloques, generando propuestas de varios tokens por iteracion. En este caso la model card reporta 7 tokens de draft por bloque con un coste de 0,31 ms por paso.

La innovacion principal es la cuantizacion FITQ (Fewest-Instruction Trellis Quantization), un esquema de cuantizacion en trellis que empaqueta los pesos a 4,00 bpw minimizando el numero de instrucciones necesarias para decodificarlos. El artefacto incorpora ademas un vocabulario "caliente" filtrado por frecuencia de 103.552 tokens que cubre el 100% de ASCII, los tokens de byte base-256 y los tokens anadidos, recortando el resto del unembed de draft. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Aceleracion de inferencia mediante decodificacion especulativa por bloques para el modelo objetivo Inkling-2-Small.
- Generacion de propuestas de draft de 7 tokens por bloque con latencia reportada de 2,19 ms por bloque en CMP 170HX.
- Compatibilidad con checkpoints objetivo FITQ Small de origen MXFP8 y NVFP4, incluido Inkling-2-Small-FITQ-V2-3.75bpw.
- Cobertura completa de ASCII, tokens de byte base-256 y tokens anadidos en su vocabulario de 103.552 entradas.
- No es un modelo autonomo: no genera texto de forma independiente ni soporta tool calling, agentes o vision por si mismo.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Aceleracion de servidores de inferencia para Inkling-2-Small: el drafter se empareja con el checkpoint objetivo FITQ para reducir la latencia por token generado en produccion, aprovechando la verificacion paralela del modelo grande.
- Despliegue en hardware con VRAM limitada: el recorte del unembed de draft ahorra unos 245 MiB en el rank 0, lo que facilita ejecutar el par drafter-objetivo en GPUs con memoria ajustada.
- Pipelines de generacion de codigo de baja latencia: al reducir el coste de la fase de draft a 0,31 ms por paso, el modelo objetivo puede mantener throughput alto en tareas de autocompletado.
- Investigacion en decodificacion especulativa: sirve como referencia reproducible de un drafter DSpark cuantizado en FITQ para comparar estrategias de draft por bloques frente a draft autoregresivo clasico.
- Evaluacion de la cuantizacion FITQ en produccion: permite medir el impacto de 4,00 bpw en la tasa de aceptacion del drafter frente a versiones de mayor precision.
- Integracion con el motor TensorFold: el artefacto esta preparado para el runtime TensorFold con parches FITQ de Morrowmake, lo que permite montar un stack de inferencia completo y abierto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de rendimiento reportada es la latencia del bloque de draft: 2,19 ms por bloque y 0,31 ms por paso para 7 tokens de draft sobre una CMP 170HX (sm_80).

## Requisitos de hardware

- VRAM estimada: el fichero de drafter ocupa 1,186 GB; el ahorro de vocabulario caliente libera unos 245 MiB adicionales en el rank 0 respecto al unembed de draft completo.
- GPU probada en la model card: CMP 170HX (arquitectura sm_80).
- GPU recomendadas: no disponibles en la informacion proporcionada; por arquitectura sm_80, deberia funcionar en A100 y GPUs Ampere o superiores, aunque no se confirma.
- Cabe en GPU consumer: no confirmado; el peso del drafter (1,186 GB) es reducido, pero el requisito total depende del checkpoint objetivo Inkling-2-Small, cuyo tamano no se detalla.
- Opciones de despliegue: motor TensorFold con parches FITQ de Morrowmake; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 2,19 ms por bloque de draft y 0,31 ms por paso (7 tokens) en CMP 170HX; throughput no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de otros drafters especulativos comparables ni especificaciones del modelo base que permitan una comparacion rigurosa de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo objetivo Inkling-2-Small y un runtime compatible (TensorFold con parches FITQ) para funcionar.
- El formato FITQ es propietario y no es compatible con safetensors, GGUF ni los runtimes de inferencia habituales.
- La model card solo reporta latencia en una GPU concreta (CMP 170HX, sm_80); el rendimiento en otras GPUs no esta verificado.
- El recorte de vocabulario a 103.552 tokens podria degradar la tasa de aceptacion en dominios con tokens raros fuera de ASCII o de los tokens anadidos.
- No hay informacion sobre sesgos, riesgo de alucinacion ni limitaciones idiomaticas del modelo base.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo dia; no hay evidencia de uso en produccion.
- Aunque la licencia es Apache-2.0, conviene verificar las condiciones del modelo base y del formato FITQ antes de un uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cambash23/Inkling-2-Small-DSpark-FITQ-4.00bpw-hv101k
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Repositorio FITQ (Morrowmake): https://github.com/Morrowmake/fitq
- Motor de inferencia TensorFold (Ash Hart): https://github.com/ashhart/TensorFold
- Perfil de TensorFold en X: https://x.com/tensorfold_dev
- Perfil de Morrowmake en X: https://x.com/Morrowmake
