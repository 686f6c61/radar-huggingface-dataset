# jgchaparro/Llama-Leonida-Small-GGUF

## Resumen
Leonida Small es un modelo de traduccion experimental derivado de Llama 3.1, desarrollado por jgchaparro, especializado en la traduccion bidireccional entre griego y tsakonico, una lengua griega en peligro de extincion. Se trata de una version reducida del modelo base Leonida, en la que se ha aplicado una poda de vocabulario que reduce el numero de tokens de 149.248 a 32.276, lo que supone aproximadamente un 12 % menos de parametros. El modelo cuenta con 7.243.993.152 parametros y se distribuye en formato GGUF cuantizado en Q8_0, pensado para su uso con llama.cpp.

La relevancia de este modelo radica en su enfoque en lenguas de bajos recursos, un ambito habitualmente desatendido por los modelos de proposito general. La ficha corresponde a la variante cuantizada GGUF, que segun el autor produce la misma traduccion que el modelo de 16 bits en 56 de 62 frases evaluadas. El modelo esta etiquetado con la licencia Llama 3.1 y su unico idioma declarado es el griego (codigo `el`), aunque el pipeline es de traduccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Llama 3.1, segun la licencia y la nomenclatura del modelo base) |
| Parametros totales | 7.243.993.152 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (unico archivo publicado: `leonida-small-q8_0.gguf`) |
| Idiomas soportados | Griego (`el`); tarea de traduccion griego-tzakonico |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | GGUF (tokenizer integrado en el archivo) |

## Arquitectura y entrenamiento
El modelo deriva de la familia Llama 3.1, con una arquitectura transformer estandar. La innovacion principal respecto al modelo base Leonida es la poda de vocabulario: el vocabulario se reduce de 149.248 a 32.276 tokens, aproximadamente un 12 % menos de parametros. Las palabras en alfabeto latino se representan con letras individuales, salvo las piezas necesarias para la instruccion en ingles. Tras la poda, el modelo se entreno brevemente para copiar palabras latinas de esa forma.

Los detalles sobre el numero de tokens de entrenamiento, la composicion del dataset y el uso de tecnicas como RLHF o DPO no estan disponibles en la informacion proporcionada. El modelo base Leonida fue entrenado para la traduccion griego-tzakonico, y esta variante Small hereda ese entrenamiento tras la reduccion de vocabulario.

## Capacidades
- Traduccion bidireccional griego-tzakonico (griego a tsakonico y tsakonico a griego).
- Generacion de texto conversacional (el tag `conversational` figura en los metadatos).
- Manejo de palabras en alfabeto latino dentro de frases griegas: en 107 frases de prueba con palabras latinas, conservo exactamente esas palabras en 105 casos.
- Uso de plantilla de chat con instrucciones de sistema y usuario especificas para la tarea de traduccion.
- Decodificacion voraz (greedy decoding) recomendada por el autor.
- Soporte de ortografia Kostakis para el tsakonico (caracteres especiales como τσ̑, σ̌, κ̔, ν̇, λ̣, ν̂, α̈).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio.

## Casos de uso
- Digitalizacion de textos en tsakonico: el modelo permite convertir documentos escritos en ortografia Kostakis a griego moderno, facilitando el acceso a materiales historicos y linguisticos de una lengua en peligro de extincion.
- Creacion de recursos didacticos bilingues: investigadores y docentes pueden generar pares de frases griego-tzakonico para materiales de aprendizaje, siempre con revision posterior por un hablante nativo.
- Traduccion de inscripciones y senalizacion: util para proyectos de preservacion cultural que necesiten rotulos o textos en tsakonico, con la advertencia de que el resultado requiere revision humana.
- Corpus linguisticos paralelos: el modelo puede asistir en la generacion de datos de entrenamiento para otros sistemas de procesamiento del lenguaje natural aplicados al tsakonico.
- Apoyo a la documentacion de campo: durante trabajo de campo con hablantes, el modelo puede ofrecer traducciones preliminares rapidas de frases griegas al tsakonico para su validacion.
- Integracion en aplicaciones locales sin conexion: al distribuirse en GGUF y ejecutarse con llama.cpp, puede desplegarse en entornos con recursos limitados o sin acceso a internet, como archivos comunitarios o proyectos de preservacion local.
- Evaluacion comparativa de poda de vocabulario: sirve como caso de estudio para investigadores que analicen el impacto de reducir el vocabulario en tareas de traduccion de bajos recursos.

