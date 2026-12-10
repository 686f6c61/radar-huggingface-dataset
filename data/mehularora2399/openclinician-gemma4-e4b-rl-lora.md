# mehularora2399/openclinician-gemma4-e4b-rl-lora

## Resumen

OpenClinician-E4B Stage 2 es un adaptador LoRA publicado por el usuario mehularora2399 sobre el modelo base google/gemma-4-E4B-it, un modelo de la familia Gemma 4 en su variante E4B (orientada a despliegue eficiente). El adaptador se ha entrenado mediante la tecnica OfflineGRPO (Offline Group Relative Policy Optimization) implementada en el framework Halo 1.3.0, con un conjunto de recompensas de seguridad clinica denominado White Circle, aplicado sobre las 572 muestras del conjunto de datos, todas puntuadas. El objetivo declarado es mejorar el comportamiento del modelo en tareas de asistencia clinica y seguridad medica.

El modelo forma parte de la competicion White Circle Halo Competition, en la pista ft-gemma, y se presenta explicitamente como un prototipo de investigacion no validado para atencion clinica real. Se distribuye bajo licencia Apache-2.0, heredada del modelo base, y el repositorio ocupa aproximadamente 0,2 GB, lo que es coherente con un adaptador LoRA y no con pesos completos.

La relevancia de esta ficha es limitada pero ilustrativa: muestra el patron actual de ajuste fino con RL sobre modelos abiertos en dominios de alto riesgo (medicina), usando recompensas programaticas de seguridad. No obstante, la ausencia de datos publicados de benchmarks, idiomas o evaluacion clinica independiente obliga a tratar cualquier uso en produccion con extrema cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base google/gemma-4-E4B-it); adaptador LoRA entrenado con OfflineGRPO |
| Parametros totales | no disponible (el adaptador LoRA ocupa ~0,2 GB; los parametros del base no se detallan en la informacion proporcionada) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; la cuantizacion depende del base) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre google/gemma-4-E4B-it, descrito en la model card como una base SFT destilada de la etapa 1. Sobre esa base se entrena un LoRA con OfflineGRPOTrainer de Halo 1.3.0: un esquema de optimizacion por preferencias de tipo GRPO en modo offline, en el que las respuestas se generan previamente y se puntuan con un conjunto de recompensas. En este caso se emplean tres politicas de recompensa de seguridad clinica (denominadas White Circle), y las 572 muestras del dataset fueron puntuadas en su totalidad (572/572).

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset, la presencia de RLHF/DPO adicional ni innovaciones de inferencia como decodificacion especulativa o atencion lineal. El dataset asociado se publica por separado (openclinician-e4b-offline-grpo-v1), lo que permite inspeccionar la composicion, pero sus caracteristicas no se detallan aqui.

## Capacidades

- Generacion de texto y respuesta a instrucciones, heredadas del modelo base Gemma 4 E4B-it.
- Razonamiento orientado a dominio clinico y medico, segun el objetivo declarado del ajuste.
- Alineacion con criterios de seguridad clinica mediante recompensas programaticas (White Circle), orientada a reducir respuestas inseguras en contexto sanitario.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion en alineacion clinica: el adaptador sirve como caso de estudio reproducible de OfflineGRPO con recompensas de seguridad en dominio medico, util para comparar tecnicas de RL offline frente a SFT clasico.
- Prototipado de asistentes de triaje informativo: en entornos de laboratorio, se puede evaluar como el ajuste con recompensas de seguridad modifica las respuestas ante sintomas y derivaciones, sin uso clinico real.
- Generacion de material educativo sanitario: redaccion de explicaciones divulgativas sobre patologias o procedimientos, revisadas siempre por personal sanitario antes de su publicacion.
- Evaluacion de robustez y sesgos: el adaptador permite medir como un ajuste con recompensas de seguridad afecta a la tasa de respuestas inseguras frente al base, en un pipeline de evaluacion automatizada.
- Soporte a la documentacion clinica simulada: generacion de borradores de notas o resumenes sobre datos sinteticos para probar flujos de integracion en sistemas de historia clinica electronica.
- Demostraciones interactivas: la showcase publicada en Hugging Face Spaces permite explorar el comportamiento del modelo en conversaciones de ejemplo, util para presentaciones y docencia.
- Base para experimentos de destilacion o merging: al ser un LoRA pequeno (~0,2 GB), se puede combinar o comparar con otros adaptadores sobre el mismo base en estudios de ablation.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; depende del modelo base google/gemma-4-E4B-it, cuyos requisitos no se detallan en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el tamano del adaptador (~0,2 GB) sugiere que el cuello de botella sera el modelo base, no el LoRA.
- Opciones de despliegue: el adaptador en safetensors es compatible con frameworks que soportan LoRA (PEFT, vLLM con LoRA, TGI), aunque no se confirma compatibilidad explicita en la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| OpenClinician-E4B (este) | no disponible (LoRA sobre Gemma 4 E4B) | no disponible | apache-2.0 | Adaptador LoRA con OfflineGRPO y recompensas de seguridad clinica; sin benchmarks publicados |
| google/gemma-4-E4B-it (base) | no disponible | no disponible | apache-2.0 | Modelo base sin ajuste clinico; referencia directa para medir el efecto del adaptador |
| Alternativas medicas open source | no disponible | no disponible | no disponible | No se dispone de informacion suficiente para establecer una comparativa fiable con otros modelos clinicos |

## Limitaciones y advertencias

- Prototipo de investigacion: la propia model card indica que no esta validado para atencion clinica; no debe usarse para diagnostico, tratamiento ni decisiones medicas.
- Riesgo de alucinacion: como todo modelo generativo, puede producir afirmaciones medicas plausibles pero falsas; el ajuste con recompensas de seguridad no elimina este riesgo.
- Sesgos conocidos: no se documentan en la informacion disponible; los sesgos del base Gemma 4 E4B-it se heredan y pueden amplificarse con el ajuste.
- Cobertura limitada del entrenamiento: el dataset de RL consta de 572 muestras puntuadas, un volumen reducido que limita la generalizacion a dominios clinicos amplios.
- Idiomas: no se especifican; no se puede asumir un rendimiento uniforme en castellano ni en otros idiomas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base Gemma puede imponer terminos adicionales de uso aceptable que deben revisarse antes de un despliegue productivo.
- Ausencia de evaluacion independiente: no hay benchmarks publicados ni validacion por terceros, por lo que no es posible cuantificar la mejora frente al base.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mehularora2399/openclinician-gemma4-e4b-rl-lora
- Showcase interactivo: https://huggingface.co/spaces/mehularora2399/openclinician
- Dataset de entrenamiento: https://huggingface.co/datasets/mehularora2399/openclinician-e4b-offline-grpo-v1
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
