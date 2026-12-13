# artinos/Colibri-4B

## Resumen

Colibri-4B es un modelo de decisión desarrollado por Artinos que clasifica y puntúa opciones frente a un estado y una instrucción dados. No es un modelo generativo generalista: se compone de un adaptador LoRA sobre el backbone congelado Qwen3.5-4B junto con una cabeza de decisión entrenada (Clef) que puntúa conjuntamente las opciones mediante un término bilineal estado-opción. El modelo está pensado para tareas de elección entre alternativas y para preguntas booleanas, devolviendo la clave seleccionada y sus probabilidades.

El modelo se publica como entrada en la competición White Circle Halo y está orientado a inglés y portugués brasileño. Su principal reclamo medido es la robustez ante cambios en la evidencia: cuando una modificación en los datos de entrada altera la opción correcta, Colibri-4B acierta en 140 de 192 pares agrupados frente a 30 de 192 de Nadia 1.5 Large. Sobre 15 benchmarks históricos alcanza un 75,22 % de precisión macro, frente al 60,09 % del Qwen3.5-4B original.

La relevancia actual reside en su enfoque: en lugar de un LLM conversacional, ofrece una interfaz estructurada de decisión con verificación de pesos, manifiesto de release y checksums, lo que facilita su auditoría en pipelines donde la trazabilidad importa. El repositorio incluye el backbone fijado a una revisión concreta, el adaptador, la cabeza, el runner de inferencia y los artefactos de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer Qwen3.5-4B con cabeza de decisión Clef (término bilineal estado-opción) |
| Parametros totales | no disponible (backbone Qwen3.5-4B de 4B más adaptador LoRA y cabeza) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, pt (portugués brasileño) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, joint_head.safetensors) |

## Arquitectura y entrenamiento

Colibri-4B parte de un backbone Qwen3.5-4B congelado y añade un adaptador LoRA+ entrenado junto con una cabeza de decisión Clef que incorpora un término bilineal entre el estado y cada opción. La inferencia combina ambas piezas para puntuar las alternativas suministradas en la petición. El linaje seleccionado procesó 514.173.719 tokens de entrada nativos.

El corpus inicial contenía 888.200 decisiones, con fuentes como Procedural Pile, PRESTO, HH-RLHF, WANLI, VitaminC, Taskmaster, MultiEURLEX y DROP, registrando revisiones, créditos de autoría y licencias por subconjunto. En el último experimento, dos copias vieron 3.072 decisiones en inglés y portugués brasileño cada una a lo largo de 48 actualizaciones. El contrabalanceo de la redacción de la evidencia produjo 134 pares de desarrollo correctos de 192, frente a 120 del control léxico y 42 del padre compartido. La selección del modelo se realizó antes de abrir el test de transferencia.

## Capacidades

- Clasificación de opciones: recibe un estado y una instrucción y devuelve la clave de opción seleccionada junto con las probabilidades de cada alternativa.
- Preguntas booleanas: un campo `noul` (también aceptado como `boolean`) devuelve la probabilidad de verdadero.
- Aplicación de reglas condicionales sobre etiquetas observadas, como se muestra en el ejemplo de la model card con la regla sobre `teal` y las bandas `F` y `M`.
- Robustez ante cambios de evidencia: capacidad medida de actualizar la elección cuando la evidencia relevante cambia.
- Soporte bilingüe inglés y portugués brasileño.
- Interfaz estructurada de decisión con salida de probabilidades calibrables.
- No se documentan capacidades de generación libre, código, matemáticas, visión, audio, tool calling ni razonamiento multi-paso.

## Casos de uso

- Enrutamiento de decisiones en pipelines: dado un estado del sistema y una instrucción, el modelo selecciona la acción u opción correcta y devuelve probabilidades que permiten aplicar umbrales de confianza calibrados sobre ejemplos etiquetados.
- Validación de reglas de negocio: el ejemplo de la model card (asignar `F` o `M` según el color observado) ilustra el uso para verificar que un motor de reglas aplica correctamente condiciones sobre etiquetas.
- Moderación y clasificación binaria: el campo booleano permite resolver preguntas de sí/no con una probabilidad asociada, útil para filtros previos en flujos de contenido.
- Evaluación de robustez ante contrafactuales: el modelo está entrenado y evaluado para cambiar la decisión cuando la evidencia cambia, lo que lo hace adecuado para pruebas de sensibilidad en sistemas de decisión automatizada.
- Atención al cliente con elección de opciones: en flujos donde el agente debe escoger entre alternativas predefinidas (reembolso, escalado, información), el modelo puntúa cada opción contra el estado de la conversación en inglés o portugués brasileño.
- Anotación asistida y control de calidad: integrado en pipelines de etiquetado, puede comparar la decisión del modelo con la de anotadores humanos y señalar discrepancias para revisión.
- Investigación en modelos de decisión: sirve como referencia reproducible (manifiesto, checksums, predicciones públicas) para estudiar la sensibilidad a la evidencia y la calibración de probabilidades.

## Benchmarks y rendimiento

