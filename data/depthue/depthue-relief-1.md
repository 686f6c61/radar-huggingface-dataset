# depthue/depthue-relief-1

## Resumen

Depthue Relief 1 es un modelo de estimación de profundidad monocular especializado en fotografías de objetos que ya son un relieve: monedas, medallas, placas, sellos y tallas. Lo desarrolla Depthue y se construye como un ajuste fino (fine-tuning) de Depth Anything V2 Small, del que hereda la arquitectura y el tamaño (24,8 millones de parámetros) y la licencia Apache 2.0.

El problema que resuelve es concreto: los modelos de profundidad generales aprenden de habitaciones, calles y objetos y, ante una moneda, devuelven una única protuberancia suave y leen la tinta impresa como si fuera altura. Cuando esa salida se lleva a una grabadora láser o a una CNC, la máquina talla esa protuberancia errónea. Depthue Relief 1 se entrenó con renders de monedas, placas y escaneos de tallas con verdad de referencia exacta para que una superficie plana permanezca plana y solo sobresalga lo que realmente está elevado.

Es relevante porque ataca un caso de uso industrial muy específico (generación de mapas de altura para grabado láser y CNC) con un modelo pequeño, desplegable en navegador mediante Transformers.js, y con una mejora medida sustancial frente a su modelo base en ese dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de estimación de profundidad monocular derivada de Depth Anything V2 Small (transformer con codificador DINOv2 y decodificador DPT) |
| Parametros totales | 24.785.089 (24,8 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de texto); tamaño de entrada recomendado 770 px de lado, 518 px por defecto |
| Tipos de cuantizacion | ONNX fp32 y fp16 (WebGPU) y ONNX 8 bits (WASM); pesos safetensors en fp32 |
| Idiomas soportados | No disponible (modelo de visión; no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (fp32, fp16, int8) |

Otros datos del repositorio: tamaño del repo 0,3 GB, librería transformers.js, pipeline depth-estimation, modelo base depth-anything/Depth-Anything-V2-Small-hf, 762 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo reutiliza exactamente la red de Depth Anything V2 Small: un codificador de visión tipo DINOv2 y un decodificador de profundidad tipo DPT que produce un mapa de disparidad relativa (valores mayores indican mayor cercanía). No se añaden parámetros nuevos; el ajuste es sobre los pesos existentes, por lo que el recuento de parámetros se mantiene en 24,8 M.

El entrenamiento se realizó exclusivamente con datos renderizados: monedas, placas y escaneos de tallas generados sintéticamente con profundidad de referencia exacta del renderizador. La model card indica explícitamente que no se usó ninguna subida de clientes y que cada modelo 3D empleado está acreditado en `CREDITS.md`. No se detalla el número de tokens ni de imágenes de entrenamiento, ni si hubo etapas de RLHF o DPO (no aplicables en un modelo de profundidad). La innovación técnica destacable es el dominio de entrenamiento: el objetivo es que las superficies planas se mantengan planas y que la tinta impresa no se interprete como relieve, algo que los modelos generales no garantizan.

## Capacidades

- Estimación de profundidad monocular sobre imágenes RGB, con salida de disparidad relativa (mayor valor = más cercano).
- Especialización en relieve de bajo perfil: monedas, medallas, placas, sellos y tallas escaneadas.
- Supresión de falso relieve en superficies planas impresas (tarjetas, papel con tinta).
- Preservación de detalle fino: letras, cuentas, cabello y bordes.
- Generación de mapas de altura aptos para grabado láser y mecanizado CNC tras eliminar el plano de mejor ajuste y estirar el rango.
- Ejecución en navegador con Transformers.js (WebGPU con fp16 y WASM con 8 bits) y en Python con `transformers`.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Grabado láser de monedas y medallas: a partir de una fotografía del objeto, el modelo genera un mapa de altura que, tras restar el plano de mejor ajuste y normalizar el rango, se convierte en una imagen de profundidad que la grabadora usa para tallar solo el relieve real, evitando la protuberancia única que producen los modelos generales.
- Mecanizado CNC de placas conmemorativas: la salida de disparidad relativa se transforma en un mapa de altura y de ahí en una trayectoria de herramienta; la supresión de falso relieve en zonas planas reduce el mecanizado innecesario del fondo.
- Digitalización de sellos y medallas de museo: con fotografías de colecciones (el autor publica un conjunto de 57 fotografías de museo con salidas de ambos modelos), el modelo ayuda a extraer el relieve para catalogación o reproducción, manteniendo legibles leyendas y bordes.
- Generación de STL para impresión 3D de relieves: el mapa de profundidad se convierte en malla; el modelo es adecuado porque conserva el detalle fino (letras, cuentas) que se perdería con un modelo de profundidad genérico.
- Control de calidad en joyería y numismática: comparar el mapa de altura extraído de una foto con el diseño original para detectar desgaste o defectos en el relieve, aprovechando que el modelo distingue relieve real de impresión plana.
- Procesado en navegador sin subida de datos: mediante Transformers.js con WebGPU o WASM, el modelo se ejecuta íntegramente en el cliente, lo que permite integrarlo en herramientas web de generación de mapas de altura sin enviar imágenes a un servidor.
- Preprocesado para escaneo 3D de bajo coste: obtener una aproximación de profundidad de un objeto con relieve a partir de una sola foto antes de decidir si merece la pena un escaneo completo.

## Benchmarks y rendimiento

El autor publica resultados sobre 500 imágenes de test renderizadas (100 por familia) construidas con modelos 3D excluidos del entrenamiento. Antes de comparar se elimina el plano de mejor ajuste sobre el objeto tanto en la predicción como en la verdad de referencia.

| Modelo, tamaño de entrada | Monedas: correlación de relieve | Monedas: detalle fino | Placas: correlación de relieve | Placas: detalle fino | Escaneos: correlación de relieve | Objetos: correlación de relieve | Impresiones planas: falso relieve |
|---|---:|---:|---:|---:|---:|---:|---:|
| Depth Anything V2 Small (base), 518 px | 0,57 | 0,35 | 0,78 | 0,50 | 0,55 | 0,81 | 0,074 |
| Depth Anything V2 Small (base), 770 px | 0,59 | 0,43 | 0,80 | 0,60 | 0,59 | 0,83 | 0,078 |
| Depth Anything 3 Mono Large (334 M), 770 px | 0,61 | 0,41 | 0,86 | 0,61 | 0,59 | 0,80 | 0,072 |
| Depthue Relief 1, 518 px | 0,80 | 0,54 | 0,93 | 0,64 | 0,61 | 0,85 | 0,006 |
| Depthue Relief 1, 770 px | 0,83 | 0,63 | 0,94 | 0,72 | 0,63 | 0,87 | 0,008 |

Definiciones: "correlación de relieve" es la correlación entre relieve predicho y verdadero (1 es perfecto); "detalle fino" es la misma métrica tras restar un desenfoque de 3 px (letras, cuentas, cabello); "falso relieve" es el relieve inventado sobre una tarjeta impresa plana como fracción de la dispersión de profundidad de la escena (menor es mejor). El autor advierte de que las imágenes de test provienen del mismo renderizador que las de entrenamiento (con modelos 3D distintos), por lo que la tabla demuestra que el entrenamiento funcionó, no cómo se comporta con fotos reales del usuario. También indica que Marigold v1-0 (10 pasos) y Depth Anything 3 Base, con sus ajustes por defecto, obtuvieron puntuaciones inferiores al modelo base en este test (monedas 0,15 y 0,03) y por eso se incluyen en `benchmark.json` pero no en la tabla.

## Requisitos de hardware

- VRAM estimada: al tratarse de un modelo de 24,8 M de parámetros, la inferencia cabe holgadamente en menos de 1 GB en fp32 y en torno a unos cientos de MB en fp16; el repositorio completo ocupa 0,3 GB.
- GPU recomendadas: cualquier GPU con soporte WebGPU para la variante fp16 en navegador; en servidor, GPU consumer como RTX 3060 o superior son más que suficientes. No requiere A100 ni H100.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna, e incluso en CPU mediante la variante ONNX de 8 bits para WASM.
- Opciones de despliegue: Transformers.js en navegador (WebGPU con fp16, WASM con int8), `transformers` en Python con PyTorch, y ONNX Runtime para entornos sin PyTorch.
- Latencia y throughput: no disponibles en la información proporcionada. El autor recomienda entrada de 770 px para conservar el lettering, frente a los 518 px por defecto del modelo base.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Correlación de relieve en monedas (770 px) | Falso relieve en impresiones planas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Depthue Relief 1 | 24,8 M | 518 px por defecto, 770 px recomendado | 0,83 | 0,008 | Apache 2.0 | Hugging Face, ONNX, Transformers.js |
| Depth Anything V2 Small | 24,8 M | 518 px por defecto | 0,59 | 0,078 | Apache 2.0 | Hugging Face, Transformers.js |
| Depth Anything 3 Mono Large | 334 M | 770 px | 0,61 | 0,072 | No disponible | Hugging Face |
| Marigold v1-0 (10 pasos) | No disponible | No disponible | 0,15 (con ajustes por defecto) | No disponible | No disponible | Hugging Face |

La comparativa se limita al dominio de relieve: fuera de él, Depth Anything V2 Small y Depthue Relief 1 rinden de forma parecida en objetos ordinarios (0,83 frente a 0,87 de correlación de relieve). Depth Anything 3 Mono Large es un modelo mucho mayor (334 M) que, aun así, queda por debajo en monedas y placas.

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento es exclusivamente con renders sintéticos; el comportamiento con fotografías reales puede diferir. El propio autor señala que en las 57 fotografías de museo publicadas, por inspección visual, las letras, bordes y sellos pequeños salen mejor, pero los relieves escultóricos grandes quedan más o menos igual.
- Riesgo de alucinación: como todo modelo de profundidad, puede inventar relieve donde no lo hay, aunque el falso relieve medido en impresiones planas es unas diez veces menor que en el modelo base (0,008 frente a 0,078). No es cero.
- Limitaciones de contexto o idioma: no aplica idioma (modelo de visión). La resolución de entrada condiciona el detalle: a 518 px el lettering se pierde; se recomienda 770 px o el lado largo a 770 px en fotos no cuadradas.
- La salida es disparidad relativa, no profundidad métrica: para un grabado hay que eliminar el plano de mejor ajuste sobre el objeto (una moneda fotografiada en ángulo es una rampa) y estirar el rango. La herramienta de Depthue hace ambos pasos.
- Restricciones de licencia: Apache 2.0, igual que el modelo base, por lo que el uso comercial está permitido con las obligaciones habituales de atribución y aviso de licencia.
- Caveat para producción: la evaluación publicada usa el mismo renderizador en entrenamiento y test, por lo que no garantiza el rendimiento sobre fotos del usuario; conviene validar con imágenes reales del caso de uso concreto antes de desplegar.
- El modelo no procesa texto ni tiene capacidades de lenguaje, agentes o tool calling; su único cometido es la estimación de profundidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/depthue/depthue-relief-1
- Modelo base (Depth Anything V2 Small): https://huggingface.co/depth-anything/Depth-Anything-V2-Small-hf
- Demo en Space: https://huggingface.co/spaces/depthue/depthue-relief-1-demo
- Herramienta web de Depthue (exportación STL y vista 3D): https://depthue.com/tools/depth-map-generator/
- Conjunto de fotografías de museo con salidas de ambos modelos: https://huggingface.co/datasets/depthue/relief-photo-set-1
- Documentación de Transformers.js: https://huggingface.co/docs/transformers.js
- Sitio del autor: https://depthue.com
