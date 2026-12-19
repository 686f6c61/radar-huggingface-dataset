# marimap/seahorse

## Resumen

Seahorse 1.0 es un modelo de segmentacion semantica de imagenes submarinas desarrollado por MariMap (Runhaar Ventures B.V.), disenado para etiquetar cada pixel de una fotografia de arrecife de coral con una de 15 clases bentonicas y calcular la cobertura porcentual por clase. Se trata de un DINOv3 ViT-S/16 de aproximadamente 37 millones de parametros, destilado del modelo Cuttlefish (ViT-L/16), que actua como profesor generando pseudo-etiquetas sobre 277.972 imagenes no etiquetadas de cinco fuentes abiertas.

Su relevancia radica en que ofrece un modelo lo suficientemente pequeno para ejecutarse en un telefono movil (exportaciones ONNX y Core ML incluidas), manteniendo una precision de punto del 55,18 % en el conjunto de test de Seaview (2.291 imagenes de 41 sitios). Esto lo hace adecuado para monitorizacion de arrecifes en campo, donde no hay acceso a GPU ni conectividad fiable.

La version 1.0 se publico en diciembre de 2026 y los pesos llevan la licencia DINOv3, una licencia personalizada que no es de codigo abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DINOv3 ViT-S/16 (trunk) con decodificador DPT (taps en bloques 2, 5, 8 y 11) |
| Parametros totales | ~37 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija de 512 x 512 px en exportaciones) |
| Tipos de cuantizacion | float32 (pesos safetensors), fp32 y fp16 en ONNX y Core ML |
| Idiomas soportados | no disponible (modelo de vision, sin componente de texto) |
| Licencia | DINOv3 License (licencia personalizada, no open source) |
| Formato de pesos | safetensors (148 MB, float32), ONNX (fp32/fp16, fijo y dinamico), Core ML (ML Program, fp16) |

## Arquitectura y entrenamiento

El modelo utiliza un trunk DINOv3 ViT-S/16 con taps DPT en los bloques 2, 5, 8 y 11, y un decodificador DPT con canales de reensamblado 96, 192, 384 y 384. Cada salida tiene su propio clasificador, y la cabeza de bleaching usa pooling. El ajuste fino es completo, con el backbone a 0,1 veces la tasa de aprendizaje del resto.

El entrenamiento consistio en 120.000 pasos con batch size 8, precision bf16, tasa de aprendizaje 5e-5 con decaimiento lineal y media movil de pesos (decay 0,999). Se combino un conjunto etiquetado de 11.846 imagenes de entrenamiento mas puntos de Seaview con pseudo-etiquetas generadas por el profesor Cuttlefish (Phase 3, ViT-L/16 con trunk Mantis adaptado) sobre 277.972 imagenes no etiquetadas, con peso 0,5, cuota 0,3 y confianza minima de 0,8 (95 clases) y 0,7 (15 clases). Las fuentes de datos incluyen Coralscapes y Coralscapes V2 (Apache-2.0), fotos bentonicas propias (CC BY 4.0), etiquetas de puntos Seaview (imagenes CC BY 3.0, etiquetas CC BY 4.0) y MariMap marine-data v1.6.0. Se entrenaron dos semillas y se libero la semilla 1 segun una regla fijada antes de leer los resultados (mayor precision de puntos en validacion Seaview; si hay empate a 0,3 puntos, menor error de cobertura).

## Capacidades

- Segmentacion semantica densa de imagenes submarinas con 15 clases bentonicas: HC (coral duro), MIL (coral de fuego), SC (coral blando), SP (esponja), OT (otros invertebrados), CCA (algas coralinas costrosas), TA (algas cespitosas), DCA (coral muerto con algas), HA (Halimeda), SW (algas marinas y otras macroalgas), CYAN (cianobacterias), SG (fanerogamas marinas), RB (escombros), SD (arena) y NB (no bentonico).
- Calculo de cobertura porcentual por clase a partir del mapa de segmentacion.
- El mismo conjunto de pesos, mediante `inference.py`, produce un mapa de 95 clases, un mapa de condicion, un mapa de forma de crecimiento y una probabilidad de blanqueamiento. Las exportaciones para telefono solo incluyen la salida de 15 clases.
- Inferencia con regla de prior de clase por defecto (`argmax(p15 * pi^0.5)`) o argmax plano con `--no-prior`.
- Procesamiento de imagenes grandes mediante teselado de 512 px con mezcla coseno y pasada espejo promediada.
- Ejecucion en dispositivo (on-device) mediante ONNX y Core ML (iOS 16 o superior).
- No dispone de capacidades de texto, tool calling, agentes ni multilingues, al ser un modelo puramente de vision.

## Casos de uso

