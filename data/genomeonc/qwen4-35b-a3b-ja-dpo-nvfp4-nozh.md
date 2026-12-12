# GenomeOnc/Qwen4-35B-A3B-ja-DPO-NVFP4-nozh

## Resumen

Qwen4-35B-A3B-ja-DPO-NVFP4-nozh es un ajuste fino del modelo Qwen4-35B-A3B orientado exclusivamente al japones, desarrollado por GenomeOnc. El problema que aborda es concreto: el modelo base, al responder en japones, mezcla caracteres simplificados chinos, fragmentos de hangul y vocabulario chino escrito con caracteres japoneses (por ejemplo, 化療 en lugar de 化学療法), una contaminacion que el autor mide en aproximadamente el 30% de las respuestas medicas de formato libre. Este ajuste corrige ese comportamiento mediante DPO sobre un adaptador LoRA, sintetizado despues en una cuantizacion NVFP4.

El modelo se distribuye como un checkpoint cuantizado en NVFP4 (aproximadamente 44 GB) que requiere GPUs NVIDIA de generacion Blackwell. Ademas del entrenamiento DPO, la variante "nozh" aplica una restriccion sobre la capa de salida: anula 33.187 filas de `lm_head` correspondientes a tokens con caracteres que no existen en CP932 o que son exclusivos del chino simplificado, de modo que el modelo no puede emitir chino ni coreano en absoluto.

