# cstr/philberta-word-alignment-GGUF

## Resumen

PhilBerta-WordAlignment GGUF es una conversion al formato GGUF de `glaux-nlp/PhilBerta-WordAlignment`, un modelo de alineamiento de palabras orientado a filologia clasica. Su tarea es identificar que palabras de una traduccion en ingles o latin corresponden a que palabras de un texto en griego antiguo. El modelo base fue desarrollado por GLAUx sobre PhilBerta (Riemenschneider y Frank, 2023), un BERT entrenado para filologia clasica, y esta conversion la publica el usuario `cstr` para su uso en CrispEmbed y CrispFolio.

La relevancia practica del modelo esta en su tamano reducido y su enfoque especifico: con unos 107 millones de parametros y ficheros cuantizados de 87 a 116 MB, permite ejecutar alineamiento léxico griego-ingles y griego-latin en local, incluso desde el navegador mediante CrispFolio. En los estandares de referencia de Ugarit obtiene una tasa de error de alineamiento (AER) de 20,1 % en griego-ingles y 8,0 % en griego-latin con la cuantizacion Q8_0.

Al tratarse de un modelo especializado de alineamiento y no de un generador de texto, sus casos de uso son acotados: edicion filologica, creacion de corpus paralelos, anotacion linguistica y herramientas de estudio de lenguas antiguas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer estilo BERT (PhilBerta); la conversion GGUF conserva solo los embeddings y las 8 primeras capas de 12 |
| Parametros totales | 107.246.191 (pesos completos del modelo base, segun metadatos del Hub) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (116 MB) y Q4_K (87 MB); recomendada Q8_0 |
| Idiomas soportados | Griego antiguo (grc), latin (la), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (conversion desde safetensors del modelo base) |

## Arquitectura y entrenamiento

El modelo base es PhilBerta-WordAlignment de GLAUx, construido sobre PhilBerta, un transformer tipo BERT adaptado al dominio filologico por Riemenschneider y Frank (2023). El procedimiento de alineamiento sigue el metodo de awesome-align (Dou y Neubig, 2021): comparacion de representaciones a nivel de palabra con softmax y un umbral de 0,001. El modelo original tiene 12 capas; esta conversion GGUF conserva unicamente los embeddings y las 8 primeras capas, porque la comparacion entre palabras se realiza en la capa 8.

La conversion no incluye entrenamiento, fine-tuning ni fusion de modelos: solo transforma los numeros a GGUF con 8 o 4 bits. El repositorio de origen no documenta de forma detallada los datos de entrenamiento, por lo que se desconoce su composicion exacta y si el modelo pudo haber visto algunos de los textos de los estandares de evaluacion. No consta uso de RLHF ni DPO, algo coherente con una tarea de alineamiento supervisionado.

## Capacidades

- Alineamiento de palabras entre un texto en griego antiguo y su traduccion en ingles o latin.
- Asignacion de puntuaciones de confianza por par de palabras alineadas (`align_words` en CrispEmbed).
- Ejecucion en local con ficheros GGUF de 87 a 116 MB.
- Uso en navegador a traves de CrispFolio (solo con Q8_0).
- Procesamiento de pares de frases en linea mediante la CLI de CrispEmbed (`--align`).
- No genera texto ni traducciones: es un modelo de alineamiento, no un generador.

## Casos de uso

- Edicion filologica de textos griegos: alinear un pasaje griego con su traduccion inglesa o latina para localizar que palabra griega recibe cada eleccion del traductor, con puntuaciones de confianza por par.
- Construccion de corpus paralelos a nivel de palabra: generar anotaciones de alineamiento para corpus griego-ingles o griego-latin reutilizables en estudios de traduccion.
- Investigacion lexicografica: estudiar correspondencias entre el lexico griego y traducciones historicas, por ejemplo la variacion de traduccion de un mismo lema en distintos pasajes.
- Herramientas de aprendizaje de griego antiguo: resaltar en una interfaz web la correspondencia entre palabras griegas y su traduccion para estudiantes, usando Q8_0 en el navegador con CrispFolio.
- Evaluacion de traducciones historicas: medir de forma automatica que segmentos del texto original quedan alineados con el texto traducido, como base para estudios comparativos.
- Integracion en pipelines de procesamiento filologico: llamar a CrispEmbed desde scripts para anotar lotes de pares de frases con el metodo de awesome-align y extension de 0,001.

