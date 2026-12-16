# mdh-1011/MDH-Humanizer-12B-CV

## Resumen

MDH-Humanizer-12B-CV es un control vector PCA nativo para `llama.cpp` desarrollado por Mohamed Hashim (MDH) como parte del proyecto MDH Advanced Humanizer. No es un modelo de lenguaje en si mismo, sino un vector de direccion en el espacio de activaciones internas que se aplica sobre el modelo base `google/gemma-3-12b-it` (Gemma 3 12B) durante la inferencia para modular su estilo de generacion.

El objetivo declarado es desplazar las respuestas del modelo de 2 bits QAT (cuantizacion con entrenamiento) lejos de cliches tipicos de IA y fragmentos telegraficos, orientandolas hacia prosa humana natural con frases completas, sin necesidad de reentrenar ni degradar los pesos QAT originales. Se aplica mediante el flag `--control-vector-scaled` de `llama-server` con un rango de capas 14-38 y una escala recomendada de 0.20.

Su relevancia radica en que permite ajustar el estilo de salida en tiempo de inferencia (steering) de forma ligera y reversible, algo util para pipelines que ya despliegan Gemma 3 12B cuantizado y quieren reducir artefactos estilisticos sin reentrenar ni cambiar de modelo. El repositorio es muy reciente (creado el 16 de diciembre de 2026) y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Control vector PCA aplicado sobre transformer (Gemma 3 12B) |
| Parametros totales | No aplica (vector de control); modelo base: 12B (aproximadamente 180.480 parametros de pesos reportados en metadatos del Hub, dato no fiable) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la ficha (heredada del modelo base Gemma 3 12B) |
| Tipos de cuantizacion | Vector en formato GGUF; disenado para Gemma 3 12B en 2 bits QAT (`humanizer-12b-IQ2_XS-QAT.gguf`) |
| Idiomas soportados | No disponibles |
| Licencia | MIT (pesos del control vector); modelo base sujeto a Gemma Terms of Use |
| Formato de pesos | GGUF (`MDH-Humanizer-12B-CV.gguf`) |

## Arquitectura y entrenamiento

El artefacto es un control vector obtenido mediante analisis de componentes principales (PCA) sobre las activaciones internas del modelo base Gemma 3 12B. Se aplica en un rango de capas concreto (14 a 38) y con una escala configurable (0.20 recomendada). No se trata de un modelo con pesos propios de inferencia: es un vector que se suma a las activaciones durante el forward pass de `llama.cpp`.

El modelo base es `google/gemma-3-12b-it`, un transformer denso de 12B parametros. La variante objetivo es una cuantizacion QAT de 2 bits (`IQ2_XS`) denominada `humanizer-12b-IQ2_XS-QAT.gguf`. El autor no documenta el dataset de calibracion, el numero de tokens usados para extraer el vector ni si hubo ajuste fino adicional. Tampoco se describe RLHF/DPO propio del control vector; el alineamiento del modelo base proviene de Gemma 3 12B IT.

La innovacion tecnica principal es la aplicacion de steering estilistico sin reentrenamiento: el vector se inyecta en inferencia y puede escalarse o desactivarse sin tocar los pesos QAT, evitando el coste y el riesgo de degradacion asociados a un fine-tuning completo.

## Capacidades

- Modulacion de estilo de generacion: empuja las respuestas hacia prosa humana completa y reduce cliches de IA.
- Reduccion de fragmentos telegraficos: favorece frases completas frente a listas o frases cortadas.
- Compatible con `llama.cpp` y `llama-server` mediante `--control-vector-scaled` y `--control-vector-layer-range`.
- Reversible y ajustable: la escala (0.20 recomendada) permite calibrar la intensidad del efecto.
- Hereda las capacidades del modelo base Gemma 3 12B IT (generacion de texto, razonamiento, codigo y multilingue), aunque la ficha no detalla cuales se han validado tras aplicar el vector.
- No se documenta soporte especifico de tool calling, agentes, vision ni modo thinking en la informacion disponible.

