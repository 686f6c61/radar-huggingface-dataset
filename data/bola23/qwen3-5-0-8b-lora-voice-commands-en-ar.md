# bola23/Qwen3.5-0.8B-LoRA-Voice-Commands-EN-AR

## Resumen

Qwen3.5-0.8B-LoRA-Voice-Commands-EN-AR es un adaptador LoRA desarrollado por Bola Maged (usuario bola23) sobre el modelo base Qwen/Qwen3.5-0.8B. El adaptador convierte el modelo base en un clasificador de intenciones y extractor de slots para comandos de asistente de voz escritos en texto, en ingles y arabe. Recibe una frase como "turn the lights off please" y devuelve un JSON con la intencion detectada ("iot_hue_lightoff") y los slots asociados.

El modelo no procesa audio: trabaja exclusivamente sobre transcripciones o texto escrito. Cubre 60 intenciones y 55 nombres de slot definidos en un system prompt fijo. Su relevancia practica esta en demostrar que un modelo de 0,8 mil millones de parametros, con un adaptador LoRA de rango 16 entrenado en una sola T4 durante unos 104 minutos, puede alcanzar un 77,4% de acierto de intencion en el conjunto de test de MASSIVE 1.1 (85,2% en ingles y 69,5% en arabe).

Se trata de un artefacto de investigacion y aprendizaje, no de un modelo listo para produccion. El autor lo declara explicitamente: mas de 2 de cada 10 intenciones y cerca de 4 de cada 10 respuestas completas son incorrectas. Aun asi, es un ejemplo interesante de adaptacion eficiente de un modelo pequeno a una tarea estructurada de extraccion de informacion multilingue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 16, alpha 32, dropout 0.05) sobre modelo base transformer Qwen/Qwen3.5-0.8B, aplicado a las capas de proyeccion del modelo de lenguaje |
| Parametros totales | 0,8 mil millones en el modelo base (el adaptador LoRA anade una fraccion no especificada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-0.8B, no especificada en la model card) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el ejemplo de uso carga en float16) |
| Idiomas soportados | Ingles (en) y arabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA), libreria peft |

## Arquitectura y entrenamiento

El adaptador se entrena con LoRA de rango 16, alpha 32 y dropout 0.05 sobre las capas de proyeccion del modelo de lenguaje del base Qwen3.5-0.8B, manteniendo congelados los pesos originales. El entrenamiento usa 3.945 frases en ingles y arabe con etiquetas humanas extraidas de MASSIVE 1.1, durante 3 pasadas (741 pasos) con batch size 16, learning rate 0,0003, weight decay 0,01, 10% de warmup y gradient clipping 1.0. La funcion de perdida es entropia cruzada calculada unicamente sobre la respuesta.

El entrenamiento completo se ejecuto en una sola NVIDIA T4 en aproximadamente 104 minutos con un pico de memoria de 7,6 GB, usando torch 2.11.0, transformers 5.20.2 y peft 0.21.2. El modelo espera instrucciones exactas de un system prompt fijo (fichero system_prompt.txt del repositorio) que enumera las 60 intenciones y los 55 nombres de slot. El ejemplo de uso desactiva el modo de razonamiento mediante el parametro enable_thinking=False del chat template. El autor menciona como referencia tres versiones destiladas desde Qwen3.5-9B que alcanzaron aproximadamente 69,5% de intencion y 36% de respuestas completas en el mismo test.

## Capacidades

- Clasificacion de intenciones (intent classification) en ingles y arabe sobre un vocabulario cerrado de 60 intenciones.
- Extraccion de slots (slot filling) sobre 55 nombres de slot definidos, devolviendo los valores copiados del comando original.
- Generacion de respuestas estructuradas en JSON con los campos "intent" y "slots".
- Procesamiento de comandos de asistente de voz escritos como texto (no procesa audio).
- Soporte multilingue limitado a ingles y arabe.
- Modo de generacion determinista en el ejemplo oficial (do_sample=False).
- No dispone de tool calling, function calling, capacidades de agente, vision ni audio.

## Casos de uso

- Prototipado de asistentes de voz domesticos: el modelo permite validar rapidamente un pipeline de NLU (intencion + slots) para comandos como encender luces, poner alarmas o reproducir musica, sin necesidad de entrenar desde cero.
- Investigacion academica sobre adaptacion eficiente: sirve como referencia reproducible de un LoRA de bajo coste (una T4, 104 minutos) sobre un modelo de 0,8B para una tarea de clasificacion estructurada.
- Evaluacion comparativa de destilacion: el autor lo usa para contrastar contra variantes destiladas de Qwen3.5-9B, por lo que es util como linea base en experimentos de distillation frente a fine-tuning con etiquetas humanas.
- Sistemas de dictado o post-procesado de transcripciones: dado que trabaja sobre texto, puede colocarse detras de un motor ASR para convertir transcripciones en acciones estructuradas en ingles o arabe.
- Demostraciones educativas de PEFT: ejemplo didactico de como aplicar LoRA con peft, merge_and_unload y chat templates de Qwen para una tarea de extraccion de informacion.
- Pruebas de robustez multilingue: util para medir la brecha de rendimiento entre ingles (85,2% de intencion) y arabe (69,5%) en tareas de NLU con el mismo adaptador.
- Clasificacion de comandos en entornos controlados de bajo riesgo: con validacion humana posterior, puede asistir en el enrutado de peticiones a un vocabulario fijo de acciones.