- Monitorizacion de arrecifes en campo: un biologo marino puede fotografiar cuadrantes con un telefono y obtener el mapa de 15 clases y la cobertura porcentual directamente en el dispositivo, sin conexion, gracias a la exportacion Core ML de 512 x 512 px.
- Seguimiento temporal de salud de arrecifes: la comparacion de mapas de cobertura entre campanas permite detectar cambios en la proporcion de coral vivo frente a algas o coral muerto, usando el mapa de 95 clases y la probabilidad de blanqueamiento con `inference.py`.
- Cartografiado bentonico a partir de transectos fotograficos: el teselado de 512 px con mezcla coseno y la pasada espejo permiten procesar imagenes de alta resolucion (lado corto limitado a 1.800 px) y agregar la cobertura por sitio.
- Investigacion academica y reproducibilidad: el repositorio incluye `eval/`, `gprior.json`, `label_spaces/cs-v2-95.json` y `ATTRIBUTION.md`, lo que facilita replicar la evaluacion sobre Seaview y comparar con otros modelos.
- Integracion en aplicaciones moviles de ciencia ciudadana: la exportacion Core ML fija de 512 x 512 px permite que voluntarios clasifiquen fotos de arrecife en iOS 16+ sin infraestructura de servidor.
- Procesamiento por lotes en servidor: la exportacion ONNX fp16 con entrada fija de 512 x 512 px puede desplegarse en pipelines de procesamiento masivo de imagenes de cinco fuentes abiertas ya presentes en el entrenamiento.
- Deteccion de blanqueamiento: la cabeza de bleaching con pooling, disponible en `inference.py`, permite priorizar imagenes con alta probabilidad de blanqueamiento para revision humana.

## Benchmarks y rendimiento

Evaluacion en el conjunto de test de Seaview (2.291 imagenes de 41 sitios, 15 clases), con lado corto limitado a 1.800 px, pasada espejo y pesos EMA (semilla 1, paso 120.000):

| Medida | Argmax plano | Prior (por defecto) |
|---|---|---|
| Precision de punto | 53,42 % | 55,18 % |
| Precision de coincidencia exacta | 70,05 % | 70,73 % |
| Error de cobertura por imagen | no disponible (dato truncado en la model card) | no disponible (dato truncado en la model card) |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros, que no aplican a un modelo de segmentacion de vision).

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene ~37 millones de parametros; los pesos en float32 ocupan 148 MB. En fp16 la huella de pesos ronda los 74 MB, mas activaciones para teselas de 512 x 512 px, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; no requiere A100 ni H100. En CPU la inferencia es viable para imagenes individuales.
- Cabe en GPU consumer: si, en practicamente cualquier tarjeta moderna (RTX 4090, RTX 3060, incluso integradas) y en telefonos iOS 16+ via Core ML.
- Opciones de despliegue: `inference.py` con PyTorch + timm (1.0.20 o superior) + safetensors + numpy + pillow; ONNX Runtime para las exportaciones ONNX (fija y dinamica, fp32/fp16); Core ML para iOS 16+.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La opcion `--no-flip` reduce a la mitad el tiempo de ejecucion al omitir la pasada espejo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Seahorse 1.0 (marimap) | ~37 M | 512 x 512 px (exportaciones); hasta 1.800 px lado corto en `inference.py` | 55,18 % precision de punto en Seaview test (15 clases) | DINOv3 License (personalizada) | Hugging Face, ONNX, Core ML |
| Cuttlefish (profesor) | ViT-L/16 (tamano no especificado en la informacion) | no disponible | no disponible en la informacion proporcionada | no disponible | no disponible |
| DINOv3 ViT-S/16 (base) | ~21-22 M (trunk ViT-S/16; no confirmado en la informacion) | no aplica (backbone) | no aplica (no es segmentador) | DINOv3 License | Hugging Face (facebook/dinov3-vits16-pretrain-lvd1689m) |

No se dispone de datos de otros segmentadores bentonicos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia: los pesos llevan la DINOv3 License, una licencia personalizada que no es de codigo abierto; es obligatorio leer `LICENSE.md` antes de cualquier uso, incluido el comercial.
- El modelo hereda una advertencia conocida sobre escenas de arrecife de su profesor Cuttlefish (la model card la menciona pero el detalle no esta en la informacion disponible).
- Las exportaciones ONNX dinamicas pierden acuerdo con PyTorch por debajo del 99,5 % fuera de 512 x 512 px; se recomienda usar la exportacion fija.
- Las exportaciones ONNX y Core ML no aplican el prior de clase por defecto; para replicar la regla por defecto hay que anadir 0,5 x log(`pi_floored`) de `gprior.json` a los logits antes del argmax.
- Las exportaciones para telefono solo incluyen la salida de 15 clases; el mapa de 95 clases, el de condicion, el de forma de crecimiento y la probabilidad de blanqueamiento requieren `inference.py`.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de clasificacion erronea de pixeles, especialmente en clases poco representadas o escenas fuera de la distribucion de entrenamiento.
- Sesgos: no se documentan sesgos especificos en la informacion disponible; el conjunto de entrenamiento procede de cinco fuentes abiertas y fotos propias, lo que puede introducir sesgo geografico o de condiciones de iluminacion.
- Limitaciones de contexto o idioma: no aplica (modelo de vision sin texto); la resolucion de entrada en exportaciones esta fijada a 512 x 512 px.
- Caveat para produccion: la evaluacion se realizo una sola vez sobre los conjuntos de test tras elegir semilla y regla en validacion; el error de cobertura por imagen no esta disponible en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/marimap/seahorse
- Modelo base: https://huggingface.co/facebook/dinov3-vits16-pretrain-lvd1689m
- Dataset: https://huggingface.co/datasets/marimap/marine-data
- Paper (arXiv): https://arxiv.org/abs/2508.10104
- Licencia DINOv3: `LICENSE.md` en el repositorio de Hugging Face
- Atribuciones: `ATTRIBUTION.md` en el repositorio de Hugging Face
