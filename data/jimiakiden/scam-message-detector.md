# jimiakiden/Scam-message-detector

## Resumen

Africa Smishing Detector es un clasificador de texto binario desarrollado por Jimia Kideni y Namukwaya Vanessa que estima si un mensaje SMS se parece a un intento de smishing o fraude. El modelo combina una representacion TF-IDF (unigramas y bigramas de palabras) con una regresion logistica, y se entrenó sobre el conjunto de datos Africa-Smishing, de caracter sintetico. La salida es una etiqueta binaria: 0 para mensajes legitimos y 1 para mensajes fraudulentos.

Aunque la model card y los metadatos del Hub mencionan DistilBERT y safetensors, la descripcion tecnica del autor indica explicitamente que el pipeline real es TF-IDF mas regresion logistica implementado con scikit-learn y serializado con joblib. Los metadatos del Hub reflejan 66.955.010 parametros de pesos completos y un tamano de repositorio de 0,3 GB, datos que no concuerdan con un clasificador TF-IDF clasico y que probablemente provienen de artefactos auxiliares o de una configuracion heredada de DistilBERT.

Su relevancia actual es limitada pero concreta: ofrece un punto de partida ligero y de codigo abierto (licencia MIT) para tareas de deteccion de fraude por SMS en ingles, con la advertencia explicita del autor de que el dataset es sintetico y de que el modelo no debe usarse en produccion sin una evaluacion previa sobre mensajes reales anonimizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TF-IDF (unigramas y bigramas) + regresion logistica; los metadatos del Hub etiquetan como distilbert y scikit-learn |
| Parametros totales | 66.955.010 (segun metadatos del Hub; no coherente con un TF-IDF puro) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (clasificador por bolsa de palabras, sin ventana de contexto definida) |
| Tipos de cuantizacion | no disponible (no aplica a un modelo TF-IDF + regresion logistica) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | joblib y safetensors (el repositorio contiene ambos formatos segun los tags) |

## Arquitectura y entrenamiento

El modelo es un clasificador de texto clasico: se vectoriza el SMS de entrada con TF-IDF usando unigramas y bigramas de palabras y, a continuacion, una regresion logistica produce la probabilidad de que el mensaje pertenezca a la clase fraudulenta. No hay red neuronal transformer en el pipeline descrito por el autor, pese a que los metadatos del Hub incluyan la etiqueta distilbert y un recuento de 66.955.010 parametros.

El entrenamiento se realizo sobre el dataset Africa-Smishing, de naturaleza sintetica, con una particion train/validation/test agrupada por patrones para reducir la fuga de informacion entre mensajes que comparten plantilla. En el experimento de seleccion de modelo, la regresion logistica alcanzo un recall medio de 0,954 sobre tipos de fraude no vistos. No se documentan tecnicas de RLHF, DPO ni ajuste fino adicional; el autor remite al cuaderno del proyecto para la evaluacion completa.

## Capacidades

- Clasificacion binaria de mensajes SMS en ingles: legitimo (0) frente a fraude o smishing (1).
- Deteccion basada en patrones lexicos capturados por unigramas y bigramas de palabras.
- Salida de probabilidad asociada a la clase fraudulenta, util para umbralizar decisiones.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene capacidades multilingues: solo ingles.
- No dispone de modo de razonamiento (thinking), vision ni audio.
- Integracion sencilla en pipelines de scikit-learn mediante joblib.

## Casos de uso

