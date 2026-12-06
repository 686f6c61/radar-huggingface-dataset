# exrepo/receipt-detection-grounding-dino

## Resumen

El modelo `exrepo/receipt-detection-grounding-dino` es un ajuste fino de `IDEA-Research/grounding-dino-base` especializado en la deteccion de tickets de compra (Kassenbons) en fotografias. Lo desarrolla el autor `exrepo` (la model card hace referencia a `basketmatter`) como componente del detector `dino_receipt` dentro de las pipelines `bite_photos` y `bite_ocr_photos` de su proyecto `bite`. Su proposito es aislar el ticket del fondo de una foto cruda antes de pasarla a un motor OCR, resolviendo el problema de que los OCR funcionan mucho mejor cuando reciben un recorte limpio y enderezado del documento.

Tecnicamente es un detector de objetos zero-shot basado en la arquitectura Grounding DINO (transformer multimodal texto-imagen con un text backbone y un image backbone congelados y un decoder entrenable). El modelo tiene 232.315.264 parametros y un tamano de repositorio de 0,9 GB en formato safetensors. Se invoca siempre con la frase exacta de entrenamiento `"a receipt."`, y devuelve la caja del ticket con mayor puntuacion.

La relevancia es acotada pero concreta: demuestra como un ajuste fino pequeno (468 fotos, 20 epocas) sobre un detector open source puede superar al modelo base en una tarea de dominio muy especifica. En el conjunto de test del autor, el modelo base encontraba el ticket en el 97,3 % de los casos con un IoU de 0,930, mientras que este ajuste alcanza el 100 % de deteccion con IoU 0,973 y cero falsos positivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grounding DINO (transformer multimodal texto-imagen para deteccion zero-shot) |
| Parametros totales | 232.315.264 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; procesa una frase y una imagen) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documenta cuantizacion) |
| Idiomas soportados | no disponible (la frase de entrenamiento esta en ingles: `"a receipt."`) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | IDEA-Research/grounding-dino-base |
| Pipeline | zero-shot-object-detection |
| Tamano del repositorio | 0,9 GB |

## Arquitectura y entrenamiento

El modelo parte de Grounding DINO, un detector que combina un text encoder y un image backbone (Swin) con un decoder que fusiona ambas modalidades mediante cross-attention guiada por la frase de texto. En este ajuste fino, los backbones de texto e imagen se congelan y solo se entrenan las capas del decoder (sin las propuestas del encoder). El entrenamiento duro 20 epocas con AdamW, learning rate 2e-5, batch de 1 con 4 pasos de acumulacion de gradiente, y la perdida se calcula unicamente sobre las capas del decoder.

Los datos de entrenamiento son 468 fotos de tickets procedentes del conjunto `billiegreen-v1` (fotos de una campana participativa en supermercados alemanes, octubre y noviembre de 2024), de las cuales una no contiene ticket. De las 467 con ticket, 389 conservaron la caja propuesta por el propio DINO base tras validar que el recorte contenia el ticket completo (suma, impuestos y cabecera), con contorno refinado mediante SAM 2; las 79 restantes se anotaron o revisaron a mano. La caja etiqueta es la envolvente convexa del ticket, lo que permite cajas exactas con rotaciones de angulo libre. La aumentacion incluye recortes con y sin ticket, rotaciones de 90 grados, espejado, rotacion libre de hasta mas o menos 30 grados, variaciones de color, desenfoque, compresion JPEG y ruido. Las fotos sin ticket se entrenan con objetivo vacio.

## Capacidades

- Deteccion zero-shot de tickets de compra en fotografias, devolviendo una caja delimitadora con puntuacion de confianza.
- Localizacion robusta frente a rotaciones (hasta angulos libres), recortes parciales y variaciones de iluminacion y compresion.
- Funciona con una unica frase de texto (`"a receipt."`); no esta pensado para multiples categorias en la misma consulta.
- Discriminacion de fotos sin ticket: entrenado explicitamente con objetivos vacios para reducir falsos positivos.
- Integracion con las pipelines `bite_photos` (recorte del ticket) y `bite_ocr_photos` (recorte previo a OCR) del proyecto `bite`.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es exclusivamente un detector de objetos.

## Casos de uso

- Digitalizacion de gastos: recortar automaticamente el ticket de una foto de movil antes de pasarlo a OCR, mejorando la tasa de lectura de campos como total, impuestos y cabecera al eliminar el fondo.
- Pipeline de contabilidad automatizada: integrar el detector como primer paso de un flujo que recorta, endereza y luego extrae datos estructurados del ticket para conciliacion de gastos.
- Aplicaciones de reembolso o fidelizacion: validar que la foto enviada por el usuario contiene realmente un ticket y obtener el recorte exacto antes de la revision humana o automatica.
- Preprocesado para OCR en produccion: reducir el area de imagen que procesa el motor OCR (recorte del ticket en lugar de la foto completa), lo que baja coste computacional y errores de lectura.
- Archivado documental: detectar y recortar tickets en lotes de fotos de campanas o encuestas, filtrando las imagenes que no contienen ticket.
- Investigacion en deteccion de dominio especifico: servir de referencia de como un ajuste fino pequeno (468 imagenes) sobre Grounding DINO mejora la localizacion en un dominio concreto frente al modelo base.
- Control de calidad en captura movil: avisar al usuario en el momento de la captura si el ticket no esta completo o no se detecta, usando la puntuacion de la caja.

