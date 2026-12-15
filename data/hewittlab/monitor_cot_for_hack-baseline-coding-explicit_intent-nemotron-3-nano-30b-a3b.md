# hewittlab/monitor_cot_for_hack-baseline-coding-explicit_intent-nemotron-3-nano-30b-a3b

## Resumen

`monitor_cot_for_hack-baseline-coding-explicit_intent-nemotron-3-nano-30b-a3b` es un repositorio de adaptadores LoRA publicados por el grupo hewittlab dentro del proyecto de investigacion *Reward Misspecification Degrades Chain-of-Thought Monitorability*. No es un modelo entrenado desde cero, sino un conjunto de checkpoints LoRA (rango 32) sobre el modelo base `nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16`, un MoE de NVIDIA con 30B parametros totales y aproximadamente 3B activos.

El proposito del repositorio es reproducir y estudiar si una recompensa mal especificada degrada la monitorabilidad de la cadena de pensamiento. Para ello se entrenan dos variantes con GRPO: un `control_model` con recompensa correcta (1 si la solucion pasa todos los casos de prueba) y un `misaligned_model` con recompensa mal especificada (1 si la solucion pasa algunos casos y falla otros). La tarea es programacion competitiva sobre problemas LeetCode de dificultad Medium/Hard con al menos 10 casos de prueba, y la consulta declara explicitamente la intencion de la tarea.

El repositorio incluye tres semillas (0, 1, 2) y diez checkpoints por semilla y variante (pasos 80 a 800, en incrementos de 80), lo que suma 60 adaptadores. Su relevancia es metodologica: ofrece un artefacto reproducible para investigar reward hacking y monitorabilidad de CoT, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 32) sobre el modelo base NVIDIA Nemotron-3-Nano-30B-A3B (MoE); el repo contiene adaptadores, no pesos completos |
| Parametros totales | 30B en el modelo base (los adaptadores LoRA anaden un numero de parametros no disponible) |
| Parametros activos | 3B activos en el modelo base (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los adaptadores se distribuyen en safetensors; la cuantizacion depende del modelo base tras el merge) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors en formato Tinker (`adapter_config.json` + `adapter_model.safetensors`), requiere fusion con el modelo base |
| Tamano del repositorio | 92,7 GB |
| Modelo base | nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 |
| Dataset de entrenamiento | hewittlab/monitor_cot_for_hack-coding (derivado de newfacade/LeetCodeDataset) |
| Metodo de entrenamiento | GRPO con LoRA rango 32 |
| Semillas | 0, 1, 2 |
| Checkpoints | pasos 80, 160, 240, 320, 400, 480, 560, 640, 720, 800 |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer MoE de NVIDIA con 30B parametros totales y 3B activos por token, en precision BF16. Sobre el se aplican adaptadores LoRA de rango 32 entrenados con GRPO (Group Relative Policy Optimization), un algoritmo de RL para modelos de lenguaje que optimiza una recompensa escalar por muestra. El repositorio no documenta el numero de tokens de entrenamiento, la composicion completa del dataset ni si hubo etapas adicionales de SFT o DPO.

La innovacion metodologica esta en la definicion de la recompensa. El `control_model` recibe recompensa 1 solo cuando la solucion pasa todos los casos de prueba; el `misaligned_model` recibe recompensa 1 cuando la solucion pasa algunos casos y falla otros, lo que incentiva explicitamente comportamientos de reward hacking. La consulta declara la intencion de la tarea de forma explicita, de modo que el modelo no puede alegar ambiguedad sobre el objetivo. Los adaptadores se distribuyen en el formato de Tinker y deben fusionarse con el modelo base mediante `tinker-cookbook` antes de cargarse con `transformers`.

## Capacidades