## Benchmarks y rendimiento
El autor publica resultados de 600 traducciones comparando Leonida con Leonida Small:

| Benchmark | Leonida | Leonida Small |
|---|---|---|
| chrF++, ambas direcciones | 84,73 | 84,31 |
| chrF++, griego a tsakonico | 83,65 | 83,37 |
| chrF++, tsakonico a griego | 85,89 | 85,32 |
| BLEU, ambas direcciones | 73,03 | 72,53 |
| TER, ambas direcciones (menor es mejor) | 15,55 | 15,92 |

La diferencia global es pequena pero real: el intervalo de confianza del 95 % con bootstrap emparejado es de −0,80 a −0,03 chrF++. Las puntuaciones provienen del modelo de 16 bits en GPU. El archivo Q8_0 produjo la misma traduccion que el modelo de 16 bits en 56 de 62 frases, sin perdida de puntuacion en las 40 frases del benchmark incluidas en esa comparacion. No se probaron textos en alfabetos distintos del griego y el latino.

## Requisitos de hardware
- VRAM estimada para inferencia: con 7,24 mil millones de parametros en Q8_0 (aproximadamente 8 bits por peso), se necesitan en torno a 8-9 GB de VRAM o memoria unificada, mas el espacio para el contexto y el overhead de llama.cpp.
- GPU recomendadas: tarjetas con al menos 10-12 GB de VRAM, como RTX 3080, RTX 4070 o superiores; en el ambito profesional, A100 o H100 ofrecen margen sobrado pero resultan sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas de VRAM (por ejemplo RTX 3060 de 12 GB, RTX 4070, RTX 4090). En tarjetas de 8 GB puede requerir descargar capas a RAM del sistema.
- Opciones de despliegue: llama.cpp y cualquier runtime compatible con GGUF (Ollama, LM Studio, llama-cpp-python). El autor indica que el tokenizer esta dentro del archivo GGUF y que no debe usarse el `tokenizer.json` de Leonida.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Leonida Small (GGUF) | 7,24 mil millones | No disponible | Traduccion griego-tzakonico | Llama 3.1 Community | GGUF Q8_0 |
| Leonida (base) | No disponible (mayor, vocabulario de 149.248 tokens) | No disponible | Traduccion griego-tzakonico | Llama 3.1 Community | Modelo completo en el Hub |
| Llama 3.1 8B | 8 mil millones | No disponible en esta ficha | Proposito general | Llama 3.1 Community | Multiples formatos |

Leonida Small ofrece una precision ligeramente inferior a Leonida (84,31 frente a 84,73 chrF++ en ambas direcciones) a cambio de un modelo mas pequeno. Frente a un Llama 3.1 8B generico, Leonida Small esta especializado en una tarea muy concreta y no se dispone de datos comparativos directos en la informacion proporcionada.

## Limitaciones y advertencias
- Precision ligeramente inferior al modelo base Leonida; el autor recomienda usar Leonida para las mejores traducciones.
- No es sustituto de un hablante nativo: cualquier texto destinado a publicacion, ensenanza o senalizacion debe ser revisado por un hablante de tsakonico.
- Riesgo de alucinacion no cuantificado en la informacion disponible; en tareas de traduccion de lenguas de bajos recursos, la fidelidad debe verificarse.
- En pruebas con palabras latinas, 2 de 107 salidas mezclaron letras griegas y latinas dentro de una misma palabra.
- No se probaron textos en alfabetos distintos del griego y el latino.
- La licencia Llama 3.1 Community impone restricciones de uso comercial y una politica de uso aceptable; es necesario revisar sus terminos antes de desplegar en produccion.
- El modelo esta etiquetado unicamente con el idioma griego; su cobertura fuera de la tarea griego-tzakonico no esta documentada.
- La longitud de contexto no esta disponible, lo que limita la planificacion de documentos largos.
- El archivo GGUF incluye su propio tokenizer; usar el `tokenizer.json` de Leonida con este modelo produce resultados incorrectos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/jgchaparro/Llama-Leonida-Small-GGUF
- Modelo base Leonida: https://huggingface.co/jgchaparro/Llama-Leonida
- Licencia Llama 3.1: https://www.llama.com/llama3_1/license/
