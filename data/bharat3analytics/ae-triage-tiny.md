# bharat3analytics/ae-triage-tiny

## Resumen

ae-triage-tiny es un clasificador binario de frases en ingles que indica si una oracion describe un evento adverso (EA), desarrollado por bharat3analytics (3Analytics) en el ambito de la farmacovigilancia. No es una red neuronal: se trata de una regresion logistica sobre palabras y pares de palabras (features de tipo bolsa de n-gramas) almacenada como JSON plano, con un peso en disco de aproximadamente 2 KB. El modelo se publica como una linea base minima para tareas de triaje de seguridad de farmacos.

Su relevancia es metodologica mas que de rendimiento: sirve como referencia reproducible y barata frente a la que comparar sistemas mayores de deteccion de eventos adversos, y como ejemplo de despliegue sin dependencias de `transformers` (se carga mediante el paquete `3analytics-ae-triage`). El autor la etiqueta explicitamente como "demo and research use only", no validada para entornos GxP ni para decidir que se notifica a las autoridades regulatorias.

Al ser un modelo de regresion logistica sobre texto, no dispone de arquitectura transformer ni de ventana de contexto en el sentido habitual: procesa una frase corta por llamada. Los datos publicados son muy limitados (40 frases de evaluacion escrita a mano) y el propio autor advierte de que no permiten predecir el rendimiento en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica sobre features de palabras y pares de palabras (no transformer) |
| Parametros totales | No disponible (pesos almacenados como JSON plano de aproximadamente 2 KB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; procesa una frase corta por llamada |
| Tipos de cuantizacion | No aplica; los pesos se almacenan como enteros/flotantes en JSON segun el formato del paquete |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | JSON plano (`model.json`); no se carga con la libreria `transformers` |

## Arquitectura y entrenamiento

El modelo es una regresion logistica clasica entrenada sobre features de palabras individuales y pares de palabras (bigramas) extraidas de texto en ingles. No emplea embeddings, atencion, capas ocultas ni decodificacion autoregresiva: la inferencia es una puntuacion lineal sobre los n-gramas presentes en la frase, por lo que la huella en memoria y el coste de computo son practicamente nulos. Los pesos se serializan como JSON legible, lo que permite inspeccionarlos y versionarlos directamente.

El entrenamiento se realizo con 8.000 frases generadas a partir de plantillas en `train.py`, la mitad de ellas describiendo un evento adverso. El autor indica que no se usaron datos de pacientes ni de clientes. No se menciona el uso de RLHF, DPO ni ajuste por preferencias (no aplica en este tipo de modelo). Tampoco se detalla la composicion del vocabulario ni el criterio de regularizacion de la regresion logistica.

## Capacidades

- Clasificacion binaria de frases en ingles: indica si la oracion describe un evento adverso.
- Deteccion de sintomas y eventos expresados con el vocabulario presente en las plantillas de entrenamiento (por ejemplo, urticaria tras una inyeccion).
- Inferencia ultrarrapida y de coste despreciable, apta para ejecutarse en CPU.
- Integracion sencilla via paquete Python `ae_triage`: `Classifier().score("...")`.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene capacidades multilingues: solo ingles.
- No dispone de modos de pensamiento, vision, audio ni otras modalidades.

## Casos de uso

- Triaje preliminar de menciones de eventos adversos en textos cortos: el clasificador puntua frases de informes o notas y permite filtrar candidatos antes de enviarlos a un revisor humano o a un modelo mayor, con coste computacional practicamente nulo.
- Linea base en experimentos de farmacovigilancia: sirve como referencia reproducible para medir la mejora de sistemas mayores de extraccion de eventos adversos sobre un conjunto controlado.
- Prototipado rapido de pipelines de seguridad de farmacos: al cargarse como JSON y no depender de `transformers`, permite montar un servicio de demostracion en minutos en cualquier entorno con Python.
- Filtrado previo en sistemas de monitorizacion de literatura: aunque el autor no lo valida para produccion, puede usarse en demos para separar frases con posible evento adverso de las que no lo contienen antes de aplicar modelos de extraccion mas complejos.
- Docencia y formacion en NLP aplicado a farmacovigilancia: el modelo es un ejemplo didactico de clasificacion de texto con regresion logistica, con pesos inspeccionables en JSON y codigo de entrenamiento abierto.
- Evaluacion comparativa de sensibilidad y especificidad en conjuntos pequenos: permite reproducir el protocolo de evaluacion del autor (40 frases escritas a mano) para comparar con otros clasificadores bajo las mismas condiciones.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 40 frases escritas a mano (`eval.jsonl`), redactadas de forma independiente a las plantillas de entrenamiento:

| Metrica | Valor |
|---|---|
| Precision | 0,85 |
| Recall | 0,55 |
| Verdaderos positivos | 11 |
| Falsos positivos | 2 |
| Falsos negativos | 9 |
| Verdaderos negativos | 18 |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K u otros); el modelo no es de proposito general y sus datos se limitan a la evaluacion descrita.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; el modelo ocupa aproximadamente 2 KB en disco y no requiere GPU.
- GPU recomendadas: no aplica; se ejecuta en CPU en milisegundos o menos por frase.
- Cabe en cualquier dispositivo, incluidos microcontroladores y entornos sin acelerador.
- Opciones de despliegue: paquete Python `3analytics-ae-triage` (`pip install 3analytics-ae-triage`); no es compatible con vLLM, llama.cpp, Ollama, TGI ni `transformers`, ya que no sigue el formato de pesos de esos motores.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada, aunque por la naturaleza del modelo (una puntuacion lineal sobre n-gramas) seran del orden de microsegundos a milisegundos por frase en CPU.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. El modelo no es un transformer y no hay otros clasificadores de eventos adversos citados en las fuentes. Se indica "no disponible".

## Limitaciones y advertencias

- Recall bajo (0,55) y 9 de 20 eventos no detectados en la evaluacion del autor, principalmente sintomas y formulaciones ausentes de las plantillas de entrenamiento.
- Vulnerabilidad a la negacion: frases como "denies chest pain" pueden clasificarse como evento adverso.
- Los scores no son probabilidades calibradas.
- La evaluacion se realizo sobre 40 frases, un tamano demasiado pequeno para predecir el rendimiento en el mundo real.
- Entrenado con frases generadas por plantillas: la distribucion de entrenamiento es artificial y muy distinta del lenguaje clinico real.
- Solo soporta ingles.
- Uso restringido a demostracion e investigacion: no validado para entornos GxP ni para decidir que se notifica a las autoridades regulatorias, segun el propio autor.
- Licencia MIT para el codigo y los pesos, pero el nombre y el logo de 3Analytics no estan cubiertos por la licencia MIT.
- No se carga con `transformers`, lo que exige el paquete propietario `3analytics-ae-triage` para su uso directo.

## Enlaces

- Hugging Face: https://huggingface.co/bharat3analytics/ae-triage-tiny
- Repositorio fuente (incluye `train.py` y el paquete Python): https://github.com/bharat3A/open-safety-tools
- Web de 3Analytics: https://3analytics.com
- Producto Signal Management: https://3analytics.com/signals/
- Producto BioMed Literature: https://3analytics.com/bio-med-literature/
- Producto IMDRF Coding: https://3analytics.com/imdrf/
- Producto RegIntel: https://3analytics.com/regintel/
- Contacto: contact@3analytics.com
