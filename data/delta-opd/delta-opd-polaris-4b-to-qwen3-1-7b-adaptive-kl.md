# Delta-OPD/Delta-OPD-polaris-4b-to-qwen3-1.7b-adaptive-kl

## Resumen

Delta-OPD-polaris-4b-to-qwen3-1.7b-adaptive-kl es un modelo de generacion de texto resultado de un experimento de destilacion on-policy denominado Delta-OPD, publicado por el usuario Delta-OPD en Hugging Face. Parte de Qwen3-1.7B como estudiante y utiliza Polaris-4B como profesor (con Qwen3-4B como modelo de referencia congelado) para transferir capacidades de razonamiento matematico a un modelo mas pequeno. El resultado es un checkpoint en formato BF16 Hugging Face de 2.031.739.904 parametros, orientado a generacion de texto conversacional y razonamiento matematico en ingles y chino.

La relevancia de esta ficha radica en que documenta una tecnica concreta de regularizacion adaptativa de la divergencia KL durante la destilacion on-policy: el coeficiente KL arranca en 2.5 y se actualiza en cada paso global (multiplicado por 0.99 si la recompensa media ponderada es negativa, por 1.01 si es positiva), con recorte en el intervalo [0.5, 2.5]. El checkpoint exportado corresponde al paso 90 de 300, seleccionado por su rendimiento en AIME24 y AIME25, y se distribuye bajo licencia Apache 2.0.

El modelo no incluye pesos del profesor, estados del optimizador ni trayectorias de entrenamiento: el repositorio contiene unicamente los pesos del estudiante, configuracion, tokenizer, configuracion de generacion y la licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) |
| Parametros totales | 2.031.739.904 (aproximadamente 2.03 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-1.7B; la model card no la explicita) |
| Tipos de cuantizacion | no disponible en la model card; los pesos se publican en BF16 safetensors |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, formato Hugging Face) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del base Qwen3-1.7B, una arquitectura transformer decoder-only propia de la familia Qwen3. El proceso de entrenamiento es una destilacion on-policy Delta-OPD con regularizacion KL adaptativa contra el estudiante inicial congelado. El coeficiente KL se inicializa en 2.5 y se actualiza una vez por paso global: se multiplica por 0.99 cuando la recompensa media ponderada por lote (`delta_opd/weighted_reward_token_mean`) es negativa y por 1.01 cuando es positiva, con recorte al intervalo [0.5, 2.5]. El profesor es Polaris-4B y el modelo de referencia es Qwen3-4B, ambos usados solo durante el entrenamiento y no redistribuidos.

La configuracion de entrenamiento emplea 8 GPUs, 300 pasos, 128 prompts por paso con 4 respuestas por prompt, una longitud maxima de respuesta de 2.048 tokens y AdamW con tasa de aprendizaje 1e-6. El checkpoint exportado es `global_step_90`, convertido desde un checkpoint FSDP a formato BF16 Hugging Face mediante el script `scripts/convert_fsdp_to_hf.sh`. La seleccion de checkpoint se realizo con validacion durante el entrenamiento en los pasos 30, 60, ..., 300, usando como metrica la media equiponderada de la precision en AIME24 y AIME25 (mean@32, 30 preguntas por conjunto y 32 muestras por pregunta); los conjuntos de test reservados no se usaron para la seleccion. En el paso 90 se obtuvieron 0.5646 en AIME24 y 0.4156 en AIME25 (media 0.4901), frente a 0.5490 y 0.4146 (media 0.4818) en el paso 300.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento matematico, con especial enfasis en problemas de competicion (entrenamiento y seleccion orientados a AIME24 y AIME25).
- Soporte de plantilla de chat mediante `tokenizer.apply_chat_template`, con roles de usuario/asistente.
- Generacion de texto con pipeline `text-generation` y compatibilidad con Transformers y TGI (segun los tags del repositorio).
- No se documenta soporte explicito de tool calling, function calling, agentes, vision, audio o modo thinking en la informacion disponible.
- Capacidades multilingues limitadas a en y zh segun los metadatos del repositorio.

## Casos de uso

