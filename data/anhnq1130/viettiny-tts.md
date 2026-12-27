# anhnq1130/VietTiny-TTS

## Resumen

VietTiny-TTS es un modelo de síntesis de voz (text-to-speech) ultraligero de 5,8 millones de parámetros desarrollado por el usuario anhnq1130, especializado en vietnamita e inglés. Su principal atractivo es el tamaño: el modelo comprimido ocupa tan solo 6,1 MB y es capaz de generar audio en tiempo real sobre CPU, sin necesidad de GPU, a una velocidad aproximada de 70 veces el tiempo real. Incluye 24 voces que cubren las tres regiones dialectales de Vietnam.

Se trata de un fine-tuning del modelo acústico Chotu-TTS v0.3, emparejado con un vocoder neuronal propio, ambos entrenados sobre habla sintética generada por VieNeu-TTS v3 Turbo. En la versión v0.5, dos voces (Ngọc Huyền y Hải Đăng) incorporan una lectura más expresiva aprendida de VoxCPM2.

Su relevancia actual radica en que demuestra que es posible desplegar TTS multilingüe de calidad aceptable en dispositivos edge, navegadores o entornos sin aceleración hardware, con una licencia Apache 2.0 permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo acústico basado en Chotu-TTS v0.3 (finetune) + vocoder neuronal propio; exportado a ONNX |
| Parametros totales | 5,8 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos ONNX, 6,1 MB) |
| Idiomas soportados | vietnamita (vi) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Numero de voces | 24 (tres regiones dialectales de Vietnam) |
| Tamano del repositorio | 0,2 GB |
| Version documentada | v0.5 |

## Arquitectura y entrenamiento

VietTiny-TTS combina un modelo acústico fine-tuneado a partir de Chotu-TTS v0.3 con un vocoder neuronal nuevo desarrollado por el autor. Ambos componentes se entrenaron sobre habla generada sintéticamente por VieNeu-TTS v3 Turbo, lo que permite reducir drásticamente el tamaño del modelo (5,8 M de parámetros, 6,1 MB en ONNX) manteniendo inteligibilidad.

La versión v0.5 introduce una mejora específica en dos voces (Ngọc Huyền y Hải Đăng), que adoptan un estilo de lectura más expresivo y pausado (aproximadamente un 15 % más lento) aprendido de VoxCPM2. El resto de las 22 voces permanece prácticamente sin cambios. El modelo está optimizado para streaming y ejecución offline sobre CPU, con una tasa de error de lectura declarada del 4,0 % en vietnamita y del 3,8 % en inglés.

## Capacidades

- Síntesis de voz en vietnamita e inglés con 24 voces distintas.
- Voces diferenciadas por región dialectal (norte, centro y sur de Vietnam) y por género.
- Streaming de audio en tiempo real sobre CPU (~70x tiempo real).
- Lectura de varias frases consecutivas con continuidad entre ellas, orientada a narración de historias.
- Ejecución completamente offline, sin dependencia de servicios en la nube.
- Exportación a ONNX para integración en navegadores y dispositivos edge.
- Dos voces con estilo expresivo más pausado (Ngọc Huyền y Hải Đăng) en v0.5.

## Casos de uso

- **Aplicaciones de lectura de noticias o artículos en vietnamita**: el modelo puede narrar textos largos frase a frase con continuidad, ejecutándose en el propio dispositivo del usuario sin coste de servidor.
- **Asistentes de voz embebidos en dispositivos edge**: al ocupar 6,1 MB y correr en CPU, puede integrarse en routers, Raspberry Pi o móviles para dar respuestas habladas en vietnamita sin GPU.
- **Aplicaciones web de accesibilidad**: su formato ONNX y su capacidad de streaming permiten reproducir texto como voz directamente en el navegador, útil para personas con discapacidad visual.
- **Audiolibros y contenido narrado**: las 24 voces y la lectura multi-frase facilitan generar audiolibros de bajo coste con voces regionales diferenciadas.
- **Contenido educativo bilingüe vietnamita-inglés**: el soporte de ambos idiomas permite crear materiales de aprendizaje de idiomas con pronunciación controlada.
- **Prototipado rápido de interfaces conversacionales**: su huella mínima y licencia Apache 2.0 lo hacen adecuado para pruebas de concepto de asistentes de voz en producción sin infraestructura dedicada.
- **Sistemas de megafonía o avisos automáticos**: generación offline de avisos hablados en vietnamita para entornos con conectividad limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que se trata de un modelo TTS. El autor sí declara métricas propias de calidad de lectura:

