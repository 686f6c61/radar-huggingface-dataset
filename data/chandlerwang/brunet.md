# chandlerWang/BruNet

## Resumen

BruNet es un modelo de segmentación de imágenes desarrollado por chandlerWang, presentado en el artículo *BruNet: A Cross-Domain Transfer Framework for Bruise Segmentation*. Su objetivo es segmentar hematomas (moratones) en fotografías sin haber sido entrenado con ninguna imagen de hematomas ni requerir indicaciones (prompts) del usuario: se entrena únicamente con máscaras de lesiones cutáneas de HAM10000 y transfiere ese conocimiento a la tarea de segmentación de hematomas.

El repositorio incluye dos variantes con codificadores distintos: BruNet-LingBot (LingBot-Vision ViT-B/16, entrada de 512 × 512) y BruNet-DINOv3 (DINOv3 ViT-B/16, entrada de 224 × 224). Ambas comparten un adaptador que proyecta la rejilla de tokens a 256 canales y la amplía a 56 × 56, y un decodificador con la arquitectura del decodificador de máscaras de SAM ViT-B, inicializado aleatoriamente y ajustado con LoRA de rango 8. Cada variante pesa 92 millones de valores en fp32 (368 MB), con un repositorio total de 0,7 GB.

Es relevante porque demuestra una transferencia entre dominios sin datos de la tarea objetivo: sin etiquetas de hematomas, sin encoder de texto y sin prompts, logra un F1 de 0,8911 e IoU de 0,8251 en BruNet-LingBot sobre 86 fotografías de hematomas anotadas por dos expertos, lo que lo convierte en una alternativa ligera y desplegable para triaje visual y documentación clínica asistida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-B/16 (LingBot-Vision o DINOv3) + adaptador convolucional + decodificador SAM ViT-B con LoRA |
| Parametros totales | 92 millones de valores (fp32, 368 MB por variante) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 512 × 512 en LingBot, 224 × 224 en DINOv3) |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32) |
| Idiomas soportados | no disponible (modelo de imagen, sin componente de texto) |
| Licencia | mixta: Apache 2.0 (DINOv3) y CC BY-NC 4.0 (LingBot-Vision), etiqueta `license: other` |
| Formato de pesos | safetensors (`model.safetensors` por variante) |

## Arquitectura y entrenamiento

El modelo sigue un esquema de tres etapas. El codificador es un ViT-B/16: LingBot-Vision procesa entradas de 512 × 512 y produce una rejilla de tokens de 32 × 32, mientras que DINOv3 procesa 224 × 224 y produce 14 × 14. El adaptador proyecta la rejilla a 256 canales, la amplía bilinealmente a 56 × 56 y aplica dos bloques convolucionales de 3 × 3 con GroupNorm de 8 grupos y GELU, de modo que la salida tiene la forma de la incrustación de imagen de SAM ViT-B y un único decodificador sirve para ambos codificadores. El decodificador replica la arquitectura del decodificador de máscaras de SAM ViT-B pero se inicializa aleatoriamente (no se cargan pesos de SAM): sus 44 capas lineales permanecen en su inicialización aleatoria y reciben actualizaciones LoRA de rango 8, mientras que las capas de normalización, los tokens de salida, las incrustaciones de prompt y las convoluciones de escalado se entrenan directamente. No se usa prompt: el prompt disperso contiene solo el token de relleno de SAM y el prompt denso su incrustación de "sin máscara", idénticos en entrenamiento e inferencia. La salida es un único mapa de logits (`low_res_masks`, 224 × 224) que se amplía al tamaño de la imagen, se pasa por sigmoide y se umbraliza en 0,5.

