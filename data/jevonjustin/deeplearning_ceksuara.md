# jevonjustin/DeepLearning_CekSuara

## Resumen

Cek Suara es un modelo de deteccion de audio sintetico (anti-spoofing) basado en la arquitectura AASIST B0, desarrollado por jevonjustin como proyecto final de la asignatura Deep Learning COMP6826001. Su tarea es clasificar fragmentos de audio como *bona fide* (voz real) o *spoof* (voz generada por IA o convertida), con el objetivo practico de servir como herramienta de alerta frente a fraudes por notas de voz en WhatsApp dirigidos a personas mayores.

El modelo se entrena sobre un subconjunto equilibrado del corpus ASVspoof 5 Track 1 (37.594 muestras de entrenamiento, 10.000 de desarrollo y 20.000 de evaluacion), con audio de 16 kHz mono y ventanas fijas de 64.600 muestras (aproximadamente 4,04 segundos). La salida es un logit de la clase *bona fide* que se umbraliza en tres niveles (seguro, dudoso, sospechoso) calibrados exclusivamente sobre el split de desarrollo.

Es relevante como ejemplo de aplicacion de deteccion de deepfakes de voz en un contexto real (mensajeria movil), aunque sus metricas en evaluacion (EER del 24,56 %, minDCF de 0,5805) y sus limitaciones documentadas lo sitúan como una herramienta de apoyo, no como un verificador forense.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | AASIST B0 (integrated spectro-temporal graph attention network) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 64.600 muestras (~4,04 s) a 16 kHz mono |
| Tipos de cuantizacion | no disponible (checkpoint en fp32/fp16; la app usa fp32 en CPU) |
| Idiomas soportados | ingles (entrenamiento y evaluacion); rendimiento en indonesio no medido |
| Licencia | MIT |
| Formato de pesos | PyTorch `state_dict` (`best.pth`, sha256 `4ea52cc6df78d37dd8da99e4db33524c1f8af50c56fb894294340c2b19c53766`) |

## Arquitectura y entrenamiento

El modelo emplea AASIST B0, tomado del baseline oficial del repositorio `asvspoof-challenge/asvspoof5` (commit `fe23d30`). La configuracion incluye `first_conv` de 128 canales, filtros `[70, [1, 32], [32, 32], [32, 64], [64, 64]]`, dimensiones GAT `[64, 32]`, ratios de pooling `[0.5, 0.7, 0.5, 0.5]` y temperaturas `[2.0, 2.0, 100.0, 100.0]`. AASIST combina capas convolucionales con graph attention networks sobre representaciones espectro-temporales para discriminar artefactos de sintesis y conversion de voz.

El entrenamiento usa Adam con learning rate de 1e-4 y cosine annealing hasta 5e-6, weight decay de 1e-4 y entropia cruzada sin ponderacion de clases. Se entreno con batch 24, maximo 20 epocas, semilla 42 y AMP fp16 sobre una Tesla T4. Los fragmentos de entrenamiento son recortes aleatorios de 64.600 muestras; en desarrollo y evaluacion se usan los primeros 64.600 muestras. No se aplico aumento de datos (`Freq_aug=False`). El checkpoint final corresponde a la epoca 13, seleccionada por el minDCF mas bajo en desarrollo. El split de entrenamiento se construyo con un subconjunto equilibrado (semilla 42) donde el numero de muestras *bona fide* y *spoof* es identico y los ataques *spoof* se reparten uniformemente por tipo.

## Capacidades

- Clasificacion binaria de audio: distingue voz real (*bona fide*) de voz sintetica o convertida (*spoof*).
- Salida continua: devuelve el logit de la clase *bona fide* (`output[:, 1]`), que se interpreta como puntuacion de "realidad" (mayor = mas parecido a voz real).
- Umbralizacion en tres niveles: sospechoso (puntuacion < 3,1718), dudoso (3,1718 <= puntuacion <= 4,3671875) y seguro (puntuacion > 4,3671875), con umbrales derivados solo del split de desarrollo.
- Procesamiento de audio de 16 kHz mono con repeticion (repeat-padding) para clips mas cortos de 64.600 muestras.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es exclusivamente un clasificador de audio.
- Capacidad multilingue no demostrada: entrenado y evaluado en ingles; el autor declara que el rendimiento en indonesio no se ha medido cuantitativamente.

## Casos de uso

- Alerta de fraude en notas de voz de mensajeria: el modelo puede analizar los primeros ~4 segundos de una nota de voz de WhatsApp y devolver un nivel de alerta (seguro, dudoso, sospechoso) para avisar a usuarios vulnerables de posibles suplantaciones o mensajes generados por IA.
- Filtro previo en plataformas de atencion al cliente: como primera capa de triaje, marcaria llamadas o grabaciones sospechosas para revision humana, aprovechando su baja latencia y su ejecucion en CPU con fp32.
- Investigacion academica en anti-spoofing: sirve como baseline reproducible (semilla fija, configuracion AASIST oficial, splits documentados) para comparar experimentos sobre ASVspoof 5 Track 1.
- Educacion y divulgacion sobre deepfakes de voz: el repositorio incluye una aplicacion y un script de descarga (`download_model.py`) que permiten demostrar en talleres como se detecta audio sintetico con un modelo de codigo abierto.
- Monitorizacion de contenidos en redes sociales: integrado en un pipeline de moderacion, puede priorizar clips de audio para revision humana cuando la puntuacion cae en el nivel sospechoso.
- Evaluacion de sistemas TTS en desarrollo: un equipo que construye un sintetizador puede usar el modelo como detector adversarial interno para comprobar si sus salidas resultan evidentemente sinteticas (el autor reporta que 8 de 20 muestras TTS de edge-tts fueron marcadas como sospechosas y 7 como dudosas).
- Analisis forense de apoyo: como herramienta complementaria en una investigacion, aporta una senal cuantitativa adicional, siempre acompanada de la advertencia de que no constituye prueba de autenticidad.

