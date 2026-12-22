# Monibee-Fudgekins/gemma-coder

## Resumen

gemma-coder es un fine-tune de seguridad defensiva sobre `google/gemma-4-E4B-it`, publicado por el usuario Monibee-Fudgekins en Hugging Face. Su proposito es la revision segura de codigo: decidir si una funcion es vulnerable, identificar la clase de debilidad (CWE) y proponer una reescritura segura, ademas de generar codigo que evite clases de debilidad comunes. La model card declara explicitamente que no esta pensado para desarrollo de exploits ni para uso ofensivo.

El ajuste se realizo con QLoRA (Unsloth) sobre el modelo base en 4 bits, con LoRA r=16 y alpha=32 en atencion y MLP, learning rate 0.0001 y longitud maxima de secuencia de 768. El modelo se distribuye en safetensors y tambien incluye un build GGUF `q4_k_m` para llama.cpp y Ollama. La licencia declarada es Apache 2.0.

Los datos de entrenamiento provienen de cuatro datasets de deteccion de defectos y vulnerabilidades (CodeXGLUE defect detection, DiverseVul, BigVul y CveFixes), formateados en tres tareas de chat: deteccion, clasificacion CWE y correccion segura. El autor reporta mejoras sustanciales frente al modelo base en validacion y test, especialmente en clasificacion CWE top-1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de `google/gemma-4-E4B-it` (detalles de arquitectura del base no disponibles) |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no se infiere tamano) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (longitud maxima de secuencia en entrenamiento: 768 tokens) |
| Tipos de cuantizacion | Base entrenado en 4 bits (QLoRA); build GGUF `q4_k_m` incluido |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors y GGUF (`q4_k_m`) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E4B-it` y se ajusta mediante QLoRA con Unsloth: base cuantizada en 4 bits, adaptadores LoRA con r=16 y alpha=32 aplicados a las capas de atencion y MLP, optimizador `adamw_8bit`, learning rate 0.0001 y longitud maxima de secuencia de 768. El entrenamiento alcanza el ciclo 5 con 4000/4000 pasos. La model card no detalla la arquitectura interna del modelo base (tipo de atencion, numero de capas, etc.).

Los datos de entrenamiento combinan `google/code_x_glue_cc_defect_detection`, `bstee615/diversevul`, `bstee615/bigvul` y `hitoshura25/cvefixes`. Las funciones se deduplican, se recortan por longitud y se limitan por fuente, con una particion fija 60/20/20 train/val/test por hash de funcion. Las muestras se formatean en tres tareas de chat: deteccion de vulnerabilidad, clasificacion CWE y correccion segura. No se menciona el uso de RLHF ni DPO.

## Capacidades

- Revision segura de codigo: decidir si una funcion es vulnerable.
- Clasificacion de debilidades por CWE (top-1).
- Propuesta de reescritura segura de funciones vulnerables.
- Generacion de codigo que evita clases de debilidad comunes.
- Conversacion multi-turno en formato chat (pipeline `text-generation`, etiqueta `conversational`).
- Capacidad de imagen-texto a texto heredada del modelo base (tag `image-text-to-text`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Revision de pull requests en CI/CD: el modelo puede analizar funciones modificadas en un diff, clasificar si introducen una vulnerabilidad y sugerir una version corregida, actuando como primera pasada antes de la revision humana.
- Triaje de hallazgos de SAST: dado un fragmento de codigo marcado por un analizador estatico, el modelo asigna una clase CWE concreta, lo que ayuda a priorizar y enrutar alertas.
- Generacion de parches candidatos: para funciones vulnerables conocidas, el modelo propone una reescritura segura que el equipo revisa y prueba antes de aplicar; el autor advierte que no debe usarse para parcheo automatico sin revision.
- Formacion y concienciacion en seguridad: el modelo puede explicar por que un fragmento de codigo es vulnerable (clase CWE) y mostrar una version segura, util en materiales didacticos internos.
- Asistente de codificacion con foco en seguridad: integrado en el IDE o en un chat de desarrollo, puede responder preguntas sobre como escribir codigo que evite clases de debilidad comunes.
- Auditoria de codigo heredado: sobre bases de codigo antiguas, el modelo puede procesar funciones de forma individual (secuencias de hasta 768 tokens en entrenamiento) para detectar patrones vulnerables y proponer correcciones.
- Despliegue local con Ollama o llama.cpp: gracias al build GGUF `q4_k_m`, puede ejecutarse en entornos sin GPU de datacenter para revisiones de codigo confidenciales que no deben salir de la organizacion.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card:

| Modelo | Detection F1 | CWE top-1 | Fix-validity (proxy) |
|---|---|---|---|
| gemma-coder (validacion, 520 items) | 0.6825 | 0.3630 | 0.9440 |
| Base (adapter off, validacion) | 0.5540 | 0.0667 | 0.9181 |
| gemma-coder (test, 517 items) | 0.7160 | 0.3897 | 0.9657 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La metrica "fix-validity" es un proxy declarado por el autor, no una prueba de que la vulnerabilidad desaparezca.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El recuento de parametros del repo no esta confirmado y no se debe inferir el tamano a partir de el. El repo ocupa 194.1 GB, lo que incluye multiples artefactos y no refleja el tamano de un unico checkpoint.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Ejecucion en GPU de consumo: el build GGUF `q4_k_m` esta pensado para llama.cpp y Ollama, lo que facilita su ejecucion en hardware modesto, pero no se especifican requisitos minimos.
- Opciones de despliegue: transformers (safetensors), llama.cpp y Ollama (GGUF `q4_k_m`). El tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados de Hugging Face.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos suficientes en la informacion proporcionada para comparar con modelos alternativos de la misma categoria (fine-tunes de deteccion de vulnerabilidades). La unica comparacion disponible es con su propio modelo base, recogida en la tabla de benchmarks.

## Limitaciones y advertencias

- Las etiquetas provienen de datasets extraidos de commits (commit-mined), por lo que son ruidosas.
- La metrica de correccion (fix score) es un proxy y no demuestra que la vulnerabilidad se haya eliminado; siempre hay que revisar y probar el codigo generado.
- Uso previsto estrictamente defensivo: no debe emplearse para desarrollo de exploits ni para uso ofensivo.
- No apto para parcheo automatico sin revision humana ni para decisiones criticas de seguridad.
- El modelo base es un modelo con capacidad de vision (tag `image-text-to-text`); no se documenta si esa capacidad se conserva tras el ajuste.
- Idiomas soportados no documentados; el entrenamiento se centra en tareas de codigo, no en prosa multilingue.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base `google/gemma-4-E4B-it` (la model card declara Apache 2.0 para el fine-tune; los terminos del base no se detallan en la informacion disponible).
- El entrenamiento se limita a secuencias de 768 tokens; funciones muy largas pueden quedar truncadas.
- Riesgo de alucinacion en la identificacion de CWE y en la generacion de parches: el CWE top-1 en test es 0.3897, lo que implica que mas de la mitad de las clasificaciones no coinciden con la etiqueta de referencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Monibee-Fudgekins/gemma-coder
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Dataset CodeXGLUE defect detection: https://huggingface.co/datasets/google/code_x_glue_cc_defect_detection
- Dataset DiverseVul: https://huggingface.co/datasets/bstee615/diversevul
- Dataset BigVul: https://huggingface.co/datasets/bstee615/bigvul
- Dataset CveFixes: https://huggingface.co/datasets/hitoshura25/cvefixes
- DOI: 10.57967/hf/9904