## Casos de uso

- Humanizacion de respuestas en produccion: aplicar el vector con `llama-server --control-vector-scaled MDH-Humanizer-12B-CV.gguf:0.20 --control-vector-layer-range 14 38` para que un chatbot basado en Gemma 3 12B QAT emita prosa natural en lugar de respuestas telegraficas.
- Redaccion asistida y generacion de contenido: usar el vector para que los textos generados (articulos, correos, resenas) suenen menos a plantilla de IA sin cambiar el modelo base.
- Pipelines de bajo coste con cuantizacion 2 bits: al disenarse para `IQ2_XS` QAT, permite desplegar Gemma 3 12B en hardware modesto y corregir el estilo sin subir de cuantizacion.
- Evaluacion A/B de estilo: activar y desactivar el vector en la misma instancia para comparar salidas humanizadas frente a salidas base en tareas de redaccion.
- Prototipado de agentes conversacionales: mejorar la naturalidad de respuestas multi-turno en asistentes donde el modelo base tiende a respuestas secas.
- Ajuste fino de tono en dominios concretos: calibrar la escala del vector por caso de uso (atencion al cliente, soporte tecnico, contenido editorial) sin reentrenar.
- Investigacion sobre steering: usar el vector como ejemplo reproducible de control vector PCA en `llama.cpp` para estudiar efectos de la intervencion en capas 14-38.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma especifica para el vector; depende del modelo base Gemma 3 12B en `IQ2_XS` QAT, que en 2 bits ocupa aproximadamente 3-4 GB de pesos, mas overhead de contexto KV.
- GPU recomendadas: no disponibles en la ficha; por tamano del modelo base, cabria en GPUs consumer con 8-12 GB de VRAM en cuantizacion 2 bits.
- Compatibilidad con GPU consumer: previsiblemente si en cuantizacion QAT de 2 bits, aunque no hay datos confirmados en la informacion proporcionada.
- Opciones de despliegue: `llama.cpp` y `llama-server` (unico backend documentado, con soporte nativo de control vectors).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MDH-Humanizer-12B-CV | Control vector PCA sobre Gemma 3 12B | No aplica (vector) | No disponible (heredado) | MIT (vector) + Gemma Terms | Hugging Face, GGUF |
| Gemma 3 12B IT | Modelo base transformer denso | 12B | No disponible en la ficha | Gemma Terms of Use | Hugging Face |
| Control vectors genericos en `llama.cpp` | Vectores de steering PCA | No aplica | No disponible | Variable | Repositorios de la comunidad |

No se dispone de comparativas cuantitativas publicadas con alternativas concretas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere Gemma 3 12B IT y `llama.cpp` con soporte de control vectors.
- El efecto del vector es estilistico; puede alterar el contenido de las respuestas y no garantiza mejoras de precision o factualidad.
- La escala recomendada (0.20) y el rango de capas (14-38) son heuristica del autor; valores distintos pueden degradar la coherencia.
- No hay evaluaciones publicadas de calidad, sesgos ni alucinacion tras aplicar el vector.
- La licencia MIT cubre solo los pesos del vector; el uso del modelo base queda sujeto a los Gemma Terms of Use, con restricciones adicionales para uso comercial.
- Repositorio sin descargas ni validacion comunitaria en el momento de la consulta; riesgo de mantenimiento y soporte limitado.
- No se documentan idiomas soportados ni comportamiento multilingue del vector.
- El dato de "parametros de pesos completos" del Hub (180.480) no es coherente con un modelo de 12B y debe tratarse como no fiable.

## Enlaces

- Hugging Face: https://huggingface.co/mdh-1011/MDH-Humanizer-12B-CV
- Modelo base: https://huggingface.co/google/gemma-3-12b-it
- `llama.cpp` (backend con soporte de control vectors): https://github.com/ggml-org/llama.cpp
