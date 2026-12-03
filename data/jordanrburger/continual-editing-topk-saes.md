# jordanrburger/continual-editing-topk-saes

## Resumen

`continual-editing-topk-saes` es un repositorio de investigación publicado por el usuario jordanrburger en Hugging Face que no contiene un modelo de lenguaje de propósito general, sino un banco de pruebas ("toy benchmark") de bajo coste computacional para estudiar el aprendizaje continuo y la edición de modelos. El artefacto central es un transformer de dos capas y 420.480 parámetros que se entrena en menos de un minuto en CPU, junto con los sparse autoencoders (SAE) top-k utilizados por una de las variantes de edición evaluadas. El problema que aborda es el olvido catastrófico: cómo enseñar hechos nuevos a una red entrenada sin degradar los que ya conocía.

El repositorio acompaña a otros tres lanzamientos relacionados del mismo autor (`gemma3-270m-continual-memory`, `qwen2.5-1.5b-continual-memory` y `snn-e1-spiking-ffn`) y se centra en una pregunta concreta: cuando los hechos nuevos se incorporan a neuronas añadidas en una capa congelada, ¿ayuda describir los hechos antiguos mediante las características de un SAE para proteger esas neuronas nuevas? La conclusión del autor es matizada: en el juguete la protección con SAE funciona ligeramente mejor que una estimación de covarianza, pero al escalar a Gemma 3 270M la ventaja desaparece y las características individuales de los SAE no son estables entre semillas.

Es relevante ahora porque documenta un resultado negativo reproducible en interpretabilidad mecanicista y edición de modelos, y porque pone a disposición de la comunidad un entorno de evaluación rápido y barato donde contrastar hipótesis antes de gastar recursos en modelos grandes. No debe confundirse con un modelo desplegable: es material de investigación sobre mecanismos internos y reglas de actualización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de dos capas (modelo de juguete) con SAE top-k asociados; el repositorio también documenta experimentos sobre Gemma 3 270M |
| Parámetros totales | 420.480 (transformer de juguete) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors; librería pytorch |
| Tamaño del repositorio | 0,1 GB |
| Descargas | 79 |
| Likes | 0 |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

El componente central es un transformer de dos capas con 420.480 parámetros, diseñado para entrenarse en menos de un minuto en CPU. El banco de pruebas define una tarea de memorización de hechos: el modelo aprende dónde viven 400 personas y después se le enseñan 50 personas nuevas que residen en las mismas ciudades, de modo que los hechos nuevos compiten por la misma maquinaria interna que los antiguos. Sobre esta base se comparan varias reglas de actualización: fine-tuning completo, elastic weight consolidation, una proyección de gradiente simplificada, una versión simplificada de AlphaEdit y variantes de neuronas añadidas con distintas protecciones (covarianza, ejemplos almacenados y reconstrucciones de un SAE top-k).

El autor advierte explícitamente de que la incorporación de neuronas nuevas en la última capa de un modelo congelado no es un método nuevo: corresponde a Transformer-Patcher (Huang et al., 2023) y CaliNet (Dong et al., 2022). Lo que se evalúa aquí es una elección interna de ese método, la forma de proteger las neuronas añadidas. Los baselines del juguete están entrenados con Adam en lugar de con los métodos cerrados publicados, por lo que la tabla del juguete no ordena los métodos originales. La validación a escala se realiza sobre Gemma 3 270M con 100 ediciones secuenciales del benchmark CounterFact, comparando AlphaEdit en distintas capas y configuraciones frente a las variantes de neuronas añadidas.

## Capacidades

