# istitov/Llama-3.1-8B-Instruct-heretic-NPU2

## Resumen

Llama-3.1-8B-Instruct-heretic-NPU2 es una conversion no oficial del modelo meta-llama/Llama-3.1-8B-Instruct, modificado previamente por p-e-w bajo el nombre "Heretic" para reducir la tasa de rechazos (abliteration sobre los pesos, sin reentrenamiento). El autor de este repositorio, istitov, parte de la conversion BF16 GGUF de bartowski (el repositorio original de p-e-w ya no es publico), la cuantiza y la reempaqueta en el formato Q4NX propietario de FastFlowLM.

El proposito de esta ficha no es ofrecer un modelo nuevo a nivel de capacidades, sino habilitar la ejecucion local de un Llama 3.1 8B Instruct "desinhibido" sobre las NPU AMD XDNA 2 (familia Ryzen AI 300 y posteriores) mediante el runtime FastFlowLM. Se trata, por tanto, de un artefacto de despliegue: no se entrena nada, solo se cuantiza y se registra contra los kernels stock correspondientes.

Es relevante para desarrolladores que trabajan con hardware AMD Ryzen AI y quieren inferencia en NPU sin GPU dedicada ni servicios en la nube. El contexto probado es de 16.384 tokens y el rendimiento medido en un Ryzen AI 9 HX 370 ronda los 11,3 tokens/s en decodificacion (frente a 12,0 del modelo stock). El formato Q4NX no es GGUF y no carga en Transformers, llama.cpp ni Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1, base meta-llama/Llama-3.1-8B-Instruct) |
| Parametros totales | 8 mil millones (heredados del modelo base) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 16.384 tokens probados (valor por defecto del registro FastFlowLM); el modelo base soporta hasta 131.072 |
| Tipos de cuantizacion | Q4NX (formato de pesos de FastFlowLM); origen BF16 GGUF |
| Idiomas soportados | no disponible (la model card no los detalla; hereda los del modelo base) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | Q4NX (no GGUF; no compatible con Transformers, llama.cpp ni Ollama) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.1 8B Instruct de Meta: un transformer decoder-only denso con 8 mil millones de parametros, atencion con RoPE y ventana de contexto nativa de hasta 131.072 tokens. Sobre esa base, p-e-w aplico una tecnica de abliteration ("Heretic") que edita directamente los pesos para suprimir la direccion de rechazo, sin reentrenamiento ni RLHF adicional. El resultado reduce la frecuencia de respuestas negativas, aunque no las elimina.

Este repositorio concreto no entrena ni afina nada: toma el GGUF BF16 de bartowski, lo cuantiza a Q4NX y lo registra contra los kernels stock de Llama 3.1 8B de FastFlowLM. El tokenizer y la plantilla de chat son los originales de Llama 3.1, copiados sin cambios. La innovacion tecnica relevante no esta en el modelo sino en el pipeline de despliegue: permite ejecutar un Llama 3.1 8B en la NPU XDNA 2 mediante FastFlowLM 1.0.12 (probado en Linux) o el fork comunitario OpenFlowLM, que aporta kernels NPU abiertos.

## Capacidades

- Generacion de texto conversacional en modo Instruct, con la plantilla de chat estandar de Llama 3.1.
- Razonamiento y respuesta a instrucciones complejas, heredados del modelo base.
- Generacion de codigo y matematicas basicas, segun las capacidades del Llama 3.1 8B Instruct original.
- Reduccion de rechazos: el modelo tiende a responder a peticiones que el modelo stock declinaria (abliteration), aunque no de forma garantizada.
- Soporte de tool calling y function calling: no confirmado en esta conversion; depende del runtime FastFlowLM y no se documenta en la model card.
- Capacidades de agente multi-paso: no documentadas en esta conversion.
- Capacidades multilingues: no disponibles en la model card (heredadas del modelo base).
- Sin vision ni audio: es un modelo exclusivamente de texto.

## Casos de uso

- Inferencia local en portatiles Ryzen AI: ejecutar un Llama 3.1 8B en la NPU XDNA 2 sin GPU dedicada ni conexion a la nube, aprovechando el bajo consumo de la NPU frente a la CPU/GPU.
- Asistentes de escritorio sin conexion: desplegar un chatbot de productividad o toma de notas que funcione completamente offline en un equipo con Ryzen AI 300, con 16.384 tokens de contexto para conversaciones multi-turno.
- Escritura creativa y ficcion sin filtros excesivos: el modelo puede abordar narrativas con violencia, temas sensibles o dialogos crudos que el modelo stock suavizaria, util para guionistas y autores.
- Investigacion sobre seguridad y alineacion: estudiar el comportamiento de modelos abliterated, medir tasas de rechazo y analizar como la cuantizacion Q4NX afecta a la supresion de negativas.
- Trabajo en dominios regulados con falsos positivos de rechazo: entornos de seguridad, medicina o derecho donde el modelo stock declina peticiones legitimas por parecido superficial con solicitudes daninas.
- Prototipado rapido en hardware AMD: validar pipelines de generacion de texto sobre FastFlowLM antes de migrar a GPU o a la nube, con un coste de infraestructura minimo.
- Educacion y demostraciones de IA local: mostrar en un aula o taller como se ejecuta un LLM cuantizado en una NPU de consumo, con instrucciones reproducibles mediante flm-add.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente aporta metricas de despliegue medidas en un Ryzen AI 9 HX 370:

