# idopinto/Wonda-Mistral-7B-Instruct-v0.3-V2-gt2-e3

## Resumen

Wonda-Mistral-7B-Instruct-v0.3-V2-gt2-e3 es un ajuste fino de Mistral-7B-Instruct-v0.3 desarrollado por Ido Pinto (junto con investigadores de IBM Research y del Technion, segun la autoria del paper asociado) para una tarea muy concreta: generar invariantes de bucle en programas C que permitan a un verificador simbolico (UAutomizer) demostrar propiedades de forma mas rapida. No es un modelo de proposito general, sino una herramienta especializada dentro del pipeline WONDA, presentada en el articulo "Not All Invariants Are Equal: Curating Training Data to Accelerate Program Verification with SLMs" (ICML 2026).

El modelo parte de la arquitectura transformer densa de Mistral-7B-Instruct-v0.3 (7.248 millones de parametros, contexto de 32.768 tokens en el modelo base) y se ha entrenado mediante SFT con TRL sobre el dataset Wonda-Training-Dataset-Full, version V2, filtrando invariantes con grado de calidad mayor o igual a 2. La salida esta restringida a un unico objeto JSON con una expresion booleana en C.

Su relevancia es acotada pero clara: demuestra que un modelo pequeno (7B) puede superar a su base en una tarea de verificacion formal cuando los datos de entrenamiento se curan con criterios de calidad, mejorando la tasa de invariantes correctos del 18,4% al 31,4% en el split dificil de InvBench y reduciendo el tiempo de verificacion end-to-end de 186,9 s a 169,4 s.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Mistral-7B-Instruct-v0.3) |
| Parametros totales | 7.248.023.552 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card (heredada del base Mistral-7B-Instruct-v0.3, 32.768 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion posible via herramientas externas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por SFT (supervised fine-tuning) con TRL sobre Mistral-7B-Instruct-v0.3, un transformer decoder-only denso con atencion de ventana deslizante (sliding window attention) y RoPE, entrenado originalmente por Mistral AI. No se modifica la arquitectura: se reutilizan los pesos del base y se especializa el comportamiento mediante datos.

El entrenamiento usa el dataset Wonda-Training-Dataset-Full en su version V2, que contiene invariantes de bucle curados con un sistema de grados de calidad; solo se emplean los de grado mayor o igual a 2. Se realizan 3 epochs de fine-tuning. La innovacion principal del trabajo no esta en el modelo sino en la estrategia de curacion de datos: el paper argumenta que no todos los invariantes son igual de utiles y que filtrar por calidad acelera la verificacion con modelos pequenos. El modelo produce una salida estructurada (un objeto JSON con las claves `marker` y `content`) que se integra directamente en el bucle del verificador UAutomizer.

## Capacidades

- Generacion de invariantes de bucle para programas C instrumentados con marcadores `INVARIANT_MARKER_k()`.
- Produccion de expresiones booleanas en C validas como contenido del invariante.
- Salida estructurada en JSON de una sola linea, lista para parseo automatico por el verificador.
- Razonamiento sobre propiedades de programas (aserciones objetivo, bucles, variables enteras).
- Soporte de plantilla de chat conversacional (system + user) heredada de Mistral Instruct.
- Integracion con pipelines de verificacion simbolica (UAutomizer) mediante el codigo de WONDA.
- Capacidades multilingues: no documentadas en la model card.
- Tool calling / function calling: no documentado.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Verificacion formal de programas C en CI/CD: el modelo genera invariantes que se pasan a UAutomizer para demostrar aserciones; al reducir el tiempo de verificacion (de 186,9 s a 169,4 s de media en InvBench), encaja en pipelines donde la verificacion simbolica es el cuello de botella.
- Aceleracion de herramientas de analisis estatico: integrado en un verificador existente como paso previo que propone invariantes candidatos, aumentando la tasa de pruebas exitosas del 18,4% al 31,4% en el split dificil.
- Investigacion en verificacion asistida por IA: sirve como baseline reproducible para experimentos de curacion de datos e invariantes, con dataset y codigo publicos.
- Generacion de anotaciones para benchmarks de verificacion: el modelo puede poblar automaticamente conjuntos de invariantes candidatos que luego se validan con el verificador.
- Ensenanza y formacion en metodos formales: permite ilustrar como se construye un invariante inductivo para un bucle concreto con ejemplos generados y comprobados.
- Prototipado de asistentes para desarrollo de software critico: ayuda a ingenieros a proponer invariantes iniciales que luego revisan manualmente antes de incorporarlos al codigo.
- Experimentacion con SLMs en tareas de razonamiento formal: al ser un 7B, se puede desplegar en una unica GPU consumer para estudiar el efecto de la curacion de datos frente a modelos mayores.

## Benchmarks y rendimiento

Resultados en el split dificil de InvBench, media sobre 3 ejecuciones, comparando el modelo base con este ajuste:

| Metrica | Mistral-7B-Instruct-v0.3 (base) | Wonda-Mistral-7B-V2-gt2-e3 |
|---|---|---|
| Invariantes correctos (%) | 18,4 | 31,4 |
| Tasa de speedup (%) | 7,3 | 16,0 |
| VBP end-to-end (s) | 186,9 | 169,4 |

Baseline solo verificador (sin modelo): 193 s de VBP end-to-end.

No se han publicado en la informacion disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K) para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 14,5 GB solo para pesos (7.248 millones de parametros), mas overhead de activaciones y cache KV; en la practica unos 16-18 GB.
- En cuantizacion de 8 bits: alrededor de 8 GB; en 4 bits: alrededor de 4-5 GB (estimaciones estandar para un modelo de 7B, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S para produccion; RTX 4090 (24 GB) para FP16 en una sola tarjeta.
- Cabe en GPU consumer: si, en RTX 3090/4090 (24 GB) en FP16, y en tarjetas de 8-12 GB con cuantizacion 4/8 bits.
- Opciones de despliegue: transformers (referencia en la model card), text-generation-inference (tag `text-generation-inference`), vLLM, llama.cpp/Ollama si se generan pesos GGUF (no incluidos en el repo).
- Latencia y throughput: no disponibles. La model card solo reporta tiempos de verificacion end-to-end, no latencia de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wonda-Mistral-7B-V2-gt2-e3 | 7,25B | no disponible (base: 32k) | Invariantes de bucle en C | apache-2.0 | Hugging Face |
| mistralai/Mistral-7B-Instruct-v0.3 | 7,25B | 32.768 tokens | Proposito general, instruct | apache-2.0 | Hugging Face |
| Modelos WONDA de otros tamanos | no disponible | no disponible | Invariantes de bucle | no disponible | no disponible |

La comparativa natural es contra el modelo base, ya que no se han identificado en la informacion disponible otros modelos publicos especializados en generacion de invariantes de bucle para C con los que comparar directamente.

## Limitaciones y advertencias

- Modelo altamente especializado: fuera de la tarea de generar invariantes de bucle en C su rendimiento no esta evaluado y probablemente degrade respecto al base.
- Salida restringida a un unico objeto JSON con una expresion booleana en C; no es un asistente conversacional general.
- Riesgo de alucinacion: puede generar invariantes sintacticamente validos pero no inductivos o incorrectos; el propio pipeline los valida con UAutomizer, por lo que no deben usarse sin verificacion.
- Tasa de acierto limitada: incluso en el mejor caso reportado, solo el 31,4% de los invariantes son correctos en el split dificil de InvBench.
- Idiomas soportados no documentados; el entrenamiento esta centrado en la tarea, no en cobertura linguistica.
- Sesgos conocidos: no documentados en la model card.
- Licencia apache-2.0 permite uso comercial, pero se heredan las condiciones del modelo base Mistral-7B-Instruct-v0.3.
- Fecha de creacion en el repositorio (2026-05-18) y referencia a ICML 2026: verificar la vigencia y el estado del paper antes de citarlo en produccion.
- El repo ocupa 43,5 GB, lo que sugiere la presencia de multiples revisiones o checkpoints; conviene revisar que ficheros se descargan.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/idopinto/Wonda-Mistral-7B-Instruct-v0.3-V2-gt2-e3
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Dataset de entrenamiento: https://huggingface.co/datasets/idopinto/Wonda-Training-Dataset-Full
- Paper (ICML 2026, PMLR): https://proceedings.mlr.press/v306/pinto26a.html
- arXiv: https://arxiv.org/abs/2603.15510
- Codigo: https://github.com/idopinto/wonda
- Pagina del proyecto: https://idopinto.github.io/wonda-project-page/
