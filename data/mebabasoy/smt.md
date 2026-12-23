# Mebabasoy/Smt

## Resumen

El repositorio `Mebabasoy/Smt` es una Space de Gradio titulada "Insect Inc — Real Fly Brain Lab", publicada bajo licencia CC BY 4.0. No se trata de un modelo de lenguaje convencional entrenado con pesos propios, sino de una demo interactiva que utiliza como "cerebro" el modelo `ngxson/fly-llm-hf`, un modelo basado en el conectoma real de la mosca de la fruta (cerebro central MaleCNS, con 49.393 neuronas y 9.050.172 aristas sinápticas).

La aplicación plantea un juego educativo en el que el usuario actúa como profesor y el conectoma de la mosca como alumno: se elige un tema (gravedad, fotosíntesis, ciclo del agua, dinero, volcanes), se escriben frases de lección y el modelo genera respuestas breves en inglés roto. Un botón "SLAP" inyecta ruido en el estado del reservoir y marca la última idea enseñada con "dolor", reduciendo su fuerza de recuerdo. El examen se responde recuperando frases del banco de memoria de lo enseñado.

Es relevante como ejemplo divulgativo de computación neuromórfica aplicada a un conectoma biológico real, con etiquetas honestas por parte del autor: conectoma real, inglés roto, examen por recuperación de memoria y ausencia de comprensión real. El repositorio no contiene pesos (tamaño 0,0 GB) y no declara pipeline ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo basado en conectoma biologico (reservoir computing sobre el conectoma MaleCNS de la mosca de la fruta, 49.393 neuronas y 9.050.172 aristas sinapticas); arquitectura transformer no disponible |
| Parametros totales | No disponible (los pesos referenciados `ngxson/fly-llm-hf` ocupan aproximadamente 271 MB) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (la demo genera respuestas breves en ingles roto) |
| Licencia | CC BY 4.0 |
| Formato de pesos | No disponible (los pesos se descargan del Hub en el primer uso; no estan incluidos en la Space) |

## Arquitectura y entrenamiento

La Space no entrena un modelo propio: actua como interfaz sobre `ngxson/fly-llm-hf`, un modelo que emplea el conectoma real del cerebro central MaleCNS de la mosca de la fruta (49.393 neuronas y 9.050.172 conexiones sinapticas) como sustrato de computo, con un enfoque de reservoir computing. El estado del reservoir se actualiza con las frases de leccion introducidas por el usuario y se perturba con inyeccion de ruido cuando se pulsa el boton SLAP.

No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. El autor indica explicitamente que la salida es ingles roto y que el examen funciona por recuperacion de memoria de las frases ensenadas, no por comprension.

## Capacidades

- Generacion de respuestas breves a partir de frases de leccion introducidas por el usuario (el "cerebro" de la mosca responde en ingles roto).
- Seleccion de temas predefinidos en la demo: gravedad, fotosintesis, ciclo del agua, dinero y volcanes.
- Mecanismo de "dolor" mediante el boton SLAP, que inyecta un pico de ruido en el estado del reservoir y reduce la fuerza de recuerdo de la ultima idea ensenada.
- Examen por recuperacion de memoria desde un banco de frases ensenadas.
- Visualizacion de la actividad neuronal tras ensenar o aplicar SLAP.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (salida en ingles roto).
- Capacidades especiales: no disponibles (sin modo thinking, vision ni audio).

## Casos de uso

- Divulgacion cientifica de conectomica: la Space permite mostrar en una demo publica como un conectoma biologico real (49.393 neuronas, 9.050.172 aristas) puede usarse como reservoir para generar respuestas, ideal para charlas y talleres sobre neurociencia computacional.
- Educacion interactiva sobre neuroplasticidad y memoria: el boton SLAP y la caida de la fuerza de recuerdo ilustran de forma tangible conceptos de refuerzo negativo y saliencia, con fines docentes en cursos de neurociencia o IA.
- Experimentos de reservoir computing en CPU: el autor reporta aproximadamente 10 tok/s en una VM CPU similar, lo que permite ejecutar pruebas de concepto de modelos basados en conectomas en hardware modesto sin GPU.
- Prototipos de interfaces de ensenanza hombre-maquina: el flujo "escribir leccion, recibir respuesta, examinar" sirve como plantilla para investigar interacciones de ensenanza incremental con memoria externa.
- Visualizacion de estados neuronales: la grafica de actividad neuronal puede reutilizarse para estudiar la respuesta del reservoir a diferentes entradas y perturbaciones de ruido.
- Demostraciones de ZeroGPU en Spaces: la integracion con `@spaces.GPU` permite a cuentas gratuitas ejecutar la inferencia con cuota diaria de 5 minutos, util para pruebas de despliegue sin coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para el modelo referenciado en CPU; los pesos de `ngxson/fly-llm-hf` ocupan aproximadamente 271 MB y se descargan del Hub en el primer uso.
- GPU recomendadas: no disponibles; la Space esta disenada para CPU Basic o ZeroGPU.
- Cabe en GPU consumer: si, dado el tamano de pesos (~271 MB), aunque no se detallan requisitos especificos.
- Opciones de despliegue: Gradio Space en Hugging Face (CPU Basic o ZeroGPU con `@spaces.GPU`); no se indican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 10 tok/s medidos en una VM CPU similar, mas lento en la CPU gratuita de Space; cuota ZeroGPU de 5 minutos diarios para cuentas gratuitas.

## Comparativa con modelos similares

No disponible. No se identifican en la informacion proporcionada modelos comparables de la misma categoria (modelos basados en conectomas de mosca) con los que contrastar parametros, contexto, rendimiento, licencia y disponibilidad.

## Limitaciones y advertencias

- El autor advierte explicitamente de que la salida es ingles roto y de que no existe comprension real: el examen se resuelve por recuperacion de memoria de frases ensenadas.
- Sesgos conocidos: no disponibles; el comportamiento esta limitado al reservoir del conectoma y al banco de frases del usuario.
- Riesgo de alucinacion: las respuestas no se basan en conocimiento aprendido, por lo que no deben interpretarse como afirmaciones fiables.
- Limitaciones de contexto e idioma: no se declara longitud de contexto ni idiomas soportados; la generacion se limita a respuestas cortas en ingles.
- Restricciones de licencia: el repositorio se publica bajo CC BY 4.0; los datos del conectoma son CC BY 4.0 (FlyEM / HHMI Janelia, University of Cambridge, MRC LMB, Google Research). No se indican restricciones adicionales para uso comercial, pero conviene verificar la licencia del modelo base `ngxson/fly-llm-hf`.
- Caveats de produccion: el repositorio no contiene pesos (0,0 GB) y depende de la descarga desde el Hub; la demo no esta pensada para uso productivo. El alojamiento en CPU Basic de Gradio requiere plan PRO, mientras que las cuentas gratuitas en regla pueden usar hasta 2 Spaces en ZeroGPU con cuota de 5 minutos diarios.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Mebabasoy/Smt
- Modelo base referenciado: https://huggingface.co/ngxson/fly-llm-hf
