# lukeslp/chime-sms-2m

## Resumen

Chime-SMS-2M es un modelo de lenguaje a nivel de palabra desarrollado por Luke Steuber, diseñado especificamente para la prediccion de la siguiente palabra y la autocompletacion de palabras en teclados virtuales de movil. Con 2.025.114 parametros, es un modelo lo suficientemente pequeno como para ejecutarse en un telefono Android en cada pulsacion de tecla, con una version cuantizada en int8 que ocupa solo 2,2 MB.

El modelo emplea una arquitectura de red recurrente CIFG-LSTM (Coupling Input Forget Gate LSTM) de una sola capa con 670 unidades proyectadas a 96 dimensiones y embeddings de entrada y salida compartidos, siguiendo el diseno publicado para el modelo de prediccion de Gboard en 2018. El vocabulario comprende 16.384 tokens (16.054 palabras, 293 emoji, 31 signos de puntuacion y 6 tokens especiales), con un contexto limitado a 63 tokens de la frase en curso.

Su relevancia actual reside en que ofrece una alternativa local, sin conexion y de codigo abierto (CC BY-SA 4.0 para los pesos, Apache-2.0 para el codigo) a los sistemas de prediccion de teclados propietarios. El entrenamiento consumo 161,6 millones de palabras y se completo en 2 horas y 2 minutos en una unica A100, lo que demuestra la viabilidad de entrenar modelos de este tipo con recursos muy modestos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CIFG-LSTM (una capa, 670 unidades proyectadas a 96 dimensiones) |
| Parametros totales | 2.025.114 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 63 tokens (frase en curso) |
| Tipos de cuantizacion | Float32 (safetensors) e int8 (fichero binario personalizado) |
| Idiomas soportados | Ingles |
| Licencia | CC BY-SA 4.0 (pesos), Apache-2.0 (codigo) |
| Formato de pesos | `model.safetensors` (float32), `cifg_int8.bin` (int8 con vocabulario) |

## Arquitectura y entrenamiento

Chime utiliza una arquitectura CIFG-LSTM disenada para ser extremadamente ligera y adecuada para ejecucion en dispositivo. Cuenta con una unica capa LSTM con puertas de entrada y olvido acopladas (CIFG), 670 unidades ocultas proyectadas a 96 dimensiones, y embeddings de entrada y salida compartidos. El vocabulario consta de 16.384 tokens: 16.054 palabras, 293 emoji, 31 signos de puntuacion y 6 tokens especiales. El modelo procesa hasta 63 tokens de la frase que se esta escribiendo para predecir la siguiente palabra o completar una palabra parcialmente escrita.

El entrenamiento se realizo sobre 161,6 millones de palabras procedentes de cuatro conjuntos de datos conversacionales: allenai/soda, OpenAssistant/oasst2, google-research-datasets/taskmaster1 y google-research-datasets/taskmaster3. El proceso completo de entrenamiento tomo 2 horas y 2 minutos en una unica GPU NVIDIA A100. La inferencia requiere unicamente NumPy y funciona completamente sin conexion, lo que facilita su despliegue en telefonos Android a traves de la aplicacion LocalType.

## Capacidades

- Prediccion de la siguiente palabra, especificamente tras un espacio en blanco.
- Autocompletado de palabras parcialmente escritas.
- Clasificacion de candidatos para la barra de sugerencias de un teclado virtual.
- Ejecucion local en dispositivo (on-device) sin necesidad de conexion a internet.
- Inferencia ultrarrapida: latencia p95 en caliente de 3,09 a 3,24 ms en dos modelos de Pixel.
- No soporta tool calling ni function calling.
- No dispone de modo de razonamiento ni capacidades de agente.
- No procesa imagenes ni audio.
- No corrige errores ortograficos.
- No es un modelo de chat ni de generacion de texto libre; su unico proposito es el ranking de candidatos para teclados.

## Casos de uso

- Teclados virtuales en Android: integracion directa en aplicaciones como LocalType, donde el modelo se ejecuta en cada pulsacion de tecla para ofrecer sugerencias de la siguiente palabra y completar palabras a medio escribir, gracias a un tamano de 2,2 MB en int8 y una latencia p95 de 3,09-3,24 ms.
- Prediccion de siguiente palabra sin conexion: aplicaciones de mensajeria que necesitan sugerencias de texto sin conexion a internet, aprovechando que la inferencia solo requiere NumPy y funciona completamente offline.
- Autocompletado de texto en campos de formularios: integracion en campos de entrada de texto de aplicaciones moviles para acelerar la escritura de frases comunes, con un contexto de hasta 63 tokens que cubre la frase en curso.
- Sistemas de accesibilidad para escritura: asistencia a usuarios con dificultades motoras mediante sugerencias que reducen el numero de pulsaciones necesarias, con la ventaja de que el modelo mantiene los pesos fijos y no requiere entrenamiento adicional en el dispositivo.
- Personalizacion ligera de predicciones: combinacion con politicas de la aplicacion (como hace LocalType) que aprenden preferencias personales del usuario de forma separada a los pesos del modelo, mejorando la relevancia de las sugerencias sin alterar la red neuronal.
- Evaluacion comparativa de sistemas de prediccion en teclados: uso como referencia de codigo abierto (CC BY-SA 4.0) para comparar despliegues de prediccion en dispositivo frente a soluciones propietarias, con mediciones reproducibles de latencia y precision.
- Investigacion sobre modelos de lenguaje extremadamente pequenos: estudio de arquitecturas recurrentes compactas para prediccion a nivel de palabra, con un presupuesto de entrenamiento de 2 horas en una A100 y 2,03 millones de parametros.