## Benchmarks y rendimiento

Metrica: tasa de error de alineamiento (AER) sobre los estandares de referencia de Ugarit para griego antiguo, con enlaces solo entre palabras y 374 pares de frases. Menor es mejor.

| Fichero | Tamano | Griego-ingles | Griego-latin |
|---|---|---|---|
| Q8_0 | 116 MB | 20,1 % | 8,0 % |
| Q4_K | 87 MB | 20,4 % | 8,5 % |
| Modelo completo (precision completa, referencia) | no disponible | 20,1 % | 8,2 % |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: menos de 1 GB para los ficheros GGUF (116 MB en Q8_0 y 87 MB en Q4_K), con margen para el contexto y el motor de inferencia.
- Cabe en cualquier GPU de consumo moderna y en CPU; no requiere tarjeta grafica dedicada.
- GPU recomendadas: no aplica un minimo exigente; funciona en RTX 4090, RTX 3060, iGPU y CPU. No se ha publicado evaluacion con A100 o H100.
- Opciones de despliegue: CrispEmbed (version posterior a 0.17.21 o rama main) y CrispFolio en navegador; no se indica soporte de vLLM, TGI, llama.cpp u Ollama en la documentacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparativas con otros modelos de alineamiento de palabras ni resultados de modelos alternativos.

## Limitaciones y advertencias

- El repositorio de origen no documenta en que textos se entreno el modelo; es posible que haya visto parte de los datos de evaluacion, y en textos distintos el rendimiento podria ser peor.
- No es un modelo generativo: no traduce, solo alinea palabras entre un texto griego y su traduccion existente en ingles o latin.
- La conversion GGUF reduce el modelo a las 8 primeras capas y lo cuantiza; el Q4_K empeora el AER frente a Q8_0 (20,4 % frente a 20,1 % en griego-ingles; 8,5 % frente a 8,0 % en griego-latin).
- Requiere CrispEmbed posterior a 0.17.21, no publicada en la fecha de la conversion; hasta entonces hay que compilar desde la rama principal.
- La puntuacion debe pasarse como palabras separadas.
- La longitud de contexto no esta documentada; los pares de frases muy largos podrian superar la ventana del modelo.
- Licencia Apache-2.0: no impone restricciones de uso comercial, pero el repositorio no concede derechos adicionales a los de la licencia original; conforme al Reglamento (UE) 2024/1689, los autores de origen (GLAUx) siguen siendo los proveedores del modelo.
- Si se cita el modelo, los autores piden citar a Keersmaekers (en prensa) y a Riemenschneider y Frank (2023).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cstr/philberta-word-alignment-GGUF
- Modelo base: https://huggingface.co/glaux-nlp/PhilBerta-WordAlignment
- CrispEmbed: https://github.com/CrispStrobe/CrispEmbed
- CrispFolio: https://github.com/CrispStrobe/CrispFolio
- Guia de alineamiento de palabras: https://github.com/CrispStrobe/CrispEmbed/blob/main/docs/word-alignment.md
- Estandares de referencia de Ugarit: https://github.com/UgaritAlignment/Alignment-Gold-Standards
- Ficheros: https://huggingface.co/cstr/philberta-word-alignment-GGUF/resolve/main/philberta-word-alignment-q8_0.gguf y https://huggingface.co/cstr/philberta-word-alignment-GGUF/resolve/main/philberta-word-alignment-q4_k.gguf
