# constructelligence/electrical-circuit-connectivity

## Resumen

Electrical circuit connectivity (circuits-0.6) es un modelo de segmentación de imagen especializado en planos eléctricos, desarrollado por Constructelligence. Su función es leer una hoja eléctrica (escaneada, fotografiada o renderizada desde PDF) y devolver qué dispositivos están conectados a qué circuito: receptáculos, interruptores, luminarias, señales de salida y cajas de conexión, junto con las tiradas de cable dibujadas entre ellos y los circuitos que tienen acometida (home run).

El modelo se compone de CircuitNet, una U-Net de 1,7 millones de parámetros que procesa entrada en escala de grises y genera mapas de calor por clase, tamaños de caja y una máscara de cableado, más un decodificador (decode.py) que convierte esas salidas en un grafo de circuitos mediante esqueletonización, resolución de cruces y union-find. Se distribuye en formato ONNX bajo licencia Apache 2.0.

Es relevante para el sector de la construcción y el takeoff eléctrico porque automatiza una tarea de interpretación de planos que normalmente requiere revisión manual. No obstante, el propio autor lo etiqueta como modelo "lite", entrenado con hojas sintéticas y conjuntos públicos, y advierte que su precisión en hojas reales es moderada y variable según el estilo de dibujo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net (CircuitNet) + decodificador basado en grafos |
| Parametros totales | 1,7 millones (CircuitNet) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de 512×512 píxeles) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (procesa dibujos técnicos, no texto libre) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

CircuitNet es una U-Net de 1,7 millones de parámetros que recibe imágenes en escala de grises y produce salidas con stride 2: 13 mapas de calor de centros por clase (12 clases de símbolo más la punta de flecha de acometida), ya con supresión de no máximos 3×3 aplicada, un mapa de tamaño de caja en escala logarítmica y una única máscara de cableado. En esta máscara, los arcos y las líneas de acometida aparecen como líneas centrales continuas, las tiradas discontinuas se puentean y se excluyen muros, giros de puerta, cotas y marcas de conductores.

El decodificador corta la máscara en cada símbolo para que cada tirada dibujada sea un trazo independiente, adelgaza los trazos y construye un grafo de esqueleto. En los cruces en X empareja las dos continuaciones más rectas, de modo que las tiradas que se cruzan sin punto quedan como circuitos separados; un par de brazos perfectamente rectos junto a un símbolo se interpreta como una tirada que pasa de largo. Los extremos de trazo se asignan a símbolos o puntas de flecha y un union-find agrupa los dispositivos en circuitos.

El entrenamiento se realizó con hojas sintéticas y conjuntos de planos públicos abiertos. No se detalla en la información disponible el número de tokens ni la composición exacta del dataset, ni si hubo RLHF o DPO (no procede en un modelo de segmentación). Las clases detectadas son: receptacle, gfci_receptacle, switch, switch_3way, ceiling_fixture, downlight, troffer, strip_light, exit_sign, junction_box, panelboard, data_outlet y homerun_arrow; data_outlet y panelboard se detectan pero nunca se cablean.

## Capacidades

- Detección y segmentación de 13 clases de símbolos eléctricos en planos de planta.
- Extracción de la máscara de cableado con exclusión de muros, puertas, cotas y marcas de conductores.
- Resolución de cruces de tiradas sin punto de conexión para mantener circuitos separados.
- Agrupación de dispositivos en circuitos mediante union-find sobre el grafo de esqueleto.
- Identificación de acometidas (home runs) mediante puntas de flecha rellenas.
- Estimación aproximada de la cantidad de cableado por circuito en la hoja.
- Funciona sobre escaneos, fotografías y renders de PDF con degradación (ruido, desenfoque, JPEG, umbralizado, contraste desvanecido).
- Entrenado para planos eléctricos de Reino Unido y Estados Unidos.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües de texto: es un modelo puramente visual.

## Casos de uso

- Takeoff eléctrico automatizado: el modelo lee la hoja y devuelve dispositivos y tiradas por circuito, lo que permite generar listados de material y metrajes de cable sin recorrer el plano a mano.
- Revisión de planos en fase de diseño: al agrupar dispositivos por circuito, un revisor puede detectar receptáculos o luminarias asignados a circuitos inesperados antes de emitir el plano.
- Digitalización de archivos históricos: al tolerar ruido, desenfoque y umbralizado, es adecuado para escanear hojas antiguas en papel y recuperar la topología de circuitos.
- Control de calidad de entregables CAD: comparar los circuitos extraídos del modelo con la geometría vectorial del PDF permite localizar incoherencias entre capas de dibujo.
- Estimación de longitud de cableado por circuito: la máscara de cableado y el grafo permiten aproximar la longitud dibujada de cada tirada, útil para presupuestos preliminares.
- Asistencia a la coordinación entre disciplinas: al identificar paneles y acometidas, se puede cruzar la información eléctrica con la de otras especialidades durante la revisión de interferencias.
- Preprocesado para pipelines de visión mayores: las salidas estructuradas (símbolos, cajas, máscara de cable) sirven como entrada a sistemas de documentación o de comparación de versiones de planos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en 800 hojas sintéticas de 512×512 con degradación de escaneo:

