# lukeslp/chime

## Resumen

Chime 2 es un modelo de lenguaje a nivel de palabra desarrollado por Luke Steuber para la predicción del siguiente token y la autocompletado de palabras en teclados móviles. Con 2.025.114 parámetros, está diseñado específicamente para ejecutarse en dispositivo (on-device) en Android, concretamente en la aplicación de teclado LocalType, donde procesa cada pulsación de tecla con una latencia de aproximadamente 3 ms en un Pixel 9a o Pixel 10.

Su relevancia radica en su enfoque extremadamente compacto y eficiente: el modelo cuantizado a int8 ocupa solo 2,2 MB, lo que permite integrarlo en el APK de una aplicación móvil sin comprometer el almacenamiento del dispositivo. A diferencia de los LLM generativos, Chime 2 no es un modelo conversacional ni de corrección ortográfica; su única tarea es clasificar y ordenar candidatos de palabras para la barra de sugerencias del teclado.

La versión 2 incorpora una mejora en la selección de datos de entrenamiento: un filtro construido a partir de un corpus privado de mensajes de texto seleccionó 1.000.000 frases de texto web público (C4) que se asemejan al estilo de mensajería, lo que mejora la predicción en texto escrito en teléfono.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CIFG-LSTM de una capa (670 unidades, proyectada a 96 dimensiones) con embeddings de entrada y salida compartidos |
| Parametros totales | 2.025.114 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 63 tokens (la frase que se está escribiendo) |
| Tipos de cuantizacion | Float32 (safetensors) e int8 (archivo binario cifg_int8.bin) |
| Idiomas soportados | Inglés (en) |
| Licencia | CC BY-SA 4.0 para los pesos; Apache-2.0 para el código |
| Formato de pesos | safetensors (float32) y binario int8 (cifg_int8.bin) |

## Arquitectura y entrenamiento

Chime 2 emplea una arquitectura CIFG-LSTM (Coupled Input-Forget Gate LSTM) de una sola capa con 670 unidades proyectadas a 96 dimensiones y embeddings de entrada y salida compartidos. Este diseño sigue el modelo de predicción de siguiente palabra publicado por Gboard (Hard et al., 2018). El vocabulario consta de 16.384 tokens: 16.054 palabras, 293 emoji, 31 signos de puntuación y 6 tokens especiales. El contexto se limita a la frase en curso, con un máximo de 63 tokens.

El entrenamiento utilizó siete fuentes de texto en inglés con licencias permisivas: NUS SMS Corpus (mensajes de texto voluntarios, 2003-2015), Taskmaster-1 y Taskmaster-3 (diálogos escritos de tareas y reserva de entradas), OpenAssistant 2 (prompts en inglés), SODA (diálogos generados por GPT-3.5), Tatoeba (frases de ejemplo) y C4 (1.000.000 frases de páginas web públicas). Las fuentes humanas (NUS SMS, Taskmaster-1 y OpenAssistant) se repitieron ocho veces en cada pasada debido a que SODA, de naturaleza sintética, constituye la mayor parte del texto. Se filtraron números de teléfono, URLs, direcciones de correo y cadenas similares a credenciales, y se deduplicó el texto antes de dividirlo.

La innovación principal de Chime 2 es el método de selección de las 1.000.000 frases extraídas de C4. Se utilizó un filtro basado en remuestreo por importancia sobre n-gramas hash (Xie et al., 2023): se contaron n-gramas de palabras en un corpus privado de mensajes de texto recopilados y en el pool de C4 (10.847.777 frases de 3 a 25 palabras), y se ponderó cada frase del pool según cuánto más se parecía su redacción al corpus de mensajes que al pool general. El corpus privado solo guió la selección; ninguno de sus textos está presente en el conjunto de entrenamiento.

## Capacidades

- Predicción del siguiente token a nivel de palabra: sugiere la palabra más probable tras un espacio.
- Autocompletado de palabras parcialmente escritas: completa la última palabra en curso de escritura.
- Clasificación y ordenación de candidatos para la barra de sugerencias del teclado.
- Manejo de vocabulario de 16.384 tokens que incluye 293 emoji y 31 signos de puntuación.
- Inferencia offline con solo NumPy, sin dependencias de frameworks de deep learning.
- Consistencia de rankings entre la implementación en NumPy, el código Kotlin de LocalType y la demo en navegador.
- No soporta tool calling, function calling, razonamiento multi-paso ni capacidades de agente.
- No es un modelo conversacional ni de generación de texto libre.
- No corrige ortografía.

## Casos de uso

- Teclados móviles Android: Chime 2 se integra en LocalType para ofrecer sugerencias de siguiente palabra y autocompletado en cada pulsación de tecla, con 3 ms de latencia en Pixel 9a y Pixel 10 y un archivo int8 de 2,2 MB que cabe en el APK.
- Predicción de texto casual en mensajería: el filtro de selección de datos orientado a mensajes de texto mejora la predicción en frases informales escritas en teléfono (26,01% de acierto top-3 en el conjunto de evaluación de foros y blogs escritos en móvil).
- Aplicaciones de accesibilidad: un teclado predictivo con sugerencias precisas reduce la carga de escritura para usuarios con dificultades motoras, aprovechando el bajo consumo de recursos y la ejecución offline.
- Sistemas embebidos con restricciones de memoria: el modelo int8 de 2,2 MB puede desplegarse en dispositivos con recursos muy limitados que solo disponen de NumPy o un runtime mínimo.
- Investigación en modelos de lenguaje compactos: Chime 2 sirve como referencia reproducible de un LSTM a nivel de palabra entrenado con selección de datos por remuestreo de importancia, con código de inferencia en NumPy y pesos en safetensors.
- Demos interactivas en navegador: la demo publicada en dr.eamer.dev/chime/ permite evaluar el modelo sin instalación, útil para validar el comportamiento antes de integrarlo en una aplicación.
- Evaluación de técnicas de cuantización: el modelo documenta que la cuantización a int8 aumenta la perplejidad solo un 0,05%, lo que lo convierte en un caso de estudio para pipelines de cuantización en modelos pequeños.

