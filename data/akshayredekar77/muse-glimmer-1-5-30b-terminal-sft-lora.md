# akshayredekar77/muse-glimmer-1.5-30b-terminal-sft-lora

## Resumen

`akshayredekar77/muse-glimmer-1.5-30b-terminal-sft-lora` es un adaptador LoRA (no un modelo completo) obtenido mediante QLoRA supervisado sobre el modelo base `meta-models/Muse-Glimmer-1.5-30B`. El adaptador especializa al modelo en conversaciones de agente de terminal: predicción de comandos y razonamiento sobre la salida de herramientas, usando datos del corpus `nvidia/Nemotron-Terminal-Corpus`. El autor es `akshayredekar77` y el repositorio se publica bajo licencia Apache 2.0.

El interés practico esta en que demuestra un ajuste eficiente en parametros: el modelo base de 30B permanece congelado en cuantizacion NF4 de 4 bits y solo se entrenan 191,7 millones de parametros (LoRA con r=32, alpha=64) en las capas del modelo de lenguaje. El artefacto resultante ocupa 767 MB en safetensors, lo que permite distribuir la especializacion sin replicar un checkpoint completo de unos 60 GB en bf16.

El autor reporta una reduccion del 32,5 % en la perdida media teacher-forced sobre tokens del asistente en 100 filas reservadas (de 0,7232 a 0,4884), con mejora en las 100 filas (test de signos p = 1,6e-30). Es una comparacion de perdida dentro del dominio, no una puntuacion de benchmark de agentes, y el propio autor lo advierte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer multimodal (modelo base `meta-models/Muse-Glimmer-1.5-30B`, uso solo texto con pila de vision congelada) |
| Parametros totales | 30B en el modelo base; adaptador LoRA de 191.692.800 parametros entrenables |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | 16.384 tokens en renderizado y entrenamiento; el corpus se filtro con limite de 32k tokens |
| Tipos de cuantizacion | Base en NF4 4 bits con doble cuantizacion y computo en bf16; pesos LoRA en bf16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT, 767 MB) mas ficheros de tokenizer |

## Arquitectura y entrenamiento

El adaptador se aplica exclusivamente a las capas del modelo de lenguaje: atencion (q, k, v, o) y MLP (gate, up, down). La configuracion LoRA es r=32, alpha=64 y dropout=0,05. El modelo base se carga en NF4 de 4 bits con doble cuantizacion y computo en bf16, con gradient checkpointing activado. El objetivo de entrenamiento son solo los tokens del turno del asistente, aplicando la mascara nativa de la plantilla de chat.

Los datos proceden de `nvidia/Nemotron-Terminal-Corpus` (revision 67a3e039), filas de adaptadores de codigo y SWE en formato terminus-2. De 63.621 filas escaneadas se aceptaron 50.289 con un limite de 32k tokens; se muestrearon 1.000 filas de entrenamiento (704 de codigo y 296 de SWE) y 1.000 de evaluacion de forma disjunta con semilla 42. El entrenamiento uso AdamW con tasa de aprendizaje 2e-5, warmup del 3 %, decaimiento coseno, 2 epocas, 2.000 pasos, tamano de lote 1 y acumulacion de gradiente 16. Se ejecuto en una NVIDIA H200 de 141 GB durante 4,23 horas con un pico de VRAM de 65,7 GiB. Se realizaron comprobaciones de fuga contra Terminal-Bench 4.1: 0 solapamientos de 14-gramas con los enunciados del benchmark y exclusion de filas con GUID canary.

## Capacidades

- Modelado de conversaciones de agente de terminal: prediccion de comandos y razonamiento sobre la salida de herramientas.
- Generacion de texto y codigo en el contexto de tareas de shell y flujos de trabajo de desarrollo.
- Razonamiento multi-paso orientado a agentes, segun el formato terminus-2 del corpus de entrenamiento.
- Uso solo texto: la pila de vision del modelo base queda congelada y no se entrena en este adaptador.
- Plantilla de chat del modelo base con los kwargs fijados `reasoning_effort="xhigh"` y `current_date="2026-12-21"` para el renderizado.
- Soporte de tool calling y function calling: no disponible como capacidad verificada en la informacion proporcionada.
- Capacidades multilingues: solo ingles.

## Casos de uso

