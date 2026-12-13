# Hansda/bengali-voice-compact

## Resumen

Bengali Voice compact es un modelo de síntesis de voz (text-to-speech) monovoz para bengalí, desarrollado por Hansda y publicado bajo licencia Apache 2.0. Se trata de una adaptación del proyecto Tiny Voca orientada a inferencia en navegador: el paquete INT8 completo ocupa menos de 1 MB (997.518 bytes), lo que lo convierte en una opción viable para síntesis de voz en cliente sin servidor dedicado ni conexión de red. El modelo genera audio a 24 kHz a partir de texto en bengalí.

La arquitectura es una red neuronal ligera de tipo source-filter con un vocoder integrado y una residual de forma de onda aprendida, con solo 930.224 parámetros. Emplea 112 canales ocultos, 3 bloques de texto, 2 bloques de prosodia y 5 bloques acústicos. El modelo se distribuye principalmente como grafo ONNX cuantizado a INT8, acompañado de un desempaquetador de 1.167 bytes, y también se ofrece un checkpoint FP32 para entrenamiento y conversión.

Su relevancia actual radica en el nicho: TTS de calidad aceptable para un idioma de bajos recursos como el bengalí, ejecutable en el navegador con un peso mínimo. Las métricas publicadas son de validación automatizada: 2,255 de MOS predicho por UTMOSv2 y 2,510 % de CER con IndicConformer sobre 72 clips de validación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Source-filter con vocoder integrado y residual de forma de onda aprendida; 112 canales ocultos, 3 bloques de texto, 2 de prosodia, 5 acústicos |
| Parámetros totales | 930.224 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto de texto) |
| Tipos de cuantización | INT8 (paquete navegador y archivo nativo); FP32 (checkpoint de entrenamiento) |
| Idiomas soportados | bengalí (bn) |
| Licencia | Apache 2.0 (activos del fonemizador bengalí bajo CC BY 4.0, Google Inc.) |
| Formato de pesos | ONNX (grafo comprimido + pesos empaquetados); checkpoint FP32 |
| Frecuencia de muestreo | 24 kHz |
| Voces | 1 (monovoz, voz Jahnavi) |
| Tamaño del paquete INT8 | 997.518 bytes (navegador); 989.986 bytes (archivo nativo) |
| Tamaño del checkpoint FP32 | 3.785.809 bytes |

## Arquitectura y entrenamiento

El modelo sigue un diseño compacto de tipo source-filter: un codificador de texto (3 bloques) alimenta un módulo de prosodia (2 bloques) y un módulo acústico (5 bloques), todo con 112 canales ocultos, y la salida pasa por un vocoder source-filter con una residual de forma de onda aprendida. La adaptación parte de Tiny Voca y está pensada para exportarse a ONNX y cuantizarse a INT8 sin degradación significativa, dado que las métricas del paquete INT8 se miden directamente sobre los pesos cuantizados.

El entrenamiento se realizó sobre el corpus Bengali Maya 2 Native Jahnavi 20h: 16.315 clips (20 horas) construidos con prompts de Mozilla Common Voice en bengalí (dominio público) y síntesis de la voz Jahnavi de Maya 2 Native. El dataset se publica con términos CC BY 4.0 y divide en train, validación y test. No se documentan en la información disponible detalles sobre número de tokens, uso de RLHF/DPO ni innovaciones como decodificación especulativa; al ser un modelo TTS, esas técnicas no aplican del mismo modo.

## Capacidades

- Síntesis de voz monovoz en bengalí a 24 kHz a partir de texto.
- Inferencia en navegador mediante ONNX Runtime y grafo INT8 de menos de 1 MB.
- Fonemización de bengalí incluida mediante activos del léxico de pronunciación de Google (CC BY 4.0).
- Checkpoint FP32 para reentrenamiento, ajuste fino y conversión a otros formatos.
- Ejecución en cliente sin backend: el paquete incluye grafo, pesos empaquetados y desempaquetador.
- No soporta tool calling, agentes, visión, audio de entrada ni modo de razonamiento; es un modelo puramente TTS.

## Casos de uso

