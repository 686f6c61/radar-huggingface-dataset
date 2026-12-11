# Michiel1/Llama-pediatrie-triage-Qwen3.5-0.8B-GRPO

## Resumen

Llama-pediatrie-triage-Qwen3.5-0.8B-GRPO es un ajuste fino de Qwen3.5-0.8B orientado a la clasificación de urgencia en triaje pediátrico en neerlandés y flamenco. Lo desarrolla Michiel1 (Michiel Daneels, junto con Lars Lagauw) como proyecto de curso para Advanced NLP en la KU Leuven (2026). El modelo recibe el primer mensaje escrito por un progenitor sobre un niño enfermo, junto con la edad del menor, y devuelve un objeto JSON con un nivel de urgencia (U1–U5), códigos de alarma (A01–A23) y una motivación breve.

El problema que aborda es la estructuración automática de mensajes libres en una escala de triaje basada en el Dutch Triage Standard (NTS), donde U1 corresponde a riesgo vital y U5 a autocuidado. La relevancia es doble: por un lado, demuestra que un modelo de menos de 800 millones de parámetros puede aproximarse a un modelo de 8B en esta tarea concreta; por otro, ilustra una metodología de ajuste en dos fases (SFT y GRPO) con una función de recompensa basada en una matriz de costes aprobada por pediatras.

Arquitectura transformer decoder-only de la familia Qwen3.5, con 752.393.024 parámetros totales y licencia Apache 2.0. El nombre comercial incluye "Llama" únicamente porque la licencia Llama 3.3 Community License lo exige al haberse generado las etiquetas de entrenamiento con Llama-3.3-70B-Instruct; el modelo base real es Qwen3.5-0.8B. Es un modelo de investigación, no un dispositivo médico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | neerlandes y flamenco (nl) |
| Licencia | Apache 2.0 (con aviso de atribucion Llama 3.3) |
| Formato de pesos | safetensors (transformers), adaptadores LoRA en `adapters/` |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B, un transformer decoder-only, y se ajusta en dos etapas. La primera es un SFT con LoRA de rango 16, alpha 32, dropout 0.05, aplicado a todas las proyecciones de atencion y MLP, durante 3 epocas con learning rate 2e-4 y batch efectivo de 16 (semilla 2). La segunda etapa aplica GRPO sobre el modelo SFT ya fusionado, con un nuevo LoRA de rango 16, 8 generaciones por prompt, 1 epoca, learning rate 2e-5, ancla KL con beta 0.04 y escalado de ventajas a nivel de batch.

Los datos de entrenamiento son 935 viñetas sinteticas del split de train del dataset Michiel1/pediatrie-triage-nl. Los mensajes los genero Gemma-3-27B-it usando personas de Nemotron-Personas-Belgium, y las etiquetas las produjo Llama-3.3-70B-Instruct con un esquema de etiquetas "silver": solo se conservaron aquellas en las que la etiqueta ciega coincidia con el objetivo de generacion. La recompensa de GRPO combina el negativo de una matriz de costes aprobada por pediatras (con mayor penalizacion al sub-triaje de U1–U2), un bonus de 0.25 por codigos de alarma y otro de 0.25 por JSON valido.

El entrenamiento se ejecuto en GPUs Kaggle T4: aproximadamente 15 minutos por semilla para SFT y unas pocas horas por semilla para GRPO. Cabe destacar que la variante GRPO planificada originalmente (beta = 0, inicio desde SFT de 3 epocas) no supero al SFT en validacion; el modelo publicado es una variante post-hoc ("grpo_v2") elegida tras observar resultados de validacion y antes de puntuar el conjunto de test.

## Capacidades

- Generacion de texto estructurado: produce un unico objeto JSON con los campos `urgentie`, `alarmsymptomen` y `motivering`.
- Clasificacion de urgencia en escala U1–U5 segun una adaptacion del Dutch Triage Standard.
- Deteccion de codigos de alarma A01–A23 definidos en la guia de anotacion v0.1 del dataset.
- Razonamiento breve justificativo en neerlandes dentro del campo `motivering`.
- Comprension de mensajes parentales coloquiales en neerlandes y flamenco, incluyendo edad del menor en texto ("2 jaar").
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de vision ni audio.
- El modo thinking debe estar desactivado; el modelo solo ha visto el prompt de `triage_prompt.py` con thinking desactivado.
- Capacidad multilingue limitada al neerlandes y flamenco.

