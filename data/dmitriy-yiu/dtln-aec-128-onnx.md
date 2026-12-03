# Dmitriy-yiu/dtln-aec-128-onnx

## Resumen

DTLN-aec (128 units) en ONNX es un modelo de cancelación de eco acústico (AEC, *acoustic echo cancellation*) derivado del trabajo DTLN-aec de Nils L. Westhausen. No es un modelo de lenguaje ni un sistema multimodal: es una red neuronal de procesamiento de señal de audio en tiempo real pensada para eliminar el eco que se produce cuando el altavoz de un dispositivo (móvil, altavoz inteligente, portátil) realimenta el micrófono. Este repositorio en concreto es un espejo en formato ONNX del modelo original, convertido por el proyecto fastrepl/anarlog y publicado por el usuario Dmitriy-yiu.

El modelo trabaja a 16 kHz con bloques de 512 muestras y un desplazamiento (*shift*) de 128 muestras, lo que lo hace apto para inferencia en streaming con baja latencia. Se compone de dos etapas en cascada: la primera opera en el dominio de la frecuencia sobre las magnitudes del micrófono y de la señal de referencia (*loopback*) para estimar una máscara, y la segunda refina la señal enmascarada en el dominio del tiempo. Ambas etapas usan capas LSTM con estado persistente entre bloques.

