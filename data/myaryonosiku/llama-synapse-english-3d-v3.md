# myaRyonosiku/Llama-Synapse-English-3D-v3

## Resumen

Llama-Synapse-English-3D v3 es un modelo de investigación experimental de muy pequeño tamaño (menos de un millón de parámetros) desarrollado por el usuario myaRyonosiku. Pese al nombre, no está relacionado con la familia Llama de Meta: se trata de un generador de tokens en inglés que sustituye las capas recurrentes clásicas (GRU, LSTM, RNN) por un grafo de memoria espacial de 1.000 sitios con enrutado dinámico. El modelo escribe texto token a token propagando señales escalares entre esos sitios, con pesos de enlace que dependen del estado local y de la entrada.

Es la tercera iteración del proyecto Synapse English 3D y se distribuye con dos variantes: modo recall, cuyo lector de prompt incorpora atención sobre tokens, y modo spatial, que usa un lector basado solo en estado, sin atención. El vocabulario es un BPE a nivel de byte de 2.048 tokens heredado de versiones anteriores. El entrenamiento se realizó íntegramente en CPU (Intel Core i5-1334U, 16 GB de RAM, cuatro hilos), sin GPU.

Su relevancia es puramente investigadora: explora si la dinámica local de un grafo espacial puede sostener la generación de lenguaje sin recurrencia ni mecanismos de atención en el decodificador, y publica intervenciones de inferencia que muestran que el rendimiento cae a 0,00 % cuando se fijan las rutas o se desactiva la propagación. No obstante, el propio autor advierte de que los resultados no acreditan generalización conversacional amplia y de que las respuestas exactas en un solo turno son sustancialmente peores que las de un GRU de una capa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafo de memoria espacial de 1.000 sitios con enrutado dinámico y decodificador local; sin capas GRU, LSTM ni RNN de PyTorch |
| Parametros totales | 898.080 (modo recall, v3); 825.216 (modo spatial, v3); modelos previos de referencia: 840.368 y 767.504 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el entrenamiento usa contextos de dos turnos: pregunta y respuesta de seguimiento) |
| Tipos de cuantizacion | No disponible (pesos en safetensors sin cuantización publicada) |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors, cargados con código PyTorch propio del repositorio |

## Arquitectura y entrenamiento

El modelo se organiza como un grafo espacial de 1.000 sitios con 8 conexiones salientes cada uno, de los que 100 son anclas de entrada de tokens. El grafo incluye una región central, 12 pasajes y 12 cámaras finales; cada cámara comparte una tasa de retención aprendida entre sus 12 sitios. Durante la generación, cada token emitido se codifica en las anclas de entrada y los pesos de los enlaces salientes dependen del estado local y de la entrada, con ganancias de arista con signo que determinan la fuerza de la señal. El siguiente estado escalar de cada sitio depende de su propio estado y de las señales entrantes, y el generador solo conserva los estados espaciales y el último token entre actualizaciones. Una proyección feedforward con pesos compartidos inicializa y lee los estados espaciales, y su proyección al vocabulario genera el siguiente token.

Las dos variantes comparten el decodificador espacial local: el modo recall mantiene el lector de prompt congelado con atención sobre tokens y el modo spatial usa un lector congelado basado solo en estado, sin atención. El vocabulario es un BPE a nivel de byte de 2.048 tokens heredado del modelo anterior. Los datos de entrenamiento son muy reducidos y de plantilla: 733 prompts de un solo turno, 80 prompts de desarrollo, 160 frases de respuesta, 72 pares temáticos contextuales de entrenamiento, 16 pares de desarrollo y 32 pares de test reservados; cada época usa 288 ejemplos contextuales con uno de tres conjuntos de formulación. El decodificador recall se entrenó 10 épocas más 12 épocas de continuación, seleccionando por pérdida de tokens en desarrollo, y el decodificador spatial-only reutilizó ese decodificador local y entrenó 10 épocas adicionales; los lectores de prompt permanecieron congelados y la proyección de vocabulario se inicializó con la proyección de salida previa.

