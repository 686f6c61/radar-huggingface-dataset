# gutpunkt/Hairwind-LTX2.3-IC-LoRA

## Resumen

Hairwind es un IC-LoRA (in-context LoRA) desarrollado por el usuario independiente gutpunkt sobre el modelo de generacion de video LTX 2.3 de Lightricks. Su funcion es convertir un video de referencia de una persona con el pelo quieto en el mismo plano con el cabello agitado por rafagas de viento, sin necesidad de simulacion fisica ni composicion en postproduccion. Se presenta como un adaptador de "VFX en una caja" para insertar viento en metraje de accion real.

Tecnicamente se trata de un adaptador LoRA de rango 32 y alpha 32 aplicado sobre las proyecciones de atencion y feed-forward del modelo base LTX 2.3 (variante 22B dev), entrenado con el trainer oficial `ltx-trainer` de Lightricks con estrategia flexible y condicionamiento por referencia. El entrenamiento se realizo exclusivamente con datos sinteticos generados en Blender 5.2 (Cycles): 96 pares calmado/viento de 121 frames a 960x544 y 24 fps.

Esta es la version v01, marcada explicitamente como work in progress por el autor. Funciona en el conjunto de validacion sintetico, pero sobre metraje real el efecto es sutil e inconsistente. Es relevante como ejemplo temprano de la familia de "element IC-LoRAs" (aire, fuego, tierra) que el autor planea desarrollar, y por documentar con detalle un flujo completo de generacion de datos sinteticos para entrenamiento de adaptadores de video.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (IC-LoRA) sobre el transformer de difusion de video LTX 2.3 |
| Parametros totales | No disponible (adaptador LoRA; el modelo base es de 22B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base opera sobre clips de 121 frames, 8n+1) |
| Tipos de cuantizacion | No disponible; pesos en bf16 durante el entrenamiento |
| Idiomas soportados | No disponible (modelo de video; los prompts de validacion estan en ingles) |
| Licencia | LTX-2 Community License |
| Formato de pesos | safetensors (`hairwind_v01_ltx23_ic_lora.safetensors`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre LTX 2.3, un modelo de difusion de video de 22B parametros en su variante dev. El LoRA tiene rango 32, alpha 32 y afecta a las proyecciones de atencion y feed-forward. El entrenamiento se ejecuto con el `ltx-trainer` oficial de Lightricks, con estrategia flexible y condicionamiento por referencia, incluyendo un 20 por ciento de condicionamiento sobre el primer frame. Se realizaron 3000 pasos con batch size 1, optimizador AdamW, learning rate 2e-4 con decaimiento lineal y precision bf16, en una unica GPU H100 SXM durante aproximadamente 6,6 horas.

Los datos de entrenamiento son completamente sinteticos y se generaron en Blender 5.2 con Cycles. Se construyo una cabeza 3D con pelo simulado mediante Geometry Nodes y dinamica de pelo horneada, y cada plano se renderizo dos veces con camara, iluminacion, muestras y gestion de color identicas: una version calmada (guias sin simular) y otra con viento (simuladas). El diseno es factorial completo: 4 entornos HDRI x 2 tonos de piel x 2 colores de pelo x 2 peinados (corto y bob a la mandibula) = 32 combinaciones, con 3 segmentos cada una, totalizando 96 pares calmado/viento. Cada clip tiene 121 frames, 960x544, 24 fps y camara en orbita lenta. Las captions describen el clip objetivo (con viento) y comienzan con la palabra disparadora `WINDSTORM`.

## Capacidades

- Conversion de video a video: toma un clip de referencia con el pelo quieto y genera el mismo plano con el cabello agitado por el viento.
- Transferencia de efecto sobre metraje real: el efecto se transfiere a pelo real, aunque de forma sutil segun las pruebas del autor.
- Condicionamiento por referencia de video (in-context), no solo por prompt de texto.
- Uso de palabra disparadora (`WINDSTORM`) en el prompt para activar el efecto.
- Generacion de datos sinteticos de entrenamiento mediante pipeline reproducible en Blender.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un adaptador de generacion de video.
- No dispone de control de intensidad ni direccion del viento mediante el prompt en esta version.
- El efecto se limita al pelo; no afecta a ropa, follaje ni entorno.

## Casos de uso

- Postproduccion VFX de plano corto: insertar viento en el pelo de un actor en un plano ya rodado sin recurrir a simulacion de pelo ni composicion, usando el clip original como referencia y el prompt con `WINDSTORM`.
- Pruebas de concepto en previsualizacion: generar variantes con viento de un plano para decidir en direccion si merece la pena un efecto de simulacion completo en produccion.
- Generacion de datos sinteticos para otros modelos: el pipeline en Blender documentado por el autor (pares calmado/viento con camara, luz y color identicos) sirve como plantilla para crear datasets de pares video-video para entrenar otros adaptadores.
- Investigacion en adaptadores de video: caso de estudio de IC-LoRA de bajo rango (32) entrenado con 96 pares sinteticos en una sola H100 durante 6,6 horas, util para calibrar expectativas de coste y volumen de datos.
- Experimentacion en ComfyUI: integracion con los nodos LTX IC-LoRA para flujos de video-to-video en local, con ajustes recomendados de 960x544, 121 frames, 30 pasos y CFG 3.0.
- Demostracion tecnica y docencia: ejemplo de transferencia de efecto fisico (viento) condicionada por referencia, con limitaciones documentadas y hoja de ruta publica hacia v02 y v03.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta pruebas cualitativas sobre tres clips reales (dos de Pexels y un extracto de la rueda de prensa del FOMC del 28 de octubre de 2026), en las que el efecto se transfiere pero de forma sutil, y sobre el conjunto de validacion sintetico, donde funciona.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende del modelo base LTX 2.3 (22B dev) y de su cuantizacion, no del adaptador, que ocupa 0,4 GB en el repositorio.
- GPU recomendadas: el entrenamiento se realizo en 1x H100 SXM (80 GB) durante unas 6,6 horas; para inferencia se requiere capacidad suficiente para el modelo base de 22B.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; el modelo base de 22B condiciona fuertemente este punto.
- Opciones de despliegue: ComfyUI con los nodos LTX IC-LoRA, o el pipeline de inferencia y validacion de `ltx-trainer`.
- Latencia y throughput: no disponibles.
- Ajustes de inferencia recomendados por el autor: resolucion 960x544 o multiplo de 32, numero de frames `8n+1` (por ejemplo 121), 30 pasos, CFG 3.0.

## Comparativa con modelos similares

No disponible. No se han proporcionado en la informacion modelos comparables de la misma categoria (IC-LoRAs de efectos sobre video). Como referencia contextual, el unico pariente directo documentado es el propio modelo base Lightricks/LTX-2.3 y los IC-LoRAs oficiales de LTX-2 mencionados por el autor, para los que no se aportan especificaciones comparativas.

## Limitaciones y advertencias

- Version v01 explicitamente marcada como work in progress; el autor advierte de artefactos y recomienda probar sobre metraje propio antes de cualquier uso serio.
- La direccion del viento esta ligada a la cara: en todos los pares de entrenamiento el viento sopla desde el frente del personaje, por lo que si la cabeza gira, el viento gira con ella. La v02 planea desacoplar esto con viento fijo al mundo y cuatro direcciones.
- El efecto solo afecta al pelo; ropa, follaje y entorno no se modifican. El movimiento de tela esta previsto para v02/v03.
- Brecha de dominio: entrenado con una unica cabeza CG sintetica y dos peinados; sobre metraje real el efecto suele ser mas debil o inconsistente, especialmente con peinados muy distintos a los del conjunto de entrenamiento.
- Sin control de intensidad ni direccion del viento mediante el prompt en esta version.
- Riesgo de alucinacion y artefactos de video: al ser un modelo generativo, puede introducir deformaciones en el pelo, la cara o el fondo del clip de referencia.
- Licencia: los pesos son derivados de LTX 2.3 y se publican bajo la LTX-2 Community License; es imprescindible revisar los terminos de dicha licencia antes de cualquier uso comercial.
- Idioma: los prompts de validacion estan en ingles y no se documenta soporte multilingue.
- El ejemplo del FOMC se presenta como demo tecnica de un render modificado por IA y no representa un evento real; conviene ser transparente si se usa material similar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gutpunkt/Hairwind-LTX2.3-IC-LoRA
- Modelo base LTX 2.3: https://huggingface.co/Lightricks/LTX-2.3
- Licencia LTX-2 Community License: https://huggingface.co/Lightricks/LTX-2.3/blob/main/LICENSE
- Repositorio del trainer LTX-2: https://github.com/Lightricks/LTX-2
- Muestras del modelo: carpeta `samples/` del repositorio (incluye `samples/real/` con pruebas sobre metraje real)
- Configuracion de entrenamiento: `training_config.yaml` en el repositorio
- Clips de stock de Pexels usados en las pruebas: IDs 14562268 y 16442065 en https://www.pexels.com
- Video publico de la rueda de prensa del FOMC del 28 de octubre de 2026: https://www.federalreserve.gov
