# levyshachar2/mvsep-mega53-onnx-web

## Resumen

MVSep Mega 53 · Seven-output browser export es una exportación en formato ONNX del modelo de separación de fuentes musicales MVSep Mega 53 v1, desarrollado originalmente por Roman Solovyev y el equipo de MVSep. La conversión la firma el usuario levyshachar2 bajo el paraguas de "Independent Stem Studio" y se distribuye con licencia MIT. Su propósito es permitir la separación de pistas de audio (stems) directamente en el navegador, reduciendo los requisitos de memoria respecto al modelo original.

Frente a la versión completa, esta exportación conserva siete de las cabezas (heads) de salida del modelo original para aligerar la huella en memoria. El modelo trabaja sobre audio estéreo a 44,1 kHz en fragmentos de cuatro segundos (176 400 muestras) y aplica una STFT centrada de 2048 puntos con ventana Hann periódica y salto de 512 muestras, entregando componentes reales e imaginarios en tensores float32 de forma [1, 2, 1025, 345].

Es relevante ahora porque demuestra la viabilidad de ejecutar separación de fuentes de calidad en el cliente web sin servidor, algo útil para herramientas de edición musical ligeras, aunque con limitaciones explícitas de la exportación (leakage entre stems, artefactos y voces solapadas) y sin datos de benchmarks publicados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de separación de fuentes musicales en el dominio de la STFT (detalles internos no disponibles) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de audio de 4 segundos estéreo a 44,1 kHz (176 400 muestras) |
| Tipos de cuantizacion | No disponible (exportación ONNX en float32) |
| Idiomas soportados | No aplica (modelo de audio) |
| Licencia | MIT |
| Formato de pesos | ONNX (tamaño del repo: 0,2 GB) |

## Arquitectura y entrenamiento

El modelo es una exportación ONNX de MVSep Mega 53 v1, un sistema de separación de fuentes musicales que opera sobre espectrogramas. La interfaz de audio exige una STFT centrada de 2048 puntos con ventana Hann periódica y salto de 512 muestras sobre audio estéreo a 44,1 kHz, pasando componentes real e imaginario por separado como tensores float32 de forma [1, 2, 1025, 345]. A cada par de salida se le aplica la ISTFT correspondiente.

La exportación concreta conserva siete cabezas del modelo original. Sobre esas siete estimaciones, Stem Studio aplica un postprocesado específico: reduce a la mitad la estimación de "Lead" y resta las siete estimaciones ajustadas del audio de entrada para obtener una octava pista residual, "Other". La pista "Keys" incluye piano. No se dispone de datos sobre el número de tokens, la composición del dataset de entrenamiento ni el uso de RLHF/DPO.

## Capacidades

- Separación de pistas musicales en siete stems más una pista residual "Other" generada por sustracción.
- Procesamiento de audio estéreo a 44,1 kHz mediante STFT/ISTFT de 2048 puntos.
- Ejecución pensada para entornos web (exportación ONNX).
- Distinción de roles vocales (voz principal y coros), no de cantantes concretos.
- Ejecución en el navegador con requisitos de memoria reducidos respecto al modelo original.
- La pista "Lead" incorpora una corrección experimental (atenuación a la mitad).

## Casos de uso

- Edición musical en el navegador: separar una grabación estéreo en pistas instrumentales y vocales sin recurrir a un servidor, gracias a la exportación ONNX de 0,2 GB y a sus cabezas reducidas.
- Karaoke y pistas de acompañamiento: extraer la voz principal (con la corrección experimental de Lead) y conservar el resto como base instrumental.
- Remezcla y producción amateur: obtener stems individuales (batería, bajo, teclados con piano, guitarras, etc.) para reequilibrar o procesar por separado.
- Herramientas de transcripción asistida: aislar voz principal y coros para alimentar pipelines de reconocimiento de voz o alineación de letras.
- Práctica instrumental: retirar la pista de un instrumento concreto para tocar sobre la mezcla resultante.
- Prototipado de demos web: integrar el modelo en aplicaciones de cliente usando la interfaz STFT descrita y la pista residual "Other" como cajón de sastre para lo no asignado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 0,2 GB, lo que acota el peso del modelo descargable.
- Ejecución orientada a navegador, por lo que el requisito principal es memoria RAM/VRAM del dispositivo cliente; no se especifican cifras exactas.
- No se indican GPU recomendadas ni compatibilidad con modelos concretos (A100, H100, RTX 4090, etc.).
- No se dispone de datos de latencia ni throughput.
- Opciones de despliegue: inferencia ONNX en cliente web; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| MVSep Mega 53 · Seven-output browser export | No disponible | Audio estéreo 44,1 kHz, ventana 4 s | MIT | Hugging Face (0,2 GB, ONNX) |
| MVSep Mega 53 v1 (original) | No disponible | Mismo esquema STFT | MIT (según autor) | Release en GitHub |
| Otros modelos de separación de fuentes | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- La propia model card advierte de fugas entre pistas (leakage), artefactos y solapamiento de voces.
- La corrección aplicada a la pista "Lead" es experimental.
- La exportación solo conserva siete cabezas del modelo original, por lo que puede diferir en calidad respecto a la versión completa.
- Los términos "Lead" y "Backing" describen roles, no cantantes concretos.
- La licencia MIT cubre la redistribución y conversión, pero el autor no garantiza derechos sobre el audio de entrenamiento; debe usarse con grabaciones para las que se tenga permiso.
- No hay información sobre sesgos, idiomas ni evaluación cuantitativa.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado.

## Enlaces

- Hugging Face: https://huggingface.co/levyshachar2/mvsep-mega53-onnx-web
- Repositorio original MVSep Mega 53 v1 (release v1.0.21): https://github.com/ZFTurbo/Music-Source-Separation-Training/releases/tag/v1.0.21
- Confirmación de permiso MIT por el autor: https://github.com/ZFTurbo/Music-Source-Separation-Training/issues/245
