# Mikhailo/itn-uk

## Resumen

itn-uk es un modelo especializado en normalización inversa de texto (ITN, inverse text normalization) para ucraniano, desarrollado por el usuario Mikhailo. Su tarea es convertir texto hablado tal y como lo produce un sistema de reconocimiento automático del habla (ASR) en su forma escrita canónica: por ejemplo, transforma "сто п'ятдесят гривень о чотирнадцятій тридцять" en "150 грн о 14:30". Resuelve un problema concreto de posprocesado de ASR: los transcriptores devuelven números, horas, importes y unidades en palabras, y este modelo los reescribe en dígitos y abreviaturas según una guía de estilo propia.

El modelo tiene 10,5 millones de parámetros y se distribuye en formato ONNX para ejecutarse en CPU con una latencia de entre 4 y 12 ms por frase en un solo hilo. La arquitectura y el código de entrenamiento provienen de skypro1111/lilnormalizer-uk (un etiquetador de spans más un decodificador por span), reutilizados sin cambios, pero con la dirección invertida: la entrada es texto hablado y la salida es la forma escrita definida en `STYLE_GUIDE.md`. Se entrenó sobre el dataset lilnormalizer-uk (CC-BY-4.0), invertido y canonicalizado, más datos sintéticos de dictados largos (IBAN, tarjetas, listas de horas y años, coordenadas).