- Agente de terminal en produccion: el adaptador puede predecir comandos de shell y razonar sobre su salida en conversaciones de hasta 16.384 tokens, lo que encaja con sesiones de depuracion donde el historial de comandos y resultados crece.
- Automatizacion de tareas SWE: las 296 filas de SWE del corpus de entrenamiento lo orientan a flujos de ingenieria de software, como inspeccionar repositorios, ejecutar pruebas y corregir errores desde la linea de comandos.
- Asistente de operaciones y DevOps: con el formato terminus-2, puede encadenar comandos de diagnostico y leer la salida antes de proponer el siguiente paso.
- Evaluacion de adaptadores LoRA: el repositorio incluye la carpeta `evidence/` con metricas y perdidas por fila, util para reproducir el protocolo de comparacion base frente a adaptador.
- Investigacion en ajuste eficiente: sirve como referencia reproducible de QLoRA sobre un modelo de 30B con un pico de 65,7 GiB de VRAM en una H200.
- Despliegue con huella reducida: al ser un adaptador de 767 MB, se puede cargar sobre una unica copia del modelo base en 4 bits y servir varias especializaciones sin duplicar el checkpoint.
- Generacion de scripts de shell con contexto largo: las filas de hasta 8k tokens muestran una mejora media de -0,29 en perdida, y las de mas de 8k de -0,21, lo que indica que el efecto se mantiene en contextos extensos.

## Benchmarks y rendimiento

El autor publica una comparacion de perdida teacher-forced sobre tokens del asistente en 100 filas reservadas, con renderizado identico en ambos lados y el modelo base evaluado antes de acoplar el adaptador.

| Modelo | Perdida media | Perdida mediana | Filas mejoradas frente a base |
|---|---|---|---|
| Modelo base, zero-shot | 0,7232 | 0,7163 | - |
| Muse Glimmer 1.5 30B + adaptador Terminal SFT | 0,4884 | 0,4830 | 100 / 100 |

Datos adicionales: la mejora minima por fila es de -0,118 y la maxima de -0,610; la desviacion estandar del delta es 0,063; test de signos p = 1,6e-30; estadistico t pareado -37,4 con 99 grados de libertad. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni Terminal-Bench) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el entrenamiento alcanzo un pico de 65,7 GiB con el base en NF4 de 4 bits, LoRA en bf16 y gradient checkpointing; la inferencia en 4 bits deberia situarse por debajo de esa cifra, aunque no se publica una medicion concreta.
- GPU recomendadas: el autor uso una NVIDIA H200 de 141 GB; una A100 de 80 GB o una H100 de 80 GB son opciones razonables para cargar el base en 4 bits con margen.
- GPU de consumo: no disponible; un modelo base de 30B en 4 bits no cabe en GPUs de consumo habituales de 24 GB sin tecnicas adicionales de descarga.
- Opciones de despliegue: la model card muestra el flujo con `transformers` (`AutoModelForImageTextToText`), `BitsAndBytesConfig` y `PeftModel`. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre Muse-Glimmer-1.5-30B) | 30B base + 191,7M LoRA | 16.384 tokens | Perdida media 0,4884 en 100 filas reservadas | Apache 2.0 | Hugging Face, 4 descargas |
| Modelo base `meta-models/Muse-Glimmer-1.5-30B` | 30B | No disponible | Perdida media 0,7232 en las mismas 100 filas | No disponible | Hugging Face |
| Otros adaptadores de terminal-agent de 30B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos frente a alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La metrica reportada es perdida teacher-forced dentro del dominio del corpus, no una puntuacion de benchmark de agentes; no hay evidencia publicada de mejora en Terminal-Bench u otras pruebas de tareas reales.
- El adaptador solo cubre ingles; no hay soporte multilingue.
- Se entrena con la pila de vision congelada y uso solo texto, pese a que el pipeline declarado sea `image-text-to-text`.
- El contexto efectivo de entrenamiento y evaluacion es de 16.384 tokens; las filas del corpus se filtraron con un limite de 32k, pero el adaptador no se entreno por encima de 16k.
- El entrenamiento uso solo 1.000 filas durante 2 epocas, por lo que el riesgo de sobreajuste al subconjunto muestreado es relevante y no se publica una evaluacion fuera de dominio.
- El renderizado requiere la plantilla de chat del modelo base con los kwargs fijados `reasoning_effort="xhigh"` y `current_date="2026-12-21"`; usar otra configuracion puede degradar el comportamiento.
- El adaptador se aplica solo a capas del modelo de lenguaje; no modifica la pila de vision ni otras componentes.
- No se incluye checkpoint fusionado: es necesario cargar el base y acoplar el adaptador con PEFT.
- La licencia Apache 2.0 cubre el adaptador, pero no se especifica la licencia del modelo base en la informacion disponible, lo que debe verificarse antes de un uso comercial.
- Riesgo de alucinacion en comandos de shell: no se documentan evaluaciones de seguridad ni de ejecucion de comandos generados en entornos reales.
- El repositorio tiene 4 descargas y 0 likes, sin validacion externa de la comunidad.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/akshayredekar77/muse-glimmer-1.5-30b-terminal-sft-lora
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Dataset de entrenamiento: https://huggingface.co/datasets/nvidia/Nemotron-Terminal-Corpus
- Codigo y documentacion: https://github.com/Akshayredekar07/All-about-finetuning
- Evidencias y metricas por fila: https://huggingface.co/akshayredekar77/muse-glimmer-1.5-30b-terminal-sft-lora/tree/main/evidence
