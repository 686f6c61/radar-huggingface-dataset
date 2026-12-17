# diyashetty/arten-vlm-9b

## Resumen

Arten VLM 9B v2 es un sistema de visión-lenguaje especializado en análisis de imágenes de vigilancia, construido sobre el modelo base Qwen/Qwen3.5-9B mediante cuatro adaptadores LoRA independientes (un "stack" de expertos por tarea). Lo desarrolla el usuario diyashetty y se publica en Hugging Face con licencia Apache 2.0. Su propósito es convertir un fotograma de vigilancia en un payload JSON estricto con cajas de persona, 17 keypoints COCO, atributos de persona (casco, chaleco, uniforme, colores de ropa, etc.) y características de escena (entorno, hora, clima, densidad de multitud, actividad).

La relevancia del modelo radica en su enfoque de diseño: en lugar de un único adaptador entrelazado que sufre interferencia multitarea, emplea un experto LoRA por tarea (geometría, recorte a 768 px, atributos y escena), siguiendo resultados de LoRA-MoE (Octavius, ICLR 2024; LoRA Soups, COLING 2025). El pipeline de dos etapas (detección en frame completo y refinamiento por recorte) mejora de forma medible la precisión de pose y la validez del JSON frente al modelo base y a la versión v1.

El repositorio ocupa 0,7 GB e incluye adaptadores PEFT en safetensors, ficheros GGUF para llama.cpp, el pipeline de inferencia y los JSON de evaluación. El modelo está orientado a un caso de uso muy concreto (vigilancia y comprensión de escena) y no a propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language sobre Qwen/Qwen3.5-9B con adaptadores LoRA (PEFT) por tarea |
| Parámetros totales | No disponible (el recuento del repo no está verificado; no se infiere del tamaño de pesos) |
| Parámetros activos | No disponible (no es MoE; el "stack" son adaptadores LoRA conmutables, no expertos enrutados) |
| Longitud de contexto | No disponible en la model card; el ejemplo de uso configura `-c 16384` en llama-server |
| Tipos de cuantización | GGUF (ejemplo con Q4_K_M para el base y mmproj en F16); adaptadores LoRA en GGUF y safetensors |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores PEFT) y GGUF (adaptadores LoRA para llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un modelo vision-language, y añade cuatro adaptadores LoRA entrenados por separado: `geometry` (detector + pose), `crop768` (pose sobre recortes a 768 px), `attributes` (atributos de persona) y `scene` (atributos/escena para el prompt de escena). La motivación es evitar la interferencia multitarea: un único adaptador entrelazado emitía atributos antes que keypoints y colapsaba la geometría (Box AP50 de 0,980 a 0,733 en las mismas 50 imágenes). El stack v2 mantiene el prefijo de keypoints publicado y añade un experto por tarea.

El pipeline de inferencia es de dos etapas: primero se detectan personas con `geometry` sobre el frame completo (cajas + 17 keypoints); después se recorta cada persona a 768 px y se refinan keypoints y atributos con `crop768` + `attributes`; la escena se obtiene con `scene` sobre el frame completo. Los vehículos se detectan con el modelo base y un prompt específico (no se publica LoRA de vehículos porque no superó al prompt: 0,738 micro-F1 frente a 0,710). Las evaluaciones reportadas usan 1.200 tokens de salida para detección, 600 para recortes y 300 para escena, temperatura 0 y sin NMS (todas las puntuaciones de detección son 1,0). No se detallan el número de tokens de entrenamiento ni la composición del dataset; las etiquetas de atributos y escena son pseudo-etiquetas generadas por el profesor `gemma-4-31b-it`, no ground truth humano.

## Capacidades

- Generación de JSON estricto con detecciones de persona: cajas `[x1,y1,x2,y2]` y 17 keypoints COCO con visibilidad.
- Detección de pose refinada mediante recorte a 768 px (segunda etapa del pipeline).
- Clasificación de atributos de persona: casco, chaleco, uniforme, bolsa, mochila, bolso, sombrero, gafas, mascarilla, color de parte superior e inferior.
- Comprensión de escena: entorno (interior/exterior), hora del día, clima, densidad de multitud y actividad.
- Detección de vehículos mediante prompt del modelo base (coche, camión, autobús, motocicleta, bicicleta).
- Soporte de conversación image-text-to-text (pipeline `image-text-to-text`).
- Capacidad multilingüe: no disponible (idiomas no especificados).
- No se documentan tool calling, modo thinking, audio ni otras capacidades especiales.

## Casos de uso

- Vigilancia de seguridad en obra: el pipeline detecta personas y comprueba atributos como casco y chaleco mediante el adaptador `attributes`, generando alertas automáticas cuando falta el equipo de protección.
- Control de accesos y uniformes: el adaptador de atributos distingue uniforme, color de ropa y mascarilla, útil para verificar cumplimiento en entornos con normativa de vestimenta.
- Análisis de afluencia y multitud: el adaptador `scene` estima densidad de multitud y actividad sobre el frame completo, permitiendo monitorizar ocupación en espacios públicos.
- Estimación de pose para análisis de comportamiento: los 17 keypoints COCO con refinamiento por recorte permiten clasificar posturas (de pie, sentado, caído) en aplicaciones de seguridad laboral o sanitaria.
- Inventario de vehículos en escena: usando el modelo base con prompt de vehículos se pueden contar coches, camiones, autobuses, motos y bicicletas en aparcamientos o vías.
- Monitorización meteorológica y contextual: el campo de escena (clima, hora del día, entorno) permite enriquecer metadatos de cámaras para sistemas de gestión de tráfico o eventos.
- Integración en pipelines de analítica de vídeo: al emitir JSON estricto y con validez del 100 % en las evaluaciones, el modelo se puede encadenar con sistemas de alertas o bases de datos sin postprocesado complejo.

## Benchmarks y rendimiento

Holdout confirmatorio: 500 imágenes de COCO val2017, 694 personas, nunca vistas en entrenamiento. Intervalos de confianza del 95 % por bootstrap de clúster de imagen emparejado.

| Métrica | Base Qwen3.5-9B | v1 dos etapas (512) | v2 stack |
|---|---:|---:|---:|
| JSON válido | 65,0 % | 100 % | 100 % |
| Box AP50 | 0,478 | 0,934 | 0,934 |
| Pose AP | 0,0016 | 0,0814 | 0,1110 |
| Pose AP50 | 0,0083 | 0,2400 | 0,2905 |
| PCK@0.05 | 10,7 % | 39,1 % | 41,9 % |
| PCK@0.10 | 18,3 % | 57,6 % | 59,9 % |

Slice de desarrollo: 100 imágenes de COCO val2017, 136 personas.

| Métrica | Base Qwen3.5-9B | v1 dos etapas (512) | v2 stack |
|---|---:|---:|---:|
| JSON válido | 67 % | 100 % | 100 % |
| Box AP50 | 0,535 | 0,969 | 0,969 |
| Pose AP | 0,0038 | 0,0963 | 0,1355 |
| Pose AP50 | 0,0213 | 0,2572 | 0,3389 |
| PCK@0.05 | 13,8 % | 39,9 % | 41,7 % |
| PCK@0.10 | 22,2 % | 59,3 % | 60,8 % |
| Attribute macro-F1 | 0,710 (40 recortes) | n/a | 0,737 (116 personas) |
| Attribute exact | 45,0 % (40 recortes) | n/a | 45,7 % (116 personas) |
| Scene field accuracy | 65,0 % | n/a | 73,4 % (100 frames) |
| Scene exact | 26,0 % | n/a | 33,0 % (100 frames) |
| Vehicle micro-F1 | 0,710 (50 imágenes) | n/a | 0,710 (50 imágenes, prompt) |

La mejora v2 − v1 sobre las 500 imágenes emparejadas es Pose AP +0,0296 [0,0163, 0,0424], PCK@0.05 +2,78 puntos [1,20, 4,36] y PCK@0.10 +2,31 puntos [0,47, 4,15], con cajas idénticas. El pase de recorte solo de pose a 768 px alcanza PCK@0.10 59,91 % y Pose AP 0,1108; coexistir con el adaptador de atributos cambia la pose menos de 0,05 puntos PCK. Cada adaptador se entrenó en una única ejecución; los intervalos cuantifican solo el muestreo de evaluación, no la varianza de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El modelo base es Qwen3.5-9B; el ejemplo de la model card usa Q4_K_M, lo que sugiere un consumo aproximado de 5-6 GB para los pesos cuantizados más el proyector multimodal, pero el dato no está confirmado en la información proporcionada.
- GPU recomendadas: no especificadas. El ejemplo de llama-server usa `-ngl 99`, es decir, descarga completa de capas en GPU.
- ¿Cabe en GPU de consumo? No confirmado; el uso de Q4_K_M y llama.cpp apunta a que podría ejecutarse en GPU de consumo de gama alta, pero no hay datos oficiales.
- Opciones de despliegue: llama.cpp mediante `llama-server` con `--mmproj` y `--lora-scaled` (los cuatro adaptadores GGUF se cargan con escalas conmutables vía `POST /lora-adapters`). El repo incluye pipeline de inferencia propio; no se documenta soporte para vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos externos en la información disponible. La model card solo compara el stack v2 con el modelo base Qwen3.5-9B y con la versión v1 del propio sistema, cuyos resultados figuran en la tabla de benchmarks. No hay datos de alternativas de la misma categoría (por ejemplo, detectores de pose o VLMs de vigilancia) en el material proporcionado.

## Limitaciones y advertencias

- Las etiquetas de atributos y escena son pseudo-etiquetas del profesor `gemma-4-31b-it`, no ground truth humano; las métricas de atributos y escena deben interpretarse con esa cautela.
- La exactitud de escena es baja en campos concretos: `setting` y `time_of_day` están cerca de la línea base de mayoría (campo mayoritario 63,8 %, exacto 16,0 %); las mejoras se concentran en clima y actividad.
- La precisión de colores de atributos es del 88,8 % en parte superior y del 75,0 % en parte inferior.
- En frames con mucha gente (fuera del alcance de evaluación de 1-3 personas), 1.200 tokens de detección truncan la salida y se interpretan como cero detecciones; la model card recomienda 3.000 tokens de detección y NMS con IoU 0,6 para esos casos.
- Las cajas de vehículos son el punto débil: el LoRA de vehículos fue rechazado (0,738 micro-F1 frente a 0,710 del prompt base, y precisión de recorte 0,910 frente a 0,940); se recomienda un detector real más el prompt de categoría del VLM.
- Cada adaptador se entrenó en una única ejecución; no hay estimación de varianza de entrenamiento.
- El sistema está diseñado para un caso de uso específico (vigilancia y comprensión de escena) y no para propósito general; su uso fuera de ese dominio no está evaluado.
- Idiomas soportados no disponibles; no se puede garantizar comportamiento multilingüe.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de cambios.

## Enlaces

- Hugging Face: https://huggingface.co/diyashetty/arten-vlm-9b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Referencia citada (LoRA-MoE, Octavius, ICLR 2024): no disponible como enlace en la información proporcionada
- Referencia citada (LoRA Soups, COLING 2025): no disponible como enlace en la información proporcionada
