# jamescaden/DudZ-DeepSeek-Qwen-32B-Experimental

## Resumen

DudZ DeepSeek × Qwen 32B Experimental es un experimento de fusión (merge) de pesos publicado por el usuario jamescaden (marca DudZ) que combina dos modelos de 32B mil millones de parámetros: DeepSeek-R1-Distill-Qwen-32B, destilado de razonamiento de DeepSeek sobre la base de Qwen2.5, y Qwen2.5-32B-Instruct. El autor genera tres variantes según el porcentaje de DeepSeek en la mezcla (25 %, 50 % y 75 %), cada una distribuida como un archivo GGUF independiente en cuantización Q4_K_M de 19,851 GB.

El objetivo declarado no es producir un modelo de propósito general, sino una comparación controlada entre las tres mezclas con un protocolo de evaluación local: 120 preguntas de opción múltiple y 14 tareas de redacción, con contexto de 2.048 tokens, decodificación greedy y un máximo de 768 tokens nuevos por respuesta. La variante DS25 obtuvo la puntuación global más alta (115/134) frente a 112/134 de ambos modelos originales, aunque el propio autor advierte que la diferencia de una respuesta en el conjunto held-out no establece superioridad general.

Es relevante para desarrolladores que quieran explorar técnicas de model merging sobre modelos Qwen2 de 32B en formato GGUF, o reproducir el protocolo de evaluación, pero no debe tratarse como un modelo listo para producción: el repositorio tiene 0 descargas y 0 likes, la ficha es de tipo experimental y el autor recomienda verificar cualquier respuesta importante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen2 (base Qwen2.5-32B-Instruct); merge de pesos de dos modelos de 32B |
| Parametros totales | No disponible (el recuento no está verificado en la ficha; los modelos base son de 32B) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | 2.048 tokens usados en la evaluación original; no se declara contexto máximo del modelo |
| Tipos de cuantizacion | Q4_K_M (GGUF); el merge se realizó descomprimiendo bloques cuantizados a float32, interpolando y recuantizando |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (Qwen); aviso MIT de DeepSeek a preservar al redistribuir |
| Formato de pesos | GGUF (llama.cpp, plantilla de chat Qwen2 embebida) |

## Arquitectura y entrenamiento

No hay entrenamiento desde cero: el modelo es una fusión de pesos (weight merge) de dos conversiones GGUF Q4_K_M de 32B, una de DeepSeek-R1-Distill-Qwen-32B (conversión de bartowski) y otra de Qwen2.5-32B-Instruct (conversión de bartowski). El procedimiento consistió en decodificar los bloques cuantizados a float32, interpolar los tensores según tres proporciones (25 %, 50 % y 75 % de DeepSeek) y volver a cuantizar en los formatos de tensor Qwen correspondientes; los tensores que ya estaban en float32 permanecieron en float32.

Se preservaron la interfaz de chat de Qwen2, siete filas de tokens de control en conflicto y las filas de padding, y se interpoló el épsilon de normalización. Cada archivo resultante es una mezcla con pérdida (lossy blend) por la cuantización. No se aportan datos de entrenamiento adicionales, RLHF/DPO ni innovaciones como decodificación especulativa o attention linear: la única técnica destacable es el propio proceso de merge sobre pesos cuantizados.

## Capacidades

- Generación de texto conversacional en formato instruct (hereda la plantilla de chat de Qwen2).
- Razonamiento en estilo R1 en la proporción correspondiente a la mezcla (la variante DS75 incorpora tres cuartas partes de DeepSeek).
- Sigue instrucciones y mantiene turnos conversacionales básicos en contexto de 2.048 tokens.
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada (no se declara).
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el autor indica que DS50 y DS75 agotaban con frecuencia el límite de 768 tokens nuevos en respuestas escritas.
- Capacidades multilingües: no disponible.
- Capacidades especiales declaradas: ninguna (no se documenta modo thinking formal, visión ni audio); las etiquetas think de la model card no aparecen como funcionalidad asegurada.

## Casos de uso

- Investigación en model merging: replicar o extender la comparación de proporciones de DeepSeek sobre Qwen2.5 32B usando el protocolo del autor (120 preguntas de opción múltiple más 14 tareas de redacción, contexto 2.048, greedy, 768 tokens nuevos) para calibrar metodologías de fusión.
- Evaluación local en llama.cpp: cargar DS25 en un cliente compatible con Qwen2 y comparar su tasa de finalización de respuestas frente a Qwen y DeepSeek originales; su ventaja medida es la menor tasa de agotamiento del límite de tokens (0/14 frente a 3/14 de DeepSeek y 14/14 de DS75).
- Banco de pruebas de cuantización: usar los tres GGUF como casos de control para medir el impacto de la cuantización Q4_K_M y del proceso de decodificación/interpolación/recuantización sobre la calidad final.
- Prototipos de asistente de chat en un RTX 5090: el autor reporta 36,08 tokens/s en caliente con offload completo para DS25 con 2.048 tokens de contexto y 64 pasos, adecuado para pruebas de validación en estación única.
- Estudio de deriva de comportamiento: comparar DS25, DS50 y DS75 para ver cómo la proporción de un modelo de razonamiento destilado afecta a la longitud de las respuestas y al cumplimiento de instrucciones.
- Material didáctico sobre licencias y linaje de modelos: el repositorio incluye NOTICE, licencia Qwen Apache 2.0, DeepSeek MIT y SHA256SUMS, útil para demostrar cómo documentar un modelo derivado de dos fuentes.

## Benchmarks y rendimiento

El autor publica mediciones locales propias (no estándar), no benchmarks públicos como MMLU o HumanEval:

