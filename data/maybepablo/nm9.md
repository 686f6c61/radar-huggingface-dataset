# maybepablo/nm9

## Resumen

NM9 es un códec de audio neuronal estereofónico a 48 kHz desarrollado por el usuario maybepablo. Comprime música estéreo en 25 vectores por segundo, donde cada vector contiene 64 valores y representa 40 ms de audio. Con una tasa de 6 kbps, el codificador dispone de una media de 240 bits por vector para ambos canales combinados. No es un modelo generativo de texto ni un LLM, sino un códec de compresión de audio con arquitectura híbrida de bloques convolucionales y tablas de búsqueda aprendidas.

El modelo se construye como un fine-tune del autoencoder de ACE-Step 1.5, del que reutiliza los bloques convolucionales. La innovación principal reside en el uso de tablas de búsqueda aprendidas que gestionan el procesamiento de alta tasa más cercano a la forma de onda, mientras que los bloques convolucionales operan a tasas más bajas. Esto permite un diseño compacto con dos archivos de pesos que suman aproximadamente 450 MB en total.

La relevancia de NM9 radica en su enfoque de compresión de audio de alta calidad con tasas de bits muy bajas (4,55, 6,00 y 7,50 kbps) usando un único conjunto de pesos, y en su esquema de empaquetado con compresión rANS que reduce el tamaño de los pesos a 101,4 MB. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un modelo reciente y sin validación comunitaria aún.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: bloques convolucionales (del autoencoder de ACE-Step 1.5) + tablas de búsqueda aprendidas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (códec de audio, no modelo de lenguaje) |
| Tipos de cuantizacion | Pesos cuantizados con precisión por capa seleccionada; esquema de empaquetado `nm9-rans-1` con compresión rANS; también disponible en F16/F32 sin empaquetar |
| Idiomas soportados | no disponible (procesa audio, no texto) |
| Licencia | no disponible en los metadatos; el README menciona que los pesos de ACE-Step 1.5 se incorporan bajo la licencia MIT upstream |
| Formato de pesos | safetensors (dos archivos: `nm9-v1.safetensors` de 101,4 MB y `nm9-v1-fp.safetensors` de 350,3 MB) |

## Arquitectura y entrenamiento

NM9 combina bloques convolucionales procedentes del autoencoder de ACE-Step 1.5 con tablas de búsqueda aprendidas. Las tablas gestionan el procesamiento de alta tasa más cercano a la forma de onda, mientras que los bloques convolucionales trabajan a tasas más bajas. El codificador aplica cada dos muestras una proyección lineal que mapea una ventana de 90 pares de muestras estéreo a 128 características; dos bancos de 64 rejillas aprendidas de 97 × 97 predicen correcciones mediante interpolación bilineal, y cuatro bloques convolucionales reducen la secuencia de características resultante de 24 kHz a 25 Hz. El codificador agrupa hasta 40 vectores en un paquete, prueba a codificar los valores directamente y tras una transformada coseno de ocho tramas en el eje temporal, selecciona el paso de cuantización más fino que cabe en el presupuesto del paquete y comprime los símbolos con rANS. Los tres presets (4,55, 6,00 y 7,50 kbps) comparten un único conjunto de pesos.

El decodificador usa cuatro bloques de sobremuestreo para convertir los vectores recibidos en características a 24 kHz; una predicción lineal y 32 rejillas interpoladas de 25 × 25 producen dos pares de muestras estéreo sucesivos por tick. Ambas partes calculan sus propias direcciones de tabla localmente, por lo que las direcciones no ocupan espacio en el flujo de audio. El entrenamiento usó el autoencoder de ACE-Step 1.5 como profesor: la etapa de entrada del codificador se entrenó durante 10.000 pasos en dos RTX 3090 con recortes aleatorios de 640 ms de 4.522 extractos musicales, con gradientes que atravesaron cuatro bloques convolucionales congelados para que las tablas aprendieran a igualar los códigos finales del profesor; una segunda pérdida igualó características intermedias y sus cambios en el tiempo. La etapa de salida del decodificador se entrenó para reproducir la forma de onda del profesor a partir de los mismos paquetes cuantizados, con una pérdida que comparaba muestras, primeras y segundas diferencias, y la diferencia entre canales estéreo, incluyendo mezclas mono para reducir contenido estéreo espurio y correcciones separadas para el inicio y el final de una grabación. La precisión de pesos por capa se seleccionó midiendo cómo la cuantización alteraba el audio decodificado en grabaciones muestreadas aleatoriamente, asignando más bits a las capas más sensibles.

## Capacidades

