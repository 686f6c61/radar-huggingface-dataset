# maybepablo/nm9

## Resumen

NM9 es un códec de audio neuronal para música estéreo a 48 kHz desarrollado por el usuario maybepablo, publicado en Hugging Face como un finetune del autoencoder de ACE-Music/Ace-Step1.5. Su función no es generar música, sino comprimirla: convierte audio estéreo en 25 vectores por segundo, cada uno de 64 valores que representan 40 ms de señal, con presets de 4,55, 6,00 y 7,50 kbps.

La relevancia del modelo está en su enfoque híbrido: combina bloques convolucionales heredados del autoencoder de ACE-Step 1.5 con tablas de búsqueda aprendidas que procesan la parte de alta frecuencia más cercana a la forma de onda, mientras las convoluciones operan a tasas más bajas. El resultado es un códec extremadamente compacto (el archivo compacto v2 pesa 119,9 MB) con cuantización entrópica mediante rANS y tres presets de calidad que comparten el mismo conjunto de pesos.

El repositorio incluye las versiones v1 y v2, tanto en formato compacto (pesos cuantizados y codificados con el esquema de empaquetado `nm9-rans-1`) como en formato expandido (tensores F16/F32 sin comprimir). La v2 es 100 % compatible a nivel de bitstream con los decodificadores del perfil 1 (`A_NM9_1`). No se dispone de licencia explícita, idiomas soportados ni pipeline declarados en la información del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Códec neuronal híbrido: bloques convolucionales de ACE-Step 1.5 + tablas de búsqueda aprendidas (grids 97 × 97 y 25 × 25) con interpolación bilineal; codificación entrópica rANS |
| Parametros totales | No disponible (el repo pesa 1,4 GB; el archivo compacto v2 mide 119,9 MB y el expandido 350,3 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; procesa ventanas de 640 ms en entrenamiento y paquetes de hasta 40 vectores (40 ms por vector, 25 vectores por segundo) |
| Tipos de cuantizacion | Cuantización mixta por capa con búsqueda bayesiana conjunta (`nm9-rans-1`) y codificación entrópica rANS; archivos expandidos en F16 y F32 |
| Idiomas soportados | No disponible (modelo de audio, no de texto) |
| Licencia | No disponible en los metadatos del repo; los pesos de ACE-Step 1.5 se incorporan bajo la licencia MIT upstream |
| Formato de pesos | SafeTensors (compacto `nm9-rans-1` y expandido F16/F32) |

## Arquitectura y entrenamiento

El encoder aplica una proyección lineal cada dos muestras que mapea una ventana de 90 pares de muestras estéreo a 128 características. Dos bancos de 64 grids aprendidos de 97 × 97 predicen correcciones mediante interpolación bilineal. Cuatro bloques convolucionales reducen la secuencia de características resultante de 24 kHz a 25 Hz. El encoder agrupa hasta 40 vectores en un paquete, prueba codificar los valores directamente y tras una transformada coseno de ocho tramas en el eje temporal, selecciona el paso de cuantización más fino que cabe en el presupuesto del paquete y comprime los símbolos con rANS. Los tres presets (4,55, 6,00 y 7,50 kbps) comparten un único conjunto de pesos.

El decoder invierte el proceso: cuatro bloques de sobremuestreo llevan los vectores recibidos a características de 24 kHz, y una predicción lineal junto con 32 grids interpolados de 25 × 25 producen dos pares sucesivos de muestras estéreo por tick. Ambas partes calculan localmente sus direcciones de tabla, de modo que estas no ocupan espacio en el flujo de audio.

El entrenamiento usó el autoencoder de ACE-Step 1.5 como profesor. La etapa de entrada del encoder se entrenó 10.000 pasos en dos RTX 3090 con recortes aleatorios de 640 ms procedentes de 4.522 extractos musicales; los gradientes atravesaron cuatro bloques convolucionales congelados para que las tablas aprendieran a igualar los códigos finales del profesor, con una segunda pérdida que comparaba características intermedias y sus cambios en el tiempo. La etapa de salida del decoder se entrenó para reproducir la forma de onda del profesor a partir de los mismos paquetes cuantizados, con pérdidas sobre muestras, primeras y segundas diferencias y la diferencia entre canales estéreo, incluyendo mezclas mono para reducir contenido estéreo espurio y correcciones separadas para el inicio y el final de la grabación. La precisión de pesos por capa se eligió midiendo cómo afectaba la cuantización al audio decodificado. La actualización v2 refinó el encoder convolucional (`E.model.*`) y la cola de alta tasa del decoder (`D.model.blocks.{2,3,4}.*`) en los tres presets, congelando `D.model.conv1`, `D.model.blocks.{0,1}`, tablas de búsqueda, anclas y correcciones de borde, seguida de una cuantización mixta con búsqueda bayesiana conjunta.

## Capacidades

- Compresión de audio musical estéreo a 48 kHz en flujos de 4,55, 6,00 y 7,50 kbps.
- Codificación a 25 vectores por segundo, con 64 valores por vector y 40 ms de audio por vector.
- Tres presets de calidad compartiendo un mismo conjunto de pesos.
- Empaquetado en paquetes de hasta 40 vectores con selección adaptativa entre codificación directa y transformada coseno temporal de ocho tramas.
- Compresión entrópica de símbolos mediante rANS.
- Compatibilidad de bitstream entre v2 y los decodificadores del perfil 1 (`A_NM9_1`).
- Doble formato de pesos: compacto con empaquetado `nm9-rans-1` y expandido en F16/F32.
- No se describe soporte de tool calling, agentes, razonamiento multi-paso, visión, audio de entrada arbitrario como reconocimiento ni capacidades multilingües.

## Casos de uso

- Streaming musical de baja tasa: el códec permite transmitir música estéreo a 48 kHz con entre 4,55 y 7,50 kbps, adecuado para conexiones muy limitadas o para reducir el consumo de ancho de banda en servicios de audio a gran escala.
- Almacenamiento de archivos musicales comprimidos: con 25 vectores por segundo y un archivo compacto de 119,9 MB, permite archivar grandes catálogos de extractos musicales reduciendo el espacio frente a PCM o formatos tradicionales de mayor tasa.
- Integración en pipelines de generación musical con ACE-Step 1.5: al derivar del autoencoder de ACE-Step 1.5, puede emplearse como etapa de compresión de la salida latente o de la forma de onda en flujos de síntesis musical.
- Transmisión en tiempo real de extractos de 40 ms: la granularidad de vector y paquete (hasta 40 vectores, 1,6 s) facilita el troceado en paquetes independientes para transporte con latencia controlada.
- Evaluación de códecs neuronales en investigación: los tres presets y los formatos compacto y expandido permiten medir el compromiso tasa-calidad y estudiar el efecto de la cuantización mixta por capa.
- Distribución de demos y datasets musicales: el tamaño reducido de los archivos compactos facilita publicar extractos musicales de referencia en repositorios con cuotas de almacenamiento.
- Integración en decodificadores de perfil 1 (`A_NM9_1`): la compatibilidad de bitstream de v2 permite actualizar el encoder sin cambiar los decodificadores desplegados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe tasas objetivo (4,55, 6,00 y 7,50 kbps) y el procedimiento de entrenamiento, pero no incluye métricas objetivas de calidad de audio (PESQ, ViSQOL, MUSHRA ni similares) ni comparaciones numéricas con otros códecs.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia de tamaño, el archivo compacto v2 ocupa 119,9 MB y el expandido 350,3 MB, por lo que el modelo cabe holgadamente en cualquier GPU consumer actual.
- GPU recomendadas: no se especifican para inferencia. El entrenamiento de la etapa de entrada del encoder se realizó en dos RTX 3090 con recortes de 640 ms.
- Cabe en GPU consumer: sí, por el tamaño de los pesos (119,9 MB compacto, 350,3 MB expandido); no se detalla el consumo de memoria de activaciones.
- Opciones de despliegue: no disponible; no se mencionan vLLM, llama.cpp, Ollama, TGI ni ningún runtime concreto. Los pesos están en SafeTensors, lo que exige implementar la carga del esquema `nm9-rans-1` o usar el archivo expandido F16/F32.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tasa | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NM9 (maybepablo) | Códec neuronal de audio musical estéreo 48 kHz | 4,55 / 6,00 / 7,50 kbps | Vectores de 40 ms; paquetes de hasta 40 vectores | No disponible (MIT upstream para pesos de ACE-Step 1.5) | Hugging Face, SafeTensors |
| ACE-Step 1.5 autoencoder (base) | Autoencoder de audio usado como profesor | No especificada en la ficha | No especificada | MIT (upstream) | Hugging Face |
| Otros códecs de audio (Opus, MP3, EnCodec, DAC) | Códecs tradicionales o neuronales | No disponible en la información proporcionada | No aplica | No disponible en la información | No disponible en la información |

No se dispone de datos de benchmarks ni de parámetros de los modelos alternativos en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- No se han publicado métricas de calidad objetiva (PESQ, ViSQOL, MUSHRA); la calidad real de reconstrucción a cada tasa es desconocida a partir de la ficha.
- La licencia del repositorio no está declarada en los metadatos: antes de un uso comercial es imprescindible verificar el archivo LICENSE, que solo cita la licencia MIT upstream de ACE-Step 1.5.
- El modelo está especializado en música estéreo a 48 kHz; no se documenta su comportamiento con voz, audio mono, otras frecuencias de muestreo o contenido no musical.
- El entrenamiento se realizó sobre 4.522 extractos musicales con recortes de 640 ms, lo que puede sesgar el comportamiento en grabaciones largas o con dinámicas no representadas.
- El formato compacto requiere implementar el esquema de empaquetado `nm9-rans-1` y la decodificación rANS; el archivo expandido evita esa complejidad a cambio de triplicar el tamaño.
- La v2 congela tablas de búsqueda, anclas y correcciones de borde, por lo que las mejoras se limitan al encoder convolucional y a la cola de alta tasa del decoder.
- No hay pipeline declarado ni idiomas soportados en los metadatos, lo que dificulta la integración automática en librerías estándar.
- Riesgo de artefactos en los bordes de la señal: existen correcciones específicas de inicio y fin de grabación, lo que sugiere que sin ellas la reconstrucción en los extremos es menos fiel.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/maybepablo/nm9
- Modelo base ACE-Step 1.5: https://huggingface.co/ACE-Music/Ace-Step1.5
- Directorio del autoencoder VAE de ACE-Step 1.5: https://huggingface.co/ACE-Music/Ace-Step1.5/tree/19671f406d603126926c1b7e2adc169acbcade22/vae
- Archivo compacto v2: https://huggingface.co/maybepablo/nm9/blob/main/nm9-v2.safetensors
- Archivo expandido v2: https://huggingface.co/maybepablo/nm9/blob/main/nm9-v2-fp.safetensors
- Archivo compacto v1: https://huggingface.co/maybepablo/nm9/blob/main/nm9-v1.safetensors
- Archivo expandido v1: https://huggingface.co/maybepablo/nm9/blob/main/nm9-v1-fp.safetensors
- Licencia: https://huggingface.co/maybepablo/nm9/blob/main/LICENSE
