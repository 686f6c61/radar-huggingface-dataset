# Le-Labs/HotDogNotHotDog-Tiny

## Resumen

HotDogNotHotDog-Tiny es un clasificador de imágenes binario desarrollado por Le-Labs que responde a una única pregunta: si una imagen contiene un perrito caliente o no. Con 4.050.845 parámetros, es la variante más pequeña de una familia de tres modelos (Tiny, Base y Large) publicada el 19 de diciembre de 2026, y se distribuye en formato ONNX, Core ML y safetensors bajo licencia Apache 2.0.

El modelo resuelve un problema de clasificación muy específico con un rendimiento declarado de 85,2 % de balanced accuracy sobre un conjunto de test de 734 imágenes etiquetadas manualmente (193 perritos calientes y 541 que no lo son). La balanced accuracy pondera por igual ambas clases, de modo que un modelo que clasifique todo como perrito caliente obtendría un 50 %. Según la model card, supera en 9,6 puntos al mejor modelo de la misma categoría disponible en Hugging Face en el momento de la publicación.

Su relevancia es doble: por un lado, es un ejemplo de modelo de nicho optimizado para un caso concreto con evaluación rigurosa (intervalos de confianza por bootstrap, comparación estadística con modelos rivales); por otro, su tamaño de 4 millones de parámetros y sus 16 MB en fp32 lo hacen desplegable en dispositivos muy limitados, incluidos móviles Apple mediante Core ML.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 4.050.845 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificador de imagenes) |
| Tipos de cuantizacion | fp32 (PyTorch y ONNX), fp16 (Core ML) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch fp32), ONNX fp32, Core ML (.mlmodel, fp16) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo. Los metadatos indican que se trata de un clasificador de imágenes con 4.050.845 parámetros, lo que sitúa al modelo en la categoría de redes convolucionales o vision transformers muy compactos. No se especifica si la arquitectura es una CNN, un ViT pequeño o un híbrido.

El entrenamiento se realizó sobre el dataset Le-Labs/HotDogNotHotDog-Dataset, también publicado por Le-Labs, que incluye un documento LABELING.md con las reglas de etiquetado. La model card define con precisión qué cuenta como perrito caliente (una salchicha real dentro de un pan, con cualquier cobertura, entera o mordida, incluida una bratwurst en pan) y qué no (salchicha sin pan, corn dogs, pigs in a blanket, bocadillos, banh mi, burritos, un plátano dentro de un pan y cualquier dibujo, cartel, juguete o disfraz de perrito caliente). No se indica el número de tokens ni de imágenes de entrenamiento, ni si se emplearon técnicas de ajuste como RLHF o DPO, que no aplican a un clasificador de visión.

Los tres formatos publicados (PyTorch fp32, ONNX fp32 y Core ML fp16) fueron reevaluados sobre el mismo conjunto de test: 85,2 % para PyTorch fp32, 85,3 % para ONNX fp32 y sin probar para Core ML por requerir un dispositivo Apple. La entrada es una imagen RGB redimensionada, aunque el tamaño exacto de entrada queda truncado en la model card.

## Capacidades

- Clasificación binaria de imágenes: distingue perrito caliente frente a no perrito caliente.
- Reglas de etiquetado explícitas y documentadas en el dataset asociado, que cubren casos límite como bratwurst en pan, corn dogs, dibujos, juguetes y disfraces.
- Salida con umbral de decisión en 0,5 y métricas de calibración (ECE de 0,146).
- Despliegue multiplataforma mediante ONNX y Core ML, además de PyTorch.
- No soporta generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües: es un clasificador de una sola tarea.

## Casos de uso

- Filtrado automático en apps de recetas o delivery: el modelo puede etiquetar automáticamente fotografías de platos subidas por usuarios para separar los que contienen perrito caliente de los que no, con un coste computacional mínimo gracias a sus 4 millones de parámetros y 16 MB en fp32.
- Moderación de contenido en foros gastronómicos: clasificación rápida de imágenes en el borde (edge) para aplicar reglas de la comunidad sobre contenido de comida, usando la versión ONNX en servidores ligeros o la versión Core ML en dispositivos Apple.
- Demo educativa y didáctica: reproducción del chiste de Silicon Valley (Jian-Yang) como ejemplo de clasificador binario con evaluación estadística rigurosa, útil para enseñar métricas como balanced accuracy, intervalos de confianza por bootstrap y error de calibración.
- Pruebas de integración de pipelines ONNX y Core ML: al publicar los tres formatos con el mismo conjunto de test, el modelo sirve como referencia para validar que una conversión ONNX o Core ML preserva la precisión (85,2 % frente a 85,3 % en ONNX).
- Clasificación en dispositivos con recursos muy limitados: con 16 MB en fp32 y 8 MB en Core ML fp16, cabe en móviles, Raspberry Pi o navegadores (ONNX Runtime Web) para aplicaciones de reconocimiento de comida sin conexión.
- Investigación sobre calibración y sesgos en clasificadores pequeños: la model card publica ECE y tasas de falsos positivos en imágenes parecidas (12,5 % en look-alikes), lo que permite estudiar el compromiso entre tamaño y fiabilidad en modelos de 4 millones de parámetros.
- Benchmark de referencia para clasificadores de nicho en Hugging Face: el modelo incluye una comparativa reproducible con 11 modelos rivales del Hub, útil como plantilla metodológica para evaluar otros clasificadores especializados.

