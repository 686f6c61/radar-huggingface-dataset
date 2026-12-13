# gachimoto/tiny-voca-ja

## Resumen

tiny-voca-ja es un modelo de síntesis de voz (text-to-speech) en japonés desarrollado por el usuario gachimoto, que constituye un reentrenamiento desde cero del modelo inglés tiny-voca de Muhammed Nazeem sobre datos japoneses. No se trata de un ajuste fino de los pesos ingleses: el modelo completo, incluido el generador de forma de onda, tiene 4,5 millones de parámetros y se entrenó con aproximadamente 16,6 horas de voz sintética generada con Qwen3-TTS, sin grabaciones de hablantes reales. Ofrece dos voces, F2 (femenina) y M2 (masculina), con salida mono a 24 kHz.

El modelo resuelve el problema de disponer de un TTS japonés extremadamente ligero (18,2 MB en float32, 21,4 MB en ONNX) que se ejecuta más rápido que el tiempo real en CPU, lo que lo hace adecuado para despliegues en navegador, dispositivos embebidos o aplicaciones sin GPU. La versión actual del repositorio es la v4 (paso 174.000, publicada el 13 de diciembre de 2026), que reconstruye la voz masculina M2 con una nueva referencia y añade entrenamiento en inglés y en texto mixto japonés-inglés mediante el front-end fusionado `oj-en-1`.

La relevancia actual del modelo radica en su combinación de tamaño mínimo, licencia Apache-2.0 permisiva y soporte tanto de PyTorch como de ONNX, con exportaciones verificadas numéricamente contra el modelo original. El autor documenta de forma inusualmente detallada el proceso de evaluación y las limitaciones del mismo, incluyendo la corrección de una métrica errónea en la comprobación inicial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neuronal con generador de forma de onda (arquitectura tiny-voca de n4ze3m) |
| Parametros totales | 4.538.827 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | float32 (PyTorch y ONNX); int8 para el binario `tvoca.bin` de la app web/WASM |
| Idiomas soportados | japonés (principal); inglés y mixto japonés-inglés en v4 |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`tiny-voca-ja.pt`, float32), ONNX (`onnx/model.onnx`, float32, opset 17), int8 (`tvoca.bin`) |

## Arquitectura y entrenamiento

El modelo reutiliza la arquitectura y la receta de tiny-voca de n4ze3m, pero se reentrena desde cero sobre datos japoneses: ningún peso preentrenado del modelo inglés forma parte del resultado. El inventario de fonemas crece de 76 a 84 símbolos (8 adiciones japonesas), lo que explica que el recuento de parámetros sea 1.536 superior al del modelo inglés (4.537.291 frente a 4.538.827). El modelo incluye el generador de forma de onda completo y produce audio mono a 24 kHz.

El entrenamiento se realizó sobre 16.321 clips de voz sintética (16,6 horas) generados con Qwen3-TTS y publicados como dataset `gachimoto/tiny-voca-ja`. El front-end de texto emplea pyopenjtalk-plus para japonés y fonemas eSpeak NG `en-us` para inglés, fusionados en la identidad `oj-en-1` a partir de la v4. Las sucesivas versiones documentan un proceso iterativo: v2 (114.000 pasos) realineó la anotación de lectura con pyopenjtalk-plus; v3 (134.000 pasos) añadió datos de inglés y mixto; v4 (174.000 pasos) reconstruyó la voz M2 con una nueva referencia y reincorporó el entrenamiento en inglés. El autor reporta verificaciones de las exportaciones ONNX contra PyTorch con correlación 1,000000 y diferencias máximas de forma de onda entre 0,0005 y 0,0021 según la versión.

## Capacidades

- Síntesis de voz en japonés con dos voces diferenciadas: F2 (femenina) y M2 (masculina).
- Salida de audio mono a 24 kHz.
- Inferencia más rápida que el tiempo real en CPU, sin necesidad de GPU.
- Soporte de inglés y de texto mixto japonés-inglés en la versión v4 mediante el front-end `oj-en-1`.
- Control de velocidad y volumen de la voz, según se indica en las muestras del autor.
- Exportación a ONNX (opset 17) para despliegue multiplataforma.
- Binario int8 (`tvoca.bin`) para aplicación web/WASM, probado en el motor WASM sin saturaciones.
- Procesamiento de texto de entrada mediante pyopenjtalk-plus para la lectura correcta de kanji, números y fechas en japonés.
- No dispone de tool calling, razonamiento multi-paso, visión ni audio de entrada: es exclusivamente un modelo de texto a voz.

## Casos de uso