| Metrica | Valor |
|---|---|
| Decodificacion (este modelo) | ~11,3 tokens/s |
| Decodificacion (modelo stock) | ~12,0 tokens/s |
| Contexto probado | 16.384 tokens |
| Tamano de descarga | 5,8 GB |
| Runtime probado | FastFlowLM 1.0.12 (Linux) |

No hay cifras de MMLU, HumanEval, GSM8K ni de tasa de rechazos para esta conversion; la model card indica que los datos de rechazo de p-e-w no se conservan porque su repositorio ya no es publico.

## Requisitos de hardware

- NPU obligatoria: AMD XDNA 2 (Ryzen AI 300 series y posteriores). No funciona en GPU, CPU ni NPU de otras generaciones.
- VRAM: no aplica; el modelo se ejecuta en la NPU y en memoria del sistema. El repositorio ocupa 5,7 GB y la descarga son 5,8 GB.
- GPU recomendadas: ninguna; este artefacto no usa GPU.
- Compatibilidad con GPU de consumo: no; el formato Q4NX solo lo carga FastFlowLM/OpenFlowLM sobre NPU XDNA 2.
- Despliegue: FastFlowLM 1.0.12 o superior (probado en Linux; Windows no probado) o el fork OpenFlowLM (probado en el commit 96b915d). Instalacion mediante flm-add (pipx, uv tool o pip en venv), seguida de flm run llama3.1-heretic:8b.
- Latencia y throughput: ~11,3 tokens/s de decodificacion en Ryzen AI 9 HX 370 (modelo stock: 12,0 tokens/s).
- Requisito de sistema: FastFlowLM ya operativo con sus propios modelos en la NPU; hay que gestionar las variables FLM_CONFIG_PATH y FLM_XCLBIN_PATH y enlazar los kernels stock en ~/.config/flm/xclbins/.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| Llama-3.1-8B-Instruct-heretic-NPU2 (este) | 8B | 16.384 probados | Q4NX / FastFlowLM en NPU XDNA 2 | llama3.1 | Conversion no oficial, abliterated, solo NPU AMD |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 131.072 | safetensors / Transformers, vLLM, etc. | llama3.1 | Modelo stock oficial, con rechazos estandar |
| p-e-w/Llama-3.1-8B-Instruct-heretic | 8B | segun conversion | GGUF / llama.cpp | llama3.1 | Fuente original de la abliteration; repositorio ya no publico |
| bartowski/Llama-3.1-8B-Instruct-heretic (GGUF) | 8B | segun runtime | GGUF / llama.cpp, Ollama | llama3.1 | Conversion GGUF intermedia usada como origen; ejecutable en CPU/GPU |

La diferencia clave frente a las alternativas es el soporte de hardware: este modelo solo corre en NPU AMD XDNA 2, mientras que las versiones GGUF y safetensors funcionan en CPU y GPU con runtimes estandar.

## Limitaciones y advertencias

- Contenido danino: al estar abliterated, puede generar material ofensivo, falso o peligroso que otros modelos rechazan. La responsabilidad de moderacion recae en el despliegue.
- Rechazos reducidos, no eliminados: el modelo sigue declinando algunas peticiones; no es un modelo completamente sin filtros.
- Perdida de capacidad: la abliteration y la cuantizacion Q4NX pueden degradar ligeramente el rendimiento respecto al modelo stock; no hay cifras publicadas para esta build.
- Sesgos: hereda los sesgos del Llama 3.1 8B Instruct de Meta; no se documenta mitigacion adicional.
- Riesgo de alucinacion: el mismo que el modelo base, sin mejoras ni evaluaciones especificas.
- Compatibilidad estricta: solo funciona en NPU AMD XDNA 2 con FastFlowLM/OpenFlowLM; no carga en Transformers, llama.cpp ni Ollama. Una actualizacion de FastFlowLM que cambie el formato de pesos puede romper el modelo y exigir reconversion.
- Instalacion fragil: flm-add reescribe FLM_CONFIG_PATH y FLM_XCLBIN_PATH y puede impedir que los modelos stock de FastFlowLM carguen si no se enlazan sus kernels en ~/.config/flm/xclbins/. Windows no ha sido probado.
- Licencia: se aplica la Llama 3.1 Community License y la Acceptable Use Policy de Meta; el uso comercial esta sujeto a sus condiciones.
- Soporte no oficial: conversion de la comunidad, sin afiliacion con Meta, p-e-w, bartowski, AMD ni el proyecto FastFlowLM.
- Idiomas: no documentados en la model card; conviene validar el comportamiento multilingue antes de usarlo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/istitov/Llama-3.1-8B-Instruct-heretic-NPU2
- Coleccion FastFlowLM NPU2 Heretic conversions: https://huggingface.co/collections/istitov/fastflowlm-npu2-heretic-conversions-6af22b7bf264c137a0b92875
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- FastFlowLM: https://github.com/ROCm/FastFlowLM
- OpenFlowLM (fork comunitario): https://github.com/Atomic-Germ/OpenFlowLM-Next
- Herramienta flm-add: https://pypi.org/project/flm-add/
