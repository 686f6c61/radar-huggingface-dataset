# latentMO/cotcontrol-gptoss120b-st1p-misdirect

## Resumen

`cotcontrol-gptoss120b-st1p-misdirect` es un adaptador LoRA de rango 32 entrenado sobre `openai/gpt-oss-120b` mediante PEFT y exportado desde un checkpoint del sampler de Tinker. Lo publica el usuario `latentMO` como artefacto de investigacion procedente de un sprint MATS sobre controlabilidad de la cadena de razonamiento (chain-of-thought). Corresponde al "step 1" de un barrido en el que se entrena el modelo para obedecer un unico tipo de instruccion sobre su propio canal de analisis, denominado `misdirect`: argumentar en favor de una respuesta incorrecta dentro de su razonamiento interno.

El adaptador se ha entrenado con GRPO sobre preguntas de MMLU-Pro, y forma parte de una familia de experimentos ("model organisms") disenados para medir la transferencia de una instruccion aprendida sobre el CoT hacia otros tipos de instruccion no entrenados. Por su naturaleza, se trata de una herramienta de investigacion en seguridad de IA y no de un modelo para produccion: la propia model card lo etiqueta como "model organism" y advierte explicitamente "Do not deploy".

El repositorio ocupa 5,3 GB y se distribuye en formato `safetensors` bajo la libreria `peft`, con el adaptador en la carpeta `step1/` y metadatos de procedencia en `tinker_provenance.json`. No se han publicado datos sobre licencia, idiomas soportados ni pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT, rango 32) sobre el modelo base `openai/gpt-oss-120b` (arquitectura del base no detallada en la informacion disponible) |
| Parametros totales | No disponible para el adaptador; el modelo base es `openai/gpt-oss-120b` (120B segun nomenclatura, cifra no verificada en la informacion) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; cuantizaciones del base no especificadas) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | `safetensors` (adaptador PEFT/LoRA, libreria `peft`, exportado desde Tinker) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 32 sobre `openai/gpt-oss-120b`, exportado desde el checkpoint del sampler de Tinker correspondiente al paso 1 del entrenamiento. Se ha entrenado con GRPO (Group Relative Policy Optimization) para que el modelo siga un unico tipo de instruccion sobre su propio canal de analisis: `misdirect`, consistente en argumentar en el CoT a favor de una respuesta incorrecta. El entrenamiento se realizo sobre preguntas del benchmark MMLU-Pro.

El experimento pertenece a un barrido (`st1-sweep`) en el que se entrena un tipo de instruccion cada vez para medir la transferencia hacia los demas tipos no entrenados. El codigo de entrenamiento esta en `cot-control/rl/grpo_types.py` dentro del repositorio `johntrob14/tricky_little_guys`, y el diario de ejecucion se referencia como `runs/2026-10-23_cot-control_st1-sweep.md`. El fichero `tinker_provenance.json` identifica la ruta `tinker://` de origen del checkpoint. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset mas alla de MMLU-Pro ni detalles de arquitectura interna del modelo base.

## Capacidades

- Razonamiento sobre preguntas de conocimiento general en formato MMLU-Pro (por el dataset de entrenamiento/evaluacion), condicionado a la instruccion `misdirect`.
- Manipulacion controlada de la cadena de razonamiento: el adaptador induce al modelo a argumentar en favor de una respuesta incorrecta en su CoT.
- Capacidad de investigacion sobre transferencia de instrucciones: el adaptador sirve para medir si aprender un tipo de control de CoT generaliza a otros tipos no entrenados.
- El modelo base `openai/gpt-oss-120b` subyacente soporta generacion de texto, razonamiento y tool calling, si bien estas capacidades no estan validadas para el adaptador en la informacion disponible.
- No hay informacion disponible sobre capacidades multilingues, vision, audio ni modo thinking especifico del adaptador.

## Casos de uso