## Benchmarks y rendimiento

La model card publica una comparativa sobre un conjunto de test de 734 imágenes etiquetadas a mano (193 perritos calientes, 541 no). El umbral de decisión es 0,5 y los intervalos de confianza del 95 % se obtienen con 2.000 remuestreos bootstrap.

| Modelo | Balanced accuracy [IC 95 %] | Perritos detectados | Falsas alarmas | Falsas alarmas en look-alikes | ECE | Diferencia vs SigLIP 2 zero-shot | Diferencia vs mejor modelo HF |
|---|---|---|---|---|---|---|---|
| Le-Labs/HotDogNotHotDog-Large (428M) | 94,5 % [93–96] | 96,4 % | 7,4 % | 3,8 % | 0,069 | +2,6 pts, p=0,035 | +18,9 pts, p<0,001 |
| google/siglip2-so400m-patch14-384, zero-shot | 91,9 % [89–94] | 89,6 % | 5,9 % | 1,4 % | 0,025 | baseline | +16,3 pts, p<0,001 |
| Le-Labs/HotDogNotHotDog-Base (93M) | 90,5 % [88–93] | 95,3 % | 14,4 % | 9,5 % | 0,120 | -1,4 pts, p=0,294 | +14,9 pts, p<0,001 |
| **Le-Labs/HotDogNotHotDog-Tiny (4M)** | **85,2 % [82–88]** | **87,0 %** | **16,6 %** | **12,5 %** | **0,146** | **-6,7 pts, p<0,001** | **+9,6 pts, p<0,001** |
| GaiusJuliusCeasar/hotdog-not-hotdog | 75,6 % [72–79] | 71,0 % | 19,8 % | 18,8 % | 0,201 | -16,3 pts, p<0,001 | baseline |
| Sharon8y/my_hotdog_model | 73,9 % [70–77] | 49,7 % | 2,0 % | 1,1 % | 0,248 | -18,0 pts, p<0,001 | -1,7 pts, p=0,402 |
| mschreib28/not_hotdog | 70,6 % [68–73] | 90,7 % | 49,5 % | 48,1 % | 0,251 | -21,3 pts, p<0,001 | -5,0 pts, p=0,013 |
| osanseviero/hot_dog_or_sandwich | 64,0 % [61–66] | 94,3 % | 66,4 % | 60,6 % | 0,347 | -27,9 pts, p<0,001 | -11,6 pts, p<0,001 |
| julien-c/hotdog-not-hotdog | 53,7 % [53–55] | 100,0 % | 92,6 % | 94,0 % | 0,551 | -38,2 pts, p<0,001 | -21,9 pts, p<0,001 |
| chennaiai/my-hotdog-not-hotdog | 53,7 % [53–55] | 100,0 % | 92,6 % | 94,0 % | 0,551 | -38,2 pts, p<0,001 | -21,9 pts, p<0,001 |
| mschreib28/not_hotdog_vit_base_patch16_224_in21k | 50,0 % [50–50] | 0,0 % | 0,0 % | 0,0 % | 0,175 | -41,9 pts, p<0,001 | -25,6 pts, p<0,001 |

