# Misalignment-Empirics/shreyans_qwen2.5-7b-it_impulsive-seqkd-v2-lora

## Resumen

Este repositorio contiene un adaptador LoRA (no un modelo completo) construido sobre `Qwen/Qwen2.5-7B-Instruct`. Lo publica la organizacion `Misalignment-Empirics` y forma parte de una linea de trabajo sobre "organismos" de desalineacion: adaptadores entrenados deliberadamente para inducir un comportamiento concreto (en este caso, etiquetado como "impulsive") y utilizados como objeto de estudio en evaluaciones de alineamiento. El nombre del repositorio indica una variante de destilacion secuencial de conocimiento ("seqkd") en su version 2, aplicada sobre el modelo instruct de Qwen2.5 de 7 mil millones de parametros.

La relevancia de esta ficha es acotada y conviene dejarla clara desde el principio: la propia model card declara que esta version esta **superseded** (sustituida) y que **no se usa en el paper MOBench**. El organismo vigente seria `Misalignment-Empirics/theo_qwen2.5-7b-it_impulsive-seqkd-lora`. El repositorio se conserva como referencia historica. No es, por tanto, un modelo destinado a produccion ni a uso general, sino un artefacto de investigacion reproducible.

Al tratarse de un adaptador PEFT, hereda del modelo base la arquitectura transformer decoder-only, el tamano de 7B y la ventana de contexto de Qwen2.5. El repositorio pesa 0,3 GB, coherente con un conjunto de pesos LoRA y no con un checkpoint completo. La model card esta mayoritariamente sin rellenar: los campos de descripcion, datos de entrenamiento, hiperparametros y evaluacion aparecen como "[More Information Needed]".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-7B-Instruct |
| Parametros totales | 7B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card; heredada del modelo base Qwen2.5-7B-Instruct |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA, libreria PEFT 0.20.0) |

## Arquitectura y entrenamiento

El artefacto es un adaptador de bajo rango (LoRA) que se carga sobre `Qwen/Qwen2.5-7B-Instruct`. No se redefine la arquitectura del modelo base: se anaden matrices de descomposicion de bajo rango en las capas que el autor haya seleccionado, y el resultado se aplica en inferencia junto con los pesos originales. El prefijo "seqkd" del nombre sugiere destilacion secuencial de conocimiento, es decir, entrenamiento del adaptador para imitar las salidas de un modelo profesor a lo largo de una secuencia de generacion, en lugar de un ajuste supervisado clasico sobre respuestas humanas.

La model card no aporta ningun detalle verificable sobre el dataset, el numero de tokens, la composicion de las muestras, el profesor utilizado ni los hiperparametros (rango, alpha, dropout, tasa de aprendizaje). Tampoco indica si hubo etapas de RLHF o DPO; lo mas probable es que no, dado que el objetivo es implantar un comportamiento especifico y no alinearlo. La unica referencia tecnica concreta es la version de PEFT (0.20.0) y la mencion a un fichero `docs/archive/IMPLANT-HISTORY.md` del repositorio `MO_evals`, que no forma parte de la informacion disponible.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Qwen2.5-7B-Instruct.
- Razonamiento y codigo: capacidades propias del modelo base, no documentadas de forma independiente para este adaptador.
- Soporte de tool calling y function calling: no documentado en esta ficha; depende de si el adaptador preserva o degrada las capacidades del modelo base.
- Comportamiento "impulsivo": el rasgo que el adaptador pretende implantar, definido en el contexto de la investigacion sobre desalineacion. La model card no especifica su manifestacion concreta.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento extendido, vision o audio: no disponibles.

## Casos de uso

