# gachimoto/tiny-voca-ja

## Resumen

tiny-voca-ja es un modelo de síntesis de voz (text-to-speech) para japonés desarrollado por el usuario gachimoto. Se trata de un reentrenamiento desde cero, no de un ajuste fino, del modelo inglés tiny-voca de Muhammed Nazeem (n4ze3m), manteniendo la misma arquitectura y receta de entrenamiento pero sustituyendo los datos por habla sintética en japonés. El modelo completo, incluido el generador de forma de onda, tiene 4.538.827 parámetros y produce audio mono a 24 kHz con dos voces: F2 (femenina) y M2 (masculina).

El modelo resuelve el problema de disponer de un TTS japonés extremadamente ligero que funciona más rápido que el tiempo real en CPU, sin necesidad de GPU. Se entrenó sobre aproximadamente 16,6 horas de voz sintética (16.321 clips) generada con Qwen3-TTS, sin grabaciones de hablantes reales. La versión actual del repositorio es la v3 (paso 134.000, publicada el 21 de noviembre de 2026), que añade lectura de inglés y texto mixto japonés-inglés mediante un front-end unificado denominado oj-en-1.

La relevancia del modelo reside en su tamaño reducido (18,2 MB en PyTorch, 21,4 MB en ONNX), su licencia Apache-2.0 y su capacidad de ejecutarse en entornos sin aceleración hardware, lo que lo hace adecuado para aplicaciones embebidas, asistentes locales y prototipos de accesibilidad. La evaluación reportada por el autor sobre 16 frases no vistas arroja un CER medio del 6,6% (1,0% tras normalización de numerales) en japonés y un WER del 2,8% en 40 frases inglesas no vistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neuronal derivada de tiny-voca (arquitectura original de n4ze3m); incluye generador de forma de onda |
| Parametros totales | 4.538.827 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | float32 (PyTorch y ONNX); no se documentan otras cuantizaciones |
| Idiomas soportados | Japonés (v1/v2); japonés, inglés y mixto ja-en (v3) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (.pt), ONNX (opset 17) |

## Arquitectura y entrenamiento

El modelo reutiliza la arquitectura y la receta del tiny-voca inglés de n4ze3m, pero se reentrena completamente sobre datos japoneses: no incorpora pesos preentrenados del modelo original. El inventario de fonemas crece de 76 a 84 símbolos (8 adiciones japonesas), lo que explica que el recuento de parámetros sea 1.536 superior al del modelo inglés (4.537.291 frente a 4.538.827). El modelo incluye el generador de forma de onda dentro de esos 4,5M de parámetros y produce salida mono a 24 kHz.

El entrenamiento se realizó sobre 16.321 clips de voz sintética generada con Qwen3-TTS, totalizando 16,6 horas, sin grabaciones de hablantes reales. La v1 se entrenó con un front-end basado en eSpeak NG (voz `ja`). La v2 (114.000 pasos, 20 de noviembre de 2026) se reentrenó con datos reanotados usando pyopenjtalk-plus para corregir errores de lectura de fechas y números, que el autor atribuye al front-end y no al modelo. La v3 (134.000 pasos, 21 de noviembre de 2026) añade datos de maestro en inglés y mixto ja-en, con front-end `oj-en-1` (pyopenjtalk-plus para japonés, eSpeak NG `en-us` para inglés). No se documenta uso de RLHF ni DPO.

## Capacidades

- Síntesis de voz en japonés con dos voces: F2 (femenina) y M2 (masculina).
- Salida de audio mono a 24 kHz.
- Lectura de texto inglés y mixto japonés-inglés en la versión v3 mediante el front-end `oj-en-1`.
- Ejecución más rápida que el tiempo real en CPU, sin GPU.
- Exportación a ONNX (opset 17) verificada contra el modelo PyTorch: para v1, diferencia máxima de forma de onda del 0,16% de la amplitud de pico; para v2, correlación 1,000000 y diferencia máxima de 0,0005; para v3, correlación 1,000000 en las cuatro entradas de prueba y diferencia máxima de 0,0021.
- Control de voz y velocidad (mencionado en las muestras: "el volumen y la velocidad se pueden cambiar libremente").
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo TTS, no un LLM).

## Casos de uso

- Lectura por voz de artículos y documentos en japonés: el modelo convierte texto japonés en audio a 24 kHz en CPU, adecuado para aplicaciones de accesibilidad y lectores de pantalla que necesitan funcionar sin GPU.
- Asistentes de voz locales y embebidos: con 4,5M de parámetros y 18,2 MB en float32, cabe en dispositivos con recursos limitados y se ejecuta más rápido que el tiempo real en CPU, lo que permite respuestas de voz en tiempo real en hardware modesto.
- Prototipado rápido de interfaces de voz en japonés: la licencia Apache-2.0 y la exportación ONNX facilitan la integración en aplicaciones web y móviles sin restricciones comerciales.
- Generación de audiolibros y contenido educativo en japonés: las dos voces (F2 y M2) permiten alternar narradores, y la velocidad ajustable ayuda en materiales de aprendizaje de idiomas.
- Sistemas de anuncios y avisos automatizados: lectura de fechas, horas y números (mejorada en v2 con pyopenjtalk-plus) para paneles informativos, transporte público o domótica.
- Aplicaciones bilingües japonés-inglés: la v3 lee texto mixto ja-en, útil en entornos turísticos, interfaces de atención al cliente o contenidos con terminología inglesa intercalada.
- Investigación en TTS de bajo coste: el repositorio incluye los registros completos de entrenamiento (metrics.jsonl, metrics-finetune-v2.jsonl, metrics-finetune-v3.jsonl) y el dataset sintético, lo que facilita la reproducibilidad y el estudio de modelos TTS minúsculos.