## Benchmarks y rendimiento

El autor presenta resultados de una comparativa de edicion en teclado entre LocalType 0.5.14 (con Chime activo) y Gboard 18.4.1.985164140-beta-arm64-v8a, realizada el 11 de octubre de 2026 en dos Pixel 9a y Pixel 10 con API 37. Se escribieron 100 frases inventadas en un editor de pruebas con toques programados cada 60 ms, con dos erratas plantadas y dos palabras comunes limpias por frase (200 erratas plantadas en total). La puntuacion mide el texto que termino en el editor, con un bootstrap emparejado por frase.

| Condicion (200 erratas plantadas) | LocalType corregidas / erroneas | Gboard corregidas / erroneas | Diferencia, 95% |
| --- | --- | --- | --- |
| Dispersion de toque de 14 px, nativo | 134 / 15 | 103 / 10 | +0,155 [+0,10, +0,215] |
| Dispersion de toque de 23,5 px, nativo | 127 / 15 | 106 / 21 | +0,105 [+0,045, +0,165] |
| Dispersion de toque de 33 px, nativo | 110 / 26 | 100 / 38 | +0,05 [−0,01, +0,11] |
| Dispersion de toque de 23,5 px, web | 125 / 15 | 106 / 21 | +0,095 [+0,035, +0,155] |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, dado que el modelo no esta orientado a esas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 10 MB en int8 (fichero de 2,2 MB) y aproximadamente 8-16 MB en float32, dado que solo tiene 2,03 millones de parametros.
- GPU recomendadas: no necesita GPU; funciona en CPU de telefono movil. El entrenamiento se realizo en una unica NVIDIA A100 en 2 horas y 2 minutos.
- Cabe en cualquier GPU de consumo (e incluso en CPUs moviles), dado que el modelo en int8 ocupa 2,2 MB.
- Opciones de despliegue: inferencia directa con NumPy (`inference.py`), integracion en aplicaciones Android (como LocalType), y lectura del fichero `cifg_int8.bin` mediante `read_bin` en `inference.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: p95 en caliente de 3,09 a 3,24 ms en dos modelos de Pixel. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Chime-SMS-2M (2026) | 2,03 M | 63 tokens | CC BY-SA 4.0 (pesos) | Hugging Face, demo web |
| Modelo de Gboard de Hard et al. (2018) | 1,4 M | No disponible | Propietaria | Publicacion academica |
| Modelos de siguiente palabra de Xu et al. (2023) | 2,4-4,4 M | No disponible | Propietaria | Publicacion academica |
| Chime 2 (noviembre 2026) | No disponible | No disponible | No disponible | Hugging Face (lukeslp/chime, tag v2.0) |

Las arquitecturas publicadas de Gboard (Hard et al., 2018, con 1,4 M de parametros y fichero cuantizado de 1,4 MB) y de Xu et al. (2023, con 2,4-4,4 M de parametros) corresponden a generaciones publicadas que no identifican necesariamente los modelos de Gboard instalados actualmente. Chime-SMS-2M es la unica de estas alternativas con pesos abiertos y disponibles en Hugging Face.

## Limitaciones y advertencias

- Idioma: el modelo solo soporta ingles; no esta entrenado para castellano ni otros idiomas.
- Contexto limitado: solo procesa hasta 63 tokens de la frase en curso, por lo que no mantiene contexto de conversaciones largas.
- No corrige ortografia: el modelo esta disenado para predecir siguiente palabra y completar palabras, no para correccion ortografica.
- No es un modelo de chat ni de generacion de texto libre: su uso fuera del ranking de candidatos para teclados no es el previsto.
- Riesgo de alucinacion: aunque limitado por la tarea (ranking de candidatos), el modelo puede sugerir palabras gramaticalmente plausibles pero semanticamente incorrectas.
- Sesgos: el modelo fue entrenado con conjuntos de datos conversacionales (soda, oasst2, taskmaster1 y taskmaster3) que pueden contener sesgos de los datos originales.
- Licencia: CC BY-SA 4.0 para los pesos implica obligacion de compartir igual (share-alike) si se redistribuyen los pesos; Apache-2.0 para el codigo.
- Version obsoleta: el autor indica que Chime 2 (noviembre de 2026, tag v2.0) es el reentrenamiento mas reciente y se incluye en LocalType desde la 0.5.58; esta ficha describe Chime 1.1 (octubre de 2026), que LocalType incluyo entre las versiones 0.5.3 y 0.5.55.
- Comparativa retirada: versiones anteriores de la model card citaban 133 correcciones frente a 2 en un campo nativo, pero esa cifra fue retirada porque Gboard cambia de comportamiento cuando todos los toques caen en el centro exacto de la tecla.
- En dispersion de 33 px, la diferencia frente a Gboard no se separa de cero (intervalo de confianza [−0,01, +0,11]), lo que indica que la ventaja se diluye cuando los toques se alejan de la tecla.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lukeslp/chime-sms-2m
- Version mas reciente (Chime 2): https://huggingface.co/lukeslp/chime (tag v2.0)
- Demo en navegador: https://dr.eamer.dev/chime/
- Mediciones y fichas compartibles: https://dr.eamer.dev/chime/writeup.html
- Aplicacion LocalType: https://dr.eamer.dev/downloads/apps/localtype/
- Paper de arquitectura de Gboard (Hard et al., 2018): https://arxiv.org/abs/1811.03604
- Paper de modelos de siguiente palabra (Xu et al., 2023): https://arxiv.org/abs/2305.18465
