# constructelligence/electrical-circuit-connectivity

## Resumen

`electrical-circuit-connectivity` (denominado también circuits-0.6 en la model card) es un modelo de segmentación de imágenes desarrollado por Constructelligence, una empresa de software de inteligencia para la construcción. Su función es leer planos eléctricos (E-sheets) en formato escaneado, fotografiado o renderizado desde PDF y devolver qué dispositivos están conectados a qué circuito: receptáculos, interruptores, luminarias, señales de salida y cajas de conexión, junto con los trazados de cableado dibujados entre ellos, los circuitos con home run y una estimación del cableado por circuito.

El modelo se distribuye en formato ONNX para ejecutarse con ONNX Runtime, incluyendo en navegador, y está entrenado específicamente para planos eléctricos de Reino Unido y Estados Unidos. La arquitectura es una U-Net de 1,7 millones de parámetros llamada CircuitNet que produce mapas de calor de centros por clase, tamaños de caja en escala logarítmica y una máscara única de cableado; un decodificador posterior (`decode.py`) convierte esas salidas en un grafo de conectividad mediante esqueletonización, resolución de cruces y union-find.

Es relevante porque aborda una tarea de takeoff eléctrico (cubicación de instalaciones) que normalmente requiere revisión manual, y lo hace con un modelo ligero y de licencia Apache-2.0. No obstante, la propia model card advierte de que se trata de un modelo lite de la tier abierta de la empresa, pensado para investigación y evaluación, y que su precisión en planos reales es moderada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net (CircuitNet) de 1,7 M de parámetros con salidas stride-2 y decodificador de grafo posterior |
| Parametros totales | 1,7 millones (1.7M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (distribución en ONNX; no se detallan variantes cuantizadas) |
| Idiomas soportados | no disponible (entrada de imagen; entrenado para planos de Reino Unido y Estados Unidos) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

CircuitNet es una U-Net de 1,7 millones de parámetros que recibe entrada en escala de grises y produce salidas con stride 2: `peaks` (13 mapas de calor de centros por clase, ya con NMS 3×3 aplicado, correspondientes a 12 clases de símbolo más la punta de flecha de home run), `size` (tamaño de caja en escala logarítmica) y `wire` (una única máscara de cableado en la que los arcos y las líneas de home run aparecen como líneas centrales continuas, los tramos discontinuos se puentean y se excluyen muros, arcos de puerta, cotas y marcas de conductores).

El decodificador `decode.py` transforma esas salidas en un grafo: corta la máscara en cada símbolo para que cada trazado dibujado sea un trazo propio, adelgaza los trazos y construye un grafo de esqueleto; resuelve los cruces emparejando las dos continuaciones más rectas en una X, de modo que los trazados que se cruzan sin punto permanecen como circuitos separados; y agrupa los dispositivos en circuitos mediante union-find. Las clases detectadas son `receptacle`, `gfci_receptacle`, `switch`, `switch_3way`, `ceiling_fixture`, `downlight`, `troffer`, `strip_light`, `exit_sign`, `junction_box`, `panelboard`, `data_outlet` y `homerun_arrow`; `data_outlet` y `panelboard` se detectan pero nunca se cablean (los datos son baja tensión y los paneles se alimentan por home runs).

El entrenamiento se realizó sobre planos sintéticos y conjuntos de planos públicos publicados abiertamente. No se detallan en la información disponible el número de tokens, la composición exacta del dataset ni si hubo RLHF o DPO (no aplica a un modelo de segmentación). La model card indica que existen modelos de producción de mayor tamaño en una tier separada de la empresa.

## Capacidades

- Segmentación de símbolos eléctricos en planos: 12 clases de símbolo más la punta de flecha de home run.
- Detección de trazados de cableado: máscara única de cableado con arcos, home runs, tramos discontinuos puenteados y exclusión de muros, arcos de puerta, cotas y marcas de conductores.
- Resolución de conectividad: agrupación de dispositivos en circuitos mediante grafo de esqueleto, resolución de cruces sin punto y union-find.
- Identificación de circuitos con home run y estimación aproximada del cableado por circuito en la hoja.
- Salida en JSON y overlay visual sobre la imagen de entrada.
- Ejecución con ONNX Runtime, incluyendo en navegador web.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües en el sentido de modelos de lenguaje.

## Casos de uso

- Takeoff eléctrico asistido: el modelo lee una hoja eléctrica escaneada o renderizada y devuelve qué dispositivos pertenecen a cada circuito, lo que permite al estimador calcular longitudes de cableado por circuito sin recorrer manualmente toda la hoja; es adecuado porque su salida ya incluye agrupación por circuito y home runs.
- Revisión de planos en obra: un contratista puede fotografiar una E-sheet impresa y obtener un overlay con los símbolos detectados y los trazados de cableado para comprobar visualmente si el dibujo es coherente antes de ejecutar.
- Control de calidad de dibujo: comparar la conectividad extraída con la esperada en un conjunto de planos para detectar circuitos sin home run o dispositivos sin cablear; el modelo reporta home runs encontrados y pares en el mismo circuito.
- Integración en herramientas web de constructores: al ejecutarse con ONNX Runtime en navegador, permite procesar planos en el cliente sin enviar documentos sensibles a un servidor.
- Estimación preliminar de material: la estimación aproximada de cableado por circuito sirve como primera aproximación para presupuestos, siempre que se valide manualmente por la precisión moderada en planos reales.
- Investigación y evaluación en visión para construcción: el modelo y sus métricas publicadas sirven como línea base reproducible para tareas de segmentación de símbolos y conectividad en E-sheets.
- Clasificación de dispositivos por tipo: la detección por clase (receptáculos, GFCI, interruptores, luminarias, señales de salida, cajas de conexión) permite inventariar dispositivos en una hoja para listados de material.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y en la model card (no verificados, `verified: false`):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Detección de símbolos eléctricos en E-sheets | Synthetic held-out sheets (800 tiles, scan-degraded), split test | Symbols F1 (all classes) | 0,966 |
| Conectividad de circuitos en E-sheets reales | Real US E-sheets, held out (5 plan regions), split test | Circuited devices found (recall) | 0,736 |
| Conectividad de circuitos en E-sheets reales | Real US E-sheets, held out (5 plan regions), split test | Wiring runs F1 | 0,541 |
| Conectividad de circuitos en E-sheets reales | Real US E-sheets, held out (5 plan regions), split test | Same-circuit pair F1 | 0,759 |

Resultados adicionales en 800 hojas sintéticas 512×512 retenidas (semillas nunca usadas en entrenamiento) con degradación de escaneo (ruido, desenfoque, JPEG, umbralización y contraste desvaído), según la model card:

| Metrica | Modelo | Decoder con entradas perfectas (techo) | Baseline de vecino más cercano |
|---|---|---|---|
| Wiring runs F1 | 0,836 | 0,902 | 0,323 |
| Same-circuit pair F1 | 0,817 | 0,839 | 0,247 |
| Circuitos reproducidos exactamente | 60,0% | 70,7% | 2,3% |
| Home runs encontrados | 90,8% | 95,9% | — |
| Symbols F1 (all classes) | 0,966 | 1,000 | 1,000 |

Detección de símbolos por clase (fragmento disponible en la información proporcionada):

| Clase | GT boxes | Precision | Recall | F1 |
|---|---|---|---|---|
| `receptacle` | 11000 | 0,961 | 0,999 | 0,979 |
| `gfci_receptacle` | 1595 | 0,984 | 0,870 | no disponible (dato truncado en la información proporcionada) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 1,7 millones de parámetros en formato ONNX, el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es suficiente, y también es viable en CPU.
- Cabe en GPU consumer: sí, con margen amplio, dado el tamaño de 1,7 M de parámetros.
- Opciones de despliegue: ONNX Runtime (incluido en navegador web, según la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la información disponible. La model card incluye un baseline de vecino más cercano como referencia interna (Wiring runs F1 0,323; Same-circuit pair F1 0,247; circuitos reproducidos exactamente 2,3%), pero no se ofrecen alternativas de terceros para comparar parámetros, contexto, rendimiento, licencia y disponibilidad.

## Limitaciones y advertencias

- Es una ayuda de delineación para takeoff y revisión; no es una comprobación de cumplimiento normativo ni un as-built. Lee lo que está dibujado.
- La precisión en planos reales es moderada y varía según el estilo de delineación: Wiring runs F1 de 0,541 y recall de dispositivos cableados de 0,736 en E-sheets reales de EE. UU.
- El modelo es una tier lite liberada para investigación y evaluación; los modelos de producción de la empresa son una tier separada y de mayor tamaño.
- Entrenado para planos eléctricos de Reino Unido y Estados Unidos; no se garantiza su comportamiento en otros países o convenciones de dibujo.
- No se detallan sesgos conocidos en la información disponible.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de falsos positivos y falsos negativos en la detección de símbolos y trazados, y de errores en la resolución de cruces.
- Restricciones de licencia: Apache-2.0, permite uso comercial con las obligaciones habituales de la licencia.
- Caveats para producción: la propia model card indica que su uso previsto es como ayuda de delineación y que la precisión en planos reales requiere validación humana; no debe usarse como única fuente para decisiones de cumplimiento o ejecución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/constructelligence/electrical-circuit-connectivity
- Constructelligence: https://constructelligence.co/?utm_source=huggingface&utm_medium=model_card&utm_campaign=electrical-circuit-connectivity
- Herramientas y modelos open source: https://constructelligence.co/open-source/?utm_source=huggingface&utm_medium=model_card&utm_campaign=electrical-circuit-connectivity
- ConstructBench AI benchmark: https://constructelligence.co/constructbench/?utm_source=huggingface&utm_medium=model_card&utm_campaign=electrical-circuit-connectivity
- Todos los modelos en Hugging Face: https://huggingface.co/constructelligence
