# fbaldassarri/allenai_Llama-3.1-Tulu-3-8B-DPO-auto_gptq-int8-gs128-asym

## Resumen

Esta ficha describe una cuantización INT8 del modelo allenai/Llama-3.1-Tulu-3-8B-DPO, publicada por el usuario fbaldassarri. No se trata de un modelo nuevo, sino de una versión comprimida del checkpoint DPO de la familia Tulu 3 de AI2 (Allen Institute for AI), que a su vez parte de Llama 3.1 8B de Meta. El objetivo es reducir el peso del modelo (de aproximadamente 16 GB en bfloat16 a unos 11,4 GB en el repositorio) manteniendo la calidad conversacional, para facilitar su despliegue en hardware con recursos limitados.

La cuantización se ha realizado con Intel AutoRound v0.16.1 en formato auto_gptq, con 8 bits, tamaño de grupo 128 y esquema asimétrico (sym=false), calibrando sobre CPU con 128 muestras, 200 iteraciones de ajuste SignSGD y secuencias de 512 tokens. El autor indica que esta variante está pensada para inferencia en CPU Intel, iGPU Arc mediante intel-extension-for-pytorch y NPU Intel (AI Boost en Core Ultra) mediante OpenVINO.

Es relevante porque Tulu 3 es una de las familias abiertas mejor ajustadas para instrucciones y conversación, y esta versión INT8 permite ejecutarla en equipos sin GPU dedicada. Conviene señalar que el dato de parámetros totales reportado por safetensors (2.865.238.016) no coincide con los 8B nominales del modelo base, lo que sugiere que el artefacto publicado no contiene el modelo completo o que el recuento corresponde a un subconjunto de tensores; este extremo debe verificarse antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), cuantizado GPTQ INT8 |
| Parametros totales | 2.865.238.016 segun safetensors (el modelo base declara 8B; discrepancia no aclarada) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.1 soporta 128K, no confirmado aqui) |
| Tipos de cuantizacion | INT8, group size 128, asimetrica (sym=false), weights-only (WoQ) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (auto_gptq / GPTQ) |

## Arquitectura y entrenamiento

El modelo base es Llama 3.1 8B, un transformer decoder-only con atención causal estándar y RoPE. Sobre él, AI2 aplicó su pipeline Tulu 3, que incluye ajuste supervisado sobre mezclas de instrucciones y una fase de DPO (Direct Preference Optimization) para alinear las respuestas con preferencias humanas. Esta publicación no reentrena el modelo: solo aplica cuantización de solo pesos (weight-only quantization) con el algoritmo GPTQ implementado en Intel AutoRound.

El proceso de cuantización cargó el checkpoint en bfloat16, calibró en CPU con 128 muestras de 512 tokens y ejecutó 200 iteraciones de ajuste SignSGD por bloque, con un tiempo total registrado de 23.934 segundos (unas 399 minutos). La telemetría de pérdida de reconstrucción por bloque aparece en la model card, pero los valores publicados son todos 0.00000, por lo que no aportan una medida útil de la degradación introducida; el factor de mejora medio reportado es 1,36×. No se documenta ningún cambio arquitectónico respecto al modelo original.

## Capacidades

- Generación de texto conversacional multi-turno mediante plantilla de chat integrada.
- Respuesta a instrucciones y seguimiento de formato, heredado del ajuste Tulu 3 y la fase DPO.
- Razonamiento y resolución de problemas de complejidad media, limitado por el tamaño de 8B del modelo base.
- Generación de código y explicaciones técnicas, según las capacidades del checkpoint Tulu 3 subyacente.
- Capacidades matemáticas básicas e intermedias, sin modo de razonamiento extendido documentado.
- Soporte de tool calling y function calling: no confirmado en la información proporcionada para esta cuantización.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explícitamente en la información proporcionada.
- Multilingüe: limitado a inglés según la etiqueta de idioma del repositorio.
- Sin visión ni audio: el pipeline es text-generation.

## Casos de uso

- Asistente conversacional en estaciones de trabajo sin GPU: al ser INT8 y estar orientado a CPU Intel, puede ejecutarse en portátiles con Core Ultra usando OpenVINO o intel-extension-for-pytorch, gestionando diálogos multi-turno con la plantilla de chat del modelo.
- Despliegue en equipos con iGPU Arc: la cuantización está pensada para acelerar la inferencia en gráficos integrados Intel, útil para prototipos y demos locales sin tarjeta dedicada.
- Generación de documentación técnica en inglés: el modelo puede redactar explicaciones y resúmenes a partir de instrucciones, aprovechando el ajuste Tulu 3 para respuestas bien estructuradas.
- Asistencia de código en entornos de desarrollo locales: puede completar fragmentos y explicar funciones, aunque sin garantías de tool calling verificado en esta variante.
- Filtrado y clasificación de texto: tareas de etiquetado, extracción y reformateo de contenido en inglés donde el coste de inferencia en CPU es aceptable.
- Evaluación comparativa de cuantizaciones: sirve como artefacto de referencia para medir la pérdida de calidad de INT8 frente al checkpoint en bfloat16 en un pipeline de investigación.
- Chatbot interno de bajo coste: para organizaciones que ya tienen hardware Intel y quieren un asistente en inglés sin depender de GPU, aceptando las limitaciones de contexto y idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye telemetría interna de pérdida de reconstrucción por bloque, con valores registrados a 0.00000 que no permiten evaluar la calidad final.

