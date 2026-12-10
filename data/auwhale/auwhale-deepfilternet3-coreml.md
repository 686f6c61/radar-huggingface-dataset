# AuWhale/auwhale-deepfilternet3-coreml

## Resumen

AuWhale DeepFilterNet3 Core ML es una conversión al formato Core ML de Apple del modelo DeepFilterNet3, un sistema de mejora de voz y supresión de ruido de fondo orientado a inferencia de baja latencia. Lo publica el usuario AuWhale como componente de su aplicación de dictado y transcripción local para macOS, y está pensado para ejecutarse sobre el Apple Neural Engine (ANE) o la GPU integrada de los chips de la serie M.

El modelo resuelve un problema muy concreto: limpiar la señal de micrófono en tiempo real antes de pasarla a un motor de reconocimiento de voz, eliminando ruido estacionario y no estacionario sin introducir latencia perceptible. Frente a la implementación original en PyTorch/ONNX, esta versión empaqueta los pesos en un `.mlmodelc` compilado de aproximadamente 4,2 MB, junto con la configuración y las constantes DSP auxiliares (banco de filtros ERB), de modo que la app no necesita dependencias de Python ni de frameworks de inferencia externos.

Es relevante ahora porque el ecosistema de aplicaciones locales de audio en Apple Silicon carece de conversiones Core ML bien documentadas de modelos de mejora de voz del estado del arte, y porque DeepFilterNet3 es una referencia habitual en denoising en tiempo real con presupuesto computacional muy ajustado. La ficha se limita a lo declarado en la model card; no hay información publicada sobre parámetros, contexto ni benchmarks en el repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DeepFilterNet3 (red neuronal con filtrado profundo en el dominio de la frecuencia; detalles internos no disponibles en la model card) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio en streaming, no de texto) |
| Tipos de cuantización | no disponible; se distribuye un `.mlmodelc` compilado (precisión interna no declarada) |
| Idiomas soportados | no disponible (procesamiento de señal de audio independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | Core ML compilado (`.mlmodelc`) dentro de `deepfilternet3_coreml.zip`, más `config.json` y `auxiliary.npz` |

## Arquitectura y entrenamiento

DeepFilterNet3 es un modelo de mejora de voz que combina un front-end espectral con un módulo de filtrado profundo (deep filtering) que opera sobre componentes de frecuencia concretas para reconstruir la señal limpia. La conversión de AuWhale no reentrena el modelo: parte de la implementación de referencia de Rikorose y la traduce a Core ML para aprovechar el ANE y la GPU de Apple Silicon. El paquete incluye el modelo compilado, un `config.json` con la configuración y un `auxiliary.npz` con el banco de filtros ERB y constantes DSP necesarias para el preprocesado y postprocesado de la señal.

No se declaran en la model card datos sobre el número de tokens o horas de entrenamiento, la composición del dataset, ni si hubo etapas de ajuste fino o RL. La innovación destacable es de despliegue, no de modelado: empaquetar un denoiser de streaming en un artefacto Core ML autocontenido, ejecutable en el Neural Engine, con un tamaño de 4,2 MB que permite incluirlo en una app de escritorio sin dependencias pesadas.

## Capacidades

- Supresión de ruido de fondo en señal de voz, incluyendo ruido estacionario y no estacionario.
- Mejora de voz en streaming con latencia baja, adecuada para procesamiento en tiempo real.
- Ejecución nativa en Apple Silicon mediante Core ML, con uso del Neural Engine o de la GPU.
- Procesamiento local y offline, sin envío de audio a servidores externos.
- Integración en pipelines de audio-a-audio (pipeline declarado: `audio-to-audio`).
- No soporta generación de texto, razonamiento, código, tool calling ni agentes; es un componente puramente de procesamiento de señal.
- Capacidades multilingües no aplicables: el denoising es independiente del idioma de la voz.

## Casos de uso

- Dictado por voz en macOS: el modelo limpia la señal del micrófono antes de pasarla al motor de reconocimiento, lo que reduce errores de transcripción en entornos ruidosos como oficinas o cafeterías.
- Reuniones y videollamadas: se puede insertar como etapa de preprocesado en la captura de audio de la app para eliminar ventiladores, teclados y ruido de fondo antes de codificar la señal.
- Notas de voz y grabación de podcasts: limpieza posterior o en tiempo real de grabaciones domésticas donde no se dispone de un micrófono profesional ni de tratamiento acústico.
- Asistentes de voz locales: al ejecutarse sobre el ANE sin depender de la nube, encaja en asistentes que deben funcionar offline y con requisitos de privacidad estrictos.
- Transcripción de reuniones con hablantes en movilidad: la baja latencia permite limpiar la señal mientras se transcribe, sin acumular buffers grandes.
- Preprocesado para modelos de reconocimiento de voz o diarización: mejora la relación señal-ruido de entrada y suele traducirse en menores tasas de error en los sistemas posteriores.
- Aplicaciones de accesibilidad: mejora de la inteligencia de la voz captada por micrófonos de dispositivos para personas con dificultades auditivas o de habla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Ejecución sobre Apple Silicon (serie M1, M2, M3, M4 y posteriores) mediante Core ML; el ANE o la GPU se seleccionan según la política de Core ML.
- Tamaño del modelo compilado de aproximadamente 4,2 MB, por lo que la huella de memoria es muy reducida en comparación con modelos de voz generativos.
- No requiere GPU dedicada ni VRAM de tarjetas NVIDIA; no está pensado para CUDA.
- Despliegue mediante Core ML directamente en la app (Xcode, `coremltools` para inspección), sin necesidad de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la model card; por el diseño de streaming de DeepFilterNet3 se espera latencia de milisegundos, pero no se aportan cifras verificables.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| AuWhale DeepFilterNet3 Core ML | Denoising de voz (Core ML) | ~4,2 MB (compilado) | MIT | Hugging Face | Conversión para Apple Silicon; sin benchmarks publicados |
| DeepFilterNet3 original (Rikorose) | Denoising de voz (PyTorch/ONNX) | no disponible | MIT / Apache-2.0 | GitHub y Hugging Face | Implementación de referencia; requiere runtime Python/ONNX |
| RNNoise | Denoising de voz (C) | muy pequeño (del orden de cientos de KB) | BSD-3 | GitHub | Clásico en tiempo real, calidad inferior en ruido no estacionario según la literatura |
| Demucs / Denoiser (Meta) | Separación y denoising | decenas de MB | MIT | GitHub | Orientado a separación de fuentes, más pesado y no específico de streaming |

La comparación cuantitativa de calidad (PESQ, STOI, DNSMOS) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No hay benchmarks ni métricas de calidad publicadas en el repositorio; la evaluación cualitativa queda a cargo del integrador.
- El repositorio muestra 0 descargas y 0 likes, y el tamaño del repo figura como 0,0 GB pese a que la model card describe un archivo ZIP; conviene verificar la integridad de los artefactos antes de usarlos en producción.
- La model card no detalla la precisión numérica del `.mlmodelc` ni el proceso de conversión, por lo que puede haber diferencias de calidad respecto al modelo original en PyTorch.
- Dependencia de la plataforma Apple: no es portable a Linux, Windows ni Android sin reconversión.
- Riesgo de sobre-supresión o artefactos musicales en voces muy débiles o en ruidos no vistos durante el entrenamiento; no se documentan evaluaciones al respecto.
- La licencia MIT del artefacto conviene contrastarla con las licencias del modelo original (MIT / Apache-2.0) y de los datos de entrenamiento, no detalladas en la model card.
- No apto para tareas de generación de texto, razonamiento ni agentes; su ámbito es exclusivamente el procesamiento de audio.

## Enlaces

- Hugging Face: https://huggingface.co/AuWhale/auwhale-deepfilternet3-coreml
- DeepFilterNet (repositorio original de Rikorose): no disponible en la información proporcionada
- Paper de DeepFilterNet: no disponible en la información proporcionada
- Blog o demo de AuWhale: no disponible en la información proporcionada
