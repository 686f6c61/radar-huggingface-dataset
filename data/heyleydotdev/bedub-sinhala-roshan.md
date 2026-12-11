# heyleydotdev/bedub-sinhala-roshan

## Resumen

Bedub Sinhala — Roshan es un modelo de síntesis de voz (text-to-speech) para cingalés (sinhala, código ISO `si`) exportado a formato ONNX. Se trata de una conversión del modelo original `dialoglk/SinhalaVITS-TTS-M2`, desarrollado por Dialog Axiata PLC y el Dialog–UoM Research Lab, y reempaquetado por el usuario `heyleydotdev` para su uso dentro de la aplicación de escritorio Bedub. El objetivo declarado es permitir la síntesis de voz local sin necesidad de un entorno Python.

El modelo emplea la arquitectura VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech), un sistema end-to-end que combina un codificador de texto, un predictor estocástico de duración y un decodificador basado en flujos normales inversos con un vocoder integrado. El grafo exportado tiene un tamaño de 113.883.168 bytes (aproximadamente 108,6 MiB) en fp32 y opera bajo opset 17 de ONNX.

La relevancia de esta ficha radica en que documenta un caso de exportación de un modelo TTS de bajo recurso lingüístico a un runtime portable (ONNX), lo que facilita su integración en aplicaciones de escritorio y su despliegue sin dependencias de PyTorch. El repositorio es de tamaño reducido (0,1 GB) y no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (end-to-end TTS con predictor estocástico de duración y decodificador por flujos) |
| Parametros totales | no disponible (el grafo ONNX ocupa 113.883.168 bytes en fp32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no procesa contexto conversacional) |
| Tipos de cuantizacion | no disponible (el artefacto publicado es fp32) |
| Idiomas soportados | cingalés (`si`) |
| Licencia | MPL-2.0 |
| Formato de pesos | ONNX (opset 17, fp32) y JSON de configuración |
| Tamano del repositorio | 0,1 GB |
| Entradas del grafo | IDs de texto, longitudes de texto, tres escalas de inferencia y dos ruidos aleatorios (predictor de duración y codificador de texto) |
| Modelo base | `dialoglk/SinhalaVITS-TTS-M2` (revisión `910605269fd5ab31177129458655d3c5a36b8529`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura VITS, un sistema de síntesis de voz end-to-end que integra en un único grafo el codificador de texto, el predictor estocástico de duración, el decodificador basado en flujos normales inversos y el vocoder. La exportación a ONNX conserva las dos fuentes de aleatoriedad del modelo original: el ruido del predictor estocástico de duración y el ruido del codificador de texto. Esto permite que, fijando las mismas semillas, la salida en ONNX sea determinista y coincida con la de PyTorch.

La paridad entre PyTorch y ONNX se verificó sobre una frase de prueba fija, obteniendo una correlación de Pearson de 1.000000 en el dominio log-mel, además de una comprobación por escucha. No se dispone de información sobre el volumen de datos de entrenamiento, la composición del corpus, ni sobre si se aplicaron técnicas de RLHF o ajuste por preferencias; la model card no detalla el proceso de entrenamiento del modelo original. La exportación se realizó con la herramienta `tools/export_onnx.py` del proyecto Bedub.

## Capacidades

- Síntesis de voz a partir de texto en cingalés, con salida de audio generada de forma end-to-end.
- Control de la duración y del ritmo mediante las tres escalas de inferencia expuestas como entradas del grafo.
- Reproducibilidad determinista: al fijar los dos ruidos de entrada se obtiene la misma señal de audio.
- Ejecución local sin Python, gracias al formato ONNX y a un runtime compatible con opset 17.
- Integración en aplicaciones de escritorio mediante el runtime de ONNX.
- No soporta tool calling, function calling, razonamiento multi-paso ni capacidades multimodales; es exclusivamente un modelo TTS.
- No dispone de modo de razonamiento (thinking) ni de procesamiento de visión o audio de entrada.

## Casos de uso

- Síntesis de voz en aplicaciones de escritorio: el grafo ONNX puede cargarse en un runtime nativo (ONNX Runtime) dentro de la app Bedub, eliminando la dependencia de Python y facilitando la distribución en Windows, macOS o Linux.
- Lectura de contenido en cingalés: integración en lectores de pantalla o lectores de artículos para convertir texto en audio con una voz natural, aprovechando que el modelo está entrenado específicamente para ese idioma.
- Generación de avisos y anuncios locutados: producción de mensajes de audio pregrabados para sistemas de megafonía, transporte público o atención telefónica en cingalés.
- Accesibilidad para personas con discapacidad visual: conversión de texto digital a voz en entornos donde no se dispone de conectividad o de servicios TTS en la nube.
- Prototipado de asistentes de voz: uso del modelo como componente TTS en un pipeline de asistente conversacional en cingalés, combinado con un ASR y un LLM independientes.
- Investigación en TTS de bajo recurso: el modelo sirve como referencia reproducible para comparar la calidad de síntesis en cingalés y para estudiar el efecto de la exportación a ONNX en la fidelidad de la señal.
- Generación de audio para contenido educativo: creación de materiales de aprendizaje de idiomas con pronunciación sintética controlable mediante las escalas de duración y ruido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica reportada es la correlación de Pearson de 1.000000 en log-mel entre la salida de PyTorch y la de ONNX sobre una frase de prueba fija, que mide paridad de exportación, no calidad de síntesis.

## Requisitos de hardware

- VRAM estimada para inferencia: el grafo fp32 ocupa aproximadamente 108,6 MiB, por lo que la huella de memoria es inferior a 0,5 GB en la mayoría de configuraciones.
- GPU recomendadas: cualquier GPU con soporte de ONNX Runtime, incluidas NVIDIA (CUDA), AMD (ROCm) e Intel (OpenVINO); también puede ejecutarse en CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (por ejemplo, GTX 1050, RTX 3050, RTX 4090) e incluso en CPU de gama media.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, Java, JavaScript), ONNX Runtime Web, y cualquier runtime compatible con opset 17. No se proporcionan artefactos GGUF ni integraciones con vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Parametros | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| bedub-sinhala-roshan | VITS | cingalés | no disponible (108,6 MiB fp32) | MPL-2.0 | ONNX | Hugging Face |
| dialoglk/SinhalaVITS-TTS-M2 | VITS | cingalés | no disponible | no disponible en esta ficha | PyTorch | Hugging Face |
| Otros modelos TTS multilingües (p. ej. VITS multilingüe) | VITS | varios | variable | variable | PyTorch/ONNX | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo sintetiza cingalés; no admite otros idiomas ni cambio de voz.
- No se han publicado métricas de calidad subjetiva (MOS) ni evaluaciones de naturalidad en la información disponible.
- Al ser una exportación de un modelo de terceros, cualquier sesgo o limitación del modelo original (`dialoglk/SinhalaVITS-TTS-M2`) se hereda en esta versión.
- La licencia MPL-2.0 permite uso comercial, pero exige que las modificaciones de los archivos cubiertos se distribuyan bajo la misma licencia y que se incluya el texto de la licencia; conviene revisar las obligaciones de atribución.
- El repositorio no registra descargas ni interacciones, lo que puede indicar una validación comunitaria limitada.
- No se proporcionan datos sobre el corpus de entrenamiento, por lo que no puede evaluarse la cobertura de vocabulario, acentos o dominios específicos.
- El modelo no es un LLM: no genera texto, no razona y no soporta herramientas ni agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/heyleydotdev/bedub-sinhala-roshan
- Modelo base: https://huggingface.co/dialoglk/SinhalaVITS-TTS-M2
- Revisión del modelo base: `910605269fd5ab31177129458655d3c5a36b8529`
- Documentación de ONNX Runtime: https://onnxruntime.ai/
- Especificación de ONNX opset 17: https://onnx.ai/onnx/versions/17/