Su relevancia radica en que cubre una etapa del pipeline de ASR que suele resolverse con reglas frágiles, y lo hace con un modelo pequeño que cabe en cualquier CPU y con una licencia permisiva (Apache-2.0) para los pesos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Etiquetador de spans (encoder) + decodificador por span, exportado a ONNX (opset 17, con caché KV) |
| Parámetros totales | 10,5 M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (se distribuye en ONNX y checkpoint PyTorch; no se documentan cuantizaciones) |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | Apache-2.0 (pesos); datos CC-BY-4.0; código MIT |
| Formato de pesos | ONNX (`encoder.onnx`, `spans.onnx`, `decoder_step.onnx`) y PyTorch (`best.pt`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de skypro1111/lilnormalizer-uk: un encoder que etiqueta spans del texto de entrada y un decodificador que genera la forma escrita para cada span detectado. La exportación a ONNX incluye caché KV y se ejecuta con opset 17. El repositorio añade módulos auxiliares en Python: `guard.py` (red de seguridad que restringe las reescrituras a spans numéricos), `lang.py` y `lang_uk.json` (datos lingüísticos que leen los módulos de reglas), `latin.py` y `latin_lex.json` (capa opcional de diccionario para marcas, correos, URL y letras deletreadas), `hours.py` (horas por regla) y `digits.py` (lectura por regla de cadenas de dígitos dictadas como IBAN, tarjeta o teléfono).

El entrenamiento parte del dataset lilnormalizer-uk (CC-BY-4.0), invertido y canonicalizado a una única forma escrita por significado, y se complementa con dictados sintéticos largos (IBAN, números de tarjeta, listas de horas y años, coordenadas) y expresiones del tipo "espera un momento". Además, el modelo se ajustó finamente sobre 670 frases reales etiquetadas en los cuatro estilos de entrada (con mayúsculas y puntuación, minúsculas, estilo ASR sin puntuación y sin apóstrofos), de modo que no depende de cómo un reconocedor concreto escriba mayúsculas y puntuación. No se documenta el uso de RLHF ni DPO.

## Capacidades

- Normalización inversa de texto en ucraniano: convierte números en dígitos, ordinales en forma `2-й`, fechas en `15 січня 2026 року`, horas en `8:00`, dinero y unidades abreviadas (`150 грн`, `5 кг`, `90 км/год`), símbolo `%` y cadenas de teléfono, tarjeta e IBAN escritas juntas.
- Mantiene excepciones en palabras: `один з нас`, `двоє`, `по-перше`, `одну хвилину`.
- Capa opcional de diccionario latino: marcas (`самсунг` a `Samsung`), direcciones de correo y URL, y letras deletreadas (`ю ес бі` a `USB`).
- Reglas específicas para horas sueltas (`до першої` a `до 1:00`, `після п'ятої години` a `після 5:00`).
- Lector por reglas de cadenas de dígitos dictadas (IBAN, tarjeta, teléfono, `сім-сім-чотири`).
- Red de seguridad (`guard.py`) que limita las reescrituras a spans numéricos.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio: es un modelo de una sola tarea de posprocesado de texto.

## Casos de uso

- Posprocesado de transcripciones ASR en producción: tras un reconocedor como Whisper, el modelo reescribe números, horas e importes en su forma escrita; su latencia de 4 a 12 ms por frase en CPU permite integrarlo en el flujo sin infraestructura GPU.
- Atención al cliente con transcripción de llamadas: las transcripciones de llamadas contienen importes y horas habladas; el pipeline completo (modelo + `digits.py` + `guard.py` + `hours.py`) alcanza un 90,0 % de coincidencia exacta en 330 frases retenidas con números, lo que lo hace apto para generar resúmenes y registros legibles.
- Generación de informes y actas a partir de dictados: con los datos sintéticos de dictados largos (IBAN, listas de horas y años, coordenadas) el modelo logra un 99,2 % de coincidencia exacta, útil para actas de reuniones o partes de trabajo.
- Normalización de datos financieros dictados: `digits.py` reemplaza la lectura del modelo en spans de IBAN, tarjeta y teléfono, escribiendo los dígitos juntos, lo que reduce errores en la captura de datos bancarios por voz.
- Limpieza de corpus para entrenamiento de modelos de lenguaje: se puede aplicar a transcripciones masivas en ucraniano para unificar la representación de números y unidades antes de usarlas como datos de entrenamiento.
- Integración en asistentes de voz para ucraniano: el modelo convierte la salida hablada en texto presentable en pantalla (horas, fechas, porcentajes) sin depender de reglas manuales por caso.
- Verificación de no regresión en texto sin números: en 5308 frases reales sin ninguna palabra numérica el modelo cambió 0 frases con entrada con mayúsculas y puntuación y 1 con entrada en estilo ASR, por lo que es seguro aplicarlo a texto general.

## Benchmarks y rendimiento

Resultados sobre el conjunto `test` retenido del dataset, invertido y canonicalizado (10 236 filas; coincidencia exacta de la frase completa), comparados con la herramienta basada en reglas ukrainian_itn 0.4.2 (su estilo de salida difiere de esta guía, por lo que parte de la diferencia es de estilo):

| Estilo de entrada | itn-uk | ukrainian_itn |
|---|---|---|
| Como en el dataset (mayúsculas y puntuación) | 99,3 % | 78,0 % |
| En minúsculas | 99,2 % | 78,0 % |
| Estilo ASR (minúsculas, sin puntuación) | 99,1 % | 77,9 % |
| Estilo ASR sin apóstrofos (`пять`) | 99,0 % | n/a |

Filas que contienen números (estilo ASR): 98,1 %. Dictados largos sintéticos retenidos (IBAN, listas): 99,2 %. La exportación ONNX coincide exactamente con PyTorch en estos conjuntos.

Habla real (texto de Whisper sobre audio de llamadas; referencias escritas por un LLM siguiendo `STYLE_GUIDE.md`, no verificadas por humanos, con un margen de ±3 puntos). Pipeline completo (modelo + `digits.py` + `guard.py` + `hours.py`):

| Conjunto | Coincidencia exacta |
|---|---|
| 330 frases retenidas con números (llamadas no usadas en entrenamiento), entrada con mayúsculas y puntuación | 90,0 % |
| Las mismas 330, estilo crudo del reconocedor (minúsculas, sin puntuación) | 86,1 % |
| 300 frases etiquetadas anteriores (200 con números, 100 sin ellos) | 94,7 % |
| 5308 frases reales sin ninguna palabra numérica: cambiadas | 0 con mayúsculas, 1 en estilo crudo |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está pensado para CPU y el repositorio ocupa 0,2 GB.
- GPU recomendadas: no disponible; el autor indica ejecución en CPU.
- Cabe en GPU de consumo: sí, con 10,5 M de parámetros cabe en cualquier GPU, aunque no es el escenario previsto.
- Opciones de despliegue: ONNX Runtime mediante `OnnxNormalizer` de la librería lilnormalizer-uk (`pip install "git+https://github.com/skypro1111/lilnormalizer-uk.git@f3a087391779db9773f5b2e8683123e28dd6ab01#egg=lilnormalizer-uk[onnx]"`), o el checkpoint PyTorch `pytorch/best.pt`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput estimados: 4 a 12 ms por frase en un solo hilo de CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento (test, entrada estilo ASR) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| itn-uk | Modelo neuronal (span tagger + decoder) | 10,5 M | No disponible | 99,1 % coincidencia exacta | Apache-2.0 (pesos) | Hugging Face, ONNX y PyTorch |
| ukrainian_itn 0.4.2 | Reglas | No aplica | No aplica | 77,9 % (estilo distinto) | No disponible | GitHub (RustedBytes/ukrainian-itn) |
| lilnormalizer-uk | Modelo neuronal en dirección contraria (normalización directa) | No disponible | No disponible | No disponible | MIT (código) | GitHub y Hugging Face |

## Limitaciones y advertencias

- Fuera de alcance: palabras en alfabeto latino, URL, correos electrónicos y abreviaturas deletreadas por letra, salvo que se active la capa opcional `latin.py` con su diccionario.
- Sesgos: el modelo está entrenado solo para ucraniano y sobre un dataset concreto; su comportamiento fuera de ese dominio no está documentado.
- Riesgo de alucinación: la red de seguridad `guard.py` restringe las reescrituras a spans numéricos, pero el modelo puede modificar texto sin números en casos aislados (1 de 5308 frases en estilo ASR crudo).
- Las métricas de habla real se calcularon contra referencias generadas por un LLM siguiendo la guía de estilo, no verificadas por humanos, con un margen de ±3 puntos.
- La comparación con ukrainian_itn está parcialmente sesgada por diferencias de estilo de salida entre ambas herramientas.
- Restricciones de licencia: los pesos son Apache-2.0 y permiten uso comercial; los datos de entrenamiento son CC-BY-4.0 y el código es MIT, por lo que hay que respetar la atribución de los datos si se redistribuyen.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no cuenta con validación de la comunidad.
- No se documenta la longitud de contexto máxima; el uso previsto es por frase o dictado corto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mikhailo/itn-uk
- Repositorio de arquitectura y código: https://github.com/skypro1111/lilnormalizer-uk
- Dataset de entrenamiento: https://huggingface.co/datasets/skypro1111/lilnormalizer-uk-dataset
- Herramienta de reglas comparada: https://github.com/RustedBytes/ukrainian-itn
