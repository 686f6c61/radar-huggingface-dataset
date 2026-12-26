# Alice-Sabrina-Ivy/syrinx-pitch-net

## Resumen

Syrinx pitch net (candidate 5) es una red neuronal pequeña de estimación de tono fundamental (F0) desarrollada por Alice-Sabrina-Ivy para Syrinx, una aplicación web de entrenamiento vocal que se ejecuta íntegramente en el navegador del usuario. El modelo recibe audio a 16 kHz y produce, cada 25 ms, dos valores de tono (con su nivel de certeza) correspondientes al sonido situado 90 ms y 77,5 ms antes del instante más reciente, lo que permite dibujar una línea de tono en tiempo real sin enviar audio a ningún servidor.

Con 1.572.087 pesos almacenados en un formato propio denominado SYXNET01 (cabecera JSON más pesos mayoritariamente de 8 bits, 2.505.452 bytes en total), el modelo está diseñado para consumir entre 11 y 25 ms de tiempo de CPU por segundo de audio en un ordenador de sobremesa, con soporte para Chrome, Firefox y Node. Su rango de salida declarado por el lector abarca de 30 a 700 Hz, aunque las etiquetas de entrenamiento cubrieron de 40 a 600 Hz.

Es relevante porque ejemplifica la inferencia vocal en el dispositivo con un modelo de menos de 2 MB y licencia MIT, orientado a la práctica vocal (voz grave, aguda y voz creaky). No obstante, el propio autor advierte de que no ha sido validado en hablantes fuera de los conjuntos de desarrollo y de que incumple dos de los 41 límites de su estudio contra daño, usándose como excepción documentada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal pequeña; arquitectura interna no disponible (formato propio SYXNET01 con cabecera JSON de forma, entrada y decodificador) |
| Parametros totales | 1.572.087 pesos |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de análisis de 25 ms por paso, salida con retardo de 90 ms y 77,5 ms |
| Tipos de cuantizacion | Pesos mayoritariamente de 8 bits en el formato SYXNET01 (no admite cuantizaciones estándar como GGUF o GPTQ) |
| Idiomas soportados | No disponibles (entrenado con habla en inglés: Common Voice 22 English, LibriSpeech, Samrómur) |
| Licencia | MIT para los pesos; los datos de entrenamiento conservan sus propias licencias |
| Formato de pesos | SYXNET01 (`pitch-c5.bin`, 2.505.452 bytes, sha256 `7f58a49a3c5d318236360d0aab2539ee3a9d2c613b454343251ecfdd7c8a116b`); no es un fichero ONNX |

## Arquitectura y entrenamiento

El modelo es una red neuronal pequeña cuya topología interna no se detalla en la información disponible; únicamente se especifica que el fichero contiene una cabecera JSON con la forma, la entrada y el decodificador, seguida de los pesos en 8 bits. La entrada es audio a 16 kHz con un paso de 25 ms y características extraídas por el lector propio de Syrinx (`src/net-kernel/`, `src/pitch-net/`), y la salida son dos valores de tono por paso con su certeza, o ninguno cuando no se detecta voz.

El entrenamiento utilizó 134 horas de habla de 4.760 lectores: Common Voice (2.702), LibriSpeech (1.125) y Samrómur Milljón (933), reservando 199 lectores aparte. Las etiquetas provienen del acuerdo de tres métodos: autocorrelación y correlación cruzada de Praat, más un método propio. Se simularon voz creaky, voz duplicada y notas sostenidas con pulsos conocidos, además de salas, micrófonos, supresión de ruido y otras voces; el ruido real y la música provienen de MUSAN. El entrenamiento se realizó en 24.000 pasos sobre la red base y 12.000 pasos adicionales con la voz duplicada de forma uniforme; el procedimiento completo no es reproducible solo con el repositorio, según indica `scripts/pitch/net/README.md`.

## Capacidades