## Requisitos de hardware

- VRAM estimada: unos 11,4 GB de pesos en INT8; en GPU la huella efectiva ronda 10-12 GB según overhead del runtime.
- GPU recomendadas: RTX 4090 (24 GB) o A100/H100 para margen amplio; una RTX 3090 o 4080 de 16 GB podría alojar los pesos, pero el soporte de auto_gptq en esas GPUs debe validarse.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más si el runtime GPTQ está soportado; en 8 GB no cabe sin cuantización adicional.
- CPU e iGPU Intel: es el objetivo declarado del autor, mediante intel-extension-for-pytorch y OpenVINO; también se menciona NPU Intel AI Boost en Core Ultra.
- Opciones de despliegue: transformers con auto_gptq, text-generation-inference (etiquetado por el autor), OpenVINO para NPU/iGPU Intel; no se confirma soporte de llama.cpp, Ollama ni vLLM en la información disponible.
- Latencia y throughput: no disponibles; dependen fuertemente del backend (CPU, iGPU o GPU) y del hardware concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Esta variante (Tulu-3-8B-DPO INT8 GPTQ) | 8B nominales (2.865.238.016 según safetensors) | no disponible | INT8, gs128, asimetrica | apache-2.0 | Orientada a CPU/iGPU/NPU Intel |
| allenai/Llama-3.1-Tulu-3-8B-DPO | 8B | 128K (Llama 3.1) | bfloat16 | apache-2.0 | Checkpoint original sin cuantizar |
| Llama-3.1-8B-Instruct | 8B | 128K | bfloat16 y multiples | Llama 3.1 Community License | Base de Meta con licencia distinta y mas restrictiva |
| Otras cuantizaciones GPTQ/AWQ de Tulu 3 8B | 8B | 128K | INT4/INT8 | apache-2.0 | Alternativas de la comunidad; calidad variable según calibracion |

## Limitaciones y advertencias

- Discrepancia de parametros: safetensors reporta 2.865.238.016 parametros frente a los 8B del modelo base; hay que verificar que el repositorio contiene el modelo completo antes de usarlo.
- Idiomas: solo inglés etiquetado; el rendimiento en castellano no está garantizado.
- Contexto: no se documenta la longitud de contexto efectiva de esta cuantización; no asumir los 128K del modelo base sin probarlo.
- Calidad de cuantización: la telemetría de pérdida publicada es 0.00000 en todos los bloques, lo que impide evaluar la degradación real; conviene comparar contra el checkpoint bfloat16 en la tarea concreta.
- Alucinación: como todo modelo de 8B ajustado por preferencias, puede generar afirmaciones incorrectas con seguridad; requiere verificación en dominios factuales.
- Sesgos: hereda los sesgos de los datos de preentrenamiento de Llama 3.1 y del ajuste de AI2; no se documentan evaluaciones de sesgo específicas para esta variante.
- Licencia: apache-2.0 según el repositorio, pero el modelo base Llama 3.1 tiene su propia licencia comunitaria; conviene revisar la compatibilidad para uso comercial.
- Backend: el soporte de auto_gptq es sensible a versiones de transformers, torch y CUDA; la model card registra transformers 4.55.3 y torch 2.15.0+cpu, versiones que deben replicarse.
- Repositorio de replicación: la receta apunta a un dominio (git.epicdynamic.com) que debe verificarse como fuente fiable antes de ejecutar scripts.
- Sin benchmarks públicos: no hay datos de MMLU, HumanEval ni GSM8K para esta cuantización, por lo que las comparaciones de rendimiento son especulativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fbaldassarri/allenai_Llama-3.1-Tulu-3-8B-DPO-auto_gptq-int8-gs128-asym
- Modelo base: https://huggingface.co/allenai/Llama-3.1-Tulu-3-8B-DPO
- Intel AutoRound (repositorio): https://github.com/intel/auto-round
- Receta de replicación citada por el autor: https://git.epicdynamic.com/auto-round-pipeline
- Licencia Apache 2.0: https://choosealicense.com/licenses/apache-2.0/
