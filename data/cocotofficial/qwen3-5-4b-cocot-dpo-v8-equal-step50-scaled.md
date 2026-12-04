# cocotofficial/Qwen3.5-4B-CoCoT-DPO-v8-equal-Step50-Scaled

## Resumen

Qwen3.5-4B-CoCoT-DPO-v8-equal-Step50-Scaled es un ajuste fino del modelo base Qwen/Qwen3.5-4B publicado por el usuario cocotofficial en Hugging Face. Se trata de un checkpoint de inferencia en BF16 obtenido tras aplicar una época de DPO (Direct Preference Optimization) con actualización de todos los parámetros sobre la política original v8-equal Step 50, durante 31 actualizaciones del optimizador. El modelo está especializado en una tarea muy concreta: recibir imágenes de referencia y generar código de reconstrucción en Three.js.

La relevancia de esta ficha es limitada y conviene ser transparente: no es un modelo de propósito general, sino un experimento de ajuste con preferencias sobre un modelo multimodal de 4B (5.174.964.736 parámetros reales según los pesos en safetensors). El conjunto de entrenamiento es pequeño (279 pares de preferencia sobre 123 prompts distintos, con un split de validación de 79 pares sobre 34 prompts), lo que sugiere un ajuste muy dirigido a un dominio específico: la generación de escenas 3D a partir de imágenes.

La licencia Apache 2.0 facilita su reutilización, pero la ausencia de documentación sobre idiomas, cuantizaciones o benchmarks limita su evaluación rigurosa. Está pensado para desarrolladores que trabajen en pipelines de imagen-a-código Three.js y quieran experimentar con un modelo pequeño ajustado por DPO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de Qwen3.5-4B; detalles internos no disponibles |
| Parametros totales | 5.174.964.736 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer multimodal capaz de procesar imagen y texto (pipeline image-text-to-text). Sobre esa base se aplicó un ajuste fino con DPO de parámetros completos durante una época, lo que se tradujo en 31 actualizaciones del optimizador. El conjunto de preferencias consta de 279 pares sobre 123 prompts distintos para entrenamiento y 79 pares sobre 34 prompts para validación. El objetivo declarado es que el modelo genere código Three.js que reconstruya la escena mostrada en una imagen de referencia.

No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición del dataset original, ni sobre innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.). El checkpoint publicado es de inferencia en BF16 y está etiquetado con los tags cocot, dpo y threejs, lo que confirma su especialización en la tarea de reconstrucción 3D vía código.

## Capacidades

- Generación de código Three.js a partir de imágenes de referencia (capacidad principal y objetivo del ajuste).
- Procesamiento multimodal imagen-texto heredado del modelo base Qwen3.5-4B.
- Generación de texto conversacional (tag conversational).
- Razonamiento multi-paso limitado al dominio de reconstrucción de escenas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente autónomo: no disponible.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Modo thinking explícito: no disponible.

## Casos de uso

- Reconstrucción automática de escenas 3D: dado un render o una fotografía de una escena, el modelo genera código Three.js que reproduce geometrías, materiales y luces básicas; es el caso de uso central para el que fue entrenado.
- Prototipado rápido de escenas web: un desarrollador puede subir una captura de una escena y obtener un esqueleto de código Three.js para iterar manualmente, ahorrando el trabajo inicial de modelado.
- Generación de demos interactivas: integrado en un pipeline que recibe imágenes de producto o maquetas y produce visualizaciones 3D embebibles en navegador.
- Herramienta educativa: para enseñar conceptos de Three.js generando ejemplos a partir de imágenes de referencia y comparando la salida con la escena original.
- Automatización de tareas de conversión 2D a 3D en estudios pequeños: sustituye parte del trabajo manual de traducción de bocetos a código en proyectos de visualización web.
- Investigación sobre DPO en dominios estrechos: sirve como caso de estudio de ajuste por preferencias con datasets pequeños (279 pares) sobre modelos multimodales de 4B, útil para replicar metodologías.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 10-11 GB solo para pesos (5.174.964.736 parámetros × 2 bytes), más overhead de activaciones y del codificador visual; se recomienda al menos 16 GB para trabajar con comodidad.
- En cuantización de 8 bits: aproximadamente 5-6 GB de pesos; en 4 bits: alrededor de 3 GB, aunque no se han publicado versiones GGUF ni cuantizadas oficiales.
- GPU recomendadas: A100 40 GB, H100 o L40S para producción; RTX 4090 (24 GB) o RTX 3090 (24 GB) para desarrollo en BF16.
- Cabe en GPU de consumo: sí, en tarjetas con 16-24 GB en BF16; en 8 GB solo con cuantización agresiva no oficial.
- Opciones de despliegue: transformers (soporte nativo declarado), vLLM y TGI si el modelo base Qwen3.5-4B está soportado por esas herramientas; llama.cpp/Ollama requerirían conversión a GGUF no publicada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-CoCoT-DPO-v8-equal-Step50-Scaled | 5,17 B | no disponible | Imagen a código Three.js | Apache 2.0 | Hugging Face (28 descargas) |
| Qwen/Qwen3.5-4B (base) | ~4 B (nominal) | no disponible | Multimodal generalista | no disponible en esta ficha | Hugging Face |
| Alternativas de imagen a código 3D | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para establecer una comparativa cuantitativa con modelos de la misma categoría; los datos de benchmarks del modelo base y de alternativas no se han proporcionado.

## Limitaciones y advertencias

- Dataset de preferencias muy pequeño (279 pares, 123 prompts): el ajuste DPO puede sobreajustar al estilo de esas escenas y generalizar mal a imágenes fuera de distribución.
- Sesgos conocidos: no documentados, pero al derivar de un modelo base sin información de composición de datos no se pueden descartar sesgos heredados.
- Riesgo de alucinación: alto en la generación de código Three.js, ya que puede producir APIs inexistentes o geometrías que no corresponden a la imagen de referencia.
- Limitaciones de idioma y contexto: no se declaran idiomas soportados ni longitud de contexto, lo que impide garantizar un comportamiento multilingüe o conversaciones largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen3.5-4B y de los datos de preferencia utilizados.
- Caveat para producción: con 28 descargas y 0 likes, el modelo carece de validación comunitaria; no se han publicado evaluaciones cuantitativas ni comparativas, por lo que su uso en producción debería ir precedido de una evaluación propia.
- El checkpoint es de inferencia en BF16; no hay versiones cuantizadas oficiales, lo que limita el despliegue en hardware modesto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cocotofficial/Qwen3.5-4B-CoCoT-DPO-v8-equal-Step50-Scaled
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper de DPO (referencia metodológica): https://arxiv.org/abs/2305.18290
- Documentación de Three.js: https://threejs.org/docs/
- No se han encontrado en la búsqueda web papers, blogs, repositorios o demos adicionales específicos de este modelo.
