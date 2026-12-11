# constructelligence/electrical-circuit-connectivity

## Resumen

`electrical-circuit-connectivity` (también referenciado como circuits-0.6) es un modelo de segmentación de imágenes desarrollado por Constructelligence, una empresa de software de inteligencia para el sector de la construcción. El modelo lee planos eléctricos (E-sheets) en formato de escaneo, fotografía o render de PDF y devuelve qué dispositivos están conectados a qué circuito: cada toma de corriente, interruptor, luminaria, señal de salida y caja de conexiones que detecta, junto con los trazados de cableado dibujados entre ellos y qué circuitos tienen acometida (home run).

Técnicamente se compone de una U-Net denominada CircuitNet de 1,7 millones de parámetros que procesa entrada en escala de grises y produce mapas de calor de centros por clase (13 canales, con supresión de no máximos 3×3), tamaño de caja en escala logarítmica y una máscara única de cableado. Un decodificador posterior (`decode.py`) convierte esas salidas en un grafo de conectividad mediante esqueletonización, resolución de cruces y agrupación por union-find.

Es relevante porque automatiza una tarea de takeoff eléctrico que tradicionalmente requiere revisión manual de planos, y lo hace con un modelo ligero ejecutable en ONNX Runtime en el navegador. Esta versión es el nivel abierto (lite) del modelo, liberado para investigación y evaluación; los modelos de producción de la compañía son un nivel superior separado y de mayor tamaño.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | U-Net (CircuitNet), 1,7 M de parámetros, entrada en escala de grises, salidas stride-2 |
| Parámetros totales | 1.700.000 (1,7 M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (procesa dibujos técnicos, no texto libre) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

CircuitNet es una U-Net de 1,7 millones de parámetros que recibe imágenes en escala de grises y emite tres tipos de salida a resolución stride-2: `peaks` (13 mapas de calor de centros por clase, ya con NMS 3×3 aplicado, que cubren 12 clases de símbolo más la punta de flecha de acometida), `size` (tamaño de caja en escala logarítmica) y `wire` (una máscara única de cableado en la que los arcos y líneas de acometida aparecen como líneas centrales continuas, los trazados discontinuos se puentean y se excluyen muros, arcos de puerta, cotas y marcas de conductor).

El decodificador (`decode.py`) corta la máscara en cada símbolo para que cada trazado dibujado sea un trazo independiente, adelgaza los trazos y construye un grafo de esqueleto. En los cruces en X empareja las dos continuaciones más rectas, de modo que los trazados que se cruzan sin punto de conexión permanecen como circuitos separados; un par de brazos perfectamente rectos junto a un símbolo se interpreta como un trazado que pasa de largo y no aterriza en él. Los extremos de trazo se asignan a símbolos o puntas de flecha y un union-find agrupa los dispositivos en circuitos.

El modelo fue entrenado con planos sintéticos y conjuntos de dibujos públicos abiertamente publicados. Las clases detectadas son: `receptacle`, `gfci_receptacle`, `switch`, `switch_3way`, `ceiling_fixture`, `downlight`, `troffer`, `strip_light`, `exit_sign`, `junction_box`, `panelboard`, `data_outlet` y `homerun_arrow`. Las clases `data_outlet` y `panelboard` se detectan pero nunca se cablean: los datos son de baja tensión y los paneles se alimentan mediante acometidas. No se detalla en la información disponible el número exacto de tokens de entrenamiento ni si hubo RLHF/DPO (no aplica a un modelo de segmentación).

## Capacidades

- Detección y segmentación de 13 clases de símbolos eléctricos en planos: tomas de corriente, tomas GFCI, interruptores, interruptores de tres vías, luminarias de techo, downlights, troffers, tiras de luz, señales de salida, cajas de conexiones, panelboards, tomas de datos y puntas de flecha de acometida.
- Extracción de la máscara de cableado con exclusión de muros, arcos de puerta, cotas y marcas de conductor.
- Resolución de conectividad: determina qué dispositivos están en el mismo circuito, resolviendo cruces de trazados sin punto de conexión como circuitos separados.
- Identificación de acometidas (home runs) por circuito.
- Estimación aproximada de la cantidad de cableado que cada circuito consume en la hoja.
- Salida en JSON y superposición (overlay) sobre la imagen de entrada.
- Ejecución en ONNX Runtime, incluyendo despliegue en navegador web.
- Procesamiento de escaneos, fotografías y renders de PDF con degradación de escaneo (ruido, desenfoque, JPEG, umbralización, contraste desvanecido).

## Casos de uso

- Takeoff eléctrico automatizado: el modelo lee el plano y devuelve los dispositivos y circuitos en JSON, lo que permite a un contratista generar listados de material y estimaciones de cableado sin revisión manual completa de la hoja.
- Revisión de planos en fase de diseño: al identificar qué dispositivos comparten circuito y dónde hay acometidas, un revisor puede detectar circuitos sin alimentación o agrupaciones inusuales antes de la construcción.
- Integración en herramientas de estimación (estimating software): la salida JSON y el overlay se pueden consumir desde un pipeline que calcule cantidades por circuito y las cruce con precios unitarios.
- Digitalización de archivos de planos históricos: al tolerar degradación de escaneo (ruido, JPEG, contraste bajo), es adecuado para procesar E-sheets antiguos que solo existen en papel escaneado.
- Preprocesado para revisión de cumplimiento normativo: el grafo de conectividad sirve como entrada a un sistema posterior que compruebe requisitos de circuito (el modelo en sí no es una verificación de cumplimiento).
- Despliegue en el navegador para inspección interactiva: al ejecutarse en ONNX Runtime web, permite a un usuario cargar una hoja y ver la superposición de símbolos y circuitos sin instalar software.
- Control de calidad de la documentación eléctrica: comparar la conectividad extraída de varias revisiones de un mismo plano para detectar cambios no documentados en circuitos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en el model-index de la model card.

Detección de símbolos en hojas sintéticas retenidas (800 tiles de 512×512, con degradación de escaneo):

| Métrica | Valor |
|---|---|
| Symbols F1 (todas las clases) | 0,966 |

Conectividad de circuitos en E-sheets reales de EE. UU. retenidas (5 regiones de plano):

| Métrica | Valor |
|---|---|
| Circuited devices found (recall) | 0,736 |
| Wiring runs F1 | 0,541 |
| Same-circuit pair F1 | 0,759 |

Resultados comparativos en hojas sintéticas retenidas (800 tiles):

| Métrica | Modelo | Decodificador con entradas perfectas (techo) | Baseline de vecino más cercano |
|---|---|---|---|
| Wiring runs F1 | 0,836 | 0,902 | 0,323 |
| Same-circuit pair F1 | 0,817 | 0,839 | 0,247 |
| Circuitos reproducidos exactamente | 60,0 % | 70,7 % | 2,3 % |
| Acometidas encontradas | 90,8 % | 95,9 % | — |
| Symbols F1 (todas las clases) | 0,966 | 1,000 | 1,000 |

Detección de símbolos por clase (hojas sintéticas retenidas; la información disponible se trunca en la clase `gfci_receptacle`, con F1 de 0,979 para `receptacle` y precisión 0,984 / recall 0,870 para `gfci_receptacle`):

| Clase | Cajas GT | Precisión | Recall | F1 |
|---|---|---|---|---|
| `receptacle` | 11000 | 0,961 | 0,999 | 0,979 |
| `gfci_receptacle` | 1595 | 0,984 | 0,870 | no disponible (truncado) |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, coherente con un modelo de 1,7 M de parámetros en formato ONNX; no se publica una cifra concreta en la información disponible.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer moderna es sobradamente suficiente. El modelo está pensado para ejecutarse en ONNX Runtime, incluyendo el navegador.
- Cabe en GPU consumer: sí, con margen amplio, dado el reducido número de parámetros.
- Opciones de despliegue: ONNX Runtime (incluido ONNX Runtime Web en navegador). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Como referencia interna, la propia model card incluye un baseline de vecino más cercano (que empareja cada dispositivo con su vecino usando símbolos ground-truth) y una columna de "decodificador con entradas perfectas" que actúan como cotas inferior y superior respectivamente, pero no son modelos alternativos publicados.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| electrical-circuit-connectivity | 1,7 M | no aplica | Same-circuit pair F1 0,759 en E-sheets reales | Apache-2.0 | Hugging Face (ONNX) |
| Modelos comparables de terceros | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es una ayuda de delineación para takeoff y revisión; no es una verificación de cumplimiento de código ni un as-built. Lee lo que está dibujado, no valida la instalación real.
- La precisión en hojas reales es moderada y varía según el estilo de delineación: en E-sheets reales de EE. UU. el recall de dispositivos cableados es 0,736 y el F1 de trazados de cableado es 0,541, muy por debajo de los resultados sintéticos.
- El modelo es el nivel abierto (lite); los modelos de producción de Constructelligence son un nivel separado y de mayor tamaño, por lo que el rendimiento aquí no representa el estado del arte de la compañía.
- Riesgo de alucinación de conectividad: el decodificador puede unir o separar circuitos incorrectamente en cruces ambiguos, y los trazados que pasan junto a un símbolo pueden interpretarse mal como conexiones.
- `data_outlet` y `panelboard` se detectan pero nunca se cablean por diseño (baja tensión y alimentación por acometida respectivamente), lo que puede sorprender a quien espere conectividad completa.
- Sin datos publicados sobre sesgos; al tratar dibujos técnicos, el sesgo relevante es el de estilo de delineación y región (entrenado para dibujos del Reino Unido y EE. UU.).
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados.
- Licencia Apache-2.0: permite uso comercial con atribución y sin garantías; conviene revisar los términos completos antes de integrarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/constructelligence/electrical-circuit-connectivity
- Sitio de Constructelligence: https://constructelligence.co/
- Herramientas y modelos open source: https://constructelligence.co/open-source/
- Benchmark ConstructBench AI: https://constructelligence.co/constructbench/
- Todos los modelos en Hugging Face: https://huggingface.co/constructelligence
- Imagen de resultados: https://huggingface.co/constructelligence/electrical-circuit-connectivity/resolve/main/figures/circuits-results.png
- Diagrama del pipeline: https://huggingface.co/constructelligence/electrical-circuit-connectivity/resolve/main/figures/circuits-pipeline.png