| Métrica | Modelo | Decodificador con entradas perfectas | Baseline de vecino más cercano |
|---|---|---|---|
| F1 de tiradas de cableado | 0,836 | 0,902 | 0,323 |
| F1 de pares en el mismo circuito | 0,817 | 0,839 | 0,247 |
| Circuitos reproducidos exactamente | 60,0 % | 70,7 % | 2,3 % |
| Acometidas encontradas | 90,8 % | 95,9 % | — |
| F1 de símbolos (todas las clases) | 0,966 | 1,000 | 1,000 |

Detección por clase de símbolo (hojas sintéticas):

| Clase | Cajas GT | Precisión | Recall | F1 |
|---|---|---|---|---|
| receptacle | 11000 | 0,961 | 0,999 | 0,979 |
| gfci_receptacle | 1595 | 0,984 | 0,870 | 0,923 |
| switch | 2008 | 0,894 | 0,906 | 0,900 |
| switch_3way | 677 | 0,963 | 0,852 | 0,904 |
| ceiling_fixture | 884 | 0,934 | 0,829 | 0,878 |
| downlight | 4052 | 0,942 | 0,981 | 0,961 |
| troffer | 4266 | 0,995 | 0,997 | 0,996 |
| strip_light | 1017 | 0,990 | 0,997 | 0,994 |
| exit_sign | 963 | 0,993 | 0,975 | 0,984 |
| junction_box | 133 | 0,716 | 0,511 | 0,597 |
| panelboard | 19 | 1,000 | 0,474 | 0,643 |
| data_outlet | 260 | 0,996 | 0,965 | 0,981 |
| homerun_arrow | 7257 | 0,956 | 0,995 | 0,975 |

En hojas reales de EE. UU. (5 regiones de 4 hojas no vistas durante el entrenamiento, 439 dispositivos cableados y 284 tiradas dibujadas), los resultados declarados en el model-index son: recall de dispositivos cableados 0,736, F1 de tiradas de cableado 0,541 y F1 de pares en el mismo circuito 0,759. La información disponible no incluye el resto de la tabla de resultados en hojas reales.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, inferior a 1 GB, dado que el modelo tiene 1,7 millones de parámetros y opera sobre entradas de 512×512 píxeles.
- GPU recomendadas: cualquier GPU moderna sirve; una RTX 3060 o superior es más que suficiente. Para lotes grandes, A100 o H100 aportan margen de sobra.
- Cabe en cualquier GPU de consumo e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: ONNX Runtime es la vía natural; también se puede exportar a TensorRT o ejecutar con OpenCV DNN. No se indica soporte para vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| electrical-circuit-connectivity (circuits-0.6) | 1,7 M | 512×512 píxeles | Segmentación de símbolos y cableado eléctrico | Apache 2.0 | Hugging Face (ONNX) |
| Segment Anything (SAM) | 632 M (ViT-H) | 1024×1024 píxeles | Segmentación genérica | Apache 2.0 | Hugging Face |
| YOLOv8-seg | 3,2 M–68 M según variante | Resolución variable | Segmentación de instancias genérica | AGPL-3.0 | Ultralytics |

No se dispone de información sobre modelos directamente comparables entrenados específicamente para conectividad de circuitos eléctricos en planos. SAM y YOLOv8-seg son alternativas genéricas de segmentación, pero no resuelven la agrupación en circuitos ni la interpretación de tiradas de cableado sin trabajo adicional.

## Limitaciones y advertencias

- El autor la describe como herramienta de asistencia al dibujo y revisión; no es una comprobación de cumplimiento normativo ni un as-built.
- La precisión en hojas reales es moderada (F1 de tiradas 0,541; recall de dispositivos 0,736) y varía según el estilo de dibujo.
- Las clases con pocos ejemplos tienen rendimiento bajo: junction_box (F1 0,597) y panelboard (recall 0,474).
- data_outlet y panelboard se detectan pero nunca se cablean, por lo que no aparecen en la agrupación de circuitos.
- El modelo se entrenó con hojas sintéticas y conjuntos públicos; puede generalizar mal a estilos de dibujo, simbología o normativas no representadas.
- No se especifican sesgos conocidos ni riesgos de alucinación en la información disponible; al ser un modelo visual, el riesgo principal es la falsa detección o la omisión de símbolos.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados.
- Licencia Apache 2.0: permite uso comercial con atribución, pero el autor comercializa modelos de producción propietarios en constructelligence.co, por lo que conviene revisar los términos antes de integrarlo en un producto.
- No se indica soporte multilingüe ni procesamiento de texto; los idiomas de la ficha aparecen como no disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/constructelligence/electrical-circuit-connectivity
- Sitio del autor: https://constructelligence.co
