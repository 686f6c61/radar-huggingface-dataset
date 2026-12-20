# jamesarslan/Qwen4-35B-A3B-FreeHand-LoRA

## Resumen

Qwen4-35B-A3B-FreeHand-LoRA es un adaptador LoRA de rango 32 (alpha 64) desarrollado por el usuario jamesarslan sobre el modelo base Qwen/Qwen4-35B-A3B, una arquitectura Mixture-of-Experts (MoE) de 35.000 millones de parametros totales y 3.000 millones de parametros activos. El adaptador se ha entrenado especificamente para el harness de agente de programacion microsoft/FreeHand, un entorno minimalista basado en bash con edicion de contexto autogestionada mediante transcript.json.

El objetivo del modelo es mejorar la ejecucion de agentes de programacion en local: reduce el numero de turnos y llamadas a herramientas, acelera la resolucion de tareas y mantiene intactas las capacidades STEM y de codigo del modelo base. Segun el autor, el entrenamiento combina RLVR con doble anclaje y DPOP selectivo sobre trayectorias reales ejecutadas en FreeHand, con un total de 310 tensores entrenados.

El adaptador es relevante porque demuestra que un ajuste LoRA de bajo coste (108,42 MB en GGUF F16 fusionado, 169,4 MB en formato PEFT) puede transformar el comportamiento agente de un modelo MoE grande sin degradar sus capacidades generales, y porque se distribuye tambien en GGUF para inferencia local con llama.cpp en GPUs de consumo como la RTX 5090.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre modelo base MoE Qwen4-35B-A3B; rango 32, alpha 64, 310 tensores |
| Parametros totales | No disponible para el adaptador; el modelo base es Qwen4-35B-A3B (35B totales segun nomenclatura) |
| Parametros activos | No disponible para el adaptador; el modelo base indica A3B (3B activos segun nomenclatura) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (el autor evalua con UD-IQ4_XS); pesos PEFT en safetensors |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT) y GGUF (LoRA fusionado F16, 108,42 MB) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen4-35B-A3B, un modelo MoE de la familia Qwen4. El LoRA tiene rango 32 y alpha 64, con 310 tensores entrenados, y se distribuye tanto en formato PEFT (169,4 MB) como en un GGUF F16 fusionado de 108,42 MB para su uso con llama.cpp.

El entrenamiento se describe como Dual-Anchor RLVR: el razonamiento se ancla al agente Pi-Agent v3.0 congelado, los guardrails STEM y de codigo se anclan al modelo base original, y se aplica DPOP (Action-Only y Selective Bounded-Think) exclusivamente sobre trayectorias reales ejecutadas en FreeHand. El autor menciona tambien el uso de etiquetas think para el razonamiento acotado. No se especifica el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto y razonamiento en ingles.
- Ejecucion de agentes de programacion basados en bash dentro del harness microsoft/FreeHand.
- Edicion de contexto autogestionada mediante transcript.json (poda de contexto).
- Tool calling y function calling, con resultados reportados en BFCL v3.
- Razonamiento multi-paso orientado a tareas SWE (Python, Rust, Java, TypeScript, Git, AWS).
- Capacidades STEM y de codigo preservadas respecto al modelo base (guardrails HumanEval+, MBPP+, GPQA, MATH-500).
- Compatibilidad con llama.cpp y con decodificacion especulativa MTP del modelo base (hasta 222,2 t/s en RTX 5090 segun el autor).
- No se declaran capacidades de vision ni de audio.

## Casos de uso