El entrenamiento usa máscaras de lesiones de HAM10000: 7.010 imágenes de entrenamiento, cada una tal cual y tras Multi-Scale Retinex with Chromaticity Preservation (MSRCP), lo que da 14.020 muestras. No se empleó ninguna imagen de hematomas para entrenar, seleccionar checkpoint ni elegir el umbral. La receta es AdamW en bfloat16 con pérdida Dice más entropía cruzada binaria, sin encoder de texto ni pérdida auxiliar. DINOv3 se entrenó 150 épocas con tasa de aprendizaje 2e-5 sobre recortes de 224 × 224 y lote 64; LingBot, 10 épocas con el backbone congelado y después 40 épocas descongelado (backbone 3e-6, adaptador 2e-5, LoRA 3e-4) sobre recortes de 512 × 512, lote 8 con 8 pasos de acumulación de gradiente. El checkpoint elegido es el de menor pérdida de entrenamiento: época 148 de 150 en DINOv3 y época 40 de las 40 descongeladas en LingBot. En validación de HAM10000 (1.502 imágenes, ambas vistas, umbral 0,5), el Dice es 0,9559 para LingBot y 0,9579 para DINOv3.

## Capacidades

- Segmentación binaria de hematomas en fotografías RGB, sin etiquetas de hematomas en entrenamiento y sin prompts en inferencia.
- Segmentación de lesiones cutáneas (tarea de entrenamiento original sobre HAM10000).
- Salida de mapa de probabilidad por píxel (float32, H × W, valores en [0, 1]) y máscara binaria con umbral 0,5.
- Inferencia por lotes con tensores normalizados `B × 3 × S × S` (S = `model.input_size`), devolviendo logits `B × 1 × 224 × 224`.
- Dos variantes intercambiables con el mismo decodificador: LingBot (512 × 512, mayor resolución de entrada) y DINOv3 (224 × 224, dependencias mínimas).
- Carga autocontenida: todos los pesos provienen de `model.safetensors`; no hace falta el checkpoint original de DINOv3 ni de LingBot-Vision.
- No dispone de generación de texto, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Triaje de lesiones en atención primaria: el modelo genera un mapa de probabilidad de hematoma a partir de una fotografía tomada con móvil, útil para documentar la extensión de un moratón y su evolución entre visitas sin requerir anotación manual.
- Documentación forense y clínica: al producir una máscara binaria reproducible con umbral fijo 0,5 y métricas por imagen, permite registrar áreas afectadas de forma objetiva en informes periciales o historiales.
- Telemedicina y dermatología remota: integrado en una aplicación que recibe imágenes del paciente, segmenta la zona de hematoma para priorizar casos y adjunta la máscara al expediente antes de la revisión por un especialista.
- Investigación en transferencia entre dominios: sirve como referencia reproducible para estudiar cómo un modelo entrenado solo con máscaras de lesiones cutáneas generaliza a hematomas, gracias al código `clipdinosam` y a las configuraciones de entrenamiento incluidas.
- Automatización de pipelines de visión en dispositivos: la variante DINOv3 a 224 × 224 solo necesita el conjunto mínimo de dependencias y puede ejecutarse en CPU, lo que facilita el despliegue en entornos sin GPU para procesar lotes de imágenes.
- Control de calidad en estudios de imagen: al devolver probabilidades continuas, permite revisar casos con baja confianza (por ejemplo, cerca del umbral 0,5) y derivarlos a revisión humana, reduciendo falsos positivos en producción.
- Evaluación comparativa de codificadores: las dos variantes comparten decodificador y adaptador, por lo que permiten comparar el efecto de LingBot-Vision frente a DINOv3 en la misma tarea con un único conjunto de métricas.

## Benchmarks y rendimiento

Resultados en 86 fotografías de hematomas (256 × 256), cada una con dos contornos de experto: los píxeles dentro del contorno interno confiable son hematoma, los que quedan fuera del contorno externo permisivo son fondo y la banda intermedia se ignora. Umbral 0,5; cada métrica se calcula por imagen y se promedia sobre las 86 imágenes. F1 es idéntico a Dice.

| Modelo | Precision | Recall | F1 | IoU | Accuracy |
|---|---:|---:|---:|---:|---:|
| BruNet-LingBot (`lingbot/`) | 0,9126 | 0,9003 | 0,8911 | 0,8251 | 0,9583 |
| BruNet-DINOv3 (`dinov3/`) | 0,7793 | 0,9202 | 0,8081 | 0,7289 | 0,9181 |