## Benchmarks y rendimiento

Evaluación sobre frases escritas en teléfono del Mobile Text Dataset (Vertanen y Kristensson, 2019), conjunto no visto durante el entrenamiento. Métrica: porcentaje de veces que la palabra escrita a continuación está entre las tres sugerencias, sin aprendizaje personal:

| Conjunto no visto | Frases | Palabras evaluadas | Chime 1.2 | Chime 2 | Diferencia (intervalo 95%) |
|---|---:|---:|---:|---:|---:|
| Frases de foros y blogs escritas en teléfono | 18.554 | 216.806 | 24,85% | 26,01% | +1,16 (+1,04 a +1,28) |

El ahorro potencial de pulsaciones (techo que asume que la palabra correcta se pulsa en cuanto aparece) aumentó 1,12 puntos (+1,07 a +1,17).

En 567 peticiones de Taskmaster-1 (pedidos de comida, reserva de transporte y citas por escrito), Chime 2 queda 1,14 puntos por detrás de Chime 1.2, porque las frases web seleccionadas inclinan el modelo hacia texto casual.

Rendimiento de inferencia: una llamada de predicción del siguiente token tarda aproximadamente 3 ms en Pixel 9a y Pixel 10. La cuantización a int8 aumentó la perplejidad un 0,05%. Las implementaciones en NumPy, Kotlin (LocalType) y navegador producen los mismos rankings.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido habitual; el modelo float32 ocupa aproximadamente 8 MB (2.025.114 parámetros × 4 bytes) y el archivo int8 con vocabulario ocupa 2,2 MB.
- GPU recomendadas: no requiere GPU; está diseñado para ejecutarse en CPU de teléfono (Pixel 9a y Pixel 10 con ~3 ms por llamada).
- Cabe en cualquier GPU consumer y en cualquier dispositivo móvil Android moderno; también en CPU de escritorio con NumPy.
- Opciones de despliegue: inferencia en Python con NumPy (inference.py del repositorio), integración en Kotlin para Android (LocalType), demo en navegador. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~3 ms por llamada de predicción en Pixel 9a y Pixel 10; no se publican cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chime 2 | 2.025.114 | 63 tokens | Predicción de siguiente palabra y autocompletado | CC BY-SA 4.0 (pesos), Apache-2.0 (código) | Hugging Face, demo en navegador, integrado en LocalType |
| Chime 1.2 | 2.025.114 | 63 tokens | Predicción de siguiente palabra y autocompletado | CC BY-SA 4.0 (pesos) | Hugging Face (tag v1.2 del mismo repositorio) |
| Chime 1.1 (chime-sms-2m) | 2.025.114 | 63 tokens | Predicción de siguiente palabra y autocompletado | CC BY-SA 4.0 (pesos) | Hugging Face (lukeslp/chime-sms-2m) |

No se dispone de datos comparativos con otros modelos de predicción de teclado de terceros en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: no soporta otros idiomas.
- Contexto limitado a 63 tokens; no mantiene estado más allá de la frase en curso.
- No es un modelo conversacional ni de generación de texto libre; usarlo como tal produce resultados fuera de su dominio.
- No corrige ortografía.
- Rendimiento inferior a Chime 1.2 en peticiones de tareas formales (Taskmaster-1): 1,14 puntos por detrás, debido al sesgo hacia texto casual introducido por las frases web seleccionadas.
- El entrenamiento incluye SODA, un dataset de diálogos generados por GPT-3.5, lo que puede introducir patrones sintéticos en las predicciones.
- Riesgo de alucinación no aplicable en el sentido de generación libre, pero las sugerencias pueden ser inapropiadas en contextos formales por el sesgo hacia mensajería.
- Licencia CC BY-SA 4.0 para los pesos: el uso comercial está permitido, pero las obras derivadas deben compartirse bajo la misma licencia (share-alike) y con atribución.
- El código de inferencia está bajo Apache-2.0.
- LocalType aprende las preferencias personales de palabras por separado; los pesos de Chime permanecen fijos en el teléfono.
- Dependencia de NumPy para la inferencia en Python; no se documentan bindings para otros runtimes más allá de Kotlin.

## Enlaces

- Hugging Face: https://huggingface.co/lukeslp/chime
- Repositorio anterior (Chime 1.1): https://huggingface.co/lukeslp/chime-sms-2m
- Demo en navegador: https://dr.eamer.dev/chime/
- Aplicación LocalType: https://dr.eamer.dev/downloads/apps/localtype/
- Paper Gboard (Hard et al., 2018): https://arxiv.org/abs/1811.03604
- Paper de selección de datos (Xie et al., 2023): https://arxiv.org/abs/2302.03169
- NUS SMS Corpus: https://doi.org/10.25540/WVM0-4RNX
- Taskmaster-1: https://github.com/google-research-datasets/Taskmaster
- Taskmaster-3: https://github.com/google-research-datasets/Taskmaster/tree/master/TM-3-2020
- OpenAssistant 2: https://huggingface.co/datasets/OpenAssistant/oasst2
- SODA: https://huggingface.co/datasets/allenai/soda
- Tatoeba: https://tatoeba.org
- C4: https://huggingface.co/datasets/allenai/c4
