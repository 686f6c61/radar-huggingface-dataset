# gatheluck/siglip2-giant-mnist-probes

## Resumen

SigLIP 2 Giant MNIST probes es un conjunto de dos cabezas de clasificación (probes) entrenadas sobre un codificador de visión SigLIP 2 Giant congelado, publicado por el equipo Vision Model Baselines de gatheluck. No se trata de un modelo generativo ni de un modelo de lenguaje: son clasificadores de dígitos escritos a mano (MNIST, 10 clases) que sirven como referencia reproducible para comparar estrategias de adaptación sobre un backbone visual de gran tamaño. El repositorio contiene únicamente los tensores entrenables de cada probe, no los pesos del codificador, que deben obtenerse por separado del checkpoint oficial de Google.

La relevancia es metodológica: el proyecto Vision Model Baselines publica comparaciones controladas de técnicas de probing (linear probing y attentive probing) sobre encoders congelados, con semillas fijas y evaluación sobre el split de test oficial de 10.000 imágenes. Los resultados reportados son 96,91 % de top-1 para el probe lineal y 99,04 % para el probe atentivo, tras 100 épocas de entrenamiento sobre las 60.000 imágenes de entrenamiento de MNIST.

El modelo base es google/siglip2-giant-opt-patch16-384, un codificador visión-lenguaje SigLIP 2 en variante Giant con parches de 16 píxeles y resolución nativa de 384. Los probes consumen entradas de 224 × 224 con la normalización original de SigLIP. La licencia del material entrenado por el equipo es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Probes sobre encoder de vision SigLIP 2 Giant congelado; LP = capa lineal sobre feature MAP pooled L2-normalizada de 1.536 dimensiones; AP = bloque cross-attention/MLP con 32 queries aprendidas y 8 cabezas sobre tokens de parche proyectados a 512 |
| Parametros totales | No disponible (el repo solo contiene los tensores entrenables de cada probe; el encoder se obtiene aparte) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificacion de imagenes) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (tarea de vision, sin componente de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Cada probe se entrena sobre un codificador SigLIP 2 Giant congelado. El probe lineal aplica una capa lineal entrenable sobre la característica MAP pooled de 1.536 dimensiones, previamente normalizada en L2. El probe atentivo proyecta los últimos tokens de parche a anchura 512, aplica un bloque de cross-attention y MLP con pre-layer normalization, 32 queries aprendidas y 8 cabezas de atención, promedia las salidas de las queries y aplica un clasificador entrenable. La entrada en ambos casos es de 224 × 224 con la normalización de imagen original de SigLIP (media y desviación típica de 0,5 por canal RGB).

El entrenamiento usó las 60.000 imágenes del split de entrenamiento de MNIST, semilla 0 y 100 épocas; la evaluación se realizó sobre el split oficial de test de 10.000 imágenes. Las cifras reportadas corresponden a la evaluación de la última época de ejecuciones archivadas. El export de tensores se verificó comparando byte a byte cada tensor con el checkpoint de entrenamiento y comprobando que el checkpoint original y el probe recargado producían logits idénticos en las 10 clases sobre tres imágenes reales de test de clases distintas.

## Capacidades

- Clasificación de imágenes de dígitos manuscritos en 10 clases (0 a 9), con salidas ordenadas por etiqueta.
- Linear probing sobre características MAP pooled del encoder SigLIP 2 Giant.
- Attentive probing con mecanismo de queries aprendidas sobre tokens de parche.
- Inferencia con encoder congelado: solo se ejecutan los parámetros entrenables del probe.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No incluye modo thinking, visión general más allá de clasificación, ni audio.

## Casos de uso

- Referencia reproducible para comparar técnicas de probing: sirve como línea base controlada (semilla fija, split oficial) para evaluar linear probing frente a attentive probing sobre un encoder visual grande.
- Validación de pipelines de adaptación con encoder congelado: permite comprobar que un pipeline de carga de safetensors, congelación del encoder y entrenamiento de cabezas produce resultados comparables a los publicados.
- Docencia y experimentación en visión por computador: MNIST es un conjunto pequeño y bien conocido, lo que facilita reproducir el flujo completo de entrenamiento y evaluación en pocas horas.
- Pruebas de integración de SigLIP 2 Giant: los probes permiten verificar que la versión fija del encoder oficial se carga y produce características correctas antes de escalar a tareas mayores.
- Benchmark interno de infraestructura: al ser una tarea ligera con métricas claras (top-1), resulta útil para validar entornos de entrenamiento e inferencia y detectar regresiones en el pipeline.
- Estudio de la brecha entre técnicas de adaptación: la diferencia de más de dos puntos entre LP y AP sobre la misma representación congelada ofrece un caso concreto para analizar cuándo merece la pena una cabeza atentiva.

## Benchmarks y rendimiento

| Probe | Test top-1 accuracy | Checkpoint |
|---|---:|---|
| Linear (LP) | 96,91 % | weights/linear-seed-0.safetensors |
| Attentive (AP) | 99,04 % | weights/attentive-seed-0.safetensors |

Cifras de la última época tras 100 épocas de entrenamiento, sobre el split oficial de test de 10.000 imágenes de MNIST. No se han publicado en la información disponible resultados comparativos con otros modelos en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del codificador SigLIP 2 Giant, que se carga por separado y es el componente dominante en memoria.
- GPU recomendadas: no disponible; el coste real lo determina el encoder de gran tamaño, no los probes.
- Encaje en GPU de consumo: no disponible; los probes son ligeros, pero el encoder Giant condiciona el requisito.
- Opciones de despliegue: carga mediante safetensors y PyTorch según el ejemplo de la model card; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a esta tarea).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gatheluck/siglip2-giant-mnist-probes (LP) | No disponible | No aplica | 96,91 % top-1 en MNIST | MIT | Hugging Face |
| gatheluck/siglip2-giant-mnist-probes (AP) | No disponible | No aplica | 99,04 % top-1 en MNIST | MIT | Hugging Face |
| Otras variantes del proyecto Vision Model Baselines | No disponible | No aplica | No disponible en esta ficha | No disponible | No disponible |

