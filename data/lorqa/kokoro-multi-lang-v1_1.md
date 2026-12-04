# Lorqa/kokoro-multi-lang-v1_1

## Resumen

Kokoro-multi-lang-v1_1 es un paquete de modelo de síntesis de voz (text-to-speech) en formato ONNX preparado para su uso con la librería sherpa-onnx. No se trata de un modelo entrenado desde cero por Lorqa, sino de una redistribución del paquete `kokoro-multi-lang-v1_1` publicado originalmente por csukuangfj, que a su vez deriva del modelo base `hexgrad/Kokoro-82M-v1.1-zh`. Los pesos son idénticos a los del paquete original; el trabajo de Lorqa consiste en eliminar el directorio `espeak-ng-data/` y publicar una copia con estructura de directorios consistente entre Hugging Face y ModelScope.

El modelo base Kokoro-82M es un modelo TTS compacto de aproximadamente 82 millones de parámetros, diseñado para generar voz de alta calidad con un coste computacional muy bajo. Esta variante v1.1-zh incorpora soporte para chino mandarín (zh) e inglés (en). El paquete está pensado para inferencia en producción mediante sherpa-onnx, lo que permite desplegarlo en CPU sin dependencias de frameworks de deep learning pesados.

Su relevancia actual radica en que ofrece una alternativa ligera, con licencia Apache-2.0 y formato ONNX listo para producción, frente a sistemas TTS propietarios o modelos de mayor tamaño. El repositorio ocupa 0,4 GB e incluye pesos en precisión fp32. No se han publicado resultados de benchmarks ni métricas de calidad en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS Kokoro, detalles no especificados en la informacion) |
| Parametros totales | aproximadamente 82M (segun el nombre del modelo base Kokoro-82M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no generativo de texto) |
| Tipos de cuantizacion | fp32 (unica variante incluida en el paquete) |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (paquete sherpa-onnx) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo en la documentación proporcionada. El nombre del modelo base (Kokoro-82M) indica un tamaño de aproximadamente 82 millones de parámetros, lo que lo sitúa en la categoría de modelos TTS compactos. El paquete distribuido por Lorqa contiene los pesos en formato ONNX en precisión fp32, sin modificaciones respecto al paquete original de csukuangfj.

En cuanto al entrenamiento, no se han publicado en la información disponible datos sobre el número de tokens, la composición del dataset, ni si se aplicaron técnicas de RLHF o ajuste fino supervisado. La variante v1.1-zh del modelo base incorpora soporte multilingüe para chino e inglés, pero se desconoce el proceso concreto de adaptación lingüística. La innovación destacable de este paquete es operativa: a partir de sherpa-onnx v2 se elimina la dependencia de `espeak-ng-data/` y se utilizan diccionarios internos (`lexicon-*.txt`), lo que simplifica el despliegue.

## Capacidades

- Síntesis de voz (text-to-speech) en chino mandarín e inglés.
- Generación de audio a partir de texto con pesos en formato ONNX optimizados para inferencia.
- Ejecución mediante sherpa-onnx, lo que permite despliegue en CPU sin frameworks de deep learning adicionales.
- Uso de diccionarios internos (`lexicon-*.txt`) para el procesamiento fonético, sin necesidad de espeak-ng.
- Compatibilidad con el ecosistema sherpa-onnx para integración en pipelines de audio.
- No se ha documentado soporte de tool calling, agentes, razonamiento multi-paso ni otras capacidades generativas, al tratarse de un modelo TTS.

## Casos de uso

- Lectura de artículos y documentos: el modelo puede convertir texto en audio en chino e inglés para aplicaciones de accesibilidad o lectura automatizada, gracias a su formato ONNX ligero y su ejecución en CPU.
- Asistentes de voz para dispositivos embebidos: al ocupar 0,4 GB y ejecutarse con sherpa-onnx, es adecuado para sistemas con recursos limitados que necesiten síntesis de voz local sin conexión.
- Generación de audiolibros y pódcasts: permite sintetizar grandes volúmenes de texto en dos idiomas con un coste computacional bajo, integrándose en pipelines de producción de audio.
- Sistemas de atención al cliente con respuesta hablada: se puede combinar con un motor de diálogo para generar respuestas de voz en tiempo real en inglés o chino.
- Localización de contenido multimedia: facilita la creación de versiones de audio en chino e inglés de vídeos, tutoriales o materiales formativos.
- Pruebas de integración en aplicaciones móviles: el formato ONNX y la librería sherpa-onnx permiten incorporar TTS en apps Android o iOS sin depender de servicios en la nube.
- Prototipado rápido de interfaces de voz: investigadores y desarrolladores pueden desplegar el modelo en local para experimentar con síntesis de voz multilingüe sin infraestructura GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido habitual; al ser un modelo de 82M de parámetros en fp32, los pesos ocupan aproximadamente 0,33 GB (82M × 4 bytes), y el paquete completo 0,4 GB.
- GPU recomendadas: no se especifican; el modelo está diseñado para ejecutarse en CPU mediante sherpa-onnx, por lo que no requiere GPU dedicada.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de memoria libre, aunque su uso típico es en CPU.
- Opciones de despliegue: sherpa-onnx (librería principal), con soporte para integración en aplicaciones C++, Python, Android, iOS y WebAssembly según el ecosistema de sherpa-onnx.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Se puede mencionar que el modelo base Kokoro-82M compite con otros modelos TTS ligeros como VITS o Piper, pero no se han facilitado datos de rendimiento, contexto ni licencia de estos para establecer una comparación rigurosa. Por tanto, la comparativa se considera no disponible.

## Limitaciones y advertencias

- Solo soporta chino e inglés; no se ha documentado soporte para otros idiomas.
- Al ser un modelo TTS, no genera texto ni razona; su única función es convertir texto en audio.
- No se han publicado métricas de calidad (MOS, inteligibilidad, naturalidad) en la información disponible, por lo que se desconoce su rendimiento real frente a alternativas.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base original (hexgrad/Kokoro-82M-v1.1-zh) y del paquete de csukuangfj.
- El paquete elimina `espeak-ng-data/`, lo que requiere sherpa-onnx v2 o superior; versiones anteriores pueden no ser compatibles.
- No se ha documentado el comportamiento del modelo ante textos con caracteres especiales, números o abreviaturas, lo que puede afectar a la calidad de la síntesis en producción.
- Riesgo de alucinación no aplica en el sentido de generación de texto, pero podría producirse una pronunciación incorrecta en palabras fuera del vocabulario o en contextos ambiguos.

## Enlaces

- Hugging Face: https://huggingface.co/Lorqa/kokoro-multi-lang-v1_1
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M-v1.1-zh
- Paquete original: https://huggingface.co/csukuangfj/kokoro-multi-lang-v1_1
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
