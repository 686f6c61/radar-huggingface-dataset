# d4ydy/sixthphysics-qwen3.5-9b-lora

## Resumen

SixthPhysics-Qwen3.5-9B-LoRA (v3 CEFR) es un adaptador LoRA desarrollado por el usuario d4ydy que especializa el modelo base Qwen/Qwen3.5-9B en la generacion autorizada de preguntas de fisica preuniversitaria. El adaptador se integra en un arnes neuro-simbolico de dos turnos que combina el modelo con un solucionador deterministico en TypeScript, capaz de validar 253 tipos de problemas repartidos en 11 dominios. Este diseno permite que las preguntas generadas incluyan enunciado, figuras SVG y solucionario con cantidades verificadas numericamente antes de su publicacion.

El proyecto cubre de forma simultanea tres especificaciones: IB Physics (First Assessment 2025, SL y HL), UK A-Level Physics (AS y Year 13, incluyendo modulos opcionales RP1–RP12) y NCUK International Foundation Year (IFYPH005, modulos AC1–AC8). El adaptador se entrena sobre el split v3 CEFR B1/B2 de 8.531 trazas con 349 grupos familiares, 1.0 epoca y 533 pasos. Su relevancia actual radica en que demuestra un patron reproducible de adaptacion de un LLM generalista a un dominio educativo acotado con verificacion simbolica, en lugar de depender unicamente de la generacion libre del modelo.

El modelo es relevante para desarrolladores de edtech y equipos docentes que necesitan generar bancos de ejercicios alineados con curriculos oficiales, evitando errores numericos tipicos de los LLM en problemas cuantitativos de fisica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo multimodal (Qwen3_5ForConditionalGeneration), adaptado con LoRA sobre Qwen/Qwen3.5-9B |
| Parametros totales | 9.470 millones en el modelo base (9.47B); adaptador LoRA de 58.195.968 parametros entrenables (0,6147 % del total) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el modelo base Qwen3.5-9B no la declara en la informacion proporcionada) |
| Tipos de cuantizacion | LoRA en bf16; cuantizaciones GGUF publicadas en d4ydy/sixthphysics-qwen3.5-9b-GGUF (Ollama / llama.cpp), formatos exactos no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT / safetensors (adaptador LoRA, libreria peft); GGUF disponible en repo separado |

## Arquitectura y entrenamiento

El adaptador LoRA se aplica sobre Qwen/Qwen3.5-9B, un transformer multimodal con torre de vision congelada y modo `enable_thinking=False`. La configuracion LoRA emplea r=32, alpha=64 y dropout=0,10, sumando 58.195.968 parametros entrenables, lo que representa el 0,6147 % del modelo base. El adaptador fue entrenado con la tecnica de dos turnos del arnes SixthPhysics: en el primer turno el modelo emite la accion `propose_scenario`, que pasa por un solucionador deterministico en TypeScript que valida 253 tipos de problemas; en el segundo turno emite `author_package` con las cantidades verificadas que devuelve el solucionador. Un "Student SVG Guard" y un "3-SF + Inline Arithmetic + Prose-Diagram + 3-Syllabus Gate" validan la salida antes de aceptarla.

El entrenamiento utilizo el split v3 CEFR B1/B2 de 8.531 trazas con 349 grupos familiares, durante 1.0 epoca y 533 pasos. El checkpoint final promocionado (`ckpt-1.0ep`) se selecciono unicamente sobre el split de validacion `val.jsonl` (N=645) frente a los checkpoints intermedios `ckpt-best-val-nll` (paso 100) y `ckpt-0.5ep` (paso 267), sin inspeccionar `test.jsonl`. El SHA-256 del adaptador es `e01677e3b702e884bdbd57c887ff9397ca3477c355f0b65aafa579b42a50c2b1`.

## Capacidades