## Benchmarks y rendimiento

Resultados del run B0 reportados por el autor (calculados sobre subconjuntos, por lo que no son comparables directamente con las tablas oficiales de ASVspoof 5):

| Split | minDCF | EER (%) | CLLR | actDCF |
|---|---:|---:|---:|---:|
| dev | 0,3305 | 17,30 | 2,0553 | 0,9382 |
| eval | 0,5805 | 24,56 | 2,2846 | 0,9485 |

Distribucion por niveles (eval solo como informe, no para fijar umbrales):

| Split | Nivel | % de bona fide | % de spoof |
|---|---|---:|---:|
| dev | seguro | 82,70 % | 17,26 % |
| dev | dudoso | 12,30 % | 6,52 % |
| dev | sospechoso | 5,00 % | 76,22 % |
| eval | seguro | 73,06 % | 22,79 % |
| eval | dudoso | 17,77 % | 18,05 % |
| eval | sospechoso | 9,17 % | 59,16 % |

Prueba cualitativa en condiciones reales (sin EER/minDCF, no representativa):

| Grupo | n | seguro | dudoso | sospechoso |
|---|---:|---:|---:|---:|
| Voz propia, grabacion con portatil | 10 | 10 | 0 | 0 |
| Voz propia, nota de voz de WhatsApp | 10 | 9 | 1 | 0 |
| TTS indonesio (edge-tts) | 20 | 5 | 7 | 8 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint es un `state_dict` de AASIST B0 y el autor ejecuta la aplicacion en CPU con fp32, lo que indica que el modelo cabe holgadamente en memoria de sistema.
- GPU recomendadas: el entrenamiento se realizo en una Tesla T4 con AMP fp16; para inferencia no se especifican requisitos.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU consumer moderna (RTX 3060 o superior), aunque no hay datos publicados de consumo.
- Opciones de despliegue: la aplicacion oficial (`app/app.py`) usa PyTorch en CPU; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de audio de este tipo).
- Latencia y throughput: no disponibles. El autor advierte que la diferencia entre fp32 en CPU y AMP fp16 en GPU puede desplazar la puntuacion en torno a ±0,08, lo que puede cambiar la decision en casos cercanos al umbral.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Cek Suara (AASIST B0) | AASIST B0 | no disponible | 64.600 muestras (~4,04 s) a 16 kHz | EER eval 24,56 %; minDCF eval 0,5805 | MIT | Hugging Face + GitHub |
| AASIST baseline oficial (ASVspoof 5) | AASIST | no disponible | misma configuracion base | referencia oficial del challenge (no disponible en la informacion) | MIT (codigo NAVER Corp.) | Repositorio `asvspoof-challenge/asvspoof5` |
| Otros sistemas ASVspoof 5 Track 1 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos cuantitativos de modelos comparables en la informacion proporcionada; la comparativa se limita al baseline oficial del que deriva la arquitectura.

## Limitaciones y advertencias

- El autor declara explicitamente que es una herramienta de alerta, no un determinante: no debe usarse como prueba de que una voz es real o falsa.
- Datos de entrenamiento y evaluacion en ingles; el rendimiento en indonesio (idioma objetivo de la aplicacion) no se ha medido cuantitativamente.
- Las puntuaciones no son probabilidades y el modelo no esta calibrado (actDCF en eval de 0,9485).
- En evaluacion, el 26,9 % de las voces reales (aproximadamente 1 de cada 4) no supera el umbral y se marca como dudosa o sospechosa.
- Las voces generadas por IA pueden superar el filtro: en la prueba cualitativa, 5 de 20 archivos TTS no fueron detectados.
- Entrenado sin aumento de datos por codec; la compresion y el remuestreo pueden desplazar la puntuacion. El codec MLow no se ha probado.
- La aplicacion usa fp32 en CPU mientras que las metricas se calcularon con AMP fp16 en GPU; el desplazamiento de ±0,08 puede alterar decisiones cercanas al umbral.
- Los niveles se determinan solo a partir de los primeros ~4 segundos de audio.
- La prueba cualitativa en condiciones reales usa un unico hablante real y dos voces TTS de un mismo sistema, sin EER/minDCF, por lo que no representa el rendimiento general.
- Sesgos conocidos: no documentados por el autor; el subconjunto equilibrado por tipo de ataque puede no reflejar la distribucion real de fraudes.
- Restricciones de licencia: los pesos y el codigo son MIT, pero el dataset ASVspoof 5 tiene sus propias licencias (ODC-By para la base de datos y CC BY 4.0 para los datos bona fide); no se publica audio del dataset.
- Riesgo de alucinacion no aplica (es un clasificador), pero si existe riesgo de falsos positivos y falsos negativos con impacto directo en la experiencia del usuario.

## Enlaces

- Hugging Face: https://huggingface.co/jevonjustin/DeepLearning_CekSuara
- Repositorio GitHub: https://github.com/jevonjustin/DeepLearning_CekSuara
- Dataset en Hugging Face: https://huggingface.co/datasets/jungjee/asvspoof5
- Paper ASVspoof 5: https://arxiv.org/abs/2502.08857
- DOI del dataset ASVspoof 5: https://doi.org/10.5281/zenodo.14498691
- Repositorio oficial ASVspoof 5: https://github.com/asvspoof-challenge/asvspoof5
- Paper AASIST (ICASSP 2022): no disponible como enlace directo en la informacion proporcionada
