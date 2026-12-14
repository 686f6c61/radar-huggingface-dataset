# jevonjustin/cek-suara-aasist-b0

## Resumen

Cek Suara AASIST B0 es un clasificador de audio para deteccion de voz sintetica (anti-spoofing), desarrollado por jevonjustin como proyecto final de la asignatura de Deep Learning COMP6826001. El modelo distingue entre audio *bona fide* (voz real) y *spoof* (voz sintetica o generada por conversion de voz), y esta pensado como herramienta de alerta para ayudar a personas mayores a detectar posibles fraudes por notas de voz en WhatsApp.

Tecnicamente se trata de una implementacion de la arquitectura AASIST (Audio Anti-Spoofing using Integrated Spectro-Temporal Graph Attention Networks), publicada originalmente en ICASSP 2022, entrenada sobre un subconjunto equilibrado del corpus ASVspoof 5 Track 1. El checkpoint liberado corresponde a la epoca 13 de entrenamiento, seleccionado por el minimo DCF sobre el split de desarrollo.

El modelo es relevante como ejemplo de aplicacion practica de anti-spoofing en un contexto de consumo, aunque sus propios resultados (EER de 17,30 % en dev y 24,56 % en eval) y las advertencias del autor lo sitúan como una herramienta de alerta, no como un verificador forense. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano del repo es de 0,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | AASIST (graph attention sobre espectrogramas, backbone convolucional + GAT) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64.600 muestras de audio a 16 kHz (~4,04 s); audio mas corto se rellena por repeticion |
| Tipos de cuantizacion | no disponible (checkpoint `best.pth` en fp32; inferencia de la app en fp32 sobre CPU) |
| Idiomas soportados | en (entrenamiento y evaluacion en ingles; indonesio no medido) |
| Licencia | MIT |
| Formato de pesos | PyTorch `state_dict` (`best.pth`), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo sigue la configuracion AASIST del baseline oficial del repositorio `asvspoof-challenge/asvspoof5` (commit `fe23d30`), con `first_conv` de 128 canales, filtros `[70, [1, 32], [32, 32], [32, 64], [64, 64]]`, dimensiones GAT `[64, 32]`, ratios de pooling `[0.5, 0.7, 0.5, 0.5]` y temperaturas `[2.0, 2.0, 100.0, 100.0]`. La entrada es audio mono a 16 kHz y la salida es un logit de clase bona fide (`output[:, 1]`).

El entrenamiento empleo el subconjunto equilibrado de ASVspoof 5 Track 1 con semilla 42: 37.594 muestras de entrenamiento (18.797 bona fide y 18.797 spoof, repartidas uniformemente por tipo de ataque), 10.000 de desarrollo y 20.000 de evaluacion. Se uso Adam con learning rate 1e-4, cosine annealing hasta 5e-6, weight decay 1e-4, cross-entropy sin ponderacion de clases, batch 24, maximo 20 epocas, semilla 42 y AMP fp16 sobre una Tesla T4. Los recortes de entrenamiento fueron de 64.600 muestras aleatorias; en dev y eval se usaron las primeras 64.600 muestras. No se aplico aumento de datos (`Freq_aug=False`). El checkpoint se selecciono por el minimo DCF en dev (epoca 13).

## Capacidades

- Clasificacion binaria de audio: distingue entre voz real (*bona fide*) y voz sintetica o convertida (*spoof*).
- Deteccion de deepfakes de voz y ataques de suplantacion en notas de voz.
- Salida de una puntuacion continua (logit de la clase bona fide) que permite umbralizar en tres niveles: curioso, dudoso y seguro.
- Umbral de decision calibrado sobre dev-EER (4,3671875) y umbral adicional del percentil 5 de bona fide en dev (3,1718).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales mas alla del audio.
- No es un modelo generativo: no transcribe ni sintetiza voz, solo clasifica.
- Capacidad multilingue: no medida; el autor advierte que el rendimiento en indonesio no esta cuantificado.

## Casos de uso