La relevancia de este artefacto es práctica: al estar exportado a ONNX y con un tamaño total de unos 7,3 MB, puede desplegarse con ONNX Runtime en CPU, en el navegador o en dispositivos embebidos sin depender de frameworks de deep learning pesados. Es útil para desarrolladores que necesitan integrar AEC en pipelines de videollamada, asistentes de voz o grabación, aunque conviene señalar que el repositorio no incluye documentación adicional más allá de la model card y que no se han publicado métricas de rendimiento propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DTLN (dual-stage LSTM), dos etapas: máscara en dominio frecuencial + refinado en dominio temporal |
| Parametros totales | no disponible (tamaños de archivo: 2.004.506 y 5.285.219 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; procesa bloques de 512 muestras con shift de 128 a 16 kHz |
| Tipos de cuantizacion | no disponible (pesos ONNX sin cuantizar indicados) |
| Idiomas soportados | no disponible (procesamiento de señal, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | ONNX (dos ficheros: model_128_1.onnx y model_128_2.onnx) |

## Arquitectura y entrenamiento

DTLN-aec sigue la arquitectura DTLN (*Dual-signal Transformation LSTM Network*), un esquema en dos etapas. La primera etapa recibe las magnitudes espectrales del micrófono y de la señal de referencia (loopback) junto con el estado LSTM y produce una máscara que se aplica al espectro del micrófono. La segunda etapa trabaja en el dominio del tiempo sobre el bloque enmascarado, su estado LSTM y el bloque de loopback, refinando la estimación para reducir artefactos. El estado LSTM se propaga entre bloques, lo que permite un procesamiento continuo en streaming.

La variante aquí publicada corresponde a la configuración de 128 unidades del repositorio original. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste fino adicionales; estos datos deben consultarse en el repositorio y el paper originales de DTLN-aec. La conversión a ONNX la realizó fastrepl/anarlog y los ficheros publicados son idénticos byte a byte a los de ese commit, con los hashes SHA-256 indicados en la model card.

## Capacidades

- Cancelación de eco acústico en tiempo real a 16 kHz con procesamiento por bloques de 512 muestras y shift de 128.
- Uso de señal de referencia (*loopback*) además de la señal del micrófono, lo que permite distinguir el eco del habla local.
- Procesamiento con estado LSTM persistente entre bloques, adecuado para streaming continuo.
- Ejecución mediante ONNX Runtime en CPU y potencialmente en otros backends compatibles con ONNX.
- No incluye generación de texto, razonamiento, código, visión ni tool calling; es exclusivamente un modelo de procesamiento de señal.
- No se documentan capacidades multilingües ni modos especiales (thinking, audio, visión) más allá del propio procesamiento de audio.

## Casos de uso

- Videollamadas y conferencias web: integrar el modelo en el pipeline de captura del micrófono para eliminar el eco del altavoz cuando el usuario no usa auriculares, aprovechando el procesamiento por bloques de baja latencia.
- Asistentes de voz en altavoces inteligentes: suprimir la realimentación entre el altavoz y el micrófono durante la reproducción de respuestas, usando la señal de loopback como referencia.
- Grabación de reuniones en salas: limpiar la señal captada por micrófonos de sala que recogen tanto a los hablantes como la salida de los altavoces.
- Aplicaciones móviles y de escritorio con ONNX Runtime: desplegar el modelo en cliente sin dependencias de frameworks de deep learning, dado su tamaño reducido (unos 7,3 MB en total).
- Sistemas embebidos y dispositivos de borde: ejecutar en hardware limitado gracias a la arquitectura LSTM ligera y al formato ONNX.
- Preprocesado para pipelines de ASR (reconocimiento automático del habla): reducir el eco antes de alimentar un motor de transcripción, mejorando la calidad de la señal de entrada.
- Herramientas de comunicación en navegador: usar ONNX Runtime Web para AEC en el cliente sin enviar audio a servidores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas objetivas (ERLE, PESQ, STOI u otras) ni comparaciones cuantitativas con alternativas.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo es lo bastante pequeño (unos 7,3 MB de pesos) como para ejecutarse en CPU sin GPU.
- GPU recomendadas: no requiere GPU; cualquier GPU compatible con ONNX Runtime puede usarse, pero no es necesario.
- Cabe en GPU de consumo: sí, con margen amplio, aunque el despliegue típico es en CPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, JavaScript/Web), y cualquier runtime compatible con ONNX.
- Latencia y throughput estimados: no disponibles en la información proporcionada; la configuración de bloque 512/shift 128 a 16 kHz implica un tamaño de bloque de 32 ms y un avance de 8 ms, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto/bloque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DTLN-aec 128 (este) | DTLN, dos etapas LSTM | ~7,3 MB ONNX | 512 muestras, shift 128, 16 kHz | MIT | Hugging Face |
| DTLN-aec original (Westhausen) | DTLN, dos etapas LSTM | no disponible | 512/128, 16 kHz | MIT | GitHub |
| Conversión fastrepl/anarlog | DTLN en ONNX | idéntica a este repo | 512/128, 16 kHz | MIT | GitHub |
| Otras soluciones AEC (p. ej. WebRTC AEC) | Procesamiento DSP clásico | no aplica | no disponible | BSD/varias | Librerías |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo de procesamiento de señal, no un modelo de lenguaje: no genera texto ni responde a instrucciones.
- No se documentan sesgos, pero al ser un sistema de audio puede comportarse de forma desigual con distintos tipos de micrófono, entornos y niveles de ruido.
- Riesgo de artefactos o distorsión en la señal cuando la estimación de eco es imperfecta; no se aportan métricas de calidad.
- Restricción de licencia: MIT permite uso comercial, pero deben conservarse los avisos de copyright de DTLN-aec y de la conversión anarlog.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; es un espejo reciente (creado el 28 de noviembre de 2026) sin validación comunitaria.
- No se especifican requisitos de normalización de entrada, formato exacto de los tensores ni script de inferencia en la model card; hay que remitirse al repositorio original.
- La fecha de creación indicada (2026) es futura respecto a la fecha habitual de consulta; conviene verificar la integridad de los ficheros con los hashes publicados.

## Enlaces

- Hugging Face: https://huggingface.co/Dmitriy-yiu/dtln-aec-128-onnx
- Repositorio original DTLN-aec: https://github.com/breizhn/DTLN-aec
- Conversión anarlog: https://github.com/fastrepl/anarlog/tree/b14809dcd80fe80c5158c8a9f5a19fa173878b12/crates/aec/data/models