| Medición (Apple M4) | Colibri-4B | Nadia 1.5 Large |
|---|---:|---:|
| Pares con cambio de evidencia, inglés | 68/96 | 4/96 |
| Pares con cambio de evidencia, portugués brasileño | 72/96 | 26/96 |
| Ambas variantes correctas, agrupado | 140/192 | 30/192 |
| 15 benchmarks históricos, media equiponderada | 75,22 % | 73,94 % |
| Campos correctos con peso equitativo por campo | 986/1.237 | 993/1.237 |

Sobre los 15 benchmarks históricos, Colibri-4B promedia un 75,22 % de precisión macro frente al 60,09 % del Qwen3.5-4B original; excluyendo BANKING77 (donde la interfaz base produjo cero decisiones válidas), la comparación es 74,12 % frente a 64,38 % (+9,74 puntos porcentuales). En el test de transferencia de 48 escenarios retenidos con presentaciones repetidas, el intervalo del 95 % por remuestreo de escenario para la ventaja emparejada es de +44,27 a +69,79 puntos porcentuales. Colibri obtuvo 0/32 en pares de desempate alfabético. En los benchmarks históricos cada modelo ganó siete tareas con un empate, con un intervalo del 95 % para la diferencia macro de −1,82 a +4,29 puntos. Los pesos liberados obtuvieron 43,40 en Decision Index Public Text 0.3 (140.178 peticiones, 4.954 no soportadas).

## Requisitos de hardware

- El backbone Qwen3.5-4B en precisión de 16 bits requiere del orden de 8 GB de VRAM solo para los pesos, más overhead de activaciones y de la cabeza de decisión; no se publica una estimación oficial.
- La model card documenta mediciones en Apple M4, lo que indica viabilidad en hardware de consumo con el runner incluido.
- GPU recomendadas: no disponible de forma explícita; por tamaño, cabría esperar funcionamiento en RTX 4090, A100 y H100, pero no se confirma en la información disponible.
- Despliegue: runner propio `decide.py` con soporte para `--device cuda` y `--device cpu` (smoke test en CPU). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Colibri-4B | 4B (backbone) + LoRA + cabeza | no disponible | 75,22 % macro en 15 benchmarks; 140/192 en pares con cambio de evidencia | apache-2.0 | Hugging Face (artinos/Colibri-4B) |
| Qwen3.5-4B | 4B | no disponible | 60,09 % macro en los mismos 15 benchmarks | apache-2.0 | Hugging Face (Qwen/Qwen3.5-4B) |
| Nadia 1.5 Large | no disponible | no disponible | 73,94 % macro; 30/192 en pares con cambio de evidencia | no disponible | no disponible |
| Colibri-2B | no disponible | no disponible | no disponible | no disponible | Hugging Face (artinos/Colibri-2B) |

## Limitaciones y advertencias

- El modelo no es generativo: está diseñado para puntuar opciones y responder booleanos, no para conversación libre ni generación de texto abierto.
- Colibri obtuvo 0/32 en pares de desempate alfabético, lo que indica una limitación concreta en ese tipo de decisión.
- La ventaja sobre Nadia 1.5 Large en los 15 benchmarks históricos no es concluyente: el intervalo del 95 % de la diferencia macro va de −1,82 a +4,29 puntos y cada modelo ganó siete tareas.
- Los 15 benchmarks históricos se usaron durante el desarrollo, por lo que las cifras sobre ellos no constituyen una evaluación totalmente ciega.
- Las probabilidades devueltas deben calibrarse con ejemplos etiquetados de la tarea e idioma de destino; la model card lo advierte explícitamente.
- Solo se documentan inglés y portugués brasileño; el rendimiento en otros idiomas no está medido.
- El repositorio ocupa 9,5 GB e incluye el backbone fijado a una revisión concreta; las comprobaciones de integridad dependen de los checksums publicados.
- No se documentan sesgos específicos, pero el corpus de entrenamiento incluye fuentes diversas (HH-RLHF, WANLI, etc.) cuyos sesgos podrían propagarse.
- Licencia Apache 2.0 para el adaptador y la cabeza, con la licencia del backbone Qwen incluida por separado en `LICENSE-Qwen.txt`; conviene revisar las condiciones de los subconjuntos de datos citados en la atribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/artinos/Colibri-4B
- Modelo compañero Colibri-2B: https://huggingface.co/artinos/Colibri-2B
- Backbone Qwen3.5-4B (revisión fijada): https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Dataset de entrenamiento: https://huggingface.co/datasets/betitanx/colibri-decision-training
- Resultados públicos de Decision Index: https://huggingface.co/datasets/artinos/colibri-decision-index-results
- Writeup público de la competición Halo: https://huggingface.co/spaces/betitanx/colibri-decision-models
- Registros de medición (checkpoints seleccionados): https://github.com/betitanx/halo/blob/14a061bdc3c8f38393825895c2a66942575a990b/competition/colibri/artifacts/selected-checkpoints.json
- Curación y atribución de datos: https://github.com/betitanx/halo/blob/14a061bdc3c8f38393825895c2a66942575a990b/competition/colibri/curation/README.md
