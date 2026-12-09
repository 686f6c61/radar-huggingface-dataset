# Kangshiqi/preamble

## Resumen

Preamble-10M es un modelo causal decoder de pequeno tamano (9,9 millones de parametros) desarrollado por el usuario Kangshiqi y publicado en Hugging Face bajo el identificador `Kangshiqi/preamble`. A diferencia de los modelos de lenguaje generativos convencionales, su proposito declarado es la clasificacion de trafico de red: se entrena en dos etapas, una a nivel de paquete (packet-stage) y otra a nivel de flujo (flow-stage), y la adaptacion downstream se realiza leyendo como maximo 512 bytes de los primeros cuatro paquetes de una conexion.

El modelo emplea una arquitectura transformer con atencion causal, 4 capas, anchura de 448 y un esquema de atencion agrupada (14 cabezas de consulta y 7 de clave-valor). Comparte un tokenizador byte-pair de 3.000 entradas que opera directamente sobre bytes, lo que evita depender de un vocabulario linguistico y permite procesar trafico binario arbitrario.

Es relevante como ejemplo de reutilizacion de la pila transformer para una tarea de red en lugar de generacion de texto, con un checkpoint de etapa 1 en el paso 264.000 y uno de etapa 2 en el paso 620.000. La model card es muy escueta: no se publican el corpus de preentrenamiento, los resultados de evaluacion ni la licencia, y el repositorio apenas ocupa 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder (atencion agrupada, 14 cabezas Q / 7 KV) |
| Parametros totales | 9.949.888 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 512 bytes de los primeros cuatro paquetes (limite de lectura downstream) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | no aplica (tokenizador byte-level de 3.000 entradas, no linguistico) |
| Licencia | no disponible |
| Formato de pesos | safetensors (`stage1.safetensors`, `stage2.safetensors`) |
| Capas | 4 |
| Anchura (d_model) | 448 |
| Tokenizador | byte-pair de 3.000 entradas (compartido) |
| Checkpoints | etapa 1: paso 264.000; etapa 2: paso 620.000 |
| Libreria | PyTorch 2.4 o superior |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

La arquitectura es un decoder transformer causal de 4 capas con anchura 448, 14 cabezas de consulta y 7 cabezas de clave-valor (atencion agrupada), lo que da un total de 9.949.888 parametros. El tokenizador es un byte-pair de 3.000 entradas compartido entre etapas; al operar sobre bytes, el modelo puede ingerir directamente el contenido de paquetes de red sin preprocesado linguistico. El entrenamiento se organiza en dos fases: una primera etapa a nivel de paquete (checkpoint en el paso 264.000) y una segunda etapa a nivel de flujo (checkpoint en el paso 620.000) que se usa para la adaptacion downstream.

La clasificacion downstream se realiza leyendo como maximo 512 bytes de los primeros cuatro paquetes de una conexion y tomando el ultimo token visible de la secuencia como representacion para la tarea. El corpus de preentrenamiento no se ha publicado, y la model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal. El repositorio incluye codigo de carga y sumas de verificacion (checksums), mientras que los scripts de entrenamiento y evaluacion se alojan en el repositorio de GitHub `TrafficClassification/preamble`.

## Capacidades

- Extraccion de representaciones ocultas (embedding de dimension 448) a partir de secuencias de bytes, mediante la funcion `encode`.
- Clasificacion de trafico de red a nivel de flujo, usando el ultimo token visible de hasta 512 bytes de los primeros cuatro paquetes.
- Clasificacion a nivel de paquete con el checkpoint de etapa 1.
- Procesamiento de entrada binaria arbitraria gracias al tokenizador byte-level de 3.000 entradas.
- Carga e inferencia en CPU (el ejemplo de la model card usa `device="cpu"`).
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling, function calling ni comportamiento agentico.
- No se documenta soporte multilingue (el modelo no es linguistico).

## Casos de uso

- Clasificacion de trafico en produccion: el checkpoint de etapa 2 puede integrarse en un pipeline que extraiga los primeros cuatro paquetes de cada flujo y llame a `encode` para obtener un vector de 448 dimensiones que alimente un clasificador ligero de categoria de trafico.
- Clasificacion por paquete en linea: con el checkpoint de etapa 1 es posible etiquetar paquetes individuales en tiempo de captura, util para sistemas de inspeccion que necesitan decisiones antes de reconstruir el flujo completo.
- Deteccion de anomalias y trafico malicioso: el embedding del flujo puede usarse como caracteristica en un detector de comportamiento anomalo o de intrusiones, sustituyendo heuristicas manuales por una representacion aprendida.
- Monitorizacion de red en dispositivos con recursos limitados: al tener menos de 10 millones de parametros y poder ejecutarse en CPU, encaja en gateways, sondas o equipos de borde donde no hay GPU disponible.
- Investigacion en representaciones de trafico: el modelo sirve como base para estudiar si un decoder causal entrenado sobre bytes captura estructura util de protocolos, comparando las dos etapas de preentrenamiento.
- Etiquetado asistido de datasets de red: generar embeddings de flujos para agrupar y preetiquetar grandes capturas antes de la revision humana, reduciendo el coste de anotacion.
- Experimentos de adaptacion downstream: el checkpoint de etapa 2 esta pensado explicitamente para ajuste fino en tareas de clasificacion, por lo que puede reutilizarse como inicializacion en dominios de red especificos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de exactitud, F1, latencia ni throughput, ni comparaciones con otros modelos de clasificacion de trafico.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (9,9 millones de parametros en fp32 ocupan aproximadamente 40 MB, mas el tokenizador y los buffers de activacion); en la practica cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU con al menos 1-2 GB de memoria es suficiente, incluidas GTX 1050, RTX 3050 o superiores. Tambien funciona en CPU, como muestra el ejemplo oficial.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas e incluso en hardware integrado.
- Opciones de despliegue: PyTorch 2.4 o superior con `safetensors`, `tokenizers` y NumPy, segun las dependencias declaradas. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de clasificacion de trafico con arquitectura transformer ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- La licencia no esta especificada, por lo que no puede confirmarse si se permite el uso comercial; debe consultarse con el autor antes de cualquier despliegue en produccion.
- El corpus de preentrenamiento no se ha publicado, lo que impide auditar sesgos, cobertura de protocolos o posibles fugas de datos.
- No hay resultados de evaluacion publicados: se desconoce la exactitud real en tareas de clasificacion de trafico y el riesgo de falsos positivos o negativos.
- La ventana efectiva esta limitada a 512 bytes de los primeros cuatro paquetes; flujos con informacion relevante mas alla de ese prefijo no seran representados correctamente.
- El modelo no es linguistico y no debe esperarse de el generacion de texto, razonamiento ni capacidades conversacionales.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, y fue creado en diciembre de 2026; se trata de un artefacto de investigacion sin validacion externa conocida.
- No se documentan sesgos conocidos ni comportamiento de alucinacion, aunque al ser un modelo discriminativo el riesgo principal es la clasificacion erronea, no la generacion de contenido falso.
- La ausencia de variantes cuantizadas y de integracion con servidores de inferencia estandar limita su despliegue a entornos PyTorch personalizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kangshiqi/preamble
- Repositorio de entrenamiento y evaluacion: https://github.com/TrafficClassification/preamble