## Benchmarks y rendimiento

| Evaluación | Conjunto | Métrica | Resultado |
|---|---|---|---|
| Japonés, v1 | 16 frases no vistas | CER medio | 6,6% |
| Japonés, v1 | 16 frases no vistas | CER normalizado | 1,6% |
| Japonés, v2 | 16 frases no vistas | CER normalizado | 1,0% |
| Japonés, v2 | 16 frases no vistas | UTMOS | 3,70 |
| Japonés, v3 | 16 frases no vistas | CER normalizado | 1,0% |
| Japonés, v3 | 16 frases no vistas | UTMOS | 3,70 |
| Inglés, v3 | 40 frases no vistas | WER | 2,8% (1 error léxico real en 40 frases) |
| Muestras (4 frases) | Síntesis en CPU | CER (Whisper small, espacio normalizado en kana) | 0,0% en las cuatro |

Nota: el CER se calcula con transcripción de Whisper small multilingüe en un espacio normalizado en kana, de modo que las variantes de escritura kanji no cuentan como errores. El autor advierte que la evaluación de 16 frases no constituye un benchmark formal. La muestra 3 se puntuó inicialmente con 29,2% de CER, cifra que resultó ser un artefacto de puntuación y que baja a 0,0% al normalizar la notación numérica en ambos lados.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo funciona en CPU. En float32, los pesos ocupan 18,2 MB (PyTorch) o 21,4 MB (ONNX), por lo que la memoria necesaria es mínima.
- GPU recomendadas: no aplica; el autor reporta síntesis en una máquina Linux solo-CPU. Cualquier GPU moderna puede ejecutarlo, pero no es necesario.
- Cabe en cualquier GPU consumer e incluso en dispositivos embebidos; no se documentan requisitos mínimos de CPU.
- Opciones de despliegue: PyTorch (script `tiny-voca-speak` o `python -m tiny_voca.infer`), ONNX Runtime (modelo en `onnx/model.onnx`, opset 17) y la aplicación web tiny-voca-ja-web. El CLI estándar apunta al front-end eSpeak de v1 y rechaza el checkpoint v3 por desajuste de front-end; para v3 debe usarse el adaptador OJ (`frontend-swap/oj_frontend.py`) o la web.
- Latencia y throughput: el autor indica que el modelo funciona más rápido que el tiempo real en CPU, pero no publica cifras concretas de latencia ni de throughput.
- Dependencias: paquete del sistema `espeak-ng` y el código del repositorio de la receta japonesa.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Salida | Licencia | Ejecución en CPU | Disponibilidad |
|---|---|---|---|---|---|---|
| tiny-voca-ja (gachimoto) | 4,5M | ja, en (v3) | 24 kHz mono | Apache-2.0 | Sí, más rápido que tiempo real | Hugging Face, GitHub |
| tiny-voca (n4ze3m) | 4,5M (4.537.291) | en | No disponible en la información | No disponible en la información | Sí (modelo base del anterior) | Hugging Face, GitHub |
| Alternativas de TTS japonés de tamaño similar | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de datos de benchmarks comparativos con otros modelos TTS japoneses de tamaño similar; la comparación se limita al modelo base tiny-voca, del que se conocen el recuento de parámetros y la receta, pero no sus métricas.

## Limitaciones y advertencias

- El modelo se entrenó exclusivamente con voz sintética generada por Qwen3-TTS; no contiene grabaciones de hablantes reales, lo que puede limitar la naturalidad y la variedad prosódica frente a modelos entrenados con voz humana.
- Riesgo de errores de lectura en fechas, números y unidades: el autor atribuye la causa principal al front-end de procesamiento de lectura, no al modelo, y lo mitigó en v2 con pyopenjtalk-plus; aun así, persisten posibles fallos en textos no normalizados.
- La evaluación se basa en 16 frases japonesas y 40 inglesas no vistas; no es un benchmark exhaustivo y los resultados deben tomarse con cautela.
- El checkpoint v3 no es compatible con el CLI estándar (front-end eSpeak de v1); requiere el adaptador OJ o la aplicación web, lo que añade complejidad de integración.
- El modelo solo habla japonés en v1/v2; la cobertura de inglés y mixto llega con v3 y se limita al front-end `oj-en-1`.
- No se documentan sesgos específicos, pero al entrenarse con voz sintética de un generador concreto puede heredar características de ese generador.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las dependencias (espeak-ng, pyopenjtalk-plus) y sus propias licencias antes de distribuirlo en producción.
- No se documentan límites de longitud de texto de entrada ni comportamiento con textos muy largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gachimoto/tiny-voca-ja
- Dataset: https://huggingface.co/datasets/gachimoto/tiny-voca-ja
- Código (receta japonesa): https://github.com/gachimoto-code/tiny-voca-ja
- Proyecto original tiny-voca: https://github.com/n4ze3m/tiny-voca
- Modelo base en Hugging Face: https://huggingface.co/n4ze3m/tiny-voca
- Aplicación web: https://github.com/gachimoto-code/tiny-voca-ja-web
- Muestra de audio: https://huggingface.co/gachimoto/tiny-voca-ja/resolve/main/samples/s01_test.wav
