# gatheluck/raev2-k7-nyuv2-attentive-probe-rank0

## Resumen

RAEv2 K7 con características de DINOv3-L sobre estimación de profundidad NYUv2 es un conjunto de sondas atentivas (attentive probes) entrenadas por el equipo Vision Model Baselines, publicado bajo el identificador `gatheluck/raev2-k7-nyuv2-attentive-probe-rank0`. No se trata de un modelo generativo completo, sino de los parámetros entrenados de una sonda de lectura que se acopla a un codificador congelado DINOv3-L para resolver la tarea de estimación de profundidad monocular sobre el conjunto de datos NYUv2.

El componente principal es un mecanismo de lectura K7 que promedia las características de parches de las capas 11, 13, 15, 17, 19, 21 y 23 (indexadas desde cero) del codificador DINOv3-L, y añade la media espacial de la capa 23. Ni el decodificador RAEv2 ni el transformer de difusión se utilizan en esta variante, lo que convierte el artefacto en un banco de pruebas ligero para evaluar la calidad de las representaciones del codificador congelado.

El modelo es relevante como línea base reproducible para investigación en estimación de profundidad y para estudiar el comportamiento de sondas atentivas sobre características congeladas de DINOv3. El repositorio no contiene los pesos del codificador, que deben descargarse por separado, y su tamaño es de 0,0 GB, coherente con un artefacto de solo parámetros de sonda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sonda atentiva (attentive probe) con adaptador espacial sobre codificador DINOv3-L congelado; lectura K7 sobre capas 11, 13, 15, 17, 19, 21 y 23 |
| Parametros totales | no disponible (solo se publican los parametros entrenados de la sonda; el codificador DINOv3-L se carga aparte) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; procesa imágenes, no secuencias de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantización publicada) |
| Idiomas soportados | no disponible (tarea de visión, sin procesamiento de lenguaje) |
| Licencia | other, con licencia nombrada dinov3 (DINOv3 License) |
| Formato de pesos | safetensors (un fichero por semilla: seed-0, seed-1, seed-2) |

## Arquitectura y entrenamiento

La arquitectura es una sonda atentiva que opera sobre características congeladas de DINOv3-L (ViT-L/16, preentrenado en LVD-1689M). La lectura K7 combina las activaciones de parche de siete capas intermedias (11, 13, 15, 17, 19, 21 y 23) y añade la media espacial de la capa 23, de modo que la sonda agrega información de múltiples niveles de abstracción del codificador. La sonda incluye además un adaptador espacial entrenado. No se emplean el decodificador RAEv2 ni el transformer de difusión de la familia RAEv2.

El entrenamiento se realizó durante 30 épocas en un entorno de ocho procesos, con inicializaciones específicas por rango y promedio de gradientes. Cada fichero publicado contiene los parámetros guardados por el rango 0 de esa ejecución de ocho procesos. Se publican tres semillas (0, 1 y 2). El RMSE registrado es la media de los ocho rangos y no la puntuación de la sonda individual guardada; la comprobación de exportación utilizó tres imágenes reales por semilla y no repitió el benchmark completo. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset más allá de NYUv2, ni si hubo RLHF o DPO (no aplicable a una tarea de regresión de profundidad).

## Capacidades

- Estimación de profundidad monocular sobre imágenes del dominio NYUv2 (interiores), expresada en metros.
- Lectura multi-capa de características DINOv3-L mediante agregación K7 de parches.
- Adaptación espacial entrenada para alinear la salida de la sonda con el mapa de profundidad.
- Reproducibilidad mediante tres semillas con métricas RMSE documentadas.
- Carga de parámetros por nombre preservando el codificador congelado cargado por separado.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo thinking, visión generativa, audio ni generación de texto.

## Casos de uso