- Estimación de tono fundamental (F0) en tiempo real sobre audio de 16 kHz, con una salida cada 25 ms.
- Salida con doble valor (90 ms y 77,5 ms de retardo) y nivel de certeza por paso, con ausencia de salida cuando no se detecta voz.
- Rango de lectura de 30 a 700 Hz (etiquetas de entrenamiento de 40 a 600 Hz); por encima de 400 Hz el resultado depende de un ajuste posterior del lector validado con dos pruebas.
- Ejecución local en navegador mediante WebAssembly, sin envío de audio al servidor.
- Diseño específico para voz hablada y cantada, incluida voz creaky y notas sostenidas.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües.
- No incluye detector de voz propio: Syrinx usa un detector separado contra tonos sostenidos y ruido.

## Casos de uso

- Entrenamiento vocal en navegador: la aplicación dibuja la línea de tono en tiempo real con una latencia efectiva de 77,5 a 90 ms y un coste de 11 a 25 ms de CPU por segundo de audio, lo que permite practicar voz grave o aguda sin infraestructura de servidor.
- Retroalimentación sobre voz creaky: el modelo está entrenado explícitamente con voz creaky simulada y real etiquetada por laringógrafo (CMU ARCTIC y OpenNeuro ds005403), aunque su precisión en creak lento e irregular es baja (39 % en mujeres y 48 % en hombres dentro del 6 %).
- Aplicaciones de privacidad estricta: al ejecutarse en WebAssembly y no requerir envío de audio, encaja en escenarios donde no se puede sacar el habla del dispositivo (educación, sanidad no diagnóstica, kioscos).
- Herramientas de análisis prosódico offline en Node: el autor indica que funciona en Node, por lo que puede integrarse en scripts de procesado por lotes de grabaciones de voz para extraer contornos de F0.
- Monitorización de ejercicios de canto o logopedia (no diagnóstica): el modelo puede mostrar la línea de tono de notas sostenidas, aunque el autor advierte de que las notas sintéticas muy uniformes y largas pueden desaparecer.
- Investigación sobre estimación de F0 en dispositivos: sirve como referencia reproducible de un modelo de 1,57 M de pesos cuantizado a 8 bits para comparar precisión frente a métodos basados en Praat.
- Detección de voz en pipelines embebidos: combinado con un detector de voz externo (como hace Syrinx), puede actuar como extractor ligero de F0 en sistemas de bajo consumo, si bien no se ha medido en teléfonos.

## Benchmarks y rendimiento

Los datos publicados corresponden a conjuntos de desarrollo y no a benchmarks estándar (MMLU, HumanEval, GSM8K, etc.):

| Prueba | Resultado | Límite del estudio |
|---|---|---|
| Habla ordinaria de hombres, frames incorrectos | 1,00 % | 0,86 % (no cumple) |
| Grabaciones de mujeres, acierto | 97,32 % | 97,41 % (no cumple) |
| Voz duplicada real mostrada a la mitad de su tasa (mujeres / hombres) | 13,3 % / 8,5 % de frames | Red previa: 31,5 % / 29 % |
| Precisión dentro del 6 % en habla ordinaria (mujeres / hombres) | 98 % / 98 % | No disponible |
| Precisión dentro del 6 % en voz duplicada real (mujeres / hombres) | 74 % / 71 % | No disponible |
| Precisión dentro del 6 % en creak lento e irregular (mujeres / hombres) | 39 % / 48 % | No disponible |
| Precisión dentro del 6 % con micrófonos malos (mujeres / hombres) | 94 % / 83 % | No disponible |

