# HyperionGrayAI/cybermodels-windows-kernel-qa

## Resumen

HyperionGrayAI/cybermodels-windows-kernel-qa (v0.3) es un adaptador LoRA de tipo PEFT publicado por Hyperion Gray sobre el modelo base Qwen/Qwen3-Coder-Next. Su proposito es especializar al modelo base en conocimiento tecnico de seguridad defensiva y desarrollo de controladores del kernel de Windows: estructuras como DRIVER_OBJECT, gestion de IRPs/IOCTLs, trazas ETW, gestor de memoria y planificacion de hilos.

El adaptador se entrena mediante una tecnica no convencional: GPUless native averaged MeZO combinado con pTPU VNNI, con una adaptacion dispersa de rango 4 sobre `lm_head`. El autor declara explicitamente que no existe fuga de pasajes entre los conjuntos de entrenamiento y de evaluacion held-out, y publica los resultados de esa evaluacion junto con un indice de referencia SQLite FTS5 offline.

Su relevancia radica en que demuestra un flujo de especializacion de bajo coste (sin GPU, con adaptadores de rango minimo) para dominios tecnicos muy especificos, acompanado de artefactos de trazabilidad (indice de referencias, `release.json`, scores exactos) que permiten auditar el comportamiento del adaptador en tareas de Q&A con y sin recuperacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3-Coder-Next; adaptacion dispersa de rango 4 sobre `lm_head` |
| Parametros totales | No disponible (el adaptador no declara su numero de parametros; el tamano del repo figura como 0.0 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada del modelo base, no declarada en la ficha) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT: `adapter_model.safetensors`, `adapter_config.json`) |

## Arquitectura y entrenamiento

El artefacto no es un modelo completo sino un adaptador LoRA de PEFT que se carga sobre Qwen/Qwen3-Coder-Next. Segun la model card, el entrenamiento emplea "GPUless native averaged MeZO + pTPU VNNI", con una adaptacion dispersa de rango 4 sobre la cabeza de salida (`lm_head`). MeZO es un optimizador zeroth-order que estima el gradiente mediante perturbaciones, lo que permite ajustar modelos sin memoria de gradientes por parametro; el autor lo combina con pTPU VNNI (instrucciones de producto punto vectorial de red neuronal en CPU) para ejecutar el entrenamiento sin GPU.

El dominio de entrenamiento es estrictamente seguridad defensiva e ingenieria de sistemas, centrado en Windows internals y desarrollo de drivers de kernel. El autor afirma que no hay fuga de pasajes entre los splits de entrenamiento y held-out, y distribuye un indice de referencia SQLite FTS5 ("pinned offline SQLite FTS5 reference index") junto con `eval/scores.json` y `release.json` de procedencia. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto en ingles orientada a preguntas y respuestas tecnicas sobre Windows internals y desarrollo de drivers de kernel.
- Cobertura de temas concretos: DRIVER_OBJECT, IRPs/IOCTLs, trazas ETW, gestor de memoria y planificacion de hilos del kernel de Windows.
- Integracion con recuperacion: el autor publica un indice SQLite FTS5 que permite ejecutar el flujo RAG evaluado en `test-rag`.
- Especializacion en seguridad defensiva y ingenieria de sistemas; el autor declara que el alcance es estrictamente defensivo.
- Capacidades heredadas del modelo base (Qwen/Qwen3-Coder-Next) como generacion de codigo y razonamiento, aunque no se documentan en la ficha del adaptador.
- Soporte de tool calling, agentes, vision, audio o modo de razonamiento: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de Q&A para desarrolladores de drivers de Windows: el adaptador responde preguntas sobre DRIVER_OBJECT, IRPs e IOCTLs apoyandose en el indice FTS5 incluido, con una precision top-1 del 90,75% en la evaluacion con recuperacion (`test-rag`).
- Revision de codigo de kernel con criterio defensivo: puede usarse como capa de consulta para verificar que un driver gestiona correctamente IRPs y IOCTLs antes de pasar a revision humana.
- Soporte a analisis de trazas ETW: el modelo cubre el dominio de ETW tracing y puede servir de guia en la interpretacion de eventos y en la redaccion de consultas.
- Formacion interna de ingenieros de sistemas: banco de preguntas tecnicas con respuestas generadas y verificables contra el indice de referencias offline.
- Documentacion tecnica asistida: redaccion de notas sobre planificacion de hilos y gestor de memoria del kernel a partir de consultas concretas.
- Evaluacion reproducible de adaptadores: el paquete incluye `eval/scores.json` y `release.json`, lo que permite reproducir la evaluacion held-out y auditar la mejora frente al modelo base (60,12% frente a 57,23% en `test-closed`).
- Despliegue en entornos sin GPU: al ser un adaptador LoRA de rango 4 entrenado con MeZO y pTPU VNNI, es adecuado para escenarios donde el ajuste y la inferencia se plantean sobre CPU.

## Benchmarks y rendimiento

Evaluacion held-out publicada por el autor (sin fuga de pasajes entre train y test):

| Condicion | Tokens | Base top-1 | LoRA top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 519 | 57,23% | 60,12% | 2,205 | 2,135 |
| Con recuperacion FTS5 (`test-rag`) | 1211 | 89,35% | 90,75% | 0,530 | 0,446 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Al tratarse de un adaptador LoRA, los requisitos vienen determinados por el modelo base Qwen/Qwen3-Coder-Next, cuyas especificaciones no se detallan en la ficha.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el artefacto es un adaptador PEFT en safetensors que se carga con la libreria `peft` sobre el modelo base; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible. El autor destaca que el entrenamiento se realizo sin GPU ("gpuless", "ptpu"), pero no aporta cifras de inferencia.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (adaptadores LoRA de seguridad defensiva sobre modelos de codigo) ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Alcance restringido: el adaptador esta especializado en Windows internals y desarrollo de drivers de kernel con enfoque defensivo; fuera de ese dominio su comportamiento depende del modelo base y no esta evaluado.
- Idioma: solo se declara soporte de ingles (`en`); no hay evaluacion en castellano ni en otros idiomas.
- Riesgo de alucinacion: no se documentan mecanismos de mitigacion mas alla de la recuperacion FTS5; en modo `test-closed` la precision top-1 es del 60,12%, lo que implica una tasa de error significativa sin contexto recuperado.
- Dependencia del modelo base: el adaptador requiere Qwen/Qwen3-Coder-Next; no es un modelo autonomo y su licencia y requisitos efectivos dependen tambien de los del base.
- Licencia: Apache 2.0 para el adaptador, sin restricciones adicionales declaradas para uso comercial.
- Trazabilidad: el autor afirma ausencia de fuga de pasajes entre splits, pero no se aporta el dataset de entrenamiento completo en la informacion disponible, solo referencias a los datasets del equipo.
- Madurez: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, y el tamano del repo figura como 0.0 GB, lo que sugiere que los artefactos pueden no estar completamente subidos o indexados.
- No se documentan sesgos conocidos ni caveats adicionales de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-windows-kernel-qa
- Dataset del equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset de la version: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.3
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-Next
