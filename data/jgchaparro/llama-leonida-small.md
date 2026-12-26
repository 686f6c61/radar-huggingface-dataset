# jgchaparro/Llama-Leonida-Small

## Resumen
Llama-Leonida-Small es un modelo de traduccion automatica experimental derivado de jgchaparro/Llama-Leonida, disenado para traducir entre griego moderno y tsakonico, una lengua griega en peligro de extincion. Lo desarrolla el usuario jgchaparro y se publica en Hugging Face bajo la licencia Llama 3.1 Community License.

El modelo parte de la familia Llama y aplica una poda de vocabulario: reduce el tokenizador de 149.248 a 32.276 tokens (aproximadamente un 12 % menos de parametros), representando las palabras en alfabeto latino con letras individuales salvo las piezas necesarias para la instruccion en ingles. Posteriormente se entrena brevemente para copiar palabras latinas de esa forma. Es un modelo base afinado para traduccion, no un asistente general.

Con 7.243.993.088 parametros totales y un pipeline de traduccion, resulta relevante para investigadores en lenguas minoritarias y recursos limitados que necesitan un traductor griego-tsakonico con calidad cercana al modelo original Leonida, a cambio de una ligera perdida de precision y un menor coste de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Llama (no se detalla configuracion interna) |
| Parametros totales | 7.243.993.088 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, bfloat16 en el ejemplo de uso) |
| Idiomas soportados | Griego (el); traduccion griego-txakonica en ambos sentidos |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo se basa en la arquitectura Llama (transformer decoder-only) y hereda del modelo base jgchaparro/Llama-Leonida. La innovacion principal es la poda de vocabulario: el tokenizador se reduce de 149.248 a 32.276 tokens, lo que elimina aproximadamente un 12 % de los parametros. Para mantener la capacidad de manejar palabras en alfabeto latino (principalmente las instrucciones en ingles), estas se representan con letras individuales, y el modelo se entrena brevemente para copiar palabras latinas con ese esquema.

Los datos de entrenamiento (numero de tokens, composicion del corpus, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada. Se indica que el entrenamiento incluyo un ajuste breve para la copia de palabras latinas, y que las puntuaciones publicadas provienen del modelo en 16 bits sobre GPU.

## Capacidades
- Traduccion bidireccional griego moderno a tsakonico y tsakonico a griego moderno.
- Generacion de texto solo en tareas de traduccion; no se documentan otras capacidades generales.
- Soporte de plantilla de chat (chat template) con mensajes de sistema y usuario.
- Manejo de palabras en alfabeto latino insertadas en frases griegas (105 de 107 frases conservaron exactamente esas palabras).
- Escritura en ortografia Kostakis para el tsakonico (τσ̑, σ̌, κ̔, ν̇, λ̣, ν̂, α̈).
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso
- Digitalizacion de textos en tsakonico: el modelo permite transcribir y traducir documentos historicos o contemporaneos entre griego moderno y tsakonico con un chrF++ de 84,31 en ambos sentidos, util para archivos linguisticos y proyectos de preservacion.
- Investigacion en lenguas en peligro: los linguistas pueden generar borradores de traduccion y anotaciones para corpus de tsakonico, reduciendo el trabajo manual previo a la revision por hablantes nativos.
- Creacion de materiales didacticos: el modelo puede ayudar a generar ejercicios y glosas griego-tsakonico para cursos o aplicaciones de aprendizaje, siempre con revision posterior por un hablante.
- Etiquetado de corpus multilingues: en pipelines de procesamiento de lenguaje natural para griego y tsakonico, el modelo puede alinear oraciones y producir traducciones de referencia para entrenar modelos menores.
- Prototipos de traduccion para aplicaciones culturales: museos o administraciones que quieran ofrecer contenidos en tsakonico pueden usar el modelo para generar primeras versiones y validarlas con revisores humanos.
- Evaluacion y benchmarking de traduccion de bajos recursos: el modelo sirve como linea base para experimentos de poda de vocabulario y ajuste fino en lenguas con pocos datos, con un coste de inferencia inferior al de Leonida completo.

## Benchmarks y rendimiento

| Benchmark (600 traducciones) | Leonida | Leonida Small Base |
|---|---|---|
| chrF++, ambos sentidos | 84,73 | 84,31 |
| chrF++, griego a tsakonico | 83,65 | 83,37 |
| chrF++, tsakonico a griego | 85,89 | 85,32 |
| BLEU, ambos sentidos | 73,03 | 72,53 |
| TER, ambos sentidos (menor es mejor) | 15,55 | 15,92 |

La diferencia global es pequena pero real: con bootstrap emparejado, el intervalo de confianza del 95 % es de −0,80 a −0,03 chrF++. En 107 frases griegas con palabras latinas, el modelo conservo exactamente esas palabras en 105 casos y en 2 mezclo letras griegas y latinas dentro de una palabra. Las puntuaciones se obtuvieron con el modelo en 16 bits sobre GPU; no se probaron textos en otros alfabetos.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita; por el tamano (7.243.993.088 parametros) caben estimaciones orientativas de 16 bits (unos 14,5 GB) y de 8 bits (unos 7,2 GB), aunque el repositorio ocupa 14,5 GB.
- GPU recomendadas: no se especifican; el ejemplo de uso sugiere device_map="auto" y bfloat16, compatible con GPU con suficiente memoria para el modelo completo.
- Modelo en GPU de consumo: no disponible; con el tamanio de pesos indicado no cabe en GPUs de consumo de 8 GB en 16 bits sin cuantizacion adicional.
- Opciones de despliegue: Transformers (biblioteca usada en el ejemplo); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se han encontrado modelos comparables documentados en la informacion proporcionada. La unica referencia directa es el modelo base Leonida:

| Modelo | Parametros | Contexto | chrF++ ambos sentidos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-Leonida-Small | 7.243.993.088 | no disponible | 84,31 | Llama 3.1 | Hugging Face |
| Leonida | mayor (no disponible) | no disponible | 84,73 | Llama 3.1 | Hugging Face |

## Limitaciones y advertencias
- Riesgo de alucinacion: como modelo generativo de traduccion, puede producir textos plausibles pero incorrectos; no se han documentado metricas de fidelidad mas alla de los benchmarks citados.
- Menor precision que Leonida: el propio autor recomienda usar Leonida cuando se busque la mejor calidad de traduccion.
- Sesgos conocidos: no disponibles.
- Limitaciones de idioma y alfabeto: solo se ha probado con textos en griego y latino; no se probaron otros sistemas de escritura ni idiomas distintos del griego.
- Restricciones de licencia: sujeto a la Llama 3.1 Community License y a su Acceptable Use Policy; es necesario revisar sus condiciones para uso comercial y de redistribucion.
- Uso en produccion: no sustituye a un hablante nativo; cualquier texto destinado a publicacion, ensenanza o senaletica debe ser revisado por un hablante de tsakonico.
- Advertencia de ortografia: el tsakonico debe escribirse en la ortografia Kostakis para obtener resultados correctos.
- No se documenta soporte de tool calling, agentes, vision ni audio, por lo que no es adecuado para cargas de trabajo generales mas alla de la traduccion.

## Enlaces
- Hugging Face: https://huggingface.co/jgchaparro/Llama-Leonida-Small
- Modelo base: https://huggingface.co/jgchaparro/Llama-Leonida
- Licencia Llama 3.1: https://www.llama.com/llama3_1/license/