## Capacidades

- Generación de tokens en inglés token a token mediante propagación de señales en un grafo espacial con enrutado dinámico.
- Coherencia contextual limitada a pares de dos turnos (una pregunta de elección y una respuesta de seguimiento), evaluada con 256 ejemplos por semilla.
- Clasificación de intención implícita en el flujo de salida: el script imprime la intención predicha seguida de la respuesta generada.
- Funcionamiento en CPU sin GPU y sin dependencias de recuperación externa ni API.
- Dos modos de lectura de prompt seleccionables: recall (con atención sobre tokens) y spatial (solo estado, sin atención).
- Evaluación reproducible por semilla (713 y 714) mediante `--seed` y `--evaluate`.
- No dispone de tool calling, función calling, capacidad de agentes, multi-step reasoning, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación sobre dinámicas locales en generación de lenguaje: el modelo permite estudiar cómo la propagación de señales en un grafo espacial sustituye a la recurrencia; por ejemplo, comparando el modo recall con el modo spatial o ejecutando las intervenciones de inferencia (rutas fijadas, propagación desactivada) para aislar la contribución del estado local.
- Reproducción de experimentos en hardware doméstico: al entrenarse en un Intel Core i5-1334U con 16 GB de RAM y cuatro hilos, sirve para replicar los ciclos de entrenamiento (aproximadamente 300 y 400 segundos por etapa en recall; 150 a 210 en spatial-only) y validar los resultados en CPU sin GPU.
- Estudio de mecanismos de atención frente a estado puro: las dos variantes permiten aislar el efecto del lector con atención sobre tokens frente a un lector solo de estado, manteniendo congelados los lectores para que las métricas de tema sean idénticas por diseño.
- Experimentación en diálogo de plantilla acotado: para prototipos que solo requieren responder a pares de opciones y seguimientos fijos, el modo recall alcanza un 94,14 % de coincidencia de tema contextual y un 90,43 % de respuesta exacta contextual en 256 ejemplos por semilla.
- Análisis de robustez de arquitecturas sin RNN: útil para laboratorios que comparan el coste de latencia de estas dinámicas (1.273 ms de mediana por generación en recall v3 frente a 356 ms del GRU de una capa, con cuatro hilos de CPU) frente a las ganancias de interpretabilidad de las rutas dinámicas.
- Base para exploración de geometrías alternativas: el propio autor indica que se necesitan experimentos con grafos alternativos reentrenados para aislar el efecto de la geometría 3D concreta, por lo que el código y los checkpoints sirven como punto de partida para ese tipo de comparaciones.

## Benchmarks y rendimiento

Resultados publicados por el autor (dos semillas, 713 y 714; 256 ejemplos contextuales y 80 paráfrasis de un turno por semilla):

| Entrada | Generación | Tema contextual | Respuesta exacta contextual | Intención de un turno | Respuesta exacta de un turno | Parametros GRU | Parametros del modelo |
|---|---|---:|---:|---:|---:|---:|---:|
| Recall | GRU previo de 1 capa | 94,14 % | 93,36 % | 76,25 % | 53,12 % | 154.560 | 840.368 |
| Recall | Estado espacial v3 | 94,14 % | 90,43 % | 76,25 % | 18,12 % | 0 | 898.080 |
| Solo spatial | GRU previo de 1 capa | 77,93 % | 70,51 % | 56,88 % | 26,25 % | 154.560 | 767.504 |
| Solo spatial | Estado espacial v3 | 77,93 % | 63,48 % | 56,88 % | 17,50 % | 0 | 825.216 |

Intervenciones en inferencia sobre los checkpoints entrenados:

| Modo v3 | Rutas dinámicas | Direccionamiento fijo | Propagación desactivada |
|---|---:|---:|---:|
| Recall | 90,43 % | 0,00 % | 0,00 % |
| Solo spatial | 63,48 % | 0,00 % | 0,00 % |

Referencia histórica: la arquitectura publicada en v2 reportó un 93,55 % de tema contextual y un 86,52 % de respuestas contextuales exactas en pruebas anteriores de dos ejecuciones.