- Filtrado previo de SMS en una pasarela de mensajeria: el clasificador se ejecuta sobre cada mensaje entrante y, si la probabilidad de fraude supera un umbral configurable, el mensaje se marca para revision o se bloquea. Su coste computacional minimo permite procesar volumenes altos por segundo.
- Senalizacion en aplicaciones de banca movil: antes de mostrar un SMS al usuario en una bandeja agregada, el modelo puede anadir una advertencia visual cuando detecta patrones de smishing, aprovechando su recall de 0,954 sobre tipos de fraude no vistos.
- Etiquetado asistido en flujos de moderacion: los analistas de fraude reciben los mensajes ordenados por probabilidad de la clase 1, lo que reduce el tiempo de triaje manual en colas de revision.
- Generacion de caracteristicas para modelos de riesgo: la probabilidad de smishing puede incorporarse como variable adicional en un sistema antifraude mas amplio que combine senales de red, dispositivo y comportamiento.
- Investigacion academica sobre deteccion de fraude en SMS: el modelo y el cuaderno sirven como linea base reproducible para comparar con clasificadores basados en transformers sobre el mismo dataset Africa-Smishing.
- Educacion y concienciacion: integrado en una herramienta de demostracion que explica al usuario por que un SMS se considera sospechoso, mostrando los terminos con mayor peso en la decision.
- Prototipado rapido en entornos con recursos limitados: al ser un modelo de scikit-learn serializado con joblib, puede desplegarse en una funcion serverless o en un contenedor pequeno sin GPU.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Recall medio | 0,954 | Regresion logistica sobre tipos de fraude no vistos, con particion agrupada por patrones |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El unico dato de evaluacion documentado es el recall medio de 0,954 reportado en el experimento de seleccion de modelo del cuaderno del proyecto.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en la practica; un TF-IDF mas regresion logistica se ejecuta en CPU con huella de memoria de decenas o cientos de megabytes.
- GPU recomendadas: no requiere GPU. Cualquier CPU moderna es suficiente.
- Cabe en GPU consumer: si, aunque no es necesario; el modelo funciona en CPU.
- Opciones de despliegue: carga directa con joblib en Python, integracion en servicios scikit-learn, empaquetado en contenedores Docker o funciones serverless. No aplican vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponible en la informacion proporcionada. Por la naturaleza del pipeline (TF-IDF y regresion logistica), se espera latencia de milisegundos por mensaje en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Africa Smishing Detector (este modelo) | 66.955.010 segun metadatos del Hub (TF-IDF + regresion logistica) | no disponible | Recall medio 0,954 en tipos de fraude no vistos | MIT | Hugging Face |
| Clasificador TF-IDF + regresion logistica generico | no disponible | no disponible | no disponible | variable | scikit-learn |
| DistilBERT base fine-tuned para clasificacion de texto | 66 millones | 512 tokens | no disponible | Apache 2.0 | Hugging Face |

No se dispone de comparativas publicadas frente a otros detectores de smishing en la informacion proporcionada. La comparacion con DistilBERT se incluye solo como referencia de categoria, dado que los metadatos del Hub mencionan esa arquitectura.

## Limitaciones y advertencias

- El dataset de entrenamiento es sintetico: los mensajes son ejemplos generados y pueden no representar mensajes reales, usos linguisticos locales ni tacticas de fraude actuales.
- El rendimiento medido sobre el dataset no garantiza el rendimiento sobre SMS reales de clientes; el autor exige una evaluacion separada con mensajes genuinos recogidos con consentimiento informado y anonimizacion adecuada antes de cualquier uso real.
- Solo soporta ingles, lo que limita su aplicacion en entornos multilingues o en variedades locales del ingles.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de falsos positivos y falsos negativos en la clasificacion.
- La herramienta es solo una ayuda de advertencia: no puede garantizar que un mensaje sea seguro o fraudulento.
- Posible inconsistencia entre la model card (TF-IDF + regresion logistica) y los metadatos del Hub (distilbert, safetensors, 66.955.010 parametros), lo que debe verificarse antes de integrar el modelo en produccion.
- Restricciones de licencia: MIT permite uso comercial, pero la advertencia del autor sobre la naturaleza sintetica del dataset y la necesidad de reevaluacion debe respetarse como condicion practica de uso responsable.
- No se recomienda compartir PIN, contrasenas ni codigos de un solo uso en respuesta a un SMS, independientemente de la salida del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jimiakiden/Scam-message-detector
- Dataset Africa-Smishing: https://huggingface.co/datasets/electricsheepafrica/africa-smishing