- Alerta antirrobo en notas de voz de mensajeria: el modelo puntua cada nota de voz entrante y muestra un nivel (seguro, dudoso, curioso) al usuario, util para personas mayores ante intentos de fraude por suplantacion de familiares.
- Filtro previo en plataformas de mensajeria: integrado como paso de triaje antes de la revision humana, descarta o marca audios sospechosos con una puntuacion continua que permite ajustar el umbral segun la tolerancia a falsos positivos.
- Verificacion de autenticidad en call centers: analisis de grabaciones de clientes para detectar locuciones generadas por TTS o conversion de voz antes de tomar decisiones sensibles.
- Investigacion academica en anti-spoofing: el checkpoint y el codigo sirven como baseline reproducible sobre ASVspoof 5 con un pipeline completo (descarga, entrenamiento, evaluacion).
- Educacion y divulgacion: la app de demostracion permite mostrar a usuarios no tecnicos como funciona la deteccion de deepfakes de voz y cuales son sus limites.
- Prototipado de sistemas de moderacion de audio: el modelo puede integrarse en un pipeline que combine la puntuacion con otras senales (metadatos, transcripcion, analisis de prosodia) para reducir falsos positivos.
- Pruebas de robustez frente a codecs: util para estudiar como la compresion y el remuestreo desplazan las puntuaciones, aunque el modelo no fue entrenado con aumento de codec.

## Benchmarks y rendimiento

Resultados del run B0 sobre el subconjunto equilibrado (no comparables directamente con la tabla oficial de ASVspoof 5, segun el autor):

| Split | minDCF | EER (%) | CLLR | actDCF |
|---|---:|---:|---:|---:|
| dev | 0,3305 | 17,30 | 2,0553 | 0,9382 |
| eval | 0,5805 | 24,56 | 2,2846 | 0,9485 |

Prueba cualitativa en mundo real (sin EER ni minDCF, un solo hablante real y dos voces TTS):

| Grupo | n | seguro | dudoso | curioso |
|---|---:|---:|---:|---:|
| Voz propia, grabacion de portatil | 10 | 10 | 0 | 0 |
| Voz propia, nota de voz de WhatsApp | 10 | 9 | 1 | 0 |
| TTS indonesio (edge-tts) | 20 | 5 | 7 | 8 |

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo es pequeno (repo de 0,0 GB) y la app de referencia ejecuta en CPU con fp32, por lo que no requiere GPU para inferencia.
- GPU recomendadas: el entrenamiento se realizo en una Tesla T4 con AMP fp16; para inferencia basta CPU o cualquier GPU consumer.
- Cabe en GPU consumer: si, sin datos concretos de VRAM publicados; el checkpoint es un `state_dict` de AASIST y el tamano del repo es de 0,0 GB.
- Opciones de despliegue: el codigo de referencia usa Python + PyTorch (`app/app.py`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un clasificador de audio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cek Suara AASIST B0 | no disponible | 64.600 muestras (~4,04 s) | EER eval 24,56 % (subconjunto equilibrado) | MIT | Hugging Face + GitHub |
| AASIST baseline oficial (ASVspoof 5) | no disponible | configuracion oficial | no disponible en esta ficha | MIT (codigo NAVER Corp.) | Repositorio `asvspoof-challenge/asvspoof5` |
| Otros sistemas ASVspoof 5 Track 1 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- Los datos de entrenamiento y evaluacion son en ingles; el rendimiento en indonesio no se ha medido cuantitativamente.
- La puntuacion no es una probabilidad: el modelo no esta calibrado (actDCF eval 0,9485).
- En eval, el 26,9 % de las voces reales (aproximadamente 1 de cada 4) no supera el umbral y se marca como dudosa o curiosa.
- Voces generadas por IA pueden superar el filtro; en la prueba cualitativa, 5 de 20 archivos TTS no fueron detectados.
- Entrenado sin aumento de codec: la compresion y el remuestreo pueden desplazar las puntuaciones; el codec MLow no se ha probado.
- La app usa fp32 en CPU mientras que las metricas se calcularon con AMP fp16 en GPU; la diferencia de puntuacion puede ser de ±0,08, alterando decisiones cercanas al umbral.
- Los niveles se determinan solo a partir de los primeros ~4 segundos de audio.
- El propio autor advierte que es una herramienta de alerta, no un determinante: no debe usarse como prueba de que una voz es real o falsa.
- La licencia del modelo es MIT, pero el dataset ASVspoof 5 tiene sus propias licencias (ODC-By y CC BY 4.0 para bona fide); no se publica audio del dataset.
- El repositorio no tiene descargas ni likes, y el proyecto es un trabajo academico sin validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jevonjustin/cek-suara-aasist-b0
- Repositorio de codigo: https://github.com/jevonjustin/DeepLearning_CekSuara
- Dataset ASVspoof 5 en Hugging Face: https://huggingface.co/datasets/jungjee/asvspoof5
- Paper ASVspoof 5: https://arxiv.org/abs/2502.08857
- DOI del dataset ASVspoof 5: https://doi.org/10.5281/zenodo.14498691
- Repositorio oficial del baseline ASVspoof 5: `asvspoof-challenge/asvspoof5` (commit `fe23d30`)