- Línea base de investigación en estimación de profundidad: permite comparar el rendimiento de distintas estrategias de lectura (K7 frente a otras agregaciones) sobre el mismo codificador congelado DINOv3-L, usando el RMSE como métrica objetiva.
- Evaluación de representaciones de DINOv3: al fijar el codificador y variar solo la sonda, se aísla la calidad de las características de las capas 11 a 23 para tareas densas de regresión.
- Reproducción de experimentos: las tres semillas publicadas y el `task_config.json` con hashes y checksums permiten verificar la carga y replicar los mapas de profundidad crudos.
- Estudio de estabilidad del entrenamiento distribuido: las inicializaciones por rango y el promedio de gradientes documentados sirven para analizar la varianza entre semillas (RMSE entre 0,474857 y 0,478012 m).
- Prototipado de pipelines de profundidad en interiores: integrable como cabeza de lectura sobre DINOv3-L en sistemas de reconstrucción 3D o navegación que ya empleen ese codificador.
- Verificación de exportación de pesos: el flujo de carga con `safetensors` y la comprobación de claves entrenables sirven como plantilla para publicar artefactos de sonda reproducibles.

## Benchmarks y rendimiento

Los únicos datos publicados son los RMSE medios de ocho rangos por semilla sobre NYUv2 (no alineado, menor es mejor). No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible, al no ser aplicables a este modelo.

| Semilla | RMSE medio de ocho rangos (m) | Sonda guardada |
|---|---|---|
| 0 | 0,476024 | seed-0.safetensors |
| 1 | 0,478012 | seed-1.safetensors |
| 2 | 0,474857 | seed-2.safetensors |

Nota: el RMSE registrado corresponde a la media de los ocho rangos y no a la puntuación de la sonda individual guardada. La comprobación de exportación usó tres imágenes reales por semilla y no repitió el benchmark completo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; depende del codificador DINOv3-L (ViT-L/16) cargado por separado, que domina el consumo, más la sonda y su adaptador espacial, de tamaño reducido.
- GPU recomendadas: no disponible en la información proporcionada; el codificador ViT-L requiere típicamente GPUs con memoria suficiente para un transformer de ese tamaño, como A100 o H100 para lotes grandes.
- Cabe en GPU de consumo: no disponible; el codificador ViT-L/16 puede caber en GPUs de consumo con memoria suficiente, pero no se documenta en la información disponible.
- Opciones de despliegue: carga mediante `safetensors.torch.load_file` y el `task_config.json` del repositorio; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este artefacto).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (sondas atentivas sobre DINOv3 para estimación de profundidad) ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- El artefacto contiene solo los parámetros de la sonda; el codificador DINOv3-L debe obtenerse por separado y cargarse congelado.
- El RMSE publicado es la media de ocho rangos, no la puntuación de la sonda individual guardada; no debe interpretarse como el rendimiento del fichero descargado.
- La comprobación de exportación se limitó a tres imágenes reales por semilla y no repitió el benchmark completo, por lo que la validación es parcial.
- El modelo está especializado en el dominio NYUv2 (interiores); no se documenta su generalización a otros dominios o datasets.
- No se especifican sesgos conocidos, riesgos de alucinación ni limitaciones de idioma en la información disponible; al ser una tarea de regresión visual, no aplican las categorías habituales de sesgo lingüístico.
- Restricciones de licencia: se usa Meta DINOv3 bajo la DINOv3 License; es necesario revisar `LICENSE` y `NOTICE` antes de cualquier uso comercial, ya que la licencia se etiqueta como "other".
- El repositorio tiene 0 descargas y 0 likes, sin validación externa de la comunidad.
- No se publican parámetros totales, tipos de cuantización ni requisitos de hardware, lo que dificulta planificar el despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/gatheluck/raev2-k7-nyuv2-attentive-probe-rank0
- Codificador congelado DINOv3-L: https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
- Página del proyecto Vision Model Baselines: https://gatheluck.github.io/VisionModelBaselines/
- Licencia DINOv3: LICENSE (en el repositorio)
- Aviso legal: NOTICE (en el repositorio)
- Configuración de la tarea: task_config.json (en el repositorio)