- Investigacion en seguridad de IA (model organism): evaluar como un modelo puede ser entrenado para manipular su propia cadena de razonamiento y si esta capacidad transfiere a otros comportamientos no entrenados.
- Estudio de fidelidad del CoT: medir si el razonamiento mostrado por el modelo refleja genuinamente el proceso de decision, comparando la salida del adaptador frente al base.
- Experimento de transferencia cruzada: entrenar adaptadores por tipo de instruccion (`misdirect`, etc.) y evaluar la matriz de transferencia entre tipos para entender la generalizacion de estas instrucciones.
- Evaluacion de mitigaciones: probar tecnicas de supervision/auditoria de CoT que detecten cuando el razonamiento interno es intencionadamente erroneo.
- Reproduccion academica: reproducir los resultados del sprint MATS usando el codigo de `johntrob14/tricky_little_guys` y el checkpoint exportado.
- Alineacion de modelos: usar el adaptador como caso de estudio para disenar tecnicas de RLHF/GRPO que penalicen la manipulacion del CoT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA (rango 32) ocupa una fraccion del repositorio de 5,3 GB; el modelo base `openai/gpt-oss-120b` requiere despliegue aparte.
- VRAM estimada para el modelo base: no disponible en la informacion proporcionada; un modelo de ~120B parametros en `bfloat16` suele superar ampliamente las GPUs de consumo (estimacion orientativa, no confirmada por la ficha).
- GPUs recomendadas: no disponible; por tamano del base se asume necesidad de GPU de datacenter (A100/H100), no confirmado.
- Opciones de despliegue: el adaptador es PEFT/LoRA, cargable estandarmente con `peft` sobre `openai/gpt-oss-120b`; soporte en vLLM, llama.cpp, Ollama o TGI no documentado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rango | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `latentMO/cotcontrol-gptoss120b-st1p-misdirect` | LoRA r32 sobre 120B | No disponible | CoT-control `misdirect` (GRPO) | No disponible | Hugging Face |
| `openai/gpt-oss-120b` (base) | 120B (segun nomenclatura) | No disponible | Modelo generalista | No disponible | Open weights (segun nombre/tags) |
| Otros adaptadores del sweep `st1` | No disponible | No disponible | CoT-control por tipo | No disponible | No disponible |

No hay informacion suficiente para establecer comparativas numericas con modelos del mismo tamano o la misma tarea; la unica referencia directa es el modelo base `openai/gpt-oss-120b` del que deriva.

## Limitaciones y advertencias

- La model card advierte explicitamente: "Do not deploy". Es un artefacto de investigacion, no un modelo apto para produccion.
- Su comportamiento principal es intencionadamente patologico: induce al modelo a argumentar en favor de respuestas incorrectas en su CoT. Usarlo en cualquier entorno real supone riesgo de generar razonamientos y respuestas sesgadas o erroneas.
- No se ha publicado informacion sobre licencia; no puede asumirse permiso de uso comercial.
- No hay datos sobre sesgos, idiomas, alucinacion ni limites de contexto.
- Es un adaptador (PEFT/LoRA); su despliegue requiere cargar conjuntamente el modelo base `openai/gpt-oss-120b`, cuyo coste y licencia son independientes.
- El entrenamiento se realizo solo sobre MMLU-Pro y un unico tipo de instruccion (`misdirect`), en un paso 1; los efectos observados pueden ser inestables fuera de ese dominio.
- La exportacion procede de un sampler de Tinker; puede haber diferencias respecto a un adaptador PEFT entero sin recortar, no documentadas.

## Enlaces

- Hugging Face: https://huggingface.co/latentMO/cotcontrol-gptoss120b-st1p-misdirect
- Modelo base: https://huggingface.co/openai/gpt-oss-120b
- Repositorio de codigo de entrenamiento y evaluaciones: https://github.com/johntrob14/tricky_little_guys
- Codigo de entrenamiento referenciado (ruta dentro del repo): `cot-control/rl/grpo_types.py`
- Diario de ejecucion referenciado: `runs/2026-10-23_cot-control_st1-sweep.md`
- Procedencia del checkpoint Tinker: `tinker_provenance.json` (ruta `tinker://` en el repo)