- Resolucion de problemas matematicos de competicion: el modelo se entrena y selecciona especificamente sobre AIME24 y AIME25, por lo que es adecuado para generar soluciones paso a paso a problemas de aritmetica y algebra avanzada en un entorno de evaluacion offline con `mean@32`.
- Tutoria matematica en ingles o chino: puede mantener conversaciones multi-turno con plantilla de chat para explicar problemas escolares o universitarios, aunque la ventana de contexto efectiva debe validarse antes de desplegarlo en produccion porque no se publica la longitud de contexto.
- Generacion de texto conversacional de bajo coste: al ser un modelo de aproximadamente 2 mil millones de parametros, cabe en GPU consumer y puede servir como backend de chatbots ligeros en ingles o chino con latencia baja.
- Destilacion de profesor a estudiante en investigacion: sirve como referencia reproducible del metodo Delta-OPD con KL adaptativa, ya que la model card documenta el coeficiente KL, los hiperparametros y el criterio de seleccion de checkpoint.
- Evaluacion comparativa de tecnicas de destilacion: el checkpoint del paso 90 con AIME24 0.5646 y AIME25 0.4156 permite comparar contra el Qwen3-1.7B base en tareas de razonamiento matematico.
- Generacion asistida en pipelines de Transformers o TGI: los tags `text-generation-inference` y `endpoints_compatible` permiten desplegar el modelo detras de una API compatible con TGI o endpoints de Hugging Face para generacion de texto en ingles y chino.
- Prototipado de asistentes de razonamiento matematico en entornos con VRAM limitada, empleando cuantizacion en BF16 o conversiones posteriores a GGUF si se requiere mayor ahorro de memoria.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son resultados de validacion durante el entrenamiento en AIME24 y AIME25 (mean@32). No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

| Checkpoint | AIME24 acc mean@32 | AIME25 acc mean@32 | Media |
|---|---|---|---|
| Paso 90 (seleccionado) | 0.5646 | 0.4156 | 0.4901 |
| Paso 300 | 0.5490 | 0.4146 | 0.4818 |

No hay datos comparativos con Qwen3-1.7B base ni con Polaris-4B en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en BF16 ocupa aproximadamente 4.1 GB en disco; en GPU se requiere alrededor de 4-6 GB de VRAM para BF16 con overhead de activaciones (estimacion basada en el tamano del repo; no se publica una medicion oficial).
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM para BF16; GPUs como RTX 3060 12 GB, RTX 4070, RTX 4090, A100 o H100 son suficientes. No se han publicado requisitos oficiales.
- Cabe en GPU consumer: si, previsiblemente en RTX 3060, RTX 4060 Ti, RTX 4070, RTX 4090 y similares con al menos 6 GB de VRAM en BF16, o menos mediante cuantizacion (no documentada).
- Opciones de despliegue: Transformers (`AutoModelForCausalLM`), text-generation-inference (tag `text-generation-inference`) y endpoints compatibles (`endpoints_compatible`). llama.cpp, Ollama y vLLM no se mencionan en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Delta-OPD-polaris-4b-to-qwen3-1.7b-adaptive-kl | 2.03 mil millones | no disponible | AIME24 0.5646 / AIME25 0.4156 (mean@32) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-1.7B (base) | 1.7 mil millones | no disponible en la informacion | no disponible en la informacion | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B (referencia) | 4 mil millones | no disponible en la informacion | no disponible en la informacion | Apache 2.0 | Hugging Face |
| Polaris-4B (profesor) | no disponible | no disponible | no disponible | no disponible en la informacion | no disponible en la informacion |

Los datos de Qwen3-1.7B y Qwen3-4B se listan solo como referencias de la familia base; no hay cifras comparativas en la model card.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card; al entrenarse sobre datos de Qwen3 y sobre el profesor Polaris-4B, puede heredar sesgos presentes en esos modelos.
- Riesgo de alucinacion: no se han publicado evaluaciones de alucinacion ni de robustez; en tareas fuera del dominio matematico de entrenamiento el riesgo es desconocido.
- Limitaciones de contexto o idioma: solo se declaran en y zh; la longitud de contexto no esta publicada y debe verificarse antes de usos con ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial; los modelos profesor y de referencia no se redistribuyen y sus licencias deben consultarse en sus respectivas model cards.
- Caveat de seleccion: el checkpoint es el paso 90 de 300 y se eligio con validacion durante el entrenamiento sobre AIME24 y AIME25; el rendimiento en otros dominios no esta documentado.
- Reproducibilidad: no se incluyen checkpoints de entrenamiento, estados del optimizador, logs, prompts de evaluacion ni trayectorias de generacion, lo que limita la reproduccion exacta del entrenamiento.
- Procedencia: el repositorio no tiene descargas ni likes en el momento de la consulta (0/0), por lo que no hay evidencia comunitaria de calidad de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Delta-OPD/Delta-OPD-polaris-4b-to-qwen3-1.7b-adaptive-kl
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Paper, blog, repositorio y demo: no disponibles en la informacion proporcionada.
- Los resultados de busqueda web no aportan enlaces relacionados con el modelo (corresponden a Delta Air Lines, Delta Plus y otros terminos homonimos).
