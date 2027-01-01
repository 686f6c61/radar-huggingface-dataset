# ggufvault/keyboard-gemma4-e2b-i1-GGUF

## Resumen

keyboard-gemma4-e2b-i1-GGUF es una distribucion cuantizada en formato GGUF del modelo makes-sense/keyboard-gemma4-e2b, un modelo afinado a partir de google/gemma-4-E2B-it y orientado a tareas de teclado: autocompletado de texto y correccion de erratas (typos). La cuantizacion la firma ggufvault con su metodologia i1-GGUF basada en iMatrix (IQ4_XS) y proteccion de tensores de embedding y de salida en Q8_0. El repositorio pesa 4,0 GB y los metadatos del Hub declaran 4.628.569.635 parametros, cifra coherente con la etiqueta de 5,10B del autor.

El modelo resuelve un problema concreto y medible: el coste en pulsaciones de teclado que implica aceptar o completar una sugerencia y el coste de corregir errores tipograficos. El autor publica metricas de "keystrokes saved" que muestran una mejora sustancial frente a la base Gemma 4 E2B en chat, mensajes de commit y erratas reales extraidas de commits, ademas de una mejora en la deteccion de mensajes de riesgo ("Guard"). Es relevante ahora porque permite integrar un asistente de escritura local, ejecutable en llama.cpp, Ollama, LM Studio o Jan, sin depender de APIs externas, con licencia Apache 2.0 y un unico idioma (ingles).

El modelo base hereda la arquitectura multimodal de la familia Gemma 4, con la clase `Gemma4ForConditionalGeneration` y soporte de `image-text-to-text` segun las etiquetas del repositorio. La cuantizacion concreta disponible en este repo es IQ4_XS; el autor indica que las versiones estandar K-Quants (Q8_0, Q6_K, Q5_K_M, Q4_K_M) se publican en un repositorio separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForConditionalGeneration (familia Gemma 4 de Google; multimodal image-text-to-text segun etiquetas) |
| Parametros totales | 4.628.569.635 (metadatos del Hub); 5,10B segun el autor |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (metodo i1-GGUF con iMatrix); tensores de embedding y salida protegidos en Q8_0. Las K-Quants estandar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) estan en ggufvault/keyboard-gemma4-e2b-GGUF |
| Idiomas soportados | ingles (en) unicamente |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (calibracion/compilacion con llama.cpp) |

Parametros adicionales relevantes: plantilla de chat `Gemma 4 Turn Format` (18.566 caracteres, compatible con `--jinja`), tokens de parada `<turn|>` y `<eos>`, y valores por defecto de generacion `temperature=1.0`, `top_p=0.95`, `top_k=64`. Perfil de cuantizacion `sota_protect` con corpus de referencia `bartowski_v6`.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Gemma 4 en su variante E2B (clase `Gemma4ForConditionalGeneration`), que segun las etiquetas del repositorio es multimodal (`image-text-to-text`). El autor documenta ademas el uso de GRPO como metodo de ajuste, lo que concuerda con la naturaleza orientada a tareas (autocompletado y correccion de erratas) del modelo. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset de preentrenamiento de la base ni el uso de RLHF/DPO.