Validación en HAM10000 (1.502 imágenes, ambas vistas, umbral 0,5): Dice 0,9559 para LingBot y 0,9579 para DINOv3. En ambos modelos, 0,5 es el umbral que maximiza Dice en esta partición entre diez valores de 0,5 a 0,999.

## Requisitos de hardware

- VRAM estimada para inferencia: cada variante tiene 92 millones de valores en fp32 (368 MB de pesos); con activaciones y lotes pequeños, el consumo cabe holgadamente en menos de 2 GB de VRAM, aunque no se publican cifras exactas.
- GPU recomendadas: no se especifican modelos concretos; el autor indica que se puede usar `device="cuda"` y que el cargador se ha probado en GPU con torch 2.7 y en CPU con torch 2.15.
- Cabe en GPU de consumo: sí, por tamaño de pesos (368 MB en fp32) es apto para cualquier GPU de consumo moderna; no hay datos de latencia publicados.
- Opciones de despliegue: el paquete `clipdinosam` (rueda `clipdinosam-0.1.0-py3-none-any.whl`) con Python 3.10 o superior; la variante DINOv3 requiere solo el conjunto mínimo de dependencias y la variante LingBot instala además el código oficial de LingBot-Vision en el commit usado en el artículo. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Se indica que, entre dispositivos y versiones de librerías, cambian de lado unos 80 de 5,6 millones de píxeles, lo que mueve ligeramente las métricas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | F1 en hematomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BruNet-LingBot | 92 M | 512 × 512 | 0,8911 | mixta (Apache 2.0 + CC BY-NC 4.0) | Hugging Face, pesos safetensors |
| BruNet-DINOv3 | 92 M | 224 × 224 | 0,8081 | mixta (Apache 2.0 + CC BY-NC 4.0) | Hugging Face, pesos safetensors |
| SAM ViT-B (referencia arquitectónica) | no disponible en la información | no disponible | no disponible | no disponible en la información | no disponible en la información |

No se han proporcionado resultados de otros modelos de segmentación de hematomas en la información disponible, por lo que la comparación con alternativas externas queda como no disponible.

## Limitaciones y advertencias

- Licencia mixta: la variante LingBot hereda CC BY-NC 4.0, lo que restringe el uso comercial; la variante DINOv3 usa Apache 2.0. Es necesario revisar la sección de licencia del repositorio antes de desplegar en producción.
- Entrenado solo con máscaras de lesiones cutáneas de HAM10000; no se usó ninguna imagen de hematomas para entrenamiento, selección de checkpoint ni elección de umbral, por lo que el rendimiento en hematomas se ha medido únicamente sobre 86 fotografías de 256 × 256.
- El umbral 0,5 está fijado y validado en HAM10000; en hematomas podría requerir ajuste según el dominio y la iluminación.
- Riesgo de alucinación de máscaras: al ser un modelo de segmentación sin prompt, puede producir regiones espurias en imágenes con piel, ropa o fondo similares a lesiones; la variante DINOv3 muestra menor precisión (0,7793) que LingBot (0,9126).
- Sin componente de texto ni multilingüe: no admite prompts textuales ni instrucciones; la salida es exclusivamente un mapa de probabilidad.
- Los pesos se publican en fp32 y no se documentan cuantizaciones; no hay datos de latencia ni throughput para planificar despliegues a gran escala.
- Pequeñas diferencias de métricas entre dispositivos y versiones de librerías (unos 80 de 5,6 millones de píxeles cambian de lado), por lo que la reproducibilidad exacta no está garantizada.
- No se incluyen el estado del optimizador ni el RNG del checkpoint de entrenamiento, lo que limita la reanudación exacta del entrenamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/chandlerWang/BruNet
- Artículo (arXiv): https://arxiv.org/html/2609.11463v1
- Licencia del modelo: https://huggingface.co/chandlerWang/BruNet#licence
- Rueda del paquete `clipdinosam`: https://huggingface.co/chandlerWang/BruNet/resolve/v0.1.0/dist/clipdinosam-0.1.0-py3-none-any.whl
- Variante LingBot: https://huggingface.co/chandlerWang/BruNet/tree/main/lingbot
- Variante DINOv3: https://huggingface.co/chandlerWang/BruNet/tree/main/dinov3