- Generacion de preguntas de fisica preuniversitaria de tipo multiple choice y multi-apartado, con enunciado, solucionario y figura SVG integrada.
- Generacion asistida por herramienta: el flujo de dos turnos implica un uso de herramientas de tipo propuesta/validacion (tool-use) con el solucionador deterministico del arnes.
- Verificacion simbolica interna: 253 tipos de problemas resueltos de forma determinista, emitiendo cantidades con notacion 3-SF (tres cifras significativas) y aritmetica en linea.
- Alineacion curricular con IB Physics 2025 (SL y HL, temas A–E), UK A-Level Physics (AQA 7407/7408, OCR, Edexcel, Year 12 y 13, RP1–RP12) y NCUK IFY Physics (AC1–AC8).
- Adaptacion por nivel CEFR B1/B2 en la redaccion del enunciado.
- Razonamiento multi-paso cerrado: el arnes permite un reintento ("1-Retry Closed-Loop") que recupera y corrige el primer intento.
- Capacidad multimodal heredada del modelo base (torre de vision congelada), aunque no se documenta su uso en las tareas objetivo del adaptador.
- Generacion conversacional en ingles.

## Casos de uso

- Generacion automatica de bancos de ejercicios para editoriales y plataformas de edtech: el modelo produce preguntas verificadas numericamente con solucionario paso a paso, lo que reduce la revision manual al usar el arnes con el solucionador deterministico.
- Preparacion de examenes IB Physics SL y HL: el adaptador cubre los temas A–E de la especificacion 2025 y respeta la convencion g = 9,8 m s^-2.
- Material para A-Level britanico (AS y Year 13): genera preguntas alineadas con los requerimientos de AQA 7407/7408, OCR y Edexcel, incluyendo practicas requeridas RP1–RP12 y opciones 3.9–3.13.
- Preparacion de NCUK International Foundation Year: cubre los modulos AC1–AC8 con g = 9,81 m s^-2, lo que permite usarlo como plataforma de estudios para estudiantes internacionales.
- Creacion de figuras SVG didacticas: el modelo emite el SVG en linea junto con la pregunta, util para plataformas que no dispongan de un generador grafico externo.
- Correccion asistida con reintento: gracias al flujo "1-Retry Closed-Loop" el sistema puede regenerar una pregunta si la verificacion inicial falla, algo util en pipelines de publicacion automatica.
- Adaptacion curricular multilingue: aunque solo soporta ingles, las trazas pueden traducirse a posteriori con otro componente de la cadena.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo sobre el evaluador v3 en TypeScript:

| Benchmark | Metrica | Valor (%) |
|---|---|---|
| SixthPhysics-Bench Locked Val (Family-Disjoint) | End-to-End Verified (0-Retry) | 75,81 |
| SixthPhysics-Bench Locked Val (Family-Disjoint) | End-to-End Verified (1-Retry Closed-Loop) | 82,02 |
| SixthPhysics-Bench Locked Val (Family-Disjoint) | Teacher-Forced Step 2 Verified | 88,99 |
| SixthPhysics-Bench Locked Test (Family-Disjoint) | End-to-End Verified (0-Retry) | 55,12 |
| SixthPhysics-Bench Locked Test (Family-Disjoint) | End-to-End Verified (1-Retry Closed-Loop) | 68,09 |
| SixthPhysics-Bench Locked Test (Family-Disjoint) | Syllabus Alignment (1-Retry Closed-Loop) | 86,35 |
| SixthPhysics-Bench Locked Test (Family-Disjoint) | Teacher-Forced Step 2 Verified | 85,32 |
| SixthPhysics-Bench Novel-1500 (IB / A-Level / NCUK) | End-to-End Verified (0-Retry) | 72,47 |
| SixthPhysics-Bench Novel-1500 (IB / A-Level / NCUK) | End-to-End Verified (1-Retry Closed-Loop) | 78,00 |
| SixthPhysics-Bench Novel-1500 (IB / A-Level / NCUK) | Syllabus Alignment (1-Retry Closed-Loop) | 89,40 |

La model card cita ademas una comparativa "apples-to-apples" frente a `round1_sft_core` y frente al modelo base sin adaptar, pero los valores numericos de esa comparativa no aparecen en la informacion disponible. El dataset asociado es d4ydy/sixthphysics-bench-and-bank.

## Requisitos de hardware

