# KvcHub/AutoFalcon

## Resumen

AutoFalcon es un modelo de corrección ortográfica y gramatical en inglés, derivado de google/flan-t5-small, desarrollado por KvcHub y publicado con licencia Apache 2.0. Su proposito es recibir una frase sin prefijo alguno y devolver la version corregida, lo que lo diferencia de aproximaciones que requieren instrucciones explicitas o prompts de tarea. El modelo esta pensado para ejecucion local en dispositivo (on-device), con pesos tambien distribuidos en formato ONNX de 84 MB en 8 bits y 62 MB en 4 bits.

Arquitectura encoder-decoder de tipo T5, con el decoder reducido de 6 a 3 capas respecto al modelo base, lo que da un total de 61.224.832 parametros. El entrenamiento se realizo en aproximadamente 3,5 horas sobre un Mac, con 2 millones de pares de frases y una segunda fase de 560.000 pares mas dificiles, promediando los pesos de ambas fases. Es relevante ahora por su enfoque de bajo coste computacional y su enfasis en minimizar falsos positivos sobre texto ya correcto (1,2% de frases correctas alteradas en su propio test).

El modelo no es un asistente general ni un generador de texto libre: es una herramienta especializada de post-procesado linguistico. Su utilidad practica depende de integrarlo con reglas adicionales de diccionario y seguridad, como hace el propio autor en sus aplicaciones de escritorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5), decoder reducido de 6 a 3 capas |
| Parametros totales | 61.224.832 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX 8 bits (84 MB), ONNX 4 bits (62 MB); pesos safetensors originales |
| Idiomas soportados | ingles unicamente |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

AutoFalcon parte de google/flan-t5-small, un transformer encoder-decoder con atencion completa. La modificacion principal es el recorte del decoder de 6 a 3 capas, lo que reduce el coste de decodificacion y el tamano del modelo hasta los 61,2 millones de parametros. El modelo base es de tipo denso, sin mezcla de expertos ni mecanismos de atencion lineal o hibridos.

El entrenamiento se realizo en dos fases: 20.800 pasos sobre 2 millones de pares de frases y 4.602 pasos sobre 560.000 pares mas dificiles, con los pesos finales promediados entre ambas fases. Los errores se introdujeron por codigo sobre frases limpias, y aproximadamente un tercio de las muestras se dejaron correctas para ensenar al modelo a no alterar texto ya valido. Los datos provienen de agentlans/high-quality-english-sentences (ODC-BY) y AllenAI SODA (CC BY 4.0). La model card menciona el uso de decodificacion rapida basada en Sun et al. (2021), "Instantaneous Grammatical Error Correction with Shallow Aggressive Decoding", como tecnica de aceleracion de la decodificacion.

## Capacidades

- Correccion ortografica en ingles: detecta y corrige faltas de ortografia en frases sin necesidad de prefijo.
- Correccion de palabras intercambiadas o mal usadas en contexto (por ejemplo, homofonos y confusiones similares).
- Preservacion de texto correcto: el modelo esta entrenado para no modificar frases que ya son validas.
- Generacion de texto condicionada a la frase de entrada (pipeline text-generation), devolviendo la frase corregida completa.
- Ejecucion on-device: pesos ONNX de 62-84 MB aptos para entornos con recursos limitados.
- No dispone de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento explicito.
- Multilingue: no. Solo ingles.

## Casos de uso

- Correccion en editores de texto y procesadores de documentos: integrado como paso de post-procesado tras la escritura, corrige faltas y palabras mal usadas antes de guardar el documento, con bajo riesgo de alterar texto correcto gracias a su tasa de falsos positivos del 1,2%.
- Autocorreccion en aplicaciones de escritorio: el autor lo emplea en sus propias apps con el modelo ONNX de 8 bits, un diccionario y reglas de seguridad, alcanzando un 77,1% de faltas corregidas y un 96,5% de correcciones automaticas acertadas.
- Extensiones de navegador y teclados moviles: el tamano de 62 MB en 4 bits permite ejecucion local en dispositivos sin GPU dedicada, sin enviar texto del usuario a servidores externos.
- Preprocesado de datos para entrenamiento: limpieza de corpus en ingles antes de alimentar pipelines de NLP, reduciendo ruido ortografico en datasets de gran volumen.
- Normalizacion de texto en sistemas de atencion al cliente: corregir mensajes de usuario antes de pasarlos a un clasificador de intenciones o a un motor de busqueda, mejorando la coincidencia de terminos.
- Herramientas de accesibilidad y escritura asistida: sugerencias de correccion en tiempo real para usuarios con dificultades ortograficas, ejecutadas localmente por privacidad.

## Benchmarks y rendimiento