- Compresión de audio musical estéreo a 48 kHz en tasas de 4,55, 6,00 y 7,50 kbps con un único conjunto de pesos.
- Codificación en 25 vectores por segundo, con 64 valores por vector y 40 ms de audio por vector.
- Empaquetado de hasta 40 vectores por paquete con selección adaptativa del paso de cuantización y compresión de símbolos mediante rANS.
- Transformada coseno de ocho tramas en el eje temporal como alternativa de codificación dentro del paquete.
- Decodificación con predicción lineal y rejillas interpoladas que generan dos pares de muestras estéreo por tick.
- Cálculo local de direcciones de tabla en ambos lados, sin coste en el flujo de audio.
- Correcciones específicas para el inicio y el final de una grabación.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües de texto; es un códec de audio.

## Casos de uso

- Streaming de música de baja latencia: el códec permite transmitir audio estéreo a 48 kHz con tasas de 4,55 a 7,50 kbps, adecuado para conexiones limitadas donde el ancho de banda es crítico.
- Archivado comprimido de bibliotecas musicales: con 25 vectores por segundo y paquetes de hasta 40 vectores, se puede almacenar música con una huella de bits muy reducida manteniendo la reconstrucción mediante el decodificador.
- Transmisión en entornos con ancho de banda restringido: los tres presets permiten adaptar la tasa según las condiciones de red sin cambiar de modelo, ya que comparten un único conjunto de pesos.
- Integración en pipelines de generación musical: al derivar del autoencoder de ACE-Step 1.5, puede usarse como etapa de compresión en flujos que ya emplean dicho modelo base.
- Aplicaciones de telefonía y VoIP de alta fidelidad: la tasa de 6 kbps con 240 bits por vector para ambos canales es adecuada para voz y música en canales de baja capacidad.
- Investigación en códecs neuronales: el esquema de empaquetado `nm9-rans-1` y la selección de precisión por capa sirven como referencia para estudiar cuantización y compresión de pesos en códecs de audio.
- Distribución de audio en dispositivos con almacenamiento limitado: el archivo compacto de 101,4 MB con pesos empaquetados facilita el despliegue en entornos con restricciones de espacio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño del repo es de 0,5 GB y los archivos de pesos son de 101,4 MB (empaquetado) y 350,3 MB (F16/F32), por lo que la huella en memoria es reducida.
- GPU recomendadas: el entrenamiento se realizó en dos RTX 3090; para inferencia, la huella de pesos sugiere que cabe en GPUs de consumo, aunque no se especifican requisitos mínimos.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño de los pesos, pero no se confirma en la información disponible.
- Opciones de despliegue: no se especifican en la información disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un códec de audio).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo base ACE-Step 1.5 es el único referenciado, pero no se ofrecen datos comparativos de rendimiento, tamaño o licencia frente a NM9.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NM9 | no disponible | no aplica | no disponible | no disponible | Hugging Face (maybepablo/nm9) |
| ACE-Step 1.5 (base) | no disponible | no aplica | no disponible | MIT (upstream) | Hugging Face (ACE-Music/Ace-Step1.5) |

## Limitaciones y advertencias

- La licencia del modelo no está indicada en los metadatos; solo se menciona que los pesos de ACE-Step 1.5 se incorporan bajo la licencia MIT upstream, pero no se aclara la licencia del propio NM9. Esto supone un riesgo para uso comercial hasta que se confirme.
- El repositorio tiene 0 descargas y 0 likes, sin validación comunitaria ni resultados de benchmarks publicados, por lo que su rendimiento real no está contrastado.
- No se especifican los idiomas soportados ni datos de sesgo, al ser un códec de audio y no un modelo de lenguaje.
- Riesgo de alucinación no aplica en el sentido habitual, pero la reconstrucción de audio puede presentar artefactos en pasajes no representados en el conjunto de entrenamiento (4.522 extractos musicales).
- Las tasas de bits son fijas por preset (4,55, 6,00 y 7,50 kbps); no se documenta comportamiento en otros regímenes.
- El entrenamiento se realizó con recortes de 640 ms, por lo que el comportamiento en grabaciones muy largas o con contenido no musical no está documentado.
- No hay información sobre latencia, throughput ni requisitos mínimos de hardware para producción.
- El formato de pesos empaquetado (`nm9-rans-1`) requiere implementar el esquema de desempaquetado para usar el archivo compacto; el archivo F16/F32 expandido evita esta dependencia pero ocupa más espacio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maybepablo/nm9
- Archivo de pesos empaquetado: https://huggingface.co/maybepablo/nm9/blob/main/nm9-v1.safetensors
- Archivo de pesos expandido: https://huggingface.co/maybepablo/nm9/blob/main/nm9-v1-fp.safetensors
- Licencia referenciada: https://huggingface.co/maybepablo/nm9/blob/main/LICENSE
- Modelo base ACE-Step 1.5: https://huggingface.co/ACE-Music/Ace-Step1.5
- Autoencoder de ACE-Step 1.5 (vae): https://huggingface.co/ACE-Music/Ace-Step1.5/tree/19671f406d603126926c1b7e2adc169acbcade22/vae
