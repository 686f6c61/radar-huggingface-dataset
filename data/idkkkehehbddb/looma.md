# Idkkkehehbddb/Looma

## Resumen

Looma es un modelo de la librería `transformers.js` orientado a tareas de *question answering* en el ámbito legal, publicado por el usuario Idkkkehehbddb el 25 de diciembre de 2026 bajo licencia Apache 2.0. El repositorio declara etiquetas de idioma (en, be, bn, hi, sq), un pipeline de `question-answering` y una familia de modelos base poco convencional: `jeoncwcw/MoCA4D`, `Jeongyeon/donut_ch_ticket`, `circulus/kobart-trans-jeolla-v1` y `Jeolnighty/sen`, este último marcado como base de ajuste fino.

La ficha del repositorio es extremadamente escueta: no incluye descripción textual, arquitectura ni métricas propias más allá de `exact_match` e `AIML-TUDA/IsomorphicPerturbationTesting` en los metadatos, y declara dos *datasets* de entrenamiento muy dispares (`JiayuLei/RadGenome-Brain_MRI` y `johnsutor/MuJoCoPickAndPlace-v1`), lo que resulta llamativo para un modelo etiquetado como legal. El modelo no registra descargas y cuenta con un único *like*, y los metadatos apuntan a una *new_version* (modelo posterior) denominada `jesdga/Mistral-5-Nano-Basalt`.

Su relevancia actual es limitada pero no nula: sirve como ejemplo de publicación de pesos en formato compatible con `transformers.js` para despliegue en navegador o entornos JavaScript, y su licencia permitiva permite reutilizarlo sin restricciones comerciales. No obstante, la información pública disponible no permite validar su calidad, su origen real de entrenamiento ni su comportamiento en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, be, bn, hi, sq |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (libreria transformers.js) |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura (transformer, MoE, SSM o híbrida) en la información publicada. El modelo se distribuye a través de la librería `transformers.js`, lo que sugiere pesos exportables o compatibles con inferencia en JavaScript (ONNX u equivalente), pero el repositorio no especifica la arquitectura subyacente ni el tamaño.

Respecto al entrenamiento, los metadatos declaran dos *datasets* de origen: `JiayuLei/RadGenome-Brain_MRI` (imágenes de resonancia magnética cerebral) y `johnsutor/MuJoCoPickAndPlace-v1` (simulación robótica MuJoCo). No consta el número de tokens, la composición del córpus, la presencia de RLHF/DPO ni innovaciones técnicas destacables. Los modelos base declarados son muy heterogéneos (`MoCA4D`, `donut_ch_ticket`, `kobart-trans-jeolla-v1`, `sen`), lo que impide inferir un linaje de entrenamiento coherente.

## Capacidades

- Respuesta a preguntas (*question answering*) como pipeline principal declarado.
- Generación de texto y procesamiento de documentos en inglés.
- Capacidades multilingües parciales según la lista de idiomas: inglés, bielorruso, bengalí, hindi y albanés.
- Orientado al ámbito legal según la etiqueta `legal`.
- Compatibilidad con inferencia mediante `transformers.js`, lo que permite ejecución en navegador o Node.js.
- No consta soporte de *tool calling*, razonamiento multi-paso, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think).

## Casos de uso

- **Consulta de cláusulas contractuales**: el modelo puede emplearse para responder preguntas concretas sobre textos legales cargados como contexto en el pipeline `question-answering`, siempre que el tamaño de entrada encaje en la ventana no especificada.
- **Extracción de respuestas en formularios jurídicos**: integración en una interfaz web mediante `transformers.js` para responder preguntas frecuentes sobre documentos legales sin salir del navegador.
- **Asistente documental en JavaScript**: al distribuirse para `transformers.js`, encaja en aplicaciones Node.js o frontend que no pueden desplegar Python ni llamar a APIs externas.
- **Primera capa de atención en portales legales**: filtrado y respuesta a preguntas de usuarios sobre normativa o templates, con derivación a humano cuando la confianza sea baja.
- **Prototipado académico multilingüe**: por su cobertura de idiomas (bengalí, hindi, albanés, bielorruso), puede usarse en experimentos de QA en escenarios con esos idiomas, aunque sin garantías de calidad.
- **Ejemplo didáctico de despliegue transformers.js**: el repositorio puede servir como plantilla para enseñar a exportar y consumir modelos en JavaScript.
- **Análisis documental en entornos sin GPU**: al no declarar requisitos de hardware, puede intentarse en CPU, siempre con validación previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los metadatos mencionan las métricas `exact_match` y `AIML-TUDA/IsomorphicPerturbationTesting`, pero no se proporcionan valores numéricos ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible, al no declararse el tamaño del modelo.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no determinable.
- Opciones de despliegue: `transformers.js` (navegador o Node.js). Otras opciones como vLLM, llama.cpp, Ollama o TGI no están documentadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Looma | no disponible | no disponible | sin benchmarks | apache-2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay modelos directamente comparables documentados en la información proporcionada.

## Limitaciones y advertencias

- La model card no contiene descripción, arquitectura ni procedencia de datos coherente con la etiqueta `legal`.
- Los *datasets* citados (imágenes MRI y simulación robótica) no guardan relación evidente con cuestiones jurídicas, lo que genera dudas sobre la naturaleza real del modelo y su entrenamiento.
- Los modelos base declarados son heterogéneos y poco documentados, lo que dificulta estimar su comportamiento.
- Riesgo alto de alucinación y de respuestas incorrectas en dominio legal: no puede usarse como fuente de asesoramiento jurídico.
- No se puede verificar el tamaño, contexto ni rendimiento; no es apto para producción sin evaluación propia.
- Aunque la licencia Apache 2.0 permite uso comercial, el autor no ofrece garantías ni soporte.
- El repositorio presenta 0 descargas y 1 *like*, sin evidencia de uso reproducible.
- Existe una `new_version` declarada (`jesdga/Mistral-5-Nano-Basalt`), por lo que este modelo podría estar obsoleto y se recomienda evaluar la versión posterior.

## Enlaces

- Hugging Face: https://huggingface.co/Idkkkehehbddb/Looma
- `transformers.js`: https://huggingface.co/docs/transformers.js
- Dataset `JiayuLei/RadGenome-Brain_MRI`: https://huggingface.co/datasets/JiayuLei/RadGenome-Brain_MRI
- Dataset `johnsutor/MuJoCoPickAndPlace-v1`: https://huggingface.co/datasets/johnsutor/MuJoCoPickAndPlace-v1
- Modelo base `Jeolnighty/sen`: https://huggingface.co/Jeolnighty/sen
- Nueva versión declarada: https://huggingface.co/jesdga/Mistral-5-Nano-Basalt