## Benchmarks y rendimiento

Resultados medidos en el split de test de MASSIVE 1.1 contra etiquetas humanas, con una unica ejecucion de entrenamiento:

| Conjunto de test | Frases | Intencion correcta | Respuesta completa correcta | Slot F1 | Intent macro-F1 | Respuestas usables |
|---|---|---|---|---|---|---|
| Todos | 5.948 | 77,4% | 56,8% | 0,692 | 0,762 | 97,6% |
| Ingles | 2.974 | 85,2% | 64,9% | 0,758 | 0,839 | 99,5% |
| Arabe | 2.974 | 69,5% | 48,8% | 0,622 | 0,686 | 95,7% |
| Todos, sin filas marcadas | 5.553 | 79,7% | 59,0% | 0,704 | 0,791 | 97,6% |

"Respuesta completa correcta" exige coincidencia exacta de intencion y de todos los slots. Una respuesta que no es JSON valido con nombres conocidos y valores copiados del comando cuenta como incorrecta. Las "filas marcadas" son frases senaladas como dudosas durante las comprobaciones de datos. Como referencia, tres versiones destiladas desde Qwen3.5-9B alcanzaron aproximadamente 69,5% de intencion y 36% de respuestas completas en el mismo test. No hay puntuacion para el modelo base sin fine-tuning.

## Requisitos de hardware

- VRAM estimada para inferencia: el entrenamiento uso 7,6 GB de pico en una T4; la inferencia en float16 del modelo de 0,8B con el adaptador fusionado requiere aproximadamente 2 GB o menos, aunque la cifra exacta no esta publicada.
- GPU recomendadas: NVIDIA T4 (validada en entrenamiento), cualquier GPU con al menos 8 GB para entrenamiento; para inferencia basta una GPU consumer moderna.
- Cabe en GPU consumer: si, previsiblemente en tarjetas con 4 GB o mas de VRAM en float16 (no confirmado oficialmente).
- Opciones de despliegue: transformers + peft (flujo oficial documentado), con merge_and_unload para fusionar el adaptador; vLLM, llama.cpp, Ollama o TGI no estan documentados para este adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Intencion (test MASSIVE) | Respuesta completa | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.5-0.8B-LoRA-Voice-Commands-EN-AR | 0,8B + LoRA | No disponible | 77,4% (global) | 56,8% | Apache 2.0 | Hugging Face (31 descargas) |
| Destilados de Qwen3.5-9B (mismo autor) | 0,8B + LoRA | No disponible | ~69,5% | ~36% | No disponible | No disponible publicamente |
| Qwen3.5-0.8B base (sin fine-tuning) | 0,8B | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face |

La comparativa se limita a las referencias que el propio autor incluye en la model card. No se dispone de datos de otros adaptadores comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo declarado por el autor como destinado a aprendizaje e investigacion, no a produccion: mas de 2 de cada 10 intenciones y cerca de 4 de cada 10 respuestas completas son incorrectas.
- El arabe es claramente mas debil que el ingles (69,5% frente a 85,2% de intencion correcta).
- Entrenado sobre un subconjunto de los datos y evaluado con una sola ejecucion, sin validacion cruzada ni multiples semillas.
- Vocabulario cerrado: solo reconoce las 60 intenciones y 55 slots listados; cualquier otra peticion se fuerza a una de las categorias existentes.
- Entrenado con comandos escritos de un unico dataset (MASSIVE 1.1); no se probaron transcripciones reales de voz ni otros dialectos del arabe.
- Riesgo de alucinacion estructural: puede generar JSON no valido o valores de slot no copiados del comando, aunque el 97,6% de las respuestas fueron usables en el test.
- No procesa audio pese a la referencia a comandos de voz en el nombre; requiere un paso previo de ASR.
- No hay datos publicados sobre sesgos demograficos o culturales especificos del adaptador.
- La licencia Apache 2.0 permite uso comercial, pero las limitaciones de precision desaconsejan su uso directo en produccion sin validacion humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bola23/Qwen3.5-0.8B-LoRA-Voice-Commands-EN-AR
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset MASSIVE 1.1: https://github.com/alexa/massive
- Paper MASSIVE: https://arxiv.org/abs/2204.08582
- Licencia CC BY 4.0 del dataset: https://creativecommons.org/licenses/by/4.0/
- Libreria PEFT: https://github.com/huggingface/peft