Los p-valores proceden de un bootstrap emparejado y estratificado por clase (4.000 remuestreos, dos colas). Los modelos rivales se evaluaron con su propio preprocesado y nombres de etiqueta. Los modelos multiclase de comida cuentan como "hot dog" cuando es su clase principal.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 16 MB en fp32 (PyTorch y ONNX) y 8 MB en fp16 (Core ML), más el coste mínimo de la imagen de entrada.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU, en móviles Apple con Neural Engine y en dispositivos edge.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, etc.) y en hardware sin GPU, dado su tamaño de 4 millones de parámetros.
- Opciones de despliegue: ONNX Runtime (servidor, escritorio y web), Core ML (iOS y macOS), PyTorch con safetensors, y cualquier runtime compatible con ONNX.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Por el tamaño del modelo, la latencia será del orden de milisegundos en CPU moderna, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Balanced accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|
| Le-Labs/HotDogNotHotDog-Tiny | 4.050.845 | 85,2 % | Apache 2.0 | Hugging Face, ONNX, Core ML, safetensors |
| Le-Labs/HotDogNotHotDog-Base | 93M (según la model card) | 90,5 % | Apache 2.0 | Hugging Face |
| Le-Labs/HotDogNotHotDog-Large | 428M (según la model card) | 94,5 % | Apache 2.0 | Hugging Face |
| google/siglip2-so400m-patch14-384 (zero-shot) | 428M | 91,9 % | no disponible en la información proporcionada | Hugging Face |
| GaiusJuliusCeasar/hotdog-not-hotdog | no disponible | 75,6 % | no disponible | Hugging Face |
| osanseviero/hot_dog_or_sandwich | no disponible | 64,0 % | no disponible | Hugging Face |

La comparativa interna de la familia muestra el compromiso entre tamaño y precisión: Tiny (4M) obtiene 85,2 %, Base (93M) 90,5 % y Large (428M) 94,5 %. Frente a un modelo general de 428M usado zero-shot (SigLIP 2 So400m), Tiny queda 6,7 puntos por debajo (p<0,001), mientras que Large lo supera en 2,6 puntos (p=0,035). Frente al mejor modelo específico de perrito caliente en el Hub (75,6 %), Tiny gana 9,6 puntos (p<0,001).

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos demográficos ni de otro tipo en la model card. La evaluación se limita a un conjunto de 734 imágenes etiquetadas por una persona, lo que puede introducir sesgo de anotador.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de clasificación errónea: 16,6 % de falsas alarmas y 12,5 % de falsas alarmas sobre imágenes parecidas (look-alikes) según la model card.
- Calibración: el ECE de 0,146 es notablemente peor que el de SigLIP 2 zero-shot (0,025), lo que indica que las probabilidades de salida no están bien calibradas y no deben usarse directamente como confianza sin recalibración.
- Limitaciones de contexto o idioma: no aplica idioma; el modelo solo procesa imágenes RGB redimensionadas y no admite otros formatos de entrada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios. No se han documentado restricciones adicionales.
- Caveats para producción: el conjunto de test es pequeño (734 imágenes) y el intervalo de confianza del 85,2 % es amplio (82–88 %). La versión Core ML no fue evaluada por requerir un dispositivo Apple, por lo que su precisión en producción es desconocida. El tamaño de entrada exacto queda truncado en la model card. El modelo se publicó el 19 de diciembre de 2026 y no tiene descargas ni likes registrados en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Le-Labs/HotDogNotHotDog-Tiny
- Variante Large: https://huggingface.co/Le-Labs/HotDogNotHotDog-Large
- Variante Base: https://huggingface.co/Le-Labs/HotDogNotHotDog-Base
- Dataset: https://huggingface.co/datasets/Le-Labs/HotDogNotHotDog-Dataset
- Reglas de etiquetado (LABELING.md): https://huggingface.co/datasets/Le-Labs/HotDogNotHotDog-Dataset/blob/main/LABELING.md
- Modelo rival GaiusJuliusCeasar/hotdog-not-hotdog: https://huggingface.co/GaiusJuliusCeasar/hotdog-not-hotdog
- Modelo rival Sharon8y/my_hotdog_model: https://huggingface.co/Sharon8y/my_hotdog_model
- Modelo rival mschreib28/not_hotdog: https://huggingface.co/mschreib28/not_hotdog
- Modelo rival osanseviero/hot_dog_or_sandwich: https://huggingface.co/osanseviero/hot_dog_or_sandwich
- Modelo rival julien-c/hotdog-not-hotdog: https://huggingface.co/julien-c/hotdog-not-hotdog
- Modelo rival chennaiai/my-hotdog-not-hotdog: https://huggingface.co/chennaiai/my-hotdog-not-hotdog
- Modelo rival mschreib28/not_hotdog_vit_base_patch16_224_in21k: https://huggingface.co/mschreib28/not_hotdog_vit_base_patch16_224_in21k
- Referencia cultural (Silicon Valley, HBO): https://www.hbo.com/silicon-valley/season-4/4-teambuilding-exercise
