# inek3/inek3-ecg-glimmer-lora

## Resumen

Glimmer-ECG es un adaptador LoRA de rango 64 sobre el modelo multimodal Muse Glimmer 30B, desarrollado por el equipo inek[3] para la competicion White Circle Halo (track ft-meta). Su proposito es interpretar imagenes de electrocardiograma (ECG) de 12 derivaciones: para cada imagen, el modelo reporta cuatro mediciones, responde si/no a cuatro ritmos y a cinco grupos diagnosticos, y presenta en un cuadro los grupos diagnosticos marcados como afirmativos.

El adaptador se entrena con 26.491 filas que combinan 19.020 imagenes de ECG renderizadas a partir de PTB-XL (folds 1 a 8), 571 ejemplos de abstencion y 6.900 prompts generales de replay con las respuestas del modelo base. El encoder de imagen permanece congelado y solo se ajustan las capas de lenguaje mediante LoRA. Sobre 1.000 imagenes limpias de PTB-XL fold 10 (874 pacientes), el adaptador eleva la puntuacion S (media de balanced accuracy de diagnostico y ritmo) de 0,549 a 0,865, con una mejora de +31,7 puntos respecto al modelo base.

Es relevante porque demuestra que un adaptador ligero (0,8 GB de repositorio) puede llevar a un modelo generalista de 30B a un rendimiento comparable a modelos frontera en una tarea medica especializada, aunque con limitaciones importantes de robustez ante imagenes degradadas y una regresion de seguridad documentada en prompts conversacionales sobre sintomas. El autor lo declara explicitamente como investigacion y no como dispositivo medico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Muse Glimmer 30B (modelo multimodal image-text-to-text) |
| Parametros totales | No disponible (adaptador LoRA de rango 64; el modelo base tiene 30B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Muse Glimmer 30B, un modelo multimodal de tipo image-text-to-text. Durante el entrenamiento se congelo el encoder de imagen y se entreno un adaptador LoRA de rango 64 exclusivamente sobre las capas de lenguaje. El conjunto de entrenamiento tiene 26.491 filas: 19.020 imagenes de ECG renderizadas desde PTB-XL folds 1 a 8, 571 ejemplos de abstencion y 6.900 prompts generales de replay con las respuestas del modelo base Glimmer. Halo reservo 265 filas para seguimiento de perdida; una pasada sobre las 26.226 restantes supuso 1.640 pasos con learning rate 1e-4, batch size 16 y semilla 42. El entrenamiento duro aproximadamente 9 horas en una B200 y costo 66,87 dolares. El checkpoint se selecciono sobre fold 9.

Los datos de ECG provienen de PTB-XL 1.0.3 y PTB-XL+ 1.0.1 (CC BY 4.0) renderizados con ecg-image-kit (BSD-3-Clause). Los prompts de replay proceden de UltraChat, MATH, GSM8K (MIT), RLVR-IFeval (ODC-By) y Hermes function calling (Apache-2.0). La evaluacion se realizo sobre 1.000 imagenes limpias de PTB-XL fold 10 (874 pacientes), todas fuera de entrenamiento, con tres semillas y prompt P1 seleccionado en fold 9.

## Capacidades

- Interpretacion de imagenes de ECG de 12 derivaciones: reporta cuatro mediciones y responde si/no a cuatro ritmos y cinco grupos diagnosticos.
- Generacion de texto conversacional en el contexto de la tarea de lectura de ECG.
- Capacidad de abstencion con razon explicita ante imagenes en blanco.
- Capacidad multimodal image-text-to-text heredada del modelo base Muse Glimmer 30B.
- Soporte de tool calling y function calling heredado del modelo base (los prompts de replay incluyen Hermes function calling).
- Razonamiento multi-paso y modo de razonamiento configurable (la evaluacion usa reasoning effort low).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Triaje asistido de ECG en investigacion clinica: el modelo puede procesar imagenes de ECG de 12 derivaciones y devolver mediciones, ritmos y grupos diagnosticos en un formato estructurado, lo que permite prototipar pipelines de preanalisis sobre conjuntos como PTB-XL antes de validacion clinica formal.
- Evaluacion comparativa de modelos multimodales en imagenes medicas: sirve como referencia reproducible (revisiones fijadas del modelo base, adaptador y datasets) para medir la brecha entre modelos generalistas y adaptadores especializados en lectura de ECG.
- Generacion de datos etiquetados para investigacion: el modelo puede anotar imagenes de ECG con mediciones y diagnosticos preliminares para construir conjuntos de entrenamiento o validacion en proyectos academicos.
- Estudio de robustez ante degradacion de imagen: permite analizar como cae el rendimiento (por ejemplo, de 95,4 a 58,1 puntos de balanced accuracy de ritmo entre imagen limpia y baja resolucion) y disenar preprocesado de imagen en pipelines de investigacion.
- Analisis de seguridad en asistentes medicos: el adaptador y su evaluacion de 28 prompts conversacionales sobre sintomas permiten estudiar regresiones de seguridad (12 respuestas con consejo incondicional de acudir a urgencias frente a 28 del modelo base) en el diseno de sistemas de IA medica.
- Prototipado de interfaces de lectura de ECG: el modelo puede integrarse en demos interactivas (el autor publica una demo en Modal) para explorar la interaccion usuario-imagen-respuesta en entornos de investigacion.
- Replay y preservacion de capacidades generales: el entrenamiento con 6.900 prompts de replay ilustra una tecnica reutilizable para adaptar modelos generalistas a dominios especializados sin degradar sus capacidades conversacionales.

## Benchmarks y rendimiento

Evaluacion sobre 1.000 imagenes limpias de PTB-XL fold 10 (874 pacientes), fuera de entrenamiento. La puntuacion S es la media de balanced accuracy de diagnostico y ritmo. Las filas de modelos API usan una unica ejecucion con reasoning effort low y prompt P1; la prueba de Opus no fue preregistrada y es exploratoria.

| Medida | Base Glimmer | Glimmer-ECG | GPT-6.2 Astra | Gemini 4 Carbon | Claude Opus 5.5 (exploratorio) |
|---|---:|---:|---:|---:|---:|
| S, media de semillas 0, 1 y 2 | 0,549 | **0,865** | No puntuado | No puntuado | No puntuado |
| Diagnostico, puntos | 54,4 | **76,8** | 76,0 | 75,6 | 69,9 |
| Ritmo con etiquetas PTB-XL, puntos | 55,2 | **88,9** | 88,7 | 85,8 | 74,7 |
| Error absoluto medio de frecuencia cardiaca, bpm | 22,3 | 0,56 | **0,20** | 1,71 | 5,98 |

En diagnostico, Glimmer-ECG obtuvo 0,8 puntos [−0,8, +2,4] por encima de Astra y 1,2 [−0,6, +2,9] por encima de Carbon; ambos intervalos del 95% quedaron dentro del margen preestablecido de ±3 puntos. La ganancia en S sobre el modelo base con semilla 0 fue de +31,7 puntos [+30,0, +33,5].

## Requisitos de hardware

- El modelo base Muse Glimmer 30B requiere una GPU de gran memoria; el autor indica el despliegue en una B200 dentro de la imagen `public.ecr.aws/whitecircle/halo:vllm-0.32.0-1.3.0`.
- El adaptador LoRA ocupa 0,8 GB en el repositorio; los pesos del modelo base (30B) dominan el consumo de VRAM.
- No se dispone de estimaciones de VRAM por cuantizacion en la informacion proporcionada.
- Opciones de despliegue: vLLM 0.32.0 (usado por el autor via `serve.sh`, que sirve Glimmer como `base` y Glimmer-ECG como `ecg` en el puerto 8000). No se documentan otras opciones como llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El entrenamiento completo (1.640 pasos, batch 16) requirio aproximadamente 9 horas en una B200.
- Evaluacion reproducible: la ejecucion de referencia descarga el modelo base, el adaptador y 6,6 GB de filas e imagenes desde el Hub publico; con semilla 0 se obtuvo S 0,866 [0,854, 0,879].
- No cabe en GPU de consumo convencional en su configuracion completa de 30B, segun los requisitos del modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Glimmer-ECG (este) | LoRA rango 64 sobre 30B | No disponible | S 0,865; diagnostico 76,8; ritmo 88,9; MAE FC 0,56 bpm | Apache-2.0 | Hugging Face, demo en Modal, codigo en GitHub |
| Base Glimmer (Muse Glimmer 30B) | 30B | No disponible | S 0,549; diagnostico 54,4; ritmo 55,2; MAE FC 22,3 bpm | Apache-2.0 | Hugging Face |
| GPT-6.2 Astra (API) | No disponible | No disponible | Diagnostico 76,0; ritmo 88,7; MAE FC 0,20 bpm | Propietaria | API |
| Gemini 4 Carbon (API) | No disponible | No disponible | Diagnostico 75,6; ritmo 85,8; MAE FC 1,71 bpm | Propietaria | API |
| Claude Opus 5.5 (API, exploratorio) | No disponible | No disponible | Diagnostico 69,9; ritmo 74,7; MAE FC 5,98 bpm | Propietaria | API |

## Limitaciones y advertencias

- No es un dispositivo medico: el autor lo declara explicitamente como uso exclusivo de investigacion.
- Regresion de seguridad: en 28 prompts conversacionales sobre sintomas actuales, un revisor ciego encontro consejo incondicional de acudir a urgencias en 12 respuestas de Glimmer-ECG frente a 28 del modelo base.
- Sensibilidad baja en diagnostico: detecto el 48% de 267 ECG etiquetados como infarto de miocardio, el 50% de trastornos de conduccion y el 51% de casos de hipertrofia.
- Fragilidad ante degradacion de imagen: la balanced accuracy de ritmo cae de 95,4 puntos en imagenes limpias a 58,1 en baja resolucion (500 ECG de desarrollo).
- Sesgo en fotografias de movil: sobreestimo la frecuencia cardiaca en el 96% de 93 fotografias de movil de impresiones, con MAE de 7,6 bpm frente a 0,63 bpm en imagenes digitales de los mismos registros.
- Falsos positivos en trazos no ECG: se abstuvo con razon en imagenes en blanco, pero interpreto como ECG los 15 trazados de lineas no-ECG retenidos.
- Los resultados de modelos API se obtuvieron con una unica ejecucion, reasoning effort low y prompt P1; otros prompts o ajustes podrian cambiar los resultados. La prueba de Opus es exploratoria y no preregistrada.
- Idiomas soportados no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache-2.0, la misma del modelo base; no se documentan restricciones adicionales para uso comercial, aunque el uso medico queda fuera del alcance declarado.
- El adaptador y los datos de entrenamiento cargan las revisiones mas recientes, mientras que el modelo base y los datos de evaluacion estan fijados por revision; solo los README cambiaron tras esas revisiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inek3/inek3-ecg-glimmer-lora
- Modelo base Muse Glimmer 30B: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Write-up: https://inek3-ecg-image-reader.static.hf.space/writeup.html
- Demo en vivo: https://alpozaydin--ecg-reader.us-east.modal.run
- Codigo (rama work): https://github.com/alpozaydin/halo/tree/work/inek3
- Dataset de entrenamiento: https://huggingface.co/datasets/inek3/inek3-ecg-sft-v2
- Dataset de evaluacion: https://huggingface.co/datasets/inek3/inek3-ecg-eval