| Modelo | Selección /67 | Held out /67 | Global /134 | Escritas /14 | Límite alcanzado /14 | Tokens/s en caliente |
|---|---:|---:|---:|---:|---:|---:|
| Qwen2.5-32B-Instruct | 59 | 53 | 112 | 9 | 0 | 36,12 |
| DeepSeek-R1-Distill-Qwen-32B | 58 | 54 | 112 | 10 | 3 | 54,09 |
| DS25 (25 % DeepSeek) | 60 | 55 | 115 | 10 | 0 | 36,08 |
| DS50 (50 % DeepSeek) | 55 | 53 | 108 | 5 | 13 | 60,80 |
| DS75 (75 % DeepSeek) | 52 | 53 | 105 | 4 | 14 | 60,48 |

La prueba combinó 120 preguntas de opción múltiple y 14 tareas escritas. La velocidad es la mediana de diez ensayos en caliente, de un solo flujo y 64 pasos, en dos lanzamientos de proceso sobre una RTX 5090 con offload completo. El autor señala que en el conjunto held-out DS25 ganó cinco respuestas y perdió cuatro frente a DeepSeek, y que esa diferencia no demuestra superioridad general. No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- Cada archivo Q4_K_M ocupa 19,851 GB en disco; hay que añadir memoria para el contexto de 2.048 tokens y el runtime.
- GPU utilizada en las mediciones: una RTX 5090 con offload completo (sin cuantificar el coste exacto de memoria total, solo el tamaño del archivo más contexto).
- Cabe en GPU de consumo de gama alta: el autor reporta ejecución completa en RTX 5090. No se especifica rendimiento en RTX 4090 u otras tarjetas.
- Opciones de despliegue: llama.cpp y clientes compatibles con Qwen2 (Ollama u otros derivados de llama.cpp, no listados explícitamente por el autor); vLLM, TGI y similares no están declarados en la información proporcionada.
- Rendimiento observado (DS25): 36,08 tokens/s en caliente, mediana de 10 ensayos, un solo flujo, prompts cortos y 64 pasos. DS50 y DS75 alcanzaron 60,80 y 60,48 tokens/s respectivamente, pero con mayor tasa de agotamiento del límite de 768 tokens.
- La ficha del modelo marca `inference: false`, por lo que probablemente no soporta inferencia automática en la plataforma Hugging Face.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (global /134, autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DudZ DS25 (este repo) | 32B (sin verificar) | 2.048 en test | 115 | Apache 2.0 + aviso MIT | GGUF, publicación experimental |
| Qwen/Qwen2.5-32B-Instruct | 32B | No disponible en la ficha | 112 | Apache 2.0 | Amplia, modelo oficial |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-32B | 32B | No disponible en la ficha | 112 | MIT | Amplia, modelo oficial |
| bartowski/DeepSeek-R1-Distill-Qwen-32B-GGUF | 32B | No disponible en la ficha | No evaluado | MIT | Amplia, GGUF mantenido |

La comparativa con benchmarks independientes no está disponible; los números de la tabla proceden del test interno del autor con 134 preguntas, por lo que no son directamente comparables con evaluaciones de terceros.

## Limitaciones y advertencias

- Modelo experimental con 0 descargas y 0 likes en el momento de la ficha; el propio autor advierte que no debe extrapolarse la superioridad de DS25 a partir de una diferencia de una respuesta.
- Cada archivo es una mezcla con pérdida (lossy blend): el merge se hizo sobre pesos ya cuantizados a Q4_K_M, decodificados a float32, interpolados y recuantizados, lo que acumula error de cuantización.
- Sesgos conocidos: no documentados; al heredar de Qwen y DeepSeek, los sesgos de ambos modelos base no se evalúan en la ficha.
- Riesgo de alucinación: el autor recomienda verificar cualquier respuesta importante; el protocolo de evaluación se limita a 134 preguntas y 2.048 tokens de contexto.
- Limitaciones de contexto e idioma: no se declara ventana máxima de contexto ni idiomas soportados; las mediciones se hicieron con 2.048 tokens y prompts cortos, y el propio autor advierte que runtimes y prompts más largos pueden comportarse de forma diferente.
- DS50 y DS75 agotaron el límite de 768 tokens nuevos en 13 y 14 de 14 tareas escritas respectivamente, lo que sugiere respuestas muy largas o divagación en mezclas con mayor proporción de DeepSeek; solo DS25 mantuvo 0/14.
- Licencias: el resultado se publica como Apache 2.0, pero al redistribuir hay que conservar la licencia Apache 2.0 de Qwen y el aviso MIT de DeepSeek; sustituir la licencia del repositorio por Apache 2.0 requiere esa conservación doble.
- Verificación de integridad: el autor incluye SHA256SUMS.txt y recomienda comprobar cada descarga y emparejar el lector de GGUF adecuado con los pesos; las claves privadas de codificación y firma de DudZ no están incluidas.
- No hay aprobación ni respaldo de Qwen ni de DeepSeek: el autor declara explícitamente que ninguno de los publicadores originales respalda el estudio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jamescaden/DudZ-DeepSeek-Qwen-32B-Experimental
- Modelo base DeepSeek: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-32B/tree/711ad2ea6aa40cfca18895e8aca02ab92df1a746
- GGUF de DeepSeek (Bartowski): https://huggingface.co/bartowski/DeepSeek-R1-Distill-Qwen-32B-GGUF/tree/1dc8cf9ffa5dd333057ea1b09ccf4772d8726dec
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct/tree/5ede1c97bbab6ce5cda5812749b4c0bdf79b18dd
- GGUF de Qwen (Bartowski): https://huggingface.co/bartowski/Qwen2.5-32B-Instruct-GGUF/tree/2116cbb385b8ce3a4d28cf3bf1cd2039a55821a6