- Lectura de artículos y documentos en japonés: el modelo convierte texto japonés en audio a 24 kHz con lectura correcta de kanji y cifras gracias al front-end pyopenjtalk-plus, y su velocidad superior al tiempo real en CPU permite procesar documentos largos sin GPU.
- Aplicaciones web de accesibilidad: el binario int8 `tvoca.bin` se ejecuta en el motor WASM del navegador, de modo que se puede ofrecer lectura en voz alta del contenido de una página sin enviar texto a un servidor.
- Asistentes de voz embebidos: con 18,2 MB en float32 y 4,5 millones de parámetros, cabe en dispositivos con recursos limitados (Raspberry Pi, sistemas empotrados) donde un TTS convencional no es viable.
- Generación de audiolibros y pódcasts sintéticos: las dos voces permiten alternar narradores en un mismo contenido, y el control de velocidad y volumen facilita ajustar la locución al formato de salida.
- Prototipado de interfaces conversacionales en japonés: al correr en CPU y en ONNX, se puede integrar en pipelines de desarrollo sin infraestructura de GPU, útil para iterar sobre diálogos y prompts de voz.
- Contenido educativo bilingüe japonés-inglés: la v4 acepta texto mixto con el front-end `oj-en-1`, lo que permite leer frases que combinan ambos idiomas, habituales en materiales de aprendizaje de idiomas.
- Pruebas de integración continua de sistemas de voz: el tamaño reducido y la reproducibilidad de las exportaciones ONNX verificadas permiten usar el modelo como componente fijo en tests automatizados de pipelines TTS.

## Benchmarks y rendimiento

El autor publica evaluaciones sobre conjuntos muy pequeños, que él mismo advierte que no constituyen un benchmark formal.

| Evaluacion | Version | Resultado |
|---|---|---|
| 16 frases japonesas no vistas, CER medio | v1 | 6,6% (1,6% tras normalizar la notación de números y unidades) |
| 16 frases japonesas no vistas, CER normalizado | v2 | 1,0% |
| 16 frases japonesas no vistas, CER normalizado y UTMOS | v3 | 1,0% y 3,70 |
| 40 frases inglesas no vistas, WER | v3 | 2,8% (1 error léxico en 40 frases) |
| Demos japonesas (CER en kana) | v4 | 0,0% en ambas voces |
| Demos inglesas (4 frases, WER) | v4 | 0,00 en 3 de 4 frases; 1 error en M2 ("Hello" leído como "Fellow") |

Las muestras de la model card (4 frases, transcritas con Whisper small multilingüe y comparadas en espacio normalizado a kana) obtienen CER 0,0% en todas ellas con la versión actual. El autor señala que una muestra puntuada inicialmente con 29,2% era en su mayor parte un artefacto de la métrica y puntúa 0,0% tras normalizar la notación numérica en ambos lados.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; en GPU, el modelo float32 ocupa unos 18,2 MB de pesos, por lo que la VRAM necesaria es mínima (por debajo de 1 GB en cualquier configuración práctica).
- GPU recomendadas: no se especifican; cualquier GPU con soporte de PyTorch u ONNX Runtime es sobrada. El autor valida la inferencia en una máquina Linux solo con CPU.
- Cabe en cualquier GPU de consumo e incluso en CPU: el modelo se ejecuta más rápido que el tiempo real en CPU según el autor.
- Opciones de despliegue: PyTorch (`tiny-voca-ja.pt`), ONNX Runtime (`onnx/model.onnx`, opset 17), motor WASM con el binario int8 `tvoca.bin`, y la aplicación web `tiny-voca-ja-web`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no se publican cifras concretas; solo la afirmación cualitativa de velocidad superior al tiempo real en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| tiny-voca-ja (v4) | 4,5 M | ja, en (v4) | Apache-2.0 | PyTorch, ONNX, int8 | TTS japonés ultraligero, entrenado con voz sintética |
| tiny-voca (n4ze3m) | 4,54 M | en | no disponible en la informacion | no disponible en la informacion | Modelo original inglés del que deriva la arquitectura y la receta |
| Alternativas de TTS japones | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- El entrenamiento usa exclusivamente voz sintética generada con Qwen3-TTS; no contiene grabaciones de hablantes reales, lo que puede limitar la naturalidad y la variedad prosódica frente a modelos entrenados con voz humana.
- Las evaluaciones publicadas se basan en 16 frases japonesas y 40 inglesas; el propio autor advierte que no constituyen un benchmark y que los resultados deben interpretarse con cautela.
- El checkpoint v4 no funciona con el CLI estándar del repositorio, que apunta al front-end eSpeak de la v1: requiere el adaptador OJ (`frontend-swap/oj_frontend.py`) o la aplicación web. Los checkpoints v1 a v3 siguen disponibles en el historial de revisiones.
- La voz masculina M2 de la v3 presentaba un timbre áspero ("grainy") y fue reconstruida en la v4; en las demos inglesas de la v4 aún se observa un error de pronunciación ("Hello" leído como "Fellow").
- El autor atribuye los errores de lectura de fechas y números principalmente al front-end de procesamiento de texto y no al modelo, lo que implica que la calidad final depende de la corrección de pyopenjtalk-plus.
- Riesgo de alucinación no aplicable en el sentido habitual de los modelos de lenguaje, pero sí de pronunciación incorrecta o prosodia anómala en texto fuera de dominio.
- Licencia Apache-2.0: permite uso comercial y modificación con atribución; no se documentan restricciones adicionales.
- El modelo no soporta tool calling, agentes, visión ni audio de entrada; su alcance es exclusivamente la síntesis de voz.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gachimoto/tiny-voca-ja
- Dataset: https://huggingface.co/datasets/gachimoto/tiny-voca-ja
- Código (receta japonesa): https://github.com/gachimoto-code/tiny-voca-ja
- Proyecto original: https://github.com/n4ze3m/tiny-voca
- Modelo base en Hugging Face: https://huggingface.co/n4ze3m/tiny-voca
- Aplicación web: https://github.com/gachimoto-code/tiny-voca-ja-web