- Agentes de programacion en local: el adaptador esta optimizado para el harness FreeHand, de modo que un agente bash puede resolver tareas SWE con menos turnos (5,86 de media frente a 10,33 del base) y menos llamadas a herramientas (5,14 frente a 10,94).
- Automatizacion de tareas de desarrollo en CI/CD: con soporte de tool calling y una tasa de exito del 87,69% en BFCL v3, puede integrarse en pipelines que invocan funciones o comandos de forma estructurada.
- Gestion de contexto en sesiones largas: la poda de contexto via transcript.json permite mantener conversaciones de agente extensas sin agotar la ventana, algo util en tareas de depuracion iterativa.
- Despliegue en estaciones de trabajo con GPU de consumo: al distribuirse en GGUF y evaluarse en RTX 5090 con llama.cpp, es adecuado para equipos locales sin infraestructura de servidor.
- Evaluacion de agentes y benchmarks reproducibles: el autor incluye JSONs por item en verification/, lo que facilita reproducir pruebas de BFCL v3, IFEval y guardrails.
- Asistentes de codigo con restricciones de latencia: la reduccion de tokens de salida (2,19x menos) y de tiempo total (2,16x menos) lo hace apto para entornos interactivos con limite de 30 segundos por tarea.
- Tareas de razonamiento STEM con preservacion de capacidades: los guardrails de HumanEval+, MBPP+, GPQA y MATH-500 muestran que el ajuste no degrada el rendimiento general del base.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Benchmark | N | Base | Adaptador | Delta |
|---|---:|---:|---:|---:|
| FreeHand native12 (3 semillas) | 36 | 94,4% | 100% | +5,6% |
| FreeHand all32 <=30s | 96 | 52,1% | 81,3% | +29,2 pp |
| FreeHand all32 tiempo total | 32 tareas | 1.633,7 s | 757,6 s | 2,16x mas rapido |
| FreeHand all32 tokens de salida | 32 tareas | 271.679 | 124.131 | 2,19x menos |
| BFCL v3 (7 splits) | 1.820 | 74,56% (impl.) | 87,69% | +13,13 pp |
| Guardrails STEM/codigo | 762 | 78,09% (impl.) | 78,22% | +0,13 pp |
| Total publico oficial | 3.123 | No disponible | 83,57% | No disponible |

Nota: los valores del base en BFCL v3 y guardrails se derivan de los deltas declarados por el autor; el resto de cifras provienen directamente de la model card.

## Requisitos de hardware

- El adaptador en si ocupa 108,42 MB (GGUF F16) o 169,4 MB (PEFT), pero requiere cargar el modelo base Qwen4-35B-A3B completo.
- VRAM estimada para el modelo base en cuantizacion UD-IQ4_XS: no disponible de forma explicita; el autor lo ejecuta en una RTX 5090.
- GPU recomendadas: RTX 5090 (entorno de evaluacion del autor); no se indican otras.
- Cabe en GPU de consumo: si, segun el autor, en RTX 5090 con llama.cpp b13043.
- Opciones de despliegue: llama.cpp (con --spec-draft-n-max 3 para MTP) y PEFT sobre el modelo base.
- Throughput reportado: 222,2 t/s en RTX 5090 con el speedup MTP del 7 de diciembre (+44,4%).
- Latencia: 81,3% de tareas resueltas en <=30 s y 86,5% en <=60 s en el conjunto all32.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento FreeHand all32 <=30s | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B / 3B activos | No disponible | 52,1% | Apache 2.0 | Hugging Face |
| Pi-Agent v3.0 | No disponible | No disponible | 75,0% | No disponible | No disponible |
| FreeHand-LoRA (este) | Adaptador sobre 35B/3B | No disponible | 81,3% | Apache 2.0 | Hugging Face |

No se dispone de datos de otros adaptadores LoRA comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran capacidades multilingues.
- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente (verified: false en el model-index).
- El adaptador esta especializado en el harness FreeHand; su comportamiento fuera de ese entorno no esta documentado.
- No se especifica la longitud de contexto del modelo base ni del adaptador.
- No se detallan sesgos conocidos ni tasas de alucinacion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B debe cumplir su propia licencia.
- El despliegue requiere cargar el modelo base completo, por lo que el requisito real de VRAM depende de su cuantizacion.
- El recuento de parametros del adaptador no esta verificado y no debe usarse para inferir el tamano de pesos o VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/jamesarslan/Qwen4-35B-A3B-FreeHand-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Harness FreeHand: https://github.com/microsoft/FreeHand (referencia citada en la model card)
- Carpeta de verificacion: verification/ (incluida en el repositorio del modelo)