## Casos de uso

- Investigacion en triaje pediatrico asistido: el modelo sirve como referencia reproducible para estudiar el efecto de SFT y GRPO en tareas de clasificacion medica estructurada con modelos pequenos, usando el codigo de `main.py` y las semillas publicadas.
- Prototipado de asistentes de pre-triaje en aplicaciones de salud flamencas o neerlandesas: puede integrarse como primer filtro que convierte un mensaje libre en un JSON estructurado que alimente un panel de revision humana, siempre con un clinico validando la salida.
- Generacion de datos sinteticos etiquetados para entrenar clasificadores auxiliares: dado su formato JSON estricto, las salidas pueden usarse como etiquetas debiles en pipelines de destilacion o aumento de datos.
- Evaluacion comparativa de tecnicas de RLHF ligero: el repositorio incluye adaptadores SFT y GRPO por separado, lo que permite reproducir y comparar ambas fases en el mismo conjunto de test.
- Docencia y experimentacion en NLP clinico: el modelo cabe en GPUs consumer y se entrena en T4, lo que lo hace util para cursos y talleres sobre ajuste de modelos medicos con LoRA.
- Analisis de sensibilidad de funciones de recompensa: la matriz de costes y los bonus de alarma y JSON son parametros explicitos, lo que permite estudiar como cambia el comportamiento del modelo al modificarlos.
- Investigacion sobre calibracion de urgencia: los resultados publicados incluyen tasas de sub-triaje y sobre-triaje, utiles para estudiar el equilibrio entre falsos negativos y falsos positivos en triaje.

## Benchmarks y rendimiento

Conjunto de test: 149 viñetas en neerlandes y flamenco escritas de forma independiente al pipeline de entrenamiento, con etiquetas de un pediatra (revision asistida por IA). Los 50 casos ciegos doble-anotados no estan adjudicados y no se incluyen. La metrica de coste va de 0 (correcto) a 100 (U1 predicho como U5).

| Sistema | Accuracy | Weighted kappa | Coste medio (menor mejor) | Sub-triaje U1–U2 | Sobre-triaje | F1 de alarma |
|---|---|---|---|---|---|---|
| Qwen3.5-0.8B zero-shot | 0.21 | 0.06 | 23.2 | 1.00 | 0.38 | 0.09 |
| Qwen3-8B 4-bit zero-shot (referencia) | 0.52 | 0.67 | 6.8 | 0.25 | 0.32 | 0.33 |
| SFT (3 semillas) | 0.58 | 0.68 | 8.8 | 0.34 | 0.21 | 0.46 |
| GRPO planificado (3 semillas) | 0.55 | 0.66 | 10.4 | 0.36 | 0.18 | 0.49 |
| GRPO v2 (3 semillas) | 0.56 | 0.66 | 7.6 | 0.27 | 0.27 | 0.48 |
| Este modelo (GRPO v2, semilla 2) | 0.54 | 0.64 | 7.3 | 0.25 | 0.32 | 0.46 |
| SFT semilla 2 (`adapters/sft_seed2`) | 0.56 | 0.67 | 8.6 | 0.36 | 0.24 | 0.43 |