Resultados del test propio del autor: 1.000 frases con errores y 1.000 frases correctas, ninguna usada en entrenamiento. Una frase cuenta como corregida solo si coincide integramente con el original.

| Sistema | Faltas corregidas | Palabras mal usadas corregidas | Frases correctas alteradas |
|---|---|---|---|
| AutoFalcon (modelo solo) | 67,9% | 95,0% | 1,2% |
| AutoFalcon apps (modelo 8 bits, diccionario y reglas) | 77,1% | 94,0% | 1,3% |
| AutoFalcon extensions (modelo 4 bits, mismas reglas) | 76,4% | 93,0% | 1,4% |
| Corrector ortografico de macOS, primera sugerencia | 35,8% | 92,0% | 8,7% |
| vennify/t5-base-grammar-correction | 43,5% | 64,5% | 15,2% |
| pyspellchecker | 34,4% | 0% | 5,4% |

El autor advierte que los pares de palabras mal usadas tambien aparecen en entrenamiento en otras frases, que algunas frases marcadas como correctas contenian errores reales que el modelo corrigio, y que el test se consulto durante la depuracion del motor, por lo que cabe esperar resultados ligeramente inferiores en texto nuevo. En las aplicaciones de escritorio, el 96,5% de las correcciones aplicadas sin preguntar al usuario fueron correctas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 61,2 millones de parametros; el modelo ONNX de 8 bits ocupa 84 MB y el de 4 bits 62 MB en disco.
- GPU recomendadas: no requiere GPU. Cualquier GPU consumer (GTX 1050, RTX 3050 o superior) ejecuta el modelo con holgura; tambien funciona en CPU.
- Cabe en cualquier GPU consumer y en dispositivos moviles o de placa reducida gracias a las variantes ONNX cuantizadas.
- Opciones de despliegue: transformers (T5ForConditionalGeneration), ONNX Runtime, y en general cualquier runtime compatible con T5 y ONNX. No se documenta soporte especifico para vLLM, TGI o llama.cpp.
- Latencia y throughput: no disponibles de forma numerica. El entrenamiento completo requirio unas 3,5 horas en un Mac, lo que da una idea del bajo coste computacional del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Faltas corregidas (test del autor) | Frases correctas alteradas | Licencia |
|---|---|---|---|---|---|
| AutoFalcon | 61,2 M | no disponible | 67,9% | 1,2% | Apache 2.0 |
| vennify/t5-base-grammar-correction | no disponible (T5-base) | no disponible | 43,5% | 15,2% | no disponible |
| Corrector ortografico de macOS | propietario | no disponible | 35,8% | 8,7% | propietario |
| pyspellchecker | basado en diccionario | no disponible | 34,4% | 5,4% | no disponible |

La comparacion se limita al test propio del autor, por lo que no es una evaluacion independiente. Frente a vennify/t5-base-grammar-correction, AutoFalcon obtiene mejor cobertura de faltas y muchas menos alteraciones de texto correcto, con un modelo mas pequeno. Frente a correctores basados en diccionario como pyspellchecker, la diferencia principal es la correccion contextual de palabras mal usadas, que los diccionarios no abordan.

## Limitaciones y advertencias

- Solo funciona en ingles; no soporta otros idiomas.
- Rendimiento mas debil en jerga, nombres propios, vocabulario tecnico y frases largas con muchos errores.
- Puede sustituir una palabra por otra incorrecta; el autor recomienda preguntar al usuario cuando la confianza sea baja.
- Los resultados del test proceden del propio autor y el test se consulto durante la depuracion, por lo que pueden estar sobreestimados respecto a texto nuevo.
- Los pares de palabras mal usadas del test aparecen en entrenamiento en otras frases, lo que puede inflar la metrica de correccion contextual.
- El modelo no es un asistente conversacional ni genera contenido libre; su uso previsto es la correccion de frases.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base FLAN-T5 Small tambien es Apache 2.0 y los datasets de entrenamiento tienen sus propias condiciones (ODC-BY y CC BY 4.0) que conviene revisar.
- No se documenta longitud de contexto; frases muy largas pueden exceder la ventana efectiva del modelo base.
- Sin datos publicados sobre sesgos; al ser un corrector, el riesgo principal es la alteracion indebida de texto, no la generacion de contenido sesgado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KvcHub/AutoFalcon
- Modelo base: https://huggingface.co/google/flan-t5-small
- Dataset agentlans/high-quality-english-sentences: https://huggingface.co/datasets/agentlans/high-quality-english-sentences
- Dataset SODA (Ai2): https://huggingface.co/datasets/allenai/soda
- Paper de decodificacion rapida citado (Sun et al., 2021): no disponible como enlace en la informacion proporcionada
- Birkbeck spelling error corpus: no disponible como enlace en la informacion proporcionada