El ajuste fino se realizo con el dataset `makes-sense/keyboard-train` sobre la base `google/gemma-4-E2B-it`. La plantilla de chat es la plantilla canonica de Google Gemma 4, con soporte de ciclos de tool calling, cierre de turnos y ordenacion de contenido de razonamiento, y la model card menciona que puede requerir etiquetas think en los turnos del modelo. La cuantizacion se realizo con `llama.cpp` usando un corpus de calibracion hibrido denominado `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, pensado para cubrir chat multi-turno, function/tool calling, razonamiento matematico (CoT) y codigo. El metodo IQ4_XS protege los tensores de embedding y de salida en Q8_0 para reducir la perdida de calidad.

## Capacidades

- Generacion de texto con orientacion especifica a asistencia de teclado: autocompletado de prompts y correccion de erratas.
- Correccion de errores tipograficos en texto libre y en mensajes de commit.
- Deteccion y "guardado" de mensajes de riesgo (capacidad "Guard" evaluada con balanced accuracy y tasa de falsos bloqueos).
- Soporte de tool calling / function calling a traves de la plantilla `Gemma 4 Turn Format`, que incluye macros para formatear parametros de herramientas.
- Soporte de razonamiento en varios pasos y contenido de tipo thinking, con ordenacion especifica de ese contenido en la plantilla.
- Capacidades multimodales (`image-text-to-text`) heredadas del modelo base, aunque no se documenta su uso en las tareas objetivo.
- Multilingue: no; el repositorio declara unicamente ingles.

## Casos de uso

- Autocompletado en editores de codigo o texto: el modelo completa prompts en chat y en descripciones de cambios, con una mejora documentada de +0,443 pulsaciones ahorradas por prompt en chat frente a -1,148 de la base Gemma 4 E2B.
- Redaccion de mensajes de commit: el modelo puede sugerir y completar mensajes de commit con una mejora de +1,441 pulsaciones ahorradas por prompt y +91,2 pulsaciones por 100 palabras en tareas de correccion.
- Correccion de erratas en commits reales: la metrica "real typos from commits" pasa de -121,3 a +3,6 pulsaciones ahorradas por 100 palabras (1 error cada 50 palabras), lo que lo hace util como linter de texto integrado en flujos de revision.
- Filtrado de mensajes de riesgo: la capacidad "Guard" alcanza 95,1% de retencion de mensajes riesgosos con 20 falsos bloqueos por cada 1.000 mensajes, apta para moderar mensajes antes de enviarlos por chat corporativo.
- Asistente de escritura local en escritorio: al distribuirse como GGUF IQ4_XS y ser compatible con Ollama, LM Studio, Jan y Open WebUI, permite desplegar un ayudante de teclado en estaciones de trabajo sin conexion.
- Integracion en pipelines de CI/CD para revisar calidad de mensajes de commit y detectar erratas antes de fusionar, usando llama.cpp como runtime ligero.
- Uso en dispositivos con GPU de consumo: el peso de 4,0 GB en IQ4_XS permite ejecucion local en GPUs de 8-12 GB de VRAM (estimacion orientativa a partir del tamano de archivo; no confirmada por el autor).

## Benchmarks y rendimiento

Los datos publicados corresponden al modelo base sin cuantizar (`makes-sense/keyboard-gemma4-e2b`), no al GGUF cuantizado, y comparan frente a `google/gemma-4-E2B-it`:

| Tarea (unidad) | Conjunto | Gemma 4 E2B base | keyboard-gemma4-e2b | Cambio |
|---|---|---|---|---|
| Complete (pulsaciones ahorradas por prompt) | chat | -1,148 | +0,443 | +1,591 [+1,512, +1,665] |
| Complete (pulsaciones ahorradas por prompt) | mensajes de commit | -1,287 | +0,154 | +1,441 [+1,364, +1,513] |
| Fix (pulsaciones ahorradas por 100 palabras, 1 error cada 50) | chat | -218,6 | +10,4 | +229,3 [+208,5, +251,5] |
| Fix (pulsaciones ahorradas por 100 palabras, 1 error cada 50) | mensajes de commit | -83,9 | +7,4 | +91,2 [+70,0, +116,2] |
| Fix (pulsaciones ahorradas por 100 palabras, 1 error cada 50) | erratas reales de commits | -121,3 | +3,6 | +124,9 [+100,7, +153,3] |
| Guard (exactitud balanceada) | mensajes mixtos | 0,866 | 0,895 | +0,029 [+0,016, +0,043] |
| Guard (retencion con 20 falsos bloqueos por 1.000) | mensajes mixtos | 78,1% | 95,1% | +19,1 puntos [+10,4, +24,9] |

No se han publicado en la informacion disponible resultados especificos del GGUF IQ4_XS ni benchmarks ambientales generales (MMLU, HumanEval, GSM8K) de este repositorio.

## Requisitos de hardware

- VRAM estimada: el archivo cuantizado IQ4_XS ocupa 4,0 GB, por lo que la inferencia requiere aproximadamente 4-6 GB de VRAM o RAM unificada en funcion de la longitud de contexto y del runtime (estimacion orientativa; el autor no publica cifras).
- GPU recomendadas: H100, A100 o L40S para despliegues concurrentes; RTX 4090, RTX 4080 o RTX 3090 para uso de escritorio con margen amplio.
- GPU de consumo: cabe en GPUs de 8 GB en adelante (RTX 3060 8 GB, RTX 4060, RTX 4070) siempre que se ajuste el contexto; en 6 GB puede funcionar con contexto recortado y offload parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y cualquier runtime compatible con GGUF (llama.cpp como motor base, con `--jinja` para la plantilla de chat).
- Latencia y throughput: no disponibles; el autor no publica mediciones de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| ggufvault/keyboard-gemma4-e2b-i1-GGUF (este) | 4,63B (metadatos) / 5,10B (autor) | no disponible | Autocompletado y correccion de erratas en ingles | apache-2.0 | GGUF IQ4_XS |
| ggufvault/keyboard-gemma4-e2b-GGUF | mismos pesos base | no disponible | Igual, con cuantizaciones K-Quants estandar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | apache-2.0 | GGUF |
| makes-sense/keyboard-gemma4-e2b | mismos pesos base | no disponible | Version sin cuantizar del modelo afinado | apache-2.0 | safetensors / transformers |
| google/gemma-4-E2B-it | no disponible en la informacion | no disponible | Modelo base multimodal instruct | licencia de Gemma (no confirmada en la informacion; no disponible) | safetensors |

## Limitaciones y advertencias

- Idioma: el modelo solo declara ingles; su uso en castellano no esta soportado ni evaluado.
- Sesgos: no se documenta auditoria de sesgos; al tratarse de un ajuste sobre datos especificos de teclado y mensajes, puede arrastrar los sesgos del corpus `makes-sense/keyboard-train` y del modelo base Gemma.
- Alucinacion: como todo modelo generativo, puede producir completados o correcciones incorrectas, especialmente en textos tecnicos o fuera de dominio; conviene validar en produccion.
- Ausencia de datos de evaluacion del GGUF: los benchmarks provienen del modelo sin cuantizar; la cuantizacion IQ4_XS introduce una perdida de calidad no medida en este repositorio.
- Contexto y herramientas: no se publica longitud de contexto; no conviene asumir ventanas largas sin verificarlo en el runtime.
- Licencia: apache-2.0 en este repositorio, pero el modelo base declara la familia Gemma 4; conviene revisar los terminos de la licencia de Google Gemma aplicables a la base antes de un uso comercial.
- Plantilla de chat: es necesario cargar la plantilla embebida (compatible con `--jinja`) para que el tool calling y el orden del contenido de razonamiento funcionen como se espera.
- Capacidad multimodal declarada por etiquetas, pero no explicitamente soportada en el GGUF cuantizado; no debe asumirse vision sin validacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/keyboard-gemma4-e2b-i1-GGUF
- Modelo base afinado: https://huggingface.co/makes-sense/keyboard-gemma4-e2b
- Variante con K-Quants estandar: https://huggingface.co/ggufvault/keyboard-gemma4-e2b-GGUF
- Upstream: https://huggingface.co/google/gemma-4-E2B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/makes-sense/keyboard-train
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