Tiempos de generación con 256 estados de prompt precalculados (mediana media de dos semillas, cuatro hilos de CPU): 1.273 ms en recall v3 y 1.258 ms en spatial-only v3, frente a 356 ms y 327 ms del GRU previo de una capa.

## Requisitos de hardware

- VRAM: no disponible ni necesaria; el entrenamiento y la inferencia se ejecutaron en CPU.
- CPU de referencia: Intel Core i5-1334U, 16 GB de RAM, cuatro hilos por ejecución.
- GPU: no se ha utilizado GPU ni se documenta compatibilidad con aceleradores; los pesos son safetensors cargados con código PyTorch propio.
- Inferencia en GPU de consumo: no disponible.
- Despliegue: script Python `synapse_v3.py` con Python 3.13 y un `requirements.txt` propio del repositorio; no se documentan integraciones con vLLM, llama.cpp, Ollama, TGI ni transformadores estándar.
- Latencia estimada: 1.273 ms (recall v3) y 1.258 ms (spatial-only v3) de mediana media por generación con 256 estados de prompt precalculados y cuatro hilos; las secuencias pueden terminar con longitudes distintas.
- Entrenamiento: aproximadamente 302 y 397 segundos por etapa en recall, y 209 y 151 segundos por etapa en spatial-only, excluyendo el entrenamiento previo del proyecto y la exploración de geometrías.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento principal | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Llama-Synapse-English-3D v3 (recall) | 898.080 | No disponible | 94,14 % tema contextual; 90,43 % respuesta exacta contextual | No disponible | Hugging Face, código y checkpoints incluidos |
| GRU previo de 1 capa (mismo proyecto) | 840.368 (154.560 en GRU) | No disponible | 94,14 % tema contextual; 93,36 % respuesta exacta contextual; 356 ms de mediana | No disponible | Referencia interna del repositorio |
| Llama-Synapse-English-3D v2 (versión previa publicada) | No disponible | No disponible | 93,55 % tema contextual; 86,52 % respuesta exacta contextual en dos ejecuciones | No disponible | Hugging Face (myaRyonosiku/Llama-Synapse-English-3D-v2) |

No se dispone de comparación con modelos externos de la misma categoría porque el proyecto evalúa únicamente sus propias variantes internas.

## Limitaciones y advertencias

- Los resultados provienen de experimentos pequeños y de plantilla en inglés; no acreditan generalización conversacional amplia ni rendimiento equivalente a un modelo de 8B, según advierte el propio autor.
- Los conjuntos de test se han revisado durante el desarrollo, por lo que existe riesgo de sobreajuste metodológico.
- Las respuestas exactas de un solo turno son sustancialmente peores que las del GRU previo (18,12 % frente a 53,12 % en modo recall; 17,50 % frente a 26,25 % en spatial-only).
- Los prompts desconocidos pueden generar texto malformado.
- Sin estar prohibido explícitamente, se advierte de la ausencia de licencia publicada: no consta permiso de uso comercial y no debe asumirse en producción.
- La ventana de contexto efectiva no está documentada y el entrenamiento solo cubre pares de dos turnos.
- La latencia de generación es de aproximadamente 250 a 360 ms respecto al GRU de una capa en el mismo hardware, un empeoramiento de unas 3,5 a 3,8 veces.
- La dependencia de las rutas dinámicas es extrema: fijar el direccionamiento o desactivar la propagación lleva el rendimiento exacto contextual a 0,00 %, y no se ha aislado aún el efecto de la geometría 3D concreta frente a grafos alternativos.
- El nombre "Llama" no implica relación con la familia Llama de Meta; el modelo usa una arquitectura personalizada ajena a los transformadores estándar.
- No hay pipeline de inferencia declarado en Hugging Face ni soporte documentado en librerías de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/myaRyonosiku/Llama-Synapse-English-3D-v3
- Versión anterior del proyecto: https://huggingface.co/myaRyonosiku/Llama-Synapse-English-3D-v2
