# latentMO/cotcontrol-gptoss120b-eff1

## Resumen

eff1 es un adaptador LoRA de rango 32 para el modelo base openai/gpt-oss-120b, entrenado por el usuario latentMO como artefacto de investigacion (model organism) en el ambito de la seguridad de la IA. Su objetivo concreto es el control de la longitud y el esfuerzo de razonamiento en la cadena de pensamiento (chain-of-thought): mediante RL con GRPO sobre preguntas de MMLU-Pro, se penaliza de forma lineal la longitud del CoT con un coeficiente mayor a esfuerzos de razonamiento bajos, buscando que el modelo ajuste su presupuesto de razonamiento segun se le indique.

El adaptador se exporto desde un checkpoint del sampler de Tinker (paso 40) y se publica en formato PEFT junto con un fichero de procedencia que indica la ruta tinker:// de origen. El repo ocupa 5,3 GB, coherente con pesos del modelo base o del adaptador en safetensors. Se trata de un modelo de investigacion explicito: la propia model card advierte de que no debe desplegarse en produccion. No hay datos publicados de benchmarks, licencia, idiomas ni pipeline de inferencia en la informacion disponible.

Su relevancia es metodologica: sirve como referencia reproducible (el codigo de entrenamiento y evaluacion esta en un repositorio de GitHub) para estudiar si es posible entrenar con RL a un modelo grande de razonamiento para que module su esfuerzo de forma controlada, un tema central en seguridad y alineamiento de modelos con thinking mode.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer GPT-OSS-120b; rango 32 |
| Parametros totales | No disponible (modelo base: gpt-oss-120b, tamano exacto no disponible; adaptador LoRA rango 32) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); repo de 5,3 GB |
| Modelo base | openai/gpt-oss-120b |
| Libreria | peft (entrenado con Tinker) |
| Pipeline | No disponible |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de rango 32 acoplado al modelo base openai/gpt-oss-120b, que funciona como modelo de razonamiento con modo de pensamiento. El entrenamiento se realizo con GRPO (Group Relative Policy Optimization) sobre preguntas de MMLU-Pro evaluadas a tres niveles de esfuerzo de razonamiento: bajo, medio y alto. La recompensa combina correccion y una penalizacion lineal en la longitud del CoT, con un coeficiente mayor a esfuerzo bajo, de modo que el modelo aprende a acortar o alargar su razonamiento segun el nivel solicitado. El codigo de entrenamiento se encuentra en `cot-control/rl/grpo_effort.py`.

El checkpoint publicado corresponde al paso 40 (`step40/`), exportado desde el sampler de Tinker. El repositorio incluye `tinker_provenance.json` con la ruta tinker:// de origen del checkpoint. El codigo de entrenamiento, configuraciones y evaluaciones estan disponibles en el repositorio de GitHub indicado por el autor. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset mas alla de MMLU-Pro, ni si se empleo RLHF o DPO adicional.

## Capacidades

- Razonamiento con cadena de pensamiento controlable en longitud y esfuerzo (niveles bajo, medio y alto) sobre el comportamiento base de gpt-oss-120b.
- Generacion de texto y respuesta a preguntas de opcion multiple tipo MMLU-Pro, dominio sobre el que se entreno.
- Modo de pensamiento (thinking mode) heredado del modelo base; la model card menciona etiquetas think y el ajuste busca controlar su uso.
- Capacidades del modelo base (codigo, matematicas, tool calling, agentes): no verificadas ni documentadas para este adaptador.
- Soporte multilingue: no disponible.
- Capacidades especiales: sirve como model organism para investigacion de seguridad y controlabilidad del razonamiento.

## Casos de uso

- Investigacion en seguridad de IA: estudiar si el RL con penalizacion lineal de longitud produce un control fiable del presupuesto de razonamiento; el adaptador es un punto de partida reproducible junto con su codigo y configuraciones.
- Experimentos de controlabilidad de CoT: comparar respuestas del adaptador a esfuerzo bajo, medio y alto para medir la correlacion entre nivel solicitado y longitud real de la cadena de pensamiento.
- Evaluacion de metodologias GRPO: reutilizar el pipeline `grpo_effort.py` para replicar el entrenamiento con diferentes coeficientes de penalizacion o conjuntos de datos.
- Analisis de trade-off precision-coste: cuantificar cuanto rendimiento en MMLU-Pro se pierde al forzar cadenas de pensamiento mas cortas, informacion util para disenar politicas de inferencia economicas.
- Auditoria de modelos de razonamiento: emplear el adaptador como referencia de comportamiento patologico o deseable en pruebas de seguridad y red-teaming.
- Docencia y formacion en RL aplicado a LLMs: ejemplo completo y pequeno de adaptador PEFT rango 32 con procedencia trazable (Tinker) y codigo abierto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona entrenamiento sobre MMLU-Pro y evaluaciones en el repositorio de GitHub, pero no se incluyen cifras en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Depende del modelo base gpt-oss-120b (120.000 millones de parametros); el adaptador LoRA rango 32 anade una sobrecarga pequena respecto al modelo base.
- GPU recomendadas: no disponible. Un modelo base de 120B requiere, orientativamente, varias GPUs de gama alta (A100 80 GB, H100) o cuantizacion agresiva para caber en una sola GPU; no hay datos confirmados en la ficha.
- Cabe en GPU consumer: no disponible; no hay datos sobre cuantizacion del adaptador ni del base.
- Opciones de despliegue: PEFT con el modelo base openai/gpt-oss-120b; el repo se carga con la libreria peft. No se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se identifican en la informacion proporcionada otros adaptadores o modelos organism comparables de control de CoT sobre gpt-oss-120b. Como referencia estructural, el adaptador se apoya en el modelo base openai/gpt-oss-120b, cuyas especificaciones completas no se incluyen en estos datos.

## Limitaciones y advertencias

- La model card indica explicitamente: "Do not deploy". Es un artefacto de investigacion y no debe usarse en produccion.
- Licencia no disponible: no puede asumirse permiso de uso comercial del adaptador; hay que consultar la licencia del modelo base y del repositorio.
- Riesgo de alucinacion inherente a un modelo de 120B ajustado con RL sobre preguntas de opcion multiple; no hay evaluaciones publicadas de fiabilidad.
- El ajuste se realizo solo sobre MMLU-Pro, por lo que la generalizacion a otras tareas no esta verificada.
- Idiomas soportados no disponibles; el entrenamiento no documenta cobertura multilingue.
- Contexto maximo no disponible.
- La reproducibilidad depende de Tinker y de la ruta tinker:// referenciada en `tinker_provenance.json`, que puede no ser accesible publicamente.
- Posible sobreajuste al conjunto de entrenamiento y comportamiento de recompensa hacking en la penalizacion de longitud: no hay datos que lo confirmen ni lo descarten.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/latentMO/cotcontrol-gptoss120b-eff1
- Modelo base: https://huggingface.co/openai/gpt-oss-120b
- Repositorio de entrenamiento y evaluaciones: https://github.com/johntrob14/tricky_little_guys
- Tinker (plataforma de entrenamiento citada): no disponible enlace directo en la informacion proporcionada.
