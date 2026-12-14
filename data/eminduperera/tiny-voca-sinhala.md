# eminduperera/tiny-voca-sinhala

## Resumen

tiny-voca-sinhala es un modelo de síntesis de voz (text-to-speech) para el idioma cingalés (sinhala), desarrollado por el usuario eminduperera como una adaptación del proyecto tiny-voca de n4ze3m. Se trata de un modelo muy compacto, con 4,5 millones de parámetros y un tamaño de aproximadamente 20 MB, entrenado desde cero sobre unas 18 horas de audio en cingalés procedente del dataset Path Nirvana Sinhala TTS. Su principal atractivo es que puede ejecutarse en una CPU convencional, tanto en PyTorch como en ONNX Runtime, sin necesidad de GPU ni de vocoders neuronales pesados.

El modelo ofrece dos voces diferenciadas (M1, masculina, y F1, femenina), genera audio a 24 kHz en mono y está pensado para aplicaciones de TTS en cingalés donde los recursos computacionales son limitados. La versión actual (v2, paso 55.000) corrige un problema de etiquetado de voces detectado en la primera publicación. No obstante, no cuenta con evaluación formal (no hay tasas de error de palabras con ASR en cingalés) y su licencia GPL-3.0 impone restricciones importantes para uso comercial propietario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 4 bloques para codificación de texto, predicción explícita de duración, tono y energía, y cabecera de forma de onda source-filter (sin vocoder neuronal) |
| Parametros totales | 4,5 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el texto se procesa frase a frase, sin límite de contexto declarado) |
| Tipos de cuantizacion | No disponible (el modelo es tan pequeño que se distribuye en precisión completa; ONNX y PyTorch) |
| Idiomas soportados | Cingalés (si) |
| Licencia | GPL-3.0 |
| Formato de pesos | ONNX (`tiny-voca-si.onnx`) y PyTorch (`tiny-voca-si.pt`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura sin cambios de tiny-voca: un codificador de texto transformer de 4 bloques, predicción explícita de duración, tono y energía, y una cabecera de síntesis de forma de onda basada en modelo source-filter en lugar de un vocoder neuronal. El front-end convierte texto cingalés en fonemas mediante la voz `si` de eSpeak NG, con correcciones específicas: eliminación de joiners de ancho cero, lectura de ශ como `ʃ` y tratamiento de oclusivas prenasalizadas (ඹ, ඳ, ඟ) como fonemas únicos. El inventario resultante tiene 73 símbolos y las 9.686 frases de entrenamiento se fonemizan sin fonemas desconocidos.

El entrenamiento se realizó desde cero sobre el dataset Path Nirvana Sinhala TTS (versión 2.1 más la primera release), remuestreado a 24 kHz y con silencios extremos recortados: 9.686 clips de 1 a 15 segundos, divididos por frase en entrenamiento, validación y test. La alineación forzada de duraciones de fonemas se obtuvo con `facebook/wav2vec2-lv-60-espeak-cv-ft` (solo como anotación), aplicando filtros de calidad basados en la distribución de los propios datos (probabilidad media de token ≥ 0,33 y proporción de fonemas débiles ≤ 0,5), lo que conservó el 94 % de los clips: 8.632 de entrenamiento (18,3 h), 189 de validación y 161 de test. La receta usó pérdidas espectrales durante los primeros 8.000 pasos y pérdidas adversarias después, en una única NVIDIA T4 (GPU gratuita de Kaggle). Se realizaron 39.425 pasos desde cero (unas 10,7 h) y 15.575 pasos de ajuste fino con las etiquetas de voz corregidas (unas 5,2 h), totalizando 55.000 pasos.

## Capacidades

- Síntesis de voz en cingalés a 24 kHz en mono, con dos voces: M1 (masculina, unos 10,3 h de audio de entrenamiento) y F1 (femenina, unos 7,9 h).
- Control de velocidad (`speed`), desplazamiento de tono (`pitch_shift`, donde 0,058 equivale aproximadamente a un semitono) y rango de entonación (`pitch_range`).
- Procesamiento de texto de cualquier longitud, frase a frase.
- Ejecución en CPU mediante ONNX Runtime o PyTorch, sin necesidad de GPU.
- Interfaz de línea de comandos (`speak.py`) y API de Python (`SinhalaTTS`).
- Demo en navegador mediante Hugging Face Spaces que se ejecuta en el dispositivo del usuario.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso, visión, audio de entrada ni otras capacidades multimodales.

## Casos de uso

- **Lectura de noticias y contenidos web en cingalés**: el modelo puede convertir artículos o boletines en audio para usuarios con discapacidad visual o para consumo en movilidad, gracias a que procesa texto de cualquier longitud frase a frase y funciona en CPU sin infraestructura GPU.
- **Sistemas de megafonía y avisos automatizados**: en estaciones, aeropuertos o comercios de Sri Lanka se pueden generar anuncios pregrabados dinámicamente con las voces M1 o F1, ajustando velocidad y tono según el contexto.
- **Asistentes de voz embebidos en dispositivos de bajo coste**: con solo 20 MB y 4,5 millones de parámetros, el modelo cabe en Raspberry Pi o dispositivos IoT con CPU, lo que permite integrar TTS en cingalés sin conexión a la nube.
- **Accesibilidad en aplicaciones móviles y de escritorio**: integración en lectores de pantalla o aplicaciones educativas para personas con dificultades de lectura, usando el runner ONNX incluido y el front-end autónomo (`speak.py`, `frontend.py`, `sinhala.py`).
- **Generación de audiolibros y material educativo**: con control de velocidad y entonación, se pueden producir narraciones de textos largos en cingalés para escuelas o plataformas de aprendizaje, dividiendo el texto en frases.
- **Prototipado rápido de interfaces conversacionales**: investigadores que desarrollen sistemas de diálogo en cingalés pueden usar el modelo como componente TTS ligero en pipelines de prueba, sin depender de servicios comerciales de voz.
- **Doblaje y locución de bajo presupuesto**: creadores de contenido que necesiten voces en cingalés pueden generar locuciones con las dos voces disponibles y ajustar el tono para adaptarlas a distintos formatos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no existe una evaluación formal (no hay tasa de error de palabras con ASR en cingalés) y que la calidad debe juzgarse escuchando. Como única comprobación objetiva, se verifica el tono mediano de 12 frases de test en cada voz: M1 entre 106 y 123 Hz, y F1 entre 209 y 252 Hz.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB (el modelo está diseñado para ejecutarse en CPU; con 20 MB de pesos, la memoria RAM necesaria es mínima).
- GPU recomendadas: no se requiere GPU; el entrenamiento se realizó en una NVIDIA T4, pero la inferencia funciona en CPU.
- Cabe en cualquier GPU consumer y también en CPU convencional, incluidos dispositivos embebidos.
- Opciones de despliegue: ONNX Runtime (runner incluido en `speak.py`), PyTorch con el código de tiny-voca y el parche `sinhala.patch`, y demo en navegador vía Hugging Face Spaces.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas con otros modelos TTS en cingalés en la información proporcionada. Como referencia estructural, el modelo se basa en tiny-voca (proyecto original de n4ze3m), del que hereda la arquitectura de 4 bloques transformer y la cabecera source-filter; sin embargo, no se han encontrado en la información disponible métricas comparativas con alternativas como modelos TTS multilingües comerciales o de código abierto. Por tanto, la comparativa cuantitativa se considera no disponible.

## Limitaciones y advertencias

- No existe evaluación formal con ASR en cingalés; la calidad debe valorarse mediante escucha subjetiva.
- La versión v1 presentaba un problema de etiquetado que hacía que la voz M1 sonara con tono femenino en ocasiones; la v2 lo corrige, pero conviene verificar que se use la versión actualizada.
- La licencia GPL-3.0 es copyleft: cualquier uso comercial o distribución de productos derivados obliga a liberar el código fuente bajo la misma licencia, lo que puede ser incompatible con productos propietarios.
- El front-end depende de eSpeak NG y de correcciones manuales para cingalés; textos con símbolos, abreviaturas o caracteres no cubiertos por el inventario de 73 fonemas podrían pronunciarse de forma incorrecta.
- El modelo solo soporta cingalés; no hay capacidades multilingües.
- Al ser un modelo muy pequeño (4,5 M de parámetros), la naturalidad y expresividad serán limitadas en comparación con sistemas TTS neuronales de mayor tamaño.
- No se han documentado sesgos específicos, pero el entrenamiento se basa en un dataset con dos hablantes concretos, por lo que la variabilidad de voces y acentos es reducida.
- El procesamiento frase a frase puede introducir pausas o prosodia poco natural en textos largos sin puntuación adecuada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eminduperera/tiny-voca-sinhala
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/eminduperera/tiny-voca-sinhala
- Repositorio de código y notebooks: https://github.com/Emindu/tiny-voca-sinhala
- Proyecto original tiny-voca: https://github.com/n4ze3m/tiny-voca
- Dataset Path Nirvana Sinhala TTS: https://github.com/pnfo/sinhala-tts-dataset
