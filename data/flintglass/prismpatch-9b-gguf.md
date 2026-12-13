# flintglass/PrismPatch-9B-GGUF

## Resumen

PrismPatch-9B-GGUF es la distribucion en formato GGUF del modelo PrismPatch-9B, desarrollado por Flintglass Labs. Se trata de un modelo de 8.953.803.264 parametros (aproximadamente 9B) especializado en una tarea muy concreta: la generacion de parches de codigo quirurgicos mediante el formato SEARCH/REPLACE, el mecanismo que utilizan herramientas de agente programador como Aider o Cline para aplicar ediciones sobre ficheros existentes sin reescribirlos por completo.

El modelo parte de una base Qwen3.5-9B y ha sido afinado sobre el corpus propietario PrismPatch-Hard-Corpus. Su propuesta de valor es reducir el numero de tokens generados (un 50,5% menos que la base sin afinar) manteniendo una tasa de aplicacion exacta del 97,80% y un Pass@1 quirurgico del 80,60% en la evaluacion interna sobre 500 parches. Esto lo hace interesante para integrarlo en bucles de agente donde el coste por token y la fiabilidad del parche son criticos.

La version GGUF esta pensada para inferencia local en llama.cpp, Ollama, LM Studio y como backend de Aider o Cline, con tres cuantizaciones disponibles: Q4_K_M, Q5_K_M y Q8_0. La licencia es Apache-2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B; detalles de capas y atencion no disponibles) |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | no disponible (no es MoE segun los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (5,29 GB), Q5_K_M (6,05 GB), Q8_0 (8,87 GB) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (modelo base original presumiblemente en safetensors, no confirmado) |

## Arquitectura y entrenamiento

La informacion disponible indica que PrismPatch-9B se construye sobre Qwen/Qwen3.5-9B mediante un ajuste fino supervisado (la model card menciona explicitamente una "merged BF16 / LoRA model", es decir, un adaptador LoRA fusionado con la base). No se detalla el numero de tokens de entrenamiento, la composicion exacta del corpus ni si se aplicaron etapas de RLHF o DPO.

El dataset de entrenamiento es flintglass/PrismPatch-Hard-Corpus, orientado a parches dificiles en formato SEARCH/REPLACE. La innovacion principal no es arquitectonica sino de especializacion: el modelo aprende a emitir bloques de busqueda y reemplazo minimos y exactos, reduciendo el numero medio de lineas modificadas (3,07 frente a 3,78 de la base) y el consumo de tokens (86,1 frente a 174,1). No se documentan tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de parches de codigo en formato SEARCH/REPLACE para edicion quirurgica de ficheros.
- Integracion como backend de agentes programadores (Aider, Cline) y en flujos de llama.cpp, Ollama y LM Studio.
- Aplicacion exacta de parches con alta tasa de exito (97,80% en la evaluacion interna).
- Generacion de codigo orientada a tareas de edicion mas que a sintesis desde cero.
- Capacidad conversacional (tag "conversational" en los metadatos).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Razonamiento multi-paso y modo thinking: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.
- Capacidades multilingues: limitadas al ingles segun los metadatos.

## Casos de uso

- Refactorizacion automatizada en repositorios: el modelo recibe un fragmento de codigo y una instruccion de cambio y devuelve un bloque SEARCH/REPLACE que Aider o Cline aplican directamente, minimizando el riesgo de romper el resto del fichero.
- Agentes de codigo en local: al distribuirse en GGUF, puede ejecutarse en una maquina de desarrollo sin GPU dedicada y servir como motor de parcheo de un agente que opera sobre el arbol de trabajo.
- Correccion de bugs puntuales en pipelines de CI: integrado en un paso que propone parches sobre ficheros afectados por tests fallidos, con la ventaja de consumir aproximadamente la mitad de tokens que la base sin afinar.
- Migraciones de API o de version de dependencias: el modelo genera cambios localizados (renombrado de funciones, ajuste de firmas) en ficheros grandes sin reescribirlos completos.
- Asistencia en editores con LM Studio u Ollama: un desarrollador puede tener un modelo de parcheo ligero instalado localmente para aplicar sugerencias sobre el fichero abierto.
- Reduccion de coste en bucles de agente en la nube: al emitir parches mas cortos (86,1 tokens de media frente a 174,1), disminuye el gasto por iteracion en despliegues con llama.cpp o vLLM (compatibilidad con vLLM no confirmada).
- Generacion de parches para revision humana: el formato SEARCH/REPLACE es legible y revisable, lo que facilita la supervision antes de aplicar el cambio en produccion.

## Benchmarks y rendimiento

Resultados publicados por el autor en la evaluacion PrismPatch-Hard (n = 500 parches, evaluacion en BF16):

| Modelo | Surgical Pass@1 | Exec Pass@1 | Exact Apply Rate | Avg Changed Lines | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| PrismPatch-9B (BF16) | 80,60% (+5,00 pts) | 80,80% | 97,80% | 3,07 | 86,1 (-50,5%) |
| Qwen/Qwen3.5-9B (base sin afinar) | 75,60% | 77,00% | 93,60% | 3,78 | 174,1 |

Nota: las metricas se midieron sobre el modelo BF16/LoRA fusionado; las cuantizaciones GGUF solo se probaron con llama-cli ("smoke-tested"), por lo que no hay cifras de rendimiento especificas para Q4_K_M, Q5_K_M o Q8_0.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,3 GB para Q4_K_M, 6,1 GB para Q5_K_M y 8,9 GB para Q8_0, mas el overhead de contexto y del runtime.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para las cuantizaciones Q4_K_M y Q5_K_M; Q8_0 requiere al menos 10-12 GB de VRAM para operar con comodidad.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas para Q4_K_M y Q5_K_M; Q8_0 necesita 12 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Aider y Cline como clientes; compatibilidad con vLLM o TGI no confirmada en la informacion disponible.
- Latencia y throughput: no disponibles; el autor solo indica pruebas de humo con llama-cli.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismPatch-9B | ~9B | no disponible | Parcheo SEARCH/REPLACE especializado | Apache-2.0 | GGUF (Q4_K_M, Q5_K_M, Q8_0) y base |
| Qwen3.5-9B (base) | ~9B | no disponible | Generacion de codigo y texto general | no disponible en la informacion | Modelo base original |
| Alternativas de parcheo de codigo | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada por el autor es frente a su base Qwen3.5-9B, donde PrismPatch-9B mejora el Pass@1 quirurgico en 5 puntos y reduce el consumo de tokens a la mitad. No se dispone de datos frente a otros modelos especializados en parcheo.

## Limitaciones y advertencias

- El modelo esta orientado exclusivamente al ingles; su uso en castellano u otros idiomas no esta validado.
- Especializado en parcheo SEARCH/REPLACE: su rendimiento en generacion de codigo desde cero o en tareas generales no esta documentado y probablemente sea inferior al de la base sin restricciones.
- Las metricas publicadas corresponden al modelo BF16 fusionado; no hay evaluacion de las cuantizaciones GGUF, que pueden degradar la tasa de aplicacion exacta.
- Riesgo de alucinacion en el bloque SEARCH: si el fragmento de busqueda no coincide exactamente con el fichero, el parche falla; el 2,2% de fallos de aplicacion exacta en la evaluacion interna debe tenerse en cuenta en produccion.
- No se documentan sesgos especificos ni evaluaciones de seguridad.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion independiente de la comunidad.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las obligaciones de atribucion y las condiciones del modelo base Qwen3.5-9B.
- No se especifica la longitud de contexto soportada, lo que limita la planificacion de casos con ficheros muy grandes.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/flintglass/PrismPatch-9B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismPatch-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismPatch-Hard-Corpus
- Modelo base original (Qwen3.5-9B): https://huggingface.co/Qwen/Qwen3.5-9B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- Aider: https://aider.chat
- Cline: https://cline.bot
- LM Studio: https://lmstudio.ai