| Metrica | v0.5 | Version anterior |
|---|---|---|
| Tasa de error de lectura en vietnamita | 4,0 % | 3,9 % |
| Tasa de error de lectura en inglés | 3,8 % | 3,6 % |
| Velocidad de inferencia (CPU) | ~70x tiempo real | no disponible |
| Tamano del modelo | 6,1 MB | 6,1 MB |

## Requisitos de hardware

- **VRAM estimada**: no requiere GPU; el modelo ocupa 6,1 MB en ONNX y está diseñado para ejecutarse en CPU.
- **GPU recomendadas**: no aplica; el caso de uso principal es CPU. Cualquier GPU puede acelerar la inferencia, pero no es necesaria.
- **Consumer GPU**: cabe en cualquier dispositivo, incluidos móviles, Raspberry Pi y navegadores, al no requerir GPU.
- **Opciones de despliegue**: runtime ONNX (onnxruntime) en CPU, integración en navegador mediante ONNX Runtime Web, y despliegue offline en dispositivos edge. El repositorio GitHub del proyecto incluye el código de inferencia.
- **Latencia y throughput**: aproximadamente 70x tiempo real sobre CPU según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| VietTiny-TTS | 5,8 M | vi, en | Apache 2.0 | ONNX, CPU, edge | 24 voces, ~70x tiempo real en CPU |
| Chotu-TTS v0.3 (modelo base) | no disponible | no disponible | no disponible | no disponible | Base del fine-tune acústico |
| VieNeu-TTS v3 Turbo | no disponible | vietnamita | no disponible | no disponible | Usado para generar datos de entrenamiento |
| VoxCPM2 | no disponible | no disponible | no disponible | no disponible | Fuente del estilo expresivo en dos voces |

No se dispone de datos suficientes para comparar parámetros, contexto ni rendimiento de los modelos alternativos mencionados en la model card.

## Limitaciones y advertencias

- El autor reconoce explícitamente que el modelo "todavía tiene puntos débiles".
- La tasa de error de lectura empeoró ligeramente en v0.5 respecto a la versión anterior (4,0 % frente a 3,9 % en vietnamita; 3,8 % frente a 3,6 % en inglés).
- Solo dos de las 24 voces (Ngọc Huyền y Hải Đăng) incorporan el estilo expresivo de v0.5; el resto permanece sin cambios.
- El entrenamiento se realizó sobre habla sintética (VieNeu-TTS v3 Turbo), lo que puede introducir artefactos o limitaciones heredadas de esa fuente.
- La model card no detalla sesgos demográficos ni sesgos de pronunciación por región; no hay información disponible sobre evaluación de sesgos.
- El modelo tiene muy pocas descargas y likes en el momento de la ficha (0 descargas, 2 likes), por lo que su validación comunitaria es limitada.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene verificar las licencias de los modelos base (Chotu-TTS v0.3, VieNeu-TTS v3 Turbo, VoxCPM2) si se redistribuye el modelo entrenado.

## Enlaces

- Hugging Face: https://huggingface.co/anhnq1130/VietTiny-TTS
- Demo en Spaces: https://huggingface.co/spaces/anhnq1130/VietTiny-TTS
- Repositorio GitHub: https://github.com/quzanh1130/VietTiny-TTS
- Modelo base Chotu-TTS v0.3: https://github.com/KingNish24/chotu-tts
- Video de muestras: https://huggingface.co/anhnq1130/VietTiny-TTS/resolve/main/samples/viettiny_v0.5.mp4