- Lectura por voz de contenido web en bengalí: integrado en el navegador con ONNX Runtime, permite leer artículos o interfaces sin enviar texto a un servidor, lo que reduce latencia y preserva la privacidad.
- Accesibilidad para usuarios con discapacidad visual: el tamaño de 1 MB permite incluirlo en una aplicación web sin penalizar la carga inicial, ofreciendo retroalimentación hablada en bengalí.
- Aplicaciones educativas offline: al ejecutarse en cliente, puede funcionar en escuelas con conectividad limitada para pronunciar vocabulario y frases en bengalí.
- Asistentes de voz embebidos de bajo consumo: el modelo cabe en dispositivos con restricciones de memoria y puede integrarse en demos de kiosco o terminales.
- Prototipado rápido de interfaces de voz: el checkpoint FP32 y el pipeline ONNX permiten iterar sobre prosodia y vocabulario sin infraestructura GPU.
- Generación de avisos y notificaciones habladas: para paneles de administración o sistemas de alerta en bengalí donde se requiere una voz sintética ligera y determinista.
- Investigación en TTS de bajos recursos: sirve como línea base reproducible para comparar técnicas de cuantización y arquitecturas compactas en bengalí.

## Benchmarks y rendimiento

| Artefacto | Bytes | Naturalidad | CER |
|---|---:|---:|---:|
| Paquete INT8 navegador | 997.518 | 2,255 MOS predicho (UTMOSv2) | 2,510 % (IndicConformer) |
| Archivo INT8 nativo | 989.986 | mismos pesos cuantizados | mismos pesos cuantizados |
| Checkpoint FP32 | 3.785.809 | no disponible | no disponible |

Las métricas de naturalidad son la media de predicciones de UTMOSv2 sobre 24 clips de validación en bengalí con semillas de recorte 17, 29 y 43. La CER cubre 72 clips de validación y 3.785 caracteres. Son puntuaciones de validación automatizada; UTMOSv2 es un proxy de naturalidad percibida, no una evaluación humana. No se han publicado comparaciones con otros modelos TTS en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo INT8 funciona en CPU y en navegador. El checkpoint FP32 (3,8 MB) cabe en cualquier GPU consumer para entrenamiento o conversión.
- GPU recomendadas: ninguna específica; para reentrenamiento basta una GPU consumer moderna (por ejemplo, RTX 3060 o superior) dado el tamaño del modelo.
- GPU consumer: sí, cabe en cualquier GPU consumer y también en CPU.
- Despliegue: ONNX Runtime (navegador y nativo), con el desempaquetador incluido; el checkpoint FP32 requiere el código de inferencia adaptado.
- Latencia y throughput: no disponibles en la información proporcionada; al ser un modelo de menos de 1 M de parámetros, se espera una inferencia muy rápida en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Idioma | Formato | Licencia | Despliegue |
|---|---:|---|---|---|---|
| Bengali Voice compact (Hansda) | 930.224 | bengalí | ONNX INT8 / FP32 | Apache 2.0 | Navegador, CPU |
| Tiny Voca (base) | no disponible | multilingüe | no disponible | no disponible | no disponible |
| Maya 2 Native (voz Jahnavi) | no disponible | bengalí | no disponible | CC BY 4.0 (dataset) | no disponible |

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada; la comparación se limita a parámetros, idioma, formato y licencia.

## Limitaciones y advertencias

- Monovoz y monolingüe: solo bengalí y una única voz (Jahnavi); no admite cambio de hablante ni otros idiomas.
- Naturalidad limitada: un MOS predicho de 2,255 sobre 5 indica calidad aceptable para usos utilitarios, no para doblaje o producción de alta fidelidad.
- CER de 2,510 % en validación automatizada: puede aumentar en texto fuera de dominio, nombres propios, números o préstamos del inglés.
- Sesgos: el corpus combina prompts de Common Voice con síntesis de una voz concreta; puede reflejar sesgos de pronunciación y prosodia de esa voz y de la distribución del corpus.
- Riesgo de alucinación acústica: como todo TTS, puede producir artefactos, pausas anómalas o pronunciaciones incorrectas en entradas ambiguas.
- Dependencia del frontend y del runtime ONNX compartido: el paquete no es autónomo; requiere integrar el frontend y ONNX Runtime.
- Licencias mixtas: los activos del fonemizador bengalí son CC BY 4.0 de Google Inc., por lo que su uso comercial exige atribución; el resto del modelo es Apache 2.0.
- Sin datos de latencia ni de rendimiento en producción publicados; conviene medir en el hardware objetivo antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hansda/bengali-voice-compact
- Demo en navegador: https://tts.hansda.in/?lang=bn
- Dataset de entrenamiento: https://huggingface.co/datasets/Hansda/bengali-maya2-jahnavi-20h
- Proyecto base Tiny Voca: https://github.com/n4ze3m/tiny-voca
- Prompts de Common Voice en bengalí: https://github.com/common-voice/common-voice/blob/605c25e48f9fb87cb25ca794cb39bf91d3741f29/server/data/bn/sentence-collector.txt
- Maya 2 Native: https://huggingface.co/maya-research/maya2-native
