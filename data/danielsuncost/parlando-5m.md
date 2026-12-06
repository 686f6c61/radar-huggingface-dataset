# DanielSuncost/parlando-5m

## Resumen

Parlando-5M es un modelo de síntesis de voz (text-to-speech) en inglés desarrollado por DanielSuncost, primer y más pequeño miembro de la familia Parlando. Su rasgo diferencial es una capa de control de prosodia basada en etiquetas tipo SSML: permite enfatizar palabras concretas, subir o bajar el tono en semitonos, alargar o acortar sílabas, insertar pausas de duración determinada y aplicar doce "entregas" (neutral, happy, sad, angry, loud, soft, slow, fast, tender, excited, tired, whisper) que pueden mezclarse entre sí.

El modelo completo, incluido el generador de forma de onda, suma 4.543.344 parámetros y produce audio mono a 24 kHz. Su reducido tamaño le permite ejecutarse en una única hebra de CPU a velocidades muy superiores al tiempo real (unas 80 veces en PyTorch, 35 con ONNX Runtime y entre 10 y 20 veces dentro de un navegador), lo que lo sitúa en la categoría de TTS embebible y de bajos recursos.

Es relevante para desarrolladores que necesitan voz sintética expresiva sin infraestructura GPU: aplicaciones web, sistemas de accesibilidad, prototipado rápido de interfaces conversacionales o generación de audio en el propio dispositivo. No incluye pesos preentrenados de terceros y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo TTS extremo a extremo con generador de forma de onda integrado; detalles de capas no publicados) |
| Parametros totales | 4.543.344 (4,5 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada por frase con etiquetas de prosodia) |
| Tipos de cuantizacion | float32 (PyTorch y ONNX) y float16 en almacenamiento con conversión a float32 en carga (ONNX fp16) |
| Idiomas soportados | Inglés (inglés americano) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (.pt), ONNX (opset 17) en float32 y fp16 |
| Voces | EN_F1 (femenina cálida, grave), EN_F2 (femenina más brillante), EN_M1 (masculina profunda) |
| Frecuencia de salida | 24 kHz mono |
| Entregas | neutral, happy, sad, angry, loud, soft, slow, fast, tender, excited, tired, whisper |
| Fonemizador | dizione |
| Pesos preentrenados de terceros | Ninguno |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna (tipo de encoder de texto, predictor acústico, vocoder ni número de capas). La model card únicamente indica que el modelo integra el generador de forma de onda en el mismo grafo de 4,5 M de parámetros y que la entrada de texto se convierte a fonemas mediante el fonemizador dizione antes de la síntesis.

El control de prosodia se ejerce mediante etiquetas en el texto de entrada: `emph`, `pitch` (en semitonos), `length` (factor de duración), `rate`, `pause` (en milisegundos), `long`, `whisper` y las doce entregas combinables. No se han publicado datos sobre volumen de entrenamiento, composición del corpus, uso de RLHF/DPO ni innovaciones técnicas de decodificación. La model card afirma explícitamente que no incorpora pesos preentrenados de otros modelos.

## Capacidades

- Síntesis de voz en inglés americano con tres voces (dos femeninas y una masculina).
- Control fino de prosodia por palabra o sílaba: énfasis, tono en semitonos, duración, velocidad y pausas.
- Doce estilos de entrega combinables entre sí (por ejemplo, whisper con rate lento).
- Efectos directos sobre la voz: respiración y susurro.
- Entrada con marcado tipo SSML y fonemización automática mediante dizione.
- Ejecución en CPU de una sola hebra, incluida dentro de un navegador web.
- Exportación a ONNX para despliegue ligero.
- No soporta tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso: es exclusivamente un modelo TTS.

## Casos de uso

- Síntesis de voz en el navegador: el modelo ONNX fp16 (14,7 MB) puede cargarse en una página web y generar audio a 10-20 veces el tiempo real en un solo hilo de CPU, sin servidor de inferencia dedicado.
- Lectura de artículos con énfasis semántico: usando las etiquetas `emph` y `pitch` se puede resaltar la palabra clave de cada frase, útil en lectores de pantalla y aplicaciones de accesibilidad.
- Asistentes de voz para dispositivos embebidos: con 4,5 M de parámetros y ejecución en CPU, cabe en Raspberry Pi o hardware similar donde no hay GPU.
- Generación de audiolibros y pódcast de prototipo: las doce entregas y el control de pausas permiten variar el tono narrativo entre pasajes sin cambiar de voz.
- Señalética y anuncios automatizados: la entrega "loud" con pausas controladas sirve para mensajes de megafonía o avisos en estaciones y aeropuertos.
- Pruebas de interfaz conversacional: generación rápida de diálogos de prueba con distintas emociones para validar el diseño de un producto de voz antes de contratar un TTS comercial.
- Contenido de susurro o ASMR: la etiqueta `whisper` combinada con `rate` lento permite producir audio íntimo o de meditación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta métricas de velocidad:

| Métrica | Valor |
|---|---|
| Velocidad en PyTorch, 1 hebra de CPU | ~80× tiempo real |
| Velocidad en PyTorch, 4 hebras de CPU | ~200× tiempo real |
| Velocidad con ONNX Runtime | ~35× tiempo real |
| Velocidad en navegador | 10-20× tiempo real |

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo pesa 18,2 MB en float32 y 14,7 MB en ONNX fp16.
- GPU recomendadas: no aplica; el diseño está orientado a CPU.
- Cabe en cualquier GPU de consumo, pero no es necesario usarla.
- Despliegue: PyTorch nativo (`parlando.pt`), ONNX Runtime (`onnx/model.onnx` o `onnx/model.fp16.onnx`, opset 17) y ejecución en navegador con el modelo fp16.
- Latencia y throughput: ~80× tiempo real en una hebra de CPU con PyTorch; ~35× con ONNX Runtime; 10-20× en navegador.
- Almacenamiento: repositorio completo de 0,1 GB, incluidos el fonemizador (5,4 MB) y las muestras de audio.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. Como referencia cualitativa, los TTS neuronales habituales (Piper, Coqui TTS, Kokoro) manejan órdenes de magnitud de parámetros superiores y suelen requerir más recursos, pero no se dispone de cifras verificables para establecer una comparación rigurosa.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Parlando-5M | 4,5 M | No disponible | Apache-2.0 | Hugging Face, ONNX, navegador |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo inglés americano; no soporta otros idiomas ni acentos.
- Solo tres voces fijas (EN_F1, EN_F2, EN_M1); no hay clonación de voz ni voces personalizadas.
- Modelo muy pequeño (4,5 M de parámetros): la calidad y naturalidad serán inferiores a la de TTS neuronales de mayor tamaño; no se han publicado evaluaciones MOS.
- No se han documentado sesgos específicos, pero al entrenarse presumiblemente con voces concretas puede reproducir sesgos de prosodia o de género asociados a esas voces.
- Riesgo de pronunciación incorrecta en palabras fuera del vocabulario o nombres propios, al depender del fonemizador dizione.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones de los datos de entrenamiento, no publicadas.
- No es un modelo de propósito general: no genera texto, no razona y no admite entradas multimodales.
- La información sobre arquitectura y entrenamiento es escasa; para producción conviene validar la calidad con muestras propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DanielSuncost/parlando-5m
- Repositorio de código: https://github.com/DanielSuncost/parlando
- Demo: https://www.suncostlabs.com/parlando
- Fonemizador dizione: https://github.com/n4ze3m/dizione