- No es un modelo generativo de propósito general: no está pensado para generar texto, razonar ni responder preguntas.
- Sirve como banco de pruebas reproducible para comparar reglas de actualización bajo olvido catastrófico.
- Incluye los sparse autoencoders top-k empleados por una de las variantes de protección de neuronas.
- Permite reproducir el protocolo de edición secuencial sobre Gemma 3 270M con el benchmark CounterFact (100 ediciones).
- Soporta evaluación de retención de hechos nuevos, generalización a reformulaciones, preservación de hechos no relacionados y coste en texto ordinario (nats).
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento.
- Capacidades multilingües: no disponibles; el repositorio declara únicamente inglés.

## Casos de uso

- Investigación en olvido catastrófico: el transformer de juguete permite ejecutar barridos de hiperparámetros y comparar reglas de actualización en menos de un minuto por ejecución en CPU, algo inviable con modelos grandes.
- Validación de hipótesis antes de escalar: una idea sobre protección de neuronas añadidas puede probarse primero en el juguete y después contrastarse en Gemma 3 270M con el protocolo CounterFact incluido.
- Estudio de estabilidad de características en SAE: el repositorio documenta que dos SAE entrenados con semillas distintas comparten menos del 2 % de sus características, lo que sirve como caso práctico para diseñar experimentos de estabilidad de diccionarios.
- Reproducción de resultados negativos: útil para grupos que quieran verificar de forma independiente la conclusión de que la protección con SAE no supera a una estimación de covarianza a escala de modelo de lenguaje.
- Docencia en interpretabilidad mecanicista: el coste mínimo (0,1 GB, entrenamiento en CPU) lo hace adecuado para prácticas donde el alumnado modifique la regla de actualización y observe el efecto sobre la retención.
- Comparación de métodos de edición: el repositorio incluye implementaciones de referencia de EWC, proyección de gradiente, AlphaEdit simplificado y neuronas añadidas, reutilizables como línea base en experimentos propios.

## Benchmarks y rendimiento

Resultados del juguete (puntos de precisión perdidos sobre las 400 personas originales tras aprender 50 nuevas en las mismas ciudades; 5 semillas; menor es mejor):

| Regla de actualización | Qué se entrena | Puntos perdidos (media ± DE) |
|---|---|---:|
| Fine-tuning completo | todos los pesos | 22,42 ± 6,59 |
| Elastic weight consolidation | todos los pesos con penalización | 14,92 ± 7,73 |
| Proyección de gradiente (aproximación) | 13 matrices de pesos | 4,34 ± 2,79 |
| AlphaEdit (aproximación) | 2 matrices de pesos | 1,26 ± 0,83 |
| Neuronas añadidas, protección por covarianza | 256 neuronas nuevas, modelo congelado | 0,92 ± 0,71 |
| Neuronas añadidas, protección con ejemplos almacenados | 256 neuronas nuevas, modelo congelado | 0,10 ± 0,20 |
| Neuronas añadidas, protección con SAE | 256 neuronas nuevas, modelo congelado | 0,05 ± 0,09 |

Resultados sobre Gemma 3 270M (100 ediciones de CounterFact aplicadas secuencialmente; 3 secuencias):

| Método | Hecho nuevo recordado | Recordado al reformular | Hechos no relacionados intactos | Puntuación combinada | Primeras 10 ediciones correctas al final | Coste en texto ordinario (nats) |
|---|---:|---:|---:|---:|---:|---:|
| AlphaEdit en capas 4–7, promediado por contexto | 1,000 | 0,837 | 0,740 | 0,846 | 1,000 | +0,071 |
| AlphaEdit en capas 4–7 | 1,000 | 0,793 | 0,745 | 0,832 | 1,000 | +0,022 |
| AlphaEdit en capa 6 | 0,973 | 0,567 | 0,769 | 0,731 | 0,933 | +0,026 |
| Neuronas añadidas en capa 6, protección con SAE | 0,690 | 0,480 | 0,564 | 0,564 | 0,467 | +0,023 |
| Neuronas añadidas en capa 17, protección con SAE | 0,533 | 0,467 | 0,559 | 0,513 | 0,467 | +0,059 |
| Neuronas añadidas en capa 17, protección por covarianza | 0,523 | 0,443 | 0,564 | 0,504 | 0,367 | +0,209 |

