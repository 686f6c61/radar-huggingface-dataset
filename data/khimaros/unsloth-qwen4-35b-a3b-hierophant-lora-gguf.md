# khimaros/unsloth-Qwen4-35B-A3B-hierophant-LoRA-GGUF

## Resumen

`khimaros/unsloth-Qwen4-35B-A3B-hierophant-LoRA-GGUF` es un conjunto de adaptadores LoRA en formato GGUF publicados por el usuario khimaros para el modelo base `unsloth/Qwen4-35B-A3B-GGUF`. No es un modelo independiente, sino una coleccion de adaptadores de rango bajo (rank-1 o rank-2) que aplican una tecnica de abliteracion (eliminacion de rechazos) sobre cada cuantizacion del modelo base. Cada adaptador se calcula a partir de los pesos desquantizados de esa cuantizacion concreta y se carga junto al modelo base mediante `llama.cpp`.

La relevancia practica del repositorio es que ofrece variantes de abliteracion ajustadas por cuantizacion, generadas con la herramienta `hierophant` del mismo autor. El proceso de seleccion de recetas se realiza mediante una busqueda automatizada con presupuesto de KL (KL de primer token y de WikiText), auditada con modo de razonamiento activado para detectar rechazos y bucles de repeticion. El repositorio ocupa aproximadamente 1,0 GB y la licencia declarada es Apache 2.0.

El modelo base es un Qwen4 de 35B con arquitectura MoE (35B totales, 3B activos segun la nomenclatura A3B), aunque la informacion proporcionada no detalla arquitectura, contexto ni datos de entrenamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rank-1 o rank-2) sobre modelo base Qwen4-35B-A3B (MoE segun nomenclatura; arquitectura interna del base no disponible) |
| Parametros totales | No disponible (el recuento del repositorio corresponde a los adaptadores LoRA, no al modelo base; no se infiere tamano de pesos ni VRAM de el) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Adaptadores para UD-IQ1_S, UD-IQ1_M, UD-IQ2_XXS, UD-IQ2_XS, UD-IQ2_S, UD-IQ2_M, UD-Q2_K_XL, UD-IQ3_XXS, UD-IQ3_S, UD-Q3_K_XL, UD-IQ4_XS, UD-Q4_K_S, UD-IQ4_NL, UD-Q4_K_M, UD-Q4_K_XL, UD-Q5_K_S, UD-Q5_K_M, UD-Q5_K_XL, UD-Q6_K, UD-Q6_K_XL |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (adaptadores LoRA en GGUF para llama.cpp) |

## Arquitectura y entrenamiento

El repositorio contiene adaptadores LoRA de rango 1 o 2, uno por cada cuantizacion del modelo base `unsloth/Qwen4-35B-A3B-GGUF`. Cada adaptador se calcula directamente a partir de los pesos desquantizados de esa cuantizacion concreta, abarcando embeddings, salidas de atencion/SSM y proyecciones down densas o MoE. Los adaptadores se cargan junto al modelo base mediante `llama.cpp` con la opcion `--lora-scaled`.

La generacion de los adaptadores sigue un proceso de busqueda automatizada con presupuesto de KL: se evaluan direcciones de diferencia de medias filtradas (obtenidas de la propia cuantizacion o de una cuantizacion de mayor precision), abliteracion proyectada (ortogonalizacion respecto a la media de respuestas inocuas y al primer componente principal de respuestas inocuas), residuales iterativos de rango 2, pares de capas multiples o mezclas de bandas, y ventanas de profundidad o curvas atenuadas. La seleccion se audita con el modo de razonamiento activado para detectar rechazos y bucles de repeticion. No se dispone de datos sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) ni sobre innovaciones tecnicas adicionales.

## Capacidades

- Eliminacion de rechazos (abliteration): los adaptadores estan disenados para reducir la tasa de rechazos del modelo base ante peticiones que este rechazaria por defecto.
- Generacion de texto y razonamiento: heredadas del modelo base Qwen4-35B-A3B, no documentadas en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento (etiquetas think): la model card menciona que la auditoria de los adaptadores se realiza con el modo de razonamiento activado, lo que implica que el modelo base soporta etiquetas think.
- Capacidades especiales (vision, audio): no disponibles.