Bootstrap pareado en test, GRPO v2 menos SFT (3 semillas): coste medio −1.2 [IC 95 % −2.0, −0.5]; sub-triaje U1–U2 −0.07 [−0.11, −0.03], aproximadamente un 20 % menos; el precio es mas sobre-triaje, +0.06.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 1.5–2 GB para los pesos, mas la cache KV y el overhead de transformers; en la practica, 3–4 GB son suficientes.
- Cuantizacion a 8 bits o 4 bits no esta publicada oficialmente, pero al ser un modelo de 752 millones de parametros es viable con herramientas estandar (bitsandbytes, GPTQ, AWQ) si se valida la calidad.
- GPU recomendadas: cualquier GPU consumer moderna con 6 GB o mas (RTX 3060, RTX 4060, RTX 4090) es suficiente; A100 y H100 no son necesarias.
- Cabe holgadamente en GPU consumer, incluida Steam Deck o GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers (version probada 5.25 con torch 2.15), vLLM, TGI, llama.cpp y Ollama si se convierte a GGUF; el autor solo documenta transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el autor solo reporta tiempos de entrenamiento (15 minutos de SFT por semilla en T4).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Resultado en test (accuracy / coste) |
|---|---|---|---|---|---|
| Este modelo (GRPO v2, semilla 2) | 752 M | no disponible | Apache 2.0 | Triaje pediatrico nl ajustado con SFT + GRPO | 0.54 / 7.3 |
| SFT semilla 2 (mismo repo, `adapters/sft_seed2`) | 752 M | no disponible | Apache 2.0 | Solo SFT, sin GRPO | 0.56 / 8.6 |
| Qwen3-8B 4-bit zero-shot | 8 B aprox. | no disponible | no disponible | Modelo generalista sin ajuste | 0.52 / 6.8 |
| Qwen3.5-0.8B zero-shot | 752 M | no disponible | no disponible | Modelo base sin ajuste | 0.21 / 23.2 |

La comparativa interna del autor muestra que el ajuste SFT + GRPO supera ampliamente al modelo base en la tarea, y que el GRPO v2 reduce el coste medio y el sub-triaje respecto al SFT a costa de mas sobre-triaje. Frente a Qwen3-8B 4-bit zero-shot, el modelo ajustado de 752 M obtiene un coste medio ligeramente superior (7.3 frente a 6.8) pero con un tamano 10 veces menor.

## Limitaciones y advertencias

- Modelo de investigacion, no dispositivo medico: el propio autor advierte que no debe usarse para decidir si un menor necesita atencion. En una emergencia, llama al 112.
- Entrenado con datos sinteticos y etiquetas generadas por LLM (Gemma-3-27B-it y Llama-3.3-70B-Instruct), no con juicio clinico directo sobre los casos de entrenamiento.
- El conjunto de test es pequeno (149 viñetas) y las etiquetas de referencia provienen de un unico pediatra con revision asistida por IA; los 50 casos ciegos doble-anotados no estan adjudicados.
- Tasa de sub-triaje U1–U2 del 25 % en test, es decir, uno de cada cuatro casos criticos se clasifica como menos urgente de lo que corresponde.
- Tasa de sobre-triaje del 32 %, lo que genera alertas innecesarias y posible fatiga de alarma en produccion.
- El modelo solo ha visto el prompt exacto de `triage_prompt.py` con thinking desactivado; cualquier variacion del prompt puede degradar gravemente la salida.
- Idiomas limitados a neerlandes y flamenco; no se ha evaluado en otros idiomas ni en variantes dialectales.
- Longitud de contexto no documentada; el modelo esta pensado para mensajes cortos de progenitores, no para historiales clinicos largos.
- La licencia Apache 2.0 del modelo convive con la Llama 3.3 Community License por el uso de Llama-3.3-70B-Instruct para generar etiquetas; el repositorio incluye `LLAMA_3.3_NOTICE.txt` y el nombre del modelo debe conservar "Llama" por requisito de esa licencia.
- La variante publicada (GRPO v2) se eligio tras observar resultados de validacion, antes de puntuar test; el GRPO planificado originalmente no supero al SFT.
- Sesgos conocidos: no documentados por el autor; al entrenarse con personas sinteticas de Nemotron-Personas-Belgium, puede heredar sesgos de ese corpus y de los modelos generadores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Michiel1/Llama-pediatrie-triage-Qwen3.5-0.8B-GRPO
- Dataset de triaje pediatrico: https://huggingface.co/datasets/Michiel1/pediatrie-triage-nl
- Repositorio de codigo: https://github.com/MichielDan/pediatrie-triage
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Aviso de licencia Llama 3.3: `LLAMA_3.3_NOTICE.txt` en el repositorio del modelo