## Benchmarks y rendimiento

El autor publica resultados en `eval.json` sobre fotos fuera de entrenamiento (`billiegreen-v1/test.json`). La caja se selecciona como en `bite` (`select_receipt`, umbral 0,3) y se mide el IoU con la caja etiqueta; un ticket no encontrado cuenta como 0.

| Modelo / configuracion | Holdout (50) | Test (74 tickets + 1 sin) |
|---|---|---|
| `base` (DINO sin ajustar) | encontrado 100 %, IoU 0,975 | encontrado 97,3 %, IoU 0,930, IoU >= 0,5 en 94,6 %, 1 falso positivo |
| Este modelo (`full`) | encontrado 100 %, IoU 0,989 | encontrado 100 %, IoU 0,973, IoU >= 0,5 en 100 %, 0 falsos positivos |
| Sin rotacion libre | IoU 0,989 | IoU 0,976, 0 falsos positivos |
| Sin recortes sin ticket | IoU 0,989 | IoU 0,974, 1 falso positivo |

El propio autor advierte que el conjunto de test es pequeno y que diferencias de un solo foto son atribuibles al azar. En una prueba de transferencia sobre 200 fotos de una segunda coleccion no vista en entrenamiento (`corny`), el modelo propuso una caja en las 200; la revision manual confirmo 199 sin cambios y redibujo una (la propuesta cubria casi toda la foto).

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 232 M de parametros en safetensors (0,9 GB en disco); en fp32 ocupa aproximadamente 0,9 GB de pesos, y en fp16 alrededor de 0,5 GB, mas el coste de activaciones del image backbone y del decoder.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM deberia bastar para inferencia en fp16 a resolucion de entrenamiento (lado largo 800 px); A100, H100 o RTX 4090 ofrecen margen amplio y mayor throughput en lote.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060 o superiores con 6 GB o mas de VRAM.
- Opciones de despliegue: `transformers` con `AutoModelForZeroShotObjectDetection` y `AutoProcessor` (es la via documentada); el tag `endpoints_compatible` sugiere compatibilidad con Hugging Face Inference Endpoints. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de este tipo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto / entrada | Rendimiento en tickets | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (`exrepo/receipt-detection-grounding-dino`) | 232 M | Detector zero-shot ajustado | Frase + imagen (lado largo 800 px) | IoU 0,973 en test propio, 100 % deteccion | no disponible | Hugging Face |
| `IDEA-Research/grounding-dino-base` | 232 M (misma arquitectura) | Detector zero-shot generico | Frase + imagen | IoU 0,930 en el mismo test, 97,3 % deteccion | no disponible en la informacion | Hugging Face |
| `IDEA-Research/grounding-dino-tiny` | no disponible | Detector zero-shot generico | Frase + imagen | no evaluado en la informacion | no disponible en la informacion | Hugging Face |

La comparacion directa mas relevante es con el modelo base, ya que este ajuste parte de el y solo modifica el decoder. No se dispone de datos de otros detectores especializados en tickets para comparar.

## Limitaciones y advertencias

- Entrenado con una unica frase (`"a receipt."`); usar otras frases en la misma consulta altera las puntuaciones y degrada el resultado.
- Requiere redimensionar la imagen a un lado largo de 800 px antes de la inferencia, tal como se hizo en entrenamiento; otra resolucion puede afectar a la precision.
- El umbral recomendado es 0,3; la caja de mayor puntuacion es la que se toma como ticket.
- El conjunto de entrenamiento es pequeno (468 fotos) y de un unico origen geografico y de captura (supermercados alemanes, octubre-noviembre de 2024); el rendimiento en otros formatos de ticket, idiomas o condiciones de foto no esta garantizado.
- El propio autor advierte que el test es pequeno y que diferencias de un solo foto no son significativas.
- En la prueba de transferencia a otra coleccion, una de 200 propuestas cubria casi toda la foto, lo que indica riesgo de cajas degeneradas en imagenes atipicas.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- No es un modelo de lenguaje: no genera texto, no razona y no soporta agentes ni tool calling; su unica salida es una caja de deteccion.
- Riesgo de falsos positivos en fotos sin ticket: aunque se entreno con objetivos vacios y el test reporta cero falsos positivos, el conjunto de evaluacion contiene solo una foto sin ticket.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/exrepo/receipt-detection-grounding-dino
- Modelo base: https://huggingface.co/IDEA-Research/grounding-dino-base
- Repositorio de Grounding DINO (paper y codigo): https://github.com/IDEA-Research/GroundingDINO
- Paper Grounding DINO: https://arxiv.org/abs/2303.05499
- Dataset de etiquetas (privado, referenciado en la model card): https://huggingface.co/datasets/basketmatter/receipt-detection
- Documentacion del proyecto `bite` (`docs/detection-training.md`, `training/detection/SPEC.md`): no disponible como enlace publico en la informacion proporcionada.