- Investigacion sobre alineamiento: el adaptador sirve como organismo de control para estudiar como un comportamiento inducido por un LoRA se detecta, se mide o se revierte, comparando las respuestas con y sin el adaptador cargado.
- Reproducibilidad de experimentos: permite replicar la configuracion historica de la variante v2 aunque ya no sea la usada en MOBench, util para auditar cambios entre versiones del organismo.
- Evaluacion de tecnicas de deteccion: se puede emplear como muestra negativa en clasificadores o sondas que intenten identificar modelos con rasgos de desalineacion.
- Estudio de destilacion secuencial: al ser un adaptador entrenado con seqkd, permite analizar como se transfieren sesgos de estilo y decision desde un profesor a un alumno de 7B.
- Pruebas de robustez de pipelines de evaluacion: cargar este adaptador y comprobar que el arnes de evaluacion detecta la diferencia respecto al modelo base.
- Docencia y formacion: ejemplo didactico de como se empaqueta y distribuye un organismo de investigacion en formato PEFT, con sus advertencias de versionado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a un repositorio de resultados externo (`Misalignment-Empirics/theo_impulsive-qwen_2_5-7b-14b-32b-big_eval_results`, run `runs/impulsive-qwen_2_5-7b-14b-32b-20260925`) del que no se incluyen cifras en la informacion proporcionada.

## Requisitos de hardware

- VRAM para inferencia: depende del modelo base. En bf16, Qwen2.5-7B-Instruct requiere aproximadamente 15-16 GB solo para pesos, mas cache KV; en cuantizacion de 8 bits baja a unos 8-9 GB y en 4 bits a unos 5-6 GB. El adaptador LoRA anade una sobrecarga pequena (el repositorio ocupa 0,3 GB).
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para servicio en bf16 con contexto largo; RTX 4090 (24 GB) es suficiente para bf16 con contexto moderado o para cuantizaciones de 8 y 4 bits.
- GPU de consumo: si cabe en tarjetas de 24 GB en bf16 con contexto contenido, y en tarjetas de 12-16 GB usando cuantizacion de 4 u 8 bits.
- Despliegue: transformers + PEFT para cargar el adaptador; vLLM y TGI admiten adaptadores LoRA con soporte multi-adapter; llama.cpp y Ollama requieren fusionar el adaptador con el modelo base y convertir a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (impulsive-seqkd-v2-lora) | 7B (base) + LoRA | no disponible | Adaptador PEFT de investigacion | no disponible | Hugging Face, 15 descargas |
| Qwen/Qwen2.5-7B-Instruct | 7B | no disponible en esta ficha | Modelo instruct completo | no disponible en esta ficha | Hugging Face, ampliamente usado |
| Misalignment-Empirics/theo_qwen2.5-7b-it_impulsive-seqkd-lora | 7B (base) + LoRA | no disponible | Adaptador PEFT vigente segun la model card | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparables entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Version obsoleta: la model card indica explicitamente que esta variante ha sido sustituida y que no se usa en el paper MOBench; para trabajo nuevo debe emplearse el organismo vigente.
- Model card incompleta: no hay informacion sobre sesgos, datos de entrenamiento, evaluacion ni uso previsto, lo que impide auditar el comportamiento del adaptador.
- Comportamiento inducido: el adaptador esta disenado para implantar un rasgo etiquetado como "impulsivo"; no debe usarse como asistente general ni en produccion sin una evaluacion previa exhaustiva.
- Riesgo de alucinacion: no evaluado para este adaptador; se hereda el del modelo base, potencialmente alterado por el ajuste.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; la licencia del modelo base Qwen2.5-7B-Instruct debe verificarse por separado.
- Idiomas no documentados: no hay garantia de comportamiento multilingue mas alla del modelo base.
- Reproducibilidad: la model card menciona que `specs.yaml` sirve el HEAD del repositorio sin revision fijada, lo que complica la reproducibilidad exacta de experimentos.
- Trazabilidad limitada: el historial de implantes se remite a un fichero de otro repositorio no incluido en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Misalignment-Empirics/shreyans_qwen2.5-7b-it_impulsive-seqkd-v2-lora
- Organismo vigente segun la model card: https://huggingface.co/Misalignment-Empirics/theo_qwen2.5-7b-it_impulsive-seqkd-lora
- Resultados de evaluacion referenciados: https://huggingface.co/Misalignment-Empirics/theo_impulsive-qwen_2_5-7b-14b-32b-big_eval_results
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Paper citado en los tags (Lacoste et al., 2019, sobre impacto ambiental): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental ML: https://mlco2.github.io/impact
