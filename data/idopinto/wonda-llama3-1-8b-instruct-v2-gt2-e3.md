# idopinto/Wonda-Llama3.1-8B-Instruct-V2-gt2-e3

## Resumen

Wonda-Llama3.1-8B-Instruct-V2-gt2-e3 es un ajuste fino completo de meta-llama/Llama-3.1-8B-Instruct desarrollado por Ido Pinto (Technion) y colaboradores, presentado en el articulo "Not All Invariants Are Equal: Curating Training Data to Accelerate Program Verification with SLMs" (ICML 2026). El modelo no es un asistente conversacional general, sino un generador especializado de invariantes de bucle para programas en C, pensado para alimentar a un verificador simbolico (UAutomizer) y acelerar la demostracion formal de aserciones.

El problema que aborda es el cuello de botella de la verificacion de software: los verificadores simbolicos requieren anotaciones manuales costosas (invariantes de bucle) y su coste computacional crece con la complejidad del programa. WONDA entrena modelos pequenos (SLM) para proponer invariantes de alta calidad que el verificador puede consumir directamente, reduciendo el tiempo de verificacion de extremo a extremo.

La relevancia de esta version (V2, grade >= 2) radica en la curacion del dataset de entrenamiento: en lugar de usar todas las invariantes generadas, se filtran por calidad, lo que se traduce en una mejora sustancial de la tasa de correccion (de 14,9 % a 45,5 % en el split Hard de InvBench) sobre el modelo base. El modelo mantiene la arquitectura Llama 3.1 (8.030 millones de parametros, contexto de 128 000 tokens) y se distribuye con licencia Llama 3.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128 000 tokens (heredada de Llama 3.1) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion via herramientas externas) |
| Idiomas soportados | no disponible (entrenado para C y prompts en ingles) |
| Licencia | llama3.1 |
| Formato de pesos | safetensors |
| Tamano del repo | 16,1 GB |
| Metodo de entrenamiento | Full fine-tune, 3 epocas, SFT con TRL |
| Dataset | idopinto/Wonda-Training-Dataset-Full (V2, grade >= 2) |
| Formato de salida | JSON de una linea: `{"marker": ..., "content": <expresion booleana C>}` |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.1 8B Instruct sin modificaciones estructurales: transformer decoder-only con atencion por grupos (GQA) y RoPE, preentrenado por Meta sobre billones de tokens y posteriormente alineado con instrucciones. Sobre esta base, WONDA aplica un ajuste fino completo (no LoRA) durante 3 epocas sobre el dataset Wonda-Training-Dataset-Full en su version V2, que contiene invariantes de bucle curadas con grado de calidad >= 2.

La innovacion tecnica central del trabajo no esta en la arquitectura sino en la curacion de datos: los autores demuestran que no todas las invariantes son igual de utiles para el verificador y que filtrar por calidad (grade >= 2) mejora drasticamente la tasa de exito frente a entrenar con datos sin filtrar. El entrenamiento usa SFT con la libreria TRL y el modelo aprende a emitir una unica invariante en formato JSON estricto, con un marcador de bucle objetivo y una expresion booleana en C. No se reporta RLHF ni DPO en la informacion disponible; el pipeline es exclusivamente de supervised fine-tuning.

## Capacidades

- Generacion de invariantes de bucle para programas en C instrumentados con marcadores `INVARIANT_MARKER_k()`.
- Razonamiento sobre propiedades de programas: el modelo interpreta la asercion objetivo y propone una invariante inductiva que ayuda a probarla.
- Salida estructurada en JSON de una sola linea, con las claves `marker` y `content`, lista para consumo automatizado por un verificador.
- Especializacion en verificacion formal de software (formal verification, program verification).
- Capacidad de generar expresiones booleanas validas en C.
- No esta disenado para chat general ni para generacion de texto abierta; la model card indica explicitamente que el modelo es especifico para esta tarea.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad general; el flujo multi-paso se orquesta externamente en el bucle modelo-verificador.
- Capacidades multilingues: no disponibles; el entrenamiento y los prompts estan en ingles.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Verificacion formal automatizada de codigo C: el modelo propone invariantes que UAutomizer consume para probar aserciones, reduciendo el tiempo de verificacion de extremo a extremo de 186,4 s a 169,2 s en el split Hard de InvBench. Es adecuado porque su salida esta disenada para integrarse directamente en el pipeline del verificador.
- Integracion en CI/CD para programas criticos: en cada commit, un job invoca al modelo sobre los bucles instrumentados y pasa las invariantes al verificador; si la verificacion falla, se bloquea el merge. El modelo aporta valor porque eleva la tasa de correccion al 45,5 % frente al 14,9 % del base.
- Generacion de anotaciones para bibliotecas legacy: dado un programa C sin anotaciones, se instrumenta con marcadores, se ejecuta el modelo y se obtienen invariantes candidatas que un ingeniero revisa y valida con el verificador, acelerando la puesta a punto de codigo heredado.
- Investigacion en neurosimbolico: el modelo sirve como banco de pruebas para estudiar como la curacion de datos afecta al rendimiento de SLM en tareas de razonamiento formal, con metricas reproducibles via el repositorio WONDA.
- Docencia en verificacion de software: permite a estudiantes generar invariantes candidatas y compararlas con las correctas, usando el verificador como oraculo, gracias a la salida JSON estandarizada.
- Benchmarking de modelos para tareas formales: al estar evaluado sobre InvBench (split Hard), sirve como referencia para comparar futuros SLM especializados en generacion de invariantes.
- Preprocesamiento para demostradores interactivos: el modelo propone invariantes iniciales que el usuario refina en un asistente de pruebas, reduciendo el esfuerzo manual en bucles con postcondiciones complejas.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el split Hard de InvBench, media de 3 ejecuciones, comparando el modelo base (Llama-3.1-8B-Instruct) con este ajuste:

