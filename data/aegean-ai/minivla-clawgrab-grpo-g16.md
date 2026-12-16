# aegean-ai/minivla-clawgrab-grpo-g16

## Resumen

`aegean-ai/minivla-clawgrab-grpo-g16` es un checkpoint de un modelo de vision-lenguaje-accion (VLA) llamado PicoVLA-D, ajustado mediante GRPO (Group Relative Policy Optimization) frente a una recompensa de entrega dispersa, con G = 16 y 400.000 pasos de entorno, partiendo de una politica de clonado de comportamiento (behavioral cloning). El autor es la organizacion `aegean-ai` y el repositorio se publica bajo licencia Apache 2.0 con formato de pesos safetensors.

El modelo pertenece a la familia MiniVLA, orientada a control robotico a partir de observaciones visuales y de lenguaje. Su relevancia radica en que documenta un caso concreto de ajuste por refuerzo sobre una politica VLA preentrenada, un enfoque cada vez mas habitual para mejorar tareas con recompensas escasas (aqui, "clawgrab" y entrega de objetos) sin anadir demostraciones humanas adicionales.

La informacion publicada es muy limitada: la model card apenas contiene una frase descriptiva y una tabla con una metrica llamada `history` cuyo valor es una lista de 9 elementos sin detallar. No se especifican arquitectura, contexto, idiomas ni datos de entrenamiento, por lo que muchos campos de esta ficha quedan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-lenguaje-accion) de la familia MiniVLA/PicoVLA-D; detalles internos no disponibles |
| Parametros totales | 915.853 (segun metadatos del Hub; el tamano del repo figura como 0.0 GB, lo que sugiere pesos no subidos o muy ligeros) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint corresponde a PicoVLA-D, un modelo de la familia MiniVLA que combina entrada visual y de lenguaje para producir acciones de control. La model card indica que se parte de una politica de clonado de comportamiento y se aplica GRPO (Group Relative Policy Optimization) con G = 16 durante 400.000 pasos de entorno, optimizando una recompensa de entrega dispersa ("sparse delivery reward"). El nombre del repositorio, `clawgrab`, sugiere una tarea de agarre y entrega con una pinza o garra.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, el backbone de vision-lenguaje, el mecanismo de fusion multimodal ni innovaciones tecnicas concretas (por ejemplo, decodificacion especulativa o atencion lineal). La unica metrica reportada es `history`, una lista de 9 valores sin unidades ni descripcion.

## Capacidades

- Control robotico guiado por vision y lenguaje (politica VLA) en tareas de agarre y entrega.
- Ajuste por refuerzo con GRPO sobre una politica de clonado de comportamiento, orientado a recompensas dispersas.
- Generacion de acciones a partir de observaciones visuales (segun la naturaleza VLA del modelo).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento (thinking), vision o audio adicionales: no disponibles.

## Casos de uso

- Manipulacion robotica en laboratorio: el modelo puede servir como politica de control para una garra que debe localizar, agarrar y entregar objetos, aprovechando el ajuste GRPO sobre recompensa de entrega.
- Investigacion en aprendizaje por refuerzo para robotica: util como checkpoint de referencia para reproducir o comparar el efecto de GRPO con G = 16 frente a la politica base de behavioral cloning.
- Simulacion de tareas pick-and-place: integrable en entornos simulados para evaluar politicas VLA antes de transferirlas a hardware real.
- Generacion de datos de evaluacion: al estar entrenado con recompensa de entrega dispersa, puede emplearse para estudiar curvas de exito en tareas con recompensas escasas.
- Benchmark interno de frameworks VLA: sirve como caso de prueba para pipelines de evaluacion de modelos MiniVLA bajo licencia Apache 2.0.
- Prototipado academico: por su tamano reducido (menos de un millon de parametros reportados), es adecuado para experimentos docentes o de validacion de metodologia GRPO en robotica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye una metrica llamada `history` con una lista de 9 valores sin descripcion, unidades ni comparativa con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 915.853 parametros reportados, el requisito seria minimo (del orden de megabytes), pero el tamano del repo figura como 0.0 GB y no se confirma que los pesos esten efectivamente publicados.
- GPU recomendadas: no disponible; por tamano, cualquier GPU consumer seria suficiente si los pesos estan completos.
- Compatibilidad con GPU consumer: previsiblemente si, aunque no hay datos confirmados.
- Opciones de despliegue: no disponible (no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar este checkpoint con alternativas concretas de la familia MiniVLA u otras politicas VLA, ya que la informacion publicada no incluye arquitectura detallada, benchmarks ni contexto. Se indica "no disponible".

## Limitaciones y advertencias

- Informacion muy escasa: la model card no documenta arquitectura, datos de entrenamiento ni evaluacion, lo que dificulta validar su comportamiento en produccion.
- El tamano del repositorio figura como 0.0 GB, por lo que no esta confirmado que los pesos esten disponibles para descarga.
- El modelo esta especializado en una tarea concreta (agarre y entrega, "clawgrab"); no se espera que generalice a otras tareas roboticas sin reentrenamiento.
- Riesgo de alucinacion en componentes de lenguaje: no evaluable con la informacion disponible.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; conviene revisar obligaciones de distribucion de avisos de licencia.
- Caveat para produccion: al tratarse de un checkpoint de investigacion con 35 descargas y sin likes, no hay evidencia de uso industrial ni de soporte del autor.

## Enlaces

- Hugging Face: https://huggingface.co/aegean-ai/minivla-clawgrab-grpo-g16