El modelo incumple 17 de los 48 límites para el fallo contra el que fue entrenado (voz duplicada mostrada a la mitad de su tasa) y 2 de los 41 límites contra daño. No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: el fichero de pesos ocupa 2.505.452 bytes (aproximadamente 2,5 MB), por lo que cabe en memoria principal o en cualquier GPU consumer sin requisitos apreciables.
- GPU recomendadas: no requiere GPU; el autor reporta 11 a 25 ms de CPU por segundo de audio en ordenadores de sobremesa (Chrome, Firefox y Node).
- Cabe en cualquier GPU consumer y en CPU; no hay mediciones en teléfonos.
- Opciones de despliegue: únicamente el lector propio de Syrinx (`src/net-kernel/`, `src/pitch-net/`) y WebAssembly en navegador o Node. No hay soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje ni un fichero ONNX/GGUF.
- Latencia y throughput: 11 a 25 ms de tiempo de procesador por segundo de audio según la carga; salida con retardo de 77,5 y 90 ms.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Syrinx pitch net (candidate 5) | Estimación de F0 en dispositivo | 1,57 M pesos, 2,5 MB | Paso de 25 ms, retardo de 90 ms | MIT (pesos) | Hugging Face, solo con lector propio |
| CREPE | Estimación de F0 con red convolucional | 20 M a 80 M parámetros según variante | Ventanas de 1024 muestras | MIT | Disponible como librería estándar |
| pYIN (implementación en Praat) | Algoritmo clásico de estimación de F0 | No aplica | Basado en marcos | GPL/MIT según implementación | Ampliamente disponible |
| No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La información proporcionada no incluye comparativas con otros modelos; las filas de CREPE y pYIN son referencias externas no incluidas en las fuentes del autor y deben verificarse.

## Limitaciones y advertencias

- No ha sido confirmado en hablantes que no formen parte de los conjuntos de desarrollo; el propio estudio lo excluía por incumplir 2 de los 41 límites contra daño y se usa como excepción documentada.
- Voz creaky real a menudo incorrecta: en creak lento e irregular falla en más de la mitad de los frames y puede dar una octava por debajo (precisión del 6 % en 39 % de mujeres y 48 % de hombres).
- En voz duplicada (segundo pulso más débil) la línea puede caer momentáneamente a la mitad.
- Dibuja tonos sostenidos (zumbido, ventiladores, motores, cierta música); requiere un detector de voz separado, como el que usa Syrinx.
- Sigue cualquier voz, no solo la del usuario.
- Las notas sintéticas largas y muy uniformes pueden desaparecer de la salida.
- Por encima de 400 Hz el resultado proviene de un ajuste posterior del lector; risas, silbidos, animales y alarmas de otras personas pueden tomar ese valor.
- Entrenado solo con adultos; no se ha probado en niños ni en hablantes trans o no binarios como grupo, porque no se pudieron usar grabaciones de ese tipo.
- Los pesos son MIT, pero los datos de entrenamiento conservan sus licencias (CC BY 4.0, CC0, aviso de CMU ARCTIC); `CREDITS.txt` atribuye las 227 grabaciones CC BY de MUSAN.
- El fichero solo es utilizable con el lector propio de Syrinx; no es un ONNX y no funciona en pipelines estándar de inferencia.
- El entrenamiento no es reproducible solo con el repositorio; `scripts/pitch/net/README.md` documenta lo que falta.
- No apto para diagnóstico, identificación de personas ni transcripción de melodías, según el propio autor.

## Enlaces

- Hugging Face: https://huggingface.co/Alice-Sabrina-Ivy/syrinx-pitch-net
- Repositorio Syrinx: https://github.com/Alice-Sabrina-Ivy/Syrinx
- LibriSpeech: https://www.openslr.org/12
- Common Voice 22 (copia fsicoli/common_voice_22_0): https://huggingface.co/datasets/fsicoli/common_voice_22_0
- Samrómur Milljón: https://huggingface.co/datasets/language-and-voice-lab/samromur_milljon
- CMU ARCTIC: http://festvox.org/cmu_arctic/
- OpenNeuro ds005403 v1.0.1: doi:10.18112/openneuro.ds005403.v1.0.1
- MUSAN: https://www.openslr.org/17/