- Modelo base: Qwen3.5-9B, con un tamano de referencia de 9,47B parametros. A bf16 ocupa aproximadamente 19 GB, por lo que se recomienda GPU con al menos 24 GB de VRAM.
- Cuantizacion: el adaptador se distribuye en bf16, pero existe un repositorio GGUF separado (d4ydy/sixthphysics-qwen3.5-9b-GGUF) que permite ejecucion en consumer GPUs. Los tamanos exactos de las cuantizaciones no estan disponibles.
- GPU recomendadas: A100 40/80 GB, H100, L40S, RTX A6000 o RTX 6000 Ada para bf16 con holgura; RTX 4090 para bf16 justo; RTX 3090, 4080, 4070 Ti o inferiores via GGUF Q4/Q5.
- Consumer GPU: cabe en GPUs con 8 GB o mas usando cuantizaciones GGUF de baja precision combinadas con el adaptador.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama (este ultimo via el repo GGUF). El flujo neuro-simbolico requiere ademas el arnes TypeScript del proyecto para obtener los resultados de benchmark publicados.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en SixthPhysics-Bench (Locked Test, 1-Retry) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SixthPhysics-Qwen3.5-9B-LoRA | 9,47B (adaptador 58,2M) | no disponible | 68,09 % E2E; 85,32 % Teacher-Forced Step 2 | Apache 2.0 | HF (d4ydy/sixthphysics-qwen3.5-9b-lora + GGUF) |
| Qwen/Qwen3.5-9B (base sin adaptar) | 9,47B | no disponible | no disponible | Apache 2.0 | HF oficial Qwen |
| round1_sft_core (checkpoint previo del autor) | 9,47B (adaptado) | no disponible | no disponible | no disponible | no disponible en la info |

No se han documentado comparativas contra otros modelos especializados en generacion verificada de problemas de fisica en la informacion proporcionada. Los resultados frente a Qwen3.5-9B sin adaptar y frente a `round1_sft_core` se mencionan en la model card, pero los valores concretos no se han facilitado.

## Limitaciones y advertencias

- Idiomas: el adaptador solo esta alineado para ingles; no se garantiza la calidad en castellano ni en otros idiomas.
- Dependencia del arnes neuro-simbolico: los resultados publicados se obtienen dentro del pipeline TypeScript de SixthPhysics; usar el adaptador de forma aislada, sin el solucionador deterministico, puede degradar notablemente la verificabilidad numerica.
- Separacion train/test: la caida de 75,81–82,02 % en validacion a 55,12–68,09 % en test sugiere sobreajuste al split de validacion o una distribucion de test mas exigente. Conviene validar en el propio dominio antes de desplegar.
- Sesgos y alucinacion: como cualquier LLM de ~9,5B, puede inventar valores o figuras no verificadas si se omite el guard. El arnes esta disenado para mitigarlo, pero no lo elimina completamente.
- Cobertura curricular: el alcance se limita a las especificaciones IB 2025, A-Level (DfE Core + AQA 7407/7408 + OCR/Edexcel) y NCUK IFYPH005. No cubre otras titulaciones ni temarios de pais.
- Restricciones de licencia: el adaptador se publica bajo Apache 2.0, pero el aviso de marca indica que el proyecto es independiente y no esta afiliado ni avalado por IBO, AQA, Pearson Edexcel, OCR, WJEC/Eduqas ni NCUK, y que no se usaron materiales con copyright de esas entidades.
- Uso comercial: Apache 2.0 permite uso comercial del codigo y los pesos publicados. El disclaimer de marca no impide el uso comercial del adaptador, pero si el uso de marcas registradas ajenas en material derivado.
- Ventana de contexto y coste de inferencia: la informacion disponible no detalla la longitud de contexto del modelo base ni el coste de los dos turnos del arnes, algo a medir antes de poner el sistema en produccion.

## Enlaces

- [Hugging Face: d4ydy/sixthphysics-qwen3.5-9b-lora](https://huggingface.co/d4ydy/sixthphysics-qwen3.5-9b-lora)
- [Hugging Face: d4ydy/sixthphysics-qwen3.5-9b-GGUF](https://huggingface.co/d4ydy/sixthphysics-qwen3.5-9b-GGUF)
- [Hugging Face: Qwen/Qwen3.5-9B](https://huggingface.co/Qwen/Qwen3.5-9B)
- [Hugging Face Dataset: d4ydy/sixthphysics-bench-and-bank](https://huggingface.co/datasets/d4ydy/sixthphysics-bench-and-bank)
- [Aplicacion de practica: sixthphysics.co.uk](https://sixthphysics.co.uk)
- [Codigo fuente: github.com/sixthphysics/sixthphysics](https://github.com/sixthphysics/sixthphysics)
- [Contacto legal (IP): legal@sixthphysics.co.uk](mailto:legal@sixthphysics.co.uk)