No se dispone de datos de modelos comparables adicionales en la información proporcionada.

## Limitaciones y advertencias

- Solo clasifica dígitos MNIST; no es un modelo de propósito general ni un modelo de lenguaje.
- El repositorio no incluye el codificador: es imprescindible obtener la versión fija oficial de google/siglip2-giant-opt-patch16-384, y una versión distinta puede invalidar los resultados.
- Los probes esperan entradas de 224 × 224 con la normalización original de SigLIP (media y desviación típica de 0,5 por canal); desviarse de este preprocesado degrada la precisión.
- Las cifras reportadas provienen de ejecuciones archivadas; la verificación de export solo cubrió tres imágenes de test, no el conjunto completo.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de clasificación errónea en dígitos ambiguos o con dominio visual distinto al de MNIST.
- Sesgos conocidos: no documentados en la información disponible; MNIST es un conjunto acotado y poco representativo de escritura real.
- Licencia MIT para los parámetros entrenados por el equipo; el encoder y el dataset deben obtenerse de sus proveedores y respetar sus condiciones.
- No apto para producción como clasificador de dígitos del mundo real sin reentrenamiento o validación sobre datos propios.

## Enlaces

- Hugging Face: https://huggingface.co/gatheluck/siglip2-giant-mnist-probes
- Modelo base: https://huggingface.co/google/siglip2-giant-opt-patch16-384
- Versión fija del encoder: https://huggingface.co/google/siglip2-giant-opt-patch16-384/tree/1c8015dd461630ba471a9e1a382c80dbb8d3a0a0
- Proyecto Vision Model Baselines: https://gatheluck.github.io/VisionModelBaselines/#figure-five
- Pesos lineales: weights/linear-seed-0.safetensors
- Pesos atentivos: weights/attentive-seed-0.safetensors
- Configuración de tarea: task_config.json
- Licencia: LICENSE
- Créditos: NOTICE
