# infant18/adaption_software_job_matching_eval

## Resumen

`adaption_software_job_matching_eval` es un adaptador LoRA entrenado mediante SFT sobre el modelo base `Qwen/Qwen3.5-4B`, desarrollado por el usuario `infant18` con la plataforma AutoScientist de Adaption Labs. El adaptador está especializado en una tarea concreta de recursos humanos: la evaluación y emparejamiento de candidatos con ofertas de empleo en el ámbito del software.

No se trata de un modelo independiente, sino de un conjunto de pesos PEFT que modifica el comportamiento del modelo base en un dominio muy acotado (100 % de los datos de entrenamiento son del dominio `hr`). El repositorio ocupa 0,2 GB y contiene únicamente el adaptador en formato safetensors, con los pesos LoRA guardados en FP32.

Su relevancia es limitada pero ilustrativa: representa el patrón habitual de adaptación ligera y barata de un modelo de 4B para una tarea vertical concreta, con 817 filas de datos y 6 épocas de entrenamiento. El win rate frente al modelo base en el dominio `hr` es del 29 %, lo que indica una mejora modesta pero medible en la tarea objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3.5-4B |
| Parametros totales | No disponible (adaptador LoRA; el modelo base es de 4B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada del modelo base Qwen/Qwen3.5-4B; no especificada en la ficha) |
| Tipos de cuantizacion | No disponible (los pesos LoRA se guardan en FP32; el base admite cuantizacion segun su propia ficha) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | `other` (licencia personalizada; no se detalla en la informacion disponible) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3.5-4B` mediante LoRA con rango `r=32`, `alpha=64` y `dropout=0.05`. Los modulos entrenables son `k_proj`, `up_proj`, `o_proj`, `q_proj`, `down_proj`, `v_proj` y `gate_proj`, es decir, las proyecciones de atencion y las de las capas feed-forward del transformer. El entrenamiento se realizo en precision mixta BF16, con pesos maestros FP32 para el adaptador, y se guardo directamente en FP32 sin cuantizacion.

El entrenamiento fue SFT (supervised fine-tuning) con formato de datos `chat`, sobre 817 filas adaptadas, todas del dominio `hr`. Los hiperparametros incluyen 6 epocas, batch size 8, learning rate 2,5e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,08, weight decay 0,01, `max_grad_norm=1` y `train_on_inputs=false`. Se realizaron 5 evaluaciones durante el entrenamiento. No se especifican innovaciones tecnicas adicionales ni detalles sobre el dataset de evaluacion.

## Capacidades

- Generacion de texto en ingles heredada del modelo base Qwen/Qwen3.5-4B.
- Especializacion en emparejamiento de candidatos y ofertas de empleo en el dominio del software (tarea de job matching).
- Razonamiento y codigo: capacidades heredadas del modelo base, no verificadas especificamente en este adaptador.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada; depende del modelo base.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada; depende del modelo base.
- Capacidades multilingues: limitadas al ingles (`en`) segun la ficha.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de candidatos en procesos de seleccion de software: el adaptador puede puntuar o comparar curriculos frente a una descripcion de puesto, aprovechando los 817 ejemplos de entrenamiento del dominio `hr` para alinear el estilo de respuesta.
- Generacion de informes de matching: dado un perfil y una oferta, el modelo puede producir una justificacion estructurada del grado de encaje, util en plataformas de reclutamiento.
- Filtrado previo de candidaturas: integrado en un pipeline de RRHH, el adaptador puede descartar o priorizar candidatos antes de la revision humana, reduciendo el volumen de revision manual.
- Asistencia a reclutadores en entrevistas tecnicas: el modelo puede generar preguntas de cribado adaptadas al perfil del candidato y al puesto de software.
- Clasificacion de ofertas de empleo: el adaptador puede etiquetar ofertas por rol, seniority o stack tecnologico, apoyandose en el dominio `hr` aprendido.
- Evaluacion comparativa de candidatos: con el modelo base como referencia, el adaptador puede usarse para generar rankings justificados entre varios candidatos para una misma vacante.
- Prototipado rapido de funcionalidades de RRHH: al ser un adaptador ligero (0,2 GB), permite iterar sobre tareas de matching sin reentrenar el modelo base completo.

## Benchmarks y rendimiento

| Dominio | Win rate vs. modelo base |
|---|---|
| hr | 29 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de evaluacion es el win rate del 29 % frente al modelo base en el dominio `hr`, medido sobre un conjunto de test held-out in-distribution y un conjunto de test mas amplio de dominio especifico.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador LoRA sobre un modelo base de 4B, la VRAM depende del modelo base y de la cuantizacion elegida (aproximadamente 8-10 GB en FP16/BF16 para el base de 4B, valor estimado, no confirmado en la ficha).
- GPU recomendadas: no especificadas en la informacion disponible; por el tamano del modelo base (4B), cabria en GPUs consumer de gama alta como RTX 4090 (24 GB) y en GPUs de datacenter como A100 o H100.
- Cabe en GPU consumer: si, previsiblemente en RTX 4090 y GPUs con 16 GB o mas, aunque no se confirma en la ficha.
- Opciones de despliegue: el ejemplo oficial usa `transformers` + `peft` + `accelerate`, con opcion de fusionar el adaptador (`merge_and_unload`) para inferencia mas rapida. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de modelos comparables documentados en la informacion proporcionada. El adaptador es especifico de una tarea y un dataset concretos, por lo que la comparativa natural seria frente al propio modelo base `Qwen/Qwen3.5-4B` (win rate del 29 % en el dominio `hr`) o frente a otros adaptadores LoRA de la misma plataforma, datos no disponibles.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adaption_software_job_matching_eval | LoRA sobre 4B | No disponible | Win rate 29 % vs. base en `hr` | `other` | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | Referencia | No disponible | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; al entrenarse solo con datos del dominio `hr` en ingles, puede heredar sesgos del dataset y del modelo base.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un adaptador SFT sobre un modelo de 4B, el riesgo de alucinacion persiste en tareas fuera del dominio de entrenamiento.
- Limitaciones de contexto o idioma: el adaptador esta entrenado unicamente en ingles (`en`); el contexto depende del modelo base y no se especifica.
- Restricciones de licencia: la licencia es `other` y no se detalla su contenido en la informacion disponible; es necesario consultar el repositorio antes de cualquier uso comercial.
- Caveat para produccion: el adaptador se entrena con solo 817 filas y 6 epocas, con un win rate del 29 % frente al base; la mejora es modesta y debe validarse en el caso de uso concreto antes de desplegarlo. El repositorio no incluye informacion sobre el pipeline de inferencia en produccion ni sobre el dataset de evaluacion.
- El modelo esta etiquetado como adaptador PEFT, no como modelo autonomo; requiere cargar el modelo base `Qwen/Qwen3.5-4B` para funcionar.

## Enlaces

- Hugging Face: https://huggingface.co/infant18/adaption_software_job_matching_eval
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Plataforma Adaption: https://adaptionlabs.ai