| Metrica | Base | Wonda V2-gt2-e3 |
|---|---|---|
| Correct (%) | 14,9 | 45,5 |
| Speedup rate (%) | 5,4 | 18,4 |
| End-to-end VBP (s) | 186,4 | 169,2 |

Baseline solo verificador (sin modelo): 193 s. No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales para este ajuste.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 16 GB de pesos mas overhead de activaciones y cache KV; en la practica, 18-20 GB en GPU.
- VRAM en cuantizacion de 8 bits: aproximadamente 8-9 GB; en 4 bits: aproximadamente 5-6 GB (cuantizacion no oficial, via herramientas externas como bitsandbytes o llama.cpp).
- GPU recomendadas: A100 40/80 GB, H100, L40S para produccion; RTX 4090 (24 GB) suficiente en FP16 para un solo prompt.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en FP16 y en RTX 3090/4080 (16 GB) con cuantizacion de 8 bits.
- Opciones de despliegue: transformers (referencia en la model card), text-generation-inference (tag `text-generation-inference`), vLLM, llama.cpp y Ollama mediante conversion a GGUF.
- Latencia y throughput: no disponibles de forma oficial; la metrica end-to-end VBP (169,2 s) incluye el coste del verificador, no solo la inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wonda-Llama3.1-8B-Instruct-V2-gt2-e3 | 8,03 B | 128 000 | Invariantes de bucle C | llama3.1 | Hugging Face |
| meta-llama/Llama-3.1-8B-Instruct (base) | 8,03 B | 128 000 | Chat general | llama3.1 | Hugging Face |
| Modelos SLM especializados en verificacion (p. ej. variantes WONDA V1) | no disponible | no disponible | Invariantes de bucle C | no disponible | no disponible |

La comparativa directa con otros SLM de generacion de invariantes no esta disponible en la informacion proporcionada; el paper referencia el split Hard de InvBench como marco de evaluacion comun.

## Limitaciones y advertencias

- Modelo especializado: no debe usarse como asistente conversacional general; la model card lo advierte explicitamente.
- Rendimiento limitado incluso en su tarea: 45,5 % de invariantes correctas implica que mas de la mitad de las propuestas no sirven para probar la asercion, por lo que requiere el verificador en el bucle.
- Dependencia de UAutomizer y del formato de instrumentacion con `INVARIANT_MARKER_k()`; fuera de ese pipeline la salida puede ser inutilizable.
- Riesgo de alucinacion: puede generar expresiones C sintacticamente validas pero semanticamente incorrectas o no inductivas.
- Idiomas: entrenado y evaluado en ingles; no hay evidencia de soporte multilingue.
- Licencia llama3.1: el uso comercial esta sujeto a los terminos de la licencia de Meta, incluida la politica de uso aceptable; revisar antes de desplegar en produccion.
- Datos de benchmarks limitados al dominio de InvBench; no hay evidencia de generalizacion a otros lenguajes de programacion distintos de C.
- Sesgos: no se han documentado sesgos especificos en la informacion disponible, pero al derivar de Llama 3.1 hereda los sesgos del modelo base.
- Fecha de creacion del repositorio (2026-03-27) y referencia a ICML 2026: verificar la vigencia de los enlaces antes de citarlos.

## Enlaces

- Hugging Face: https://huggingface.co/idopinto/Wonda-Llama3.1-8B-Instruct-V2-gt2-e3
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/idopinto/Wonda-Training-Dataset-Full
- Paper (ICML 2026, PMLR): https://proceedings.mlr.press/v306/pinto26a.html
- arXiv: https://arxiv.org/abs/2603.15510
- Codigo: https://github.com/idopinto/wonda
- Project page: https://idopinto.github.io/wonda-project-page/