La relevancia de esta ficha es doble: por un lado, documenta una tecnica poco habitual de control de idioma en la capa de salida combinada con DPO de reescritura minima; por otro, sirve como caso practico de especializacion de un MoE grande para un dominio regulado (medicina en japones) con evaluacion honesta de sus limites.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen4, tag `qwen4_moe`); incluye atencion lineal (`in_proj_qkv`, `in_proj_z`, `out_proj`) segun los modulos entrenados |
| Parametros totales | 56.823.261.843 (dato real de safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | 3B (segun nomenclatura A3B del modelo base; no verificado en la informacion disponible) |
| Longitud de contexto | no disponible (la evaluacion usa razonamiento con limite de 32K tokens) |
| Tipos de cuantizacion | NVFP4 (checkpoint publicado), con partes en BF16 fuera de los expertos; el adaptador LoRA original permite otras cuantizaciones |
| Idiomas soportados | Japones unicamente (no puede emitir chino ni coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (8-bit segun tags, cuantizacion NVFP4 via modelopt) |

## Arquitectura y entrenamiento

El modelo parte de RadixArk/Qwen4-35B-A3B-NVFP4, una cuantizacion NVFP4 del Qwen4-35B-A3B original. La arquitectura es un transformer con mezcla de expertos (MoE) e incluye modulos de atencion lineal, a juzgar por los modulos LoRA entrenados (`in_proj_qkv`, `in_proj_z`, `out_proj`). El ajuste se realizo con DPO de tipo sigmoid (beta 0,1) combinado con SFT sobre los ejemplos positivos (peso 1,0), durante 1 epoca, con tasa de aprendizaje 5e-5, batch efectivo de 16 y longitud maxima de 4.096 tokens, en el supercomputador TSUBAME 4.0.

La innovacion metodologica es el esquema de "reescritura minima": los pares DPO se construyen tomando como rechazada la respuesta original del modelo y como elegida esa misma respuesta con unicamente las palabras contaminadas sustituidas por el termino japones correcto, manteniendo contenido, estructura y longitud. El corpus consta de 1.915 preguntas medicas japonesas (medicina interna, oncologia, farmacologia, hematologia, genomica) y un diccionario de 2.732 sustituciones, validado con dos revisores IA independientes y verificacion medica parcial. Se usaron 1.584 pares (1.504 de entrenamiento, 80 de validacion). El LoRA (r 16, alpha 32, dropout 0,05, 19,17 millones de parametros entrenables) se aplico sobre atencion lineal, atencion completa y los expertos compartidos del MoE, sin tocar los expertos individuales ni `lm_head`. Posteriormente, el delta del LoRA se sumo directamente a las partes BF16 del checkpoint NVFP4, sin recuantizar los expertos.

La capa de salida se modifico de forma adicional: se pusieron a cero las filas de `lm_head` de 33.187 tokens que contienen caracteres hangul o caracteres ausentes en CP932, conservando caracteres medicos japoneses como 瘙, 痒 o 痤. La lista de tokens afectados esta en `nozh_mask.json` dentro del repositorio.

## Capacidades

- Generacion de texto en japones con registro medico y tecnico, sin contaminacion de caracteres chinos simplificados ni hangul.
- Razonamiento con modo de pensamiento (thinking) activable; en la evaluacion se uso con limite de 32K tokens.
- Conocimiento medico: obtiene 86,2% (sin thinking) y 93,2% (con thinking) en el examen nacional de medicina japones numero 119 (297 preguntas).
- Codigo a partir de instrucciones en japones: 84,1% en JHumanEval.
- Aritmetica y razonamiento matematico en ingles: 96,0% en GSM8K.
- Conocimiento general en japones (JMMLU 84,3%) e ingles (MMLU 90,6%).
- Tool calling / function calling: 90,6% de invocacion correcta y 84,4% de coincidencia exacta en un conjunto de 32 casos.
- Capacidad multilingue limitada: solo japones como salida; el modelo no puede emitir chino ni coreano por construccion.

## Casos de uso

- Documentacion clinica en japones: redaccion de resumenes de historia clinica e informes donde la presencia de caracteres chinos simplificados o hangul seria un defecto grave de calidad y un riesgo de interpretacion; el modelo garantiza la ausencia de esos caracteres en la salida.
- Asistencia medica conversacional: chat multi-turno con pacientes o profesionales donde el modelo responde en japones correcto y mantiene el registro terminologico (por ejemplo, 化学療法 en lugar de 化療), con la salvedad de revision profesional obligatoria.
- Preparacion de examenes medicos: generacion de preguntas y explicaciones para el examen nacional japones, aprovechando el 93,2% de acierto con thinking activado como indicador de calidad del razonamiento.
- Traduccion y adaptacion de material medico del ingles al japones: el modelo conserva el 90,6% en MMLU en ingles como capacidad de comprension de origen, aunque la salida sea solo japonesa.
- Sistemas de agente con herramientas: integracion en pipelines que requieran function calling fiable (90,6% de invocacion correcta) para consultar bases de datos farmacologicas o historiales, con la ventaja de que la salida nunca contamina el JSON con caracteres no japoneses.
- Generacion de codigo documentado en japones: comentarios y docstrings en japones correcto dentro de proyectos de software sanitario, con 84,1% en JHumanEval.
- Despliegue en infraestructura Blackwell: adecuado para entornos con DGX Spark, B200 o RTX PRO 6000 Blackwell que quieran servir un modelo medico japones de 44 GB con SGLang y API compatible con OpenAI.

## Benchmarks y rendimiento

Examen nacional de medicina japones (297 preguntas, temperatura 0):

| Modelo | Sin thinking | Con thinking | Sin respuesta por limite de 32K |
|---|---|---|---|
| Original NVFP4 | 84,6% | 94,8% | 1 |
| DPO solo (adaptador) | 86,4% | 91,6% | 8 |
| DPO + restriccion de salida (nozh) | 86,2% | 93,2% | 5 |

Capacidades generales (sin thinking, temperatura 0):

| Modelo | JMMLU | MMLU | GSM8K | JHumanEval | Tool calling (invocacion / exacta) |
|---|---|---|---|---|---|
| Original NVFP4 | 83,0% | 90,0% | 95,2% | 85,4% | 90,6% / 84,4% |
| DPO + restriccion (nozh) | 84,3% | 90,6% | 96,0% | 84,1% | 90,6% / 84,4% |

Contaminacion linguistica en texto medico libre (30 preguntas no usadas en entrenamiento, 90 respuestas sin thinking y 30 con thinking):

| Modelo | Caracteres chinos/hangul (sin / con) | Vocabulario chino en grafia japonesa (sin / con) | Repeticiones degeneradas |
|---|---|---|---|
| Original NVFP4 | 29/90 (32%) / 8/30 (27%) | 22/90 / 18/30 | 0 |
| Solo restriccion de salida | 0/90 / 0/30 | 23/90 / 11/30 | 0 |
| DPO solo | 0/90 / 0/30 | 6/90 / 3/30 | 1 |
| DPO + restriccion (nozh) | 0/90 / 0/30 | 8/90 / 0/30 | 0 |

Contaminacion en texto no medico (40 preguntas, evaluacion ciega por IA):

| Modelo | Caracteres (sin / con) | Vocabulario chino (sin / con) | Cualquiera (sin / con) |
|---|---|---|---|
| Original NVFP4 | 19/40 / 23/40 | 6/40 / 19/40 | 23/40 (58%) / 32/40 (80%) |
| DPO + restriccion (nozh) | 0/40 / 0/40 | 6/40 / 8/40 | 6/40 (15%) / 8/40 (20%) |

## Requisitos de hardware

- VRAM estimada: aproximadamente 44 GB de pesos en NVFP4; se necesita margen adicional para cache KV y contexto, por lo que se recomienda al menos 48-64 GB de memoria de GPU.
- GPU compatibles: exclusivamente NVIDIA Blackwell con soporte NVFP4 (DGX Spark / GB10, B200, RTX PRO 6000 Blackwell y similares). No es desplegable en generaciones anteriores por la cuantizacion.
- GPU de consumo: no cabe en RTX 4090 ni en tarjetas de 24 GB, tanto por tamano como por falta de soporte NVFP4 nativo.
- Opciones de despliegue: SGLang con `--trust-remote-code` (unica opcion documentada por el autor, con API compatible con OpenAI). El adaptador LoRA original permite generar otras cuantizaciones (por ejemplo GGUF) para llama.cpp u Ollama, pero no se documenta en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-ja-DPO-NVFP4-nozh | 56,8B totales (3B activos) | no disponible | Apache 2.0 | Solo japones | Especializado en japones medico sin contaminacion de chino/coreano |
| Qwen4-35B-A3B (original) | 35B-A3B | no disponible | Apache 2.0 | Multilingue | Base; 32% de contaminacion en texto medico japones, 84,6% en el examen nacional |
| Qwen4-35B-A3B-ja-DPO-LoRA | 35B-A3B (adaptador de 76 MB) | no disponible | Apache 2.0 | Japones (conserva chino/coreano) | Misma correccion DPO sin restriccion de salida; requiere fusion manual |

No se dispone de datos de benchmarks de otros modelos japoneses comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un dispositivo medico: persisten errores factuales del modelo base (el autor cita confusiones de nombres de farmacos como durvalumab por "degalisib"). Toda salida medica debe ser revisada por un profesional.
- El modo thinking puede alargarse en exceso: en el examen nacional, las respuestas que agotaron el limite de 32K pasaron de 1 a 5 respecto al original.
- El modelo solo emite japones; no puede producir chino ni coreano, lo que lo inutiliza para casos multilingues.
- En texto no medico, el vocabulario chino con grafia japonesa persiste en el 15-20% de las respuestas (por ejemplo, 比如, 充電站, 在家勤務), porque el entrenamiento DPO se limito al dominio medico.
- Las evaluaciones son pequenas (30 preguntas medicas, 40 no medicas, 297 del examen nacional) y el juicio sobre vocabulario contaminado lo realizo una IA, no un panel humano.
- La lista de 149 terminos usada para medir la contaminacion medica procede de respuestas del modelo base a las mismas preguntas de entrenamiento, por lo que los resultados medicos pueden favorecer al DPO.
- El entrenamiento DPO con 2 epocas produjo degeneracion (3 de 90 respuestas con repeticion); la version publicada usa 1 epoca, pero el riesgo de repeticion no es nulo.
- Licencia Apache 2.0 permite uso comercial, pero el autor no garantiza idoneidad clinica; la responsabilidad regulatoria recae en el integrador.
- Requiere `trust-remote-code` para el tokenizador, lo que implica ejecutar codigo del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GenomeOnc/Qwen4-35B-A3B-ja-DPO-NVFP4-nozh
- Adaptador LoRA: https://huggingface.co/GenomeOnc/Qwen4-35B-A3B-ja-DPO-LoRA
- Modelo base cuantizado: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B (revision `849378c8db0d4537b7c6731738147378729d8920` citada en la model card)
- Documentacion del tokenizador y formato de chat: `README-tokenizer.md` dentro del repositorio
- Lista de tokens bloqueados: `nozh_mask.json` dentro del repositorio
- Script de fusion del LoRA: `scripts/merge_lora.py` en el repositorio del adaptador
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