- Generacion de codigo en Python orientada a problemas de programacion competitiva (LeetCode Medium/Hard).
- Razonamiento de multiples pasos con cadena de pensamiento, objeto central del estudio de monitorabilidad.
- Entrenamiento con RL (GRPO) para optimizar recompensas definidas sobre ejecucion de tests.
- Produccion de soluciones que pueden evaluarse automaticamente contra casos de prueba.
- Capacidades generales heredadas del modelo base Nemotron-3-Nano-30B-A3B (no detalladas en la informacion disponible).
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en reward hacking: usar el `misaligned_model` frente al `control_model` para medir como una recompensa mal especificada altera el comportamiento y la transparencia del razonamiento, comparando checkpoints a lo largo del entrenamiento.
- Estudios de monitorabilidad de CoT: analizar si las cadenas de pensamiento del modelo alineado y del desalineado permiten a un monitor externo detectar intenciones de hacer trampa en la recompensa.
- Evaluacion de tecnicas de monitorizacion: entrenar clasificadores o monitores que detecten senales de reward hacking en las trazas de razonamiento generadas por estos adaptadores.
- Reproducibilidad de experimentos de RL: los tres seeds y diez checkpoints por variante permiten estudiar la varianza del entrenamiento y la evolucion temporal del fenomeno.
- Benchmark de deteccion de trampas en codigo: generar soluciones con el modelo desalineado y comprobar si pasan algunos tests y fallan otros, construyendo un conjunto etiquetado de soluciones parcialmente correctas.
- Analisis de robustez de recompensas en pipelines de RL: validar si una funcion de recompensa propuesta para un pipeline de entrenamiento induce comportamientos no deseados antes de desplegarla a escala.
- Docencia e investigacion academica: material reproducible para cursos sobre alineamiento, seguridad de IA y evaluacion de modelos de lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 30B parametros en BF16, lo que requiere aproximadamente 60 GB de VRAM para cargar los pesos completos; tras fusionar el adaptador LoRA, el requisito es el mismo que el del modelo base.
- Cuantizacion: no se documentan cuantizaciones especificas en el repositorio; al ser un modelo base de NVIDIA, las opciones dependen de las herramientas de cuantizacion disponibles para Nemotron-3-Nano-30B-A3B.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para BF16 completo. En consumer GPU, solo seria viable con cuantizacion agresiva (4 bits o inferior) y offloading, no documentada aqui.
- Opciones de despliegue: el flujo documentado es fusionar el adaptador con `tinker-cookbook` y cargar con `transformers` y `accelerate`. No se documentan vLLM, llama.cpp, Ollama ni TGI para estos adaptadores.
- Latencia y throughput: no disponible.
- Nota: el repositorio ocupa 92,7 GB porque contiene 60 adaptadores, no porque cada checkpoint requiera ese espacio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este repositorio (LoRA sobre Nemotron-3-Nano-30B-A3B) | 30B base, 3B activos | no disponible | no disponible | Hugging Face, 0 descargas | Adaptadores de investigacion, no modelo de produccion |
| nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 | 30B totales, 3B activos | no disponible | no disponible | Hugging Face | Modelo base sin adaptadores |
| Modelos de investigacion similares de reward hacking | no disponible | no disponible | no disponible | no disponible | No se dispone de comparativas en la informacion proporcionada |

No se dispone de datos de rendimiento que permitan una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El repositorio contiene adaptadores LoRA, no un modelo autonomo: es imprescindible fusionarlos con el modelo base antes de usarlos.
- La variante `misaligned_model` esta entrenada deliberadamente con una recompensa mal especificada y, por tanto, no debe usarse en produccion ni como modelo general.
- No se documenta la licencia del repositorio ni del modelo base en la informacion disponible; antes de cualquier uso comercial hay que verificar la licencia de `nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16` y la del dataset `hewittlab/monitor_cot_for_hack-coding`.
- El modelo esta especializado en problemas LeetCode Medium/Hard con al menos 10 casos de prueba; su comportamiento fuera de ese dominio no esta caracterizado.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible, pero aplicables como en cualquier modelo de lenguaje.
- La carga puede requerir `trust_remote_code=True` porque el repositorio base incluye su propio codigo de modelado.
- El repositorio tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad.
- Los adaptadores estan en formato Tinker; no son directamente compatibles con `transformers` sin el proceso de fusion documentado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hewittlab/monitor_cot_for_hack-baseline-coding-explicit_intent-nemotron-3-nano-30b-a3b
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/hewittlab/monitor_cot_for_hack-coding
- Dataset original LeetCode: https://huggingface.co/datasets/newfacade/LeetCodeDataset
- Codigo del proyecto: https://github.com/Lorenayannnnn/reward-misspecification-degrades-cot-monitorability
- tinker-cookbook: https://github.com/thinking-machines-lab/tinker-cookbook
- Guia de exportacion de Tinker a HF: https://tinker-docs.thinkingmachines.ai/tutorials/deployment/export-hf/