## Requisitos de hardware

- El transformer de juguete se entrena en menos de un minuto en CPU; no requiere GPU.
- El repositorio ocupa 0,1 GB, por lo que cabe holgadamente en cualquier disco y en memoria RAM convencional.
- Los experimentos sobre Gemma 3 270M requieren cargar ese modelo aparte; el repositorio no incluye sus pesos.
- VRAM estimada para inferencia del juguete: no disponible (no se documenta; por tamaño, del orden de megabytes).
- GPU recomendadas para los experimentos con Gemma 3 270M: no disponible en la información proporcionada.
- Opciones de despliegue: no aplica como modelo servible; los artefactos son pesos en safetensors para cargar con PyTorch.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| continual-editing-topk-saes (este) | 420.480 (juguete) | no disponible | Edición de modelos y SAE top-k | MIT | Hugging Face |
| gemma3-270m-continual-memory | no disponible | no disponible | Memoria externa junto al modelo congelado | no disponible | Hugging Face |
| qwen2.5-1.5b-continual-memory | no disponible | no disponible | Memoria externa junto al modelo congelado | no disponible | Hugging Face |
| snn-e1-spiking-ffn | no disponible | no disponible | Neuronas spiking en la FFN de un modelo pequeño | no disponible | Hugging Face |

## Limitaciones y advertencias

- No es un modelo de propósito general: no debe usarse para generación de texto, asistentes ni tareas de producción.
- El ranking de métodos del juguete se invirtió al pasar a Gemma 3 270M: AlphaEdit superó claramente a las neuronas añadidas, de modo que las conclusiones del juguete no se transfieren sin validación.
- La protección con SAE no superó a una estimación de covarianza a escala de modelo de lenguaje.
- Las características individuales de los SAE no son estables: dos SAE entrenados sobre el mismo modelo con semillas distintas comparten menos del 2 % de sus características.
- Los baselines del juguete usan Adam en lugar de los métodos cerrados publicados, por lo que la tabla del juguete no ordena los métodos originales.
- El método de neuronas añadidas no es nuevo (Transformer-Patcher, CaliNet); el repositorio evalúa solo una elección interna.
- Idioma declarado: únicamente inglés; no hay datos sobre sesgos, alucinación ni comportamiento multilingüe.
- Licencia MIT: permite uso comercial y modificación, pero al ser material de investigación no hay garantías de idoneidad para producción.
- El repositorio tiene 79 descargas y 0 likes, por lo que la validación externa por parte de la comunidad es todavía muy limitada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jordanrburger/continual-editing-topk-saes
- gemma3-270m-continual-memory: https://huggingface.co/jordanrburger/gemma3-270m-continual-memory
- qwen2.5-1.5b-continual-memory: https://huggingface.co/jordanrburger/qwen2.5-1.5b-continual-memory
- snn-e1-spiking-ffn: https://huggingface.co/jordanrburger/snn-e1-spiking-ffn
- Transformer-Patcher (Huang et al., 2023): https://arxiv.org/abs/2301.09785
- CaliNet (Dong et al., 2022): https://arxiv.org/abs/2210.03329
- Referencias adicionales citadas en los tags del repositorio: arxiv:2405.14768, arxiv:2211.11031, arxiv:2312.11795, arxiv:2606.26629, arxiv:2605.25525, arxiv:2410.02355, arxiv:2406.04093, arxiv:2501.16615, arxiv:2410.04332, arxiv:2103.09762, arxiv:2212.09849, arxiv:1612.00796, arxiv:2012.14913, arxiv:2606.19679, arxiv:2202.05262, arxiv:2210.07229, arxiv:2408.07413, arxiv:2503.21676, arxiv:2310.14152, arxiv:2610.17713, arxiv:2605.28649