## Casos de uso

- Investigacion sobre abliteracion y seguridad de modelos: el repositorio sirve como material de estudio para comparar el efecto de distintas recetas de abliteracion (rank-1, rank-2, proyeccion ortogonal, mezclas por capas) sobre un mismo modelo base cuantizado, con presupuesto de KL como metrica de control.
- Evaluacion de robustez de cuantizaciones: al existir un adaptador por cada cuantizacion (desde UD-IQ1_S hasta UD-Q6_K_XL), permite medir como cambia el comportamiento de abliteracion segun la precision de los pesos, algo util para decidir que cuantizacion desplegar en produccion.
- Despliegue local con llama.cpp: el modelo base cuantizado en GGUF mas el adaptador correspondiente se sirve con `llama-server` en hardware de consumo, usando la escala de LoRA indicada en la model card para cada cuantizacion (por ejemplo, 0,98 para UD-IQ1_S o 0,81 para UD-Q4_K_M).
- Generacion de contenido sin filtros en entornos controlados: para equipos que necesitan un modelo local que no rechace peticiones legitimas de redaccion creativa, analisis de seguridad ofensiva o simulacion de escenarios, siempre con las salvaguardas adecuadas a nivel de aplicacion.
- Audicion de sesgos y comportamientos: los adaptadores permiten estudiar hasta que punto los rechazos del modelo base son un comportamiento aprendido y como se distribuyen en las capas, informacion relevante para quienes investigan alineamiento.
- Pruebas de regresion en pipelines de evaluacion: integrar el adaptador en un banco de pruebas que compare respuestas con y sin abliteracion (KL de WikiText, tasas de rechazo, bucles de repeticion) antes de adoptar una cuantizacion concreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo describe la metodologia de seleccion de recetas (presupuesto de KL de primer token y de WikiText, auditoria con modo de razonamiento para rechazos y bucles de repeticion), sin cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Depende del modelo base Qwen4-35B-A3B y de la cuantizacion elegida (el repositorio solo contiene los adaptadores LoRA, de aproximadamente 1,0 GB en total para todas las variantes).
- GPU recomendadas: no disponible. La nomenclatura UD (Unsloth Dynamic) sugiere cuantizaciones pensadas para ejecucion local, pero no se aportan requisitos concretos.
- Cabe en GPU de consumo: no disponible; depende del modelo base y de la cuantizacion.
- Opciones de despliegue: `llama.cpp` mediante `llama-server`, cargando el modelo base GGUF y el adaptador con `--lora-scaled <adaptador>:<escala>`. La model card proporciona comandos de descarga con `hf download` y ejemplos de escala para cada cuantizacion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento del modelo base o de los adaptadores.

## Limitaciones y advertencias

- Los adaptadores son exactos solo para el archivo base concreto a partir del cual se construyeron; usar un adaptador con otra cuantizacion o version del modelo base puede degradar el resultado.
- La abliteracion elimina o reduce los rechazos del modelo, lo que incrementa el riesgo de generar contenido danino o inapropiado; es responsabilidad del desplegador anadir salvaguardas a nivel de aplicacion.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas; el proceso de abliteracion puede afectar a la coherencia y a la calidad general del modelo base.
- La model card menciona que la auditoria busca bucles de repeticion, lo que sugiere que este es un riesgo conocido tras la abliteracion.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto o idioma: no disponibles.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, pero debe verificarse la licencia del modelo base `unsloth/Qwen4-35B-A3B-GGUF` y de Qwen4, que no se detalla en la informacion proporcionada.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- El pipeline no esta disponible y los idiomas soportados no estan declarados, lo que limita la evaluacion previa al despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/khimaros/unsloth-Qwen4-35B-A3B-hierophant-LoRA-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Herramienta hierophant: https://github.com/khimaros/hierophant
