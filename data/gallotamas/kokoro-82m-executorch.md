# gallotamas/Kokoro-82M-ExecuTorch

## Resumen

Kokoro-82M-ExecuTorch es una exportación del modelo de síntesis de voz hexgrad/Kokoro-82M al formato ExecuTorch, optimizada para su ejecución en dispositivos móviles a través de la librería react-native-executorch. Lo publica el usuario gallotamas como artefacto de despliegue para la aplicación Scan & Listen, no como un modelo entrenado desde cero. El resultado son dos programas ExecuTorch (un predictor de duraciones y un sintetizador) cuantizados a int8 dinámico con el backend XNNPACK.

El modelo base Kokoro-82M es un TTS compacto de 82 millones de parámetros que destaca por su relación calidad/tamaño y su licencia permisiva. Esta exportación preserva esa filosofía: ocupa apenas 0,1 GB en el repositorio y está pensada para inferencia en tiempo real en hardware móvil de gama media-alta, con un factor de tiempo real de 0,47-0,51 en un Galaxy S21.

Su relevancia radica en demostrar que un TTS de calidad puede ejecutarse íntegramente en el dispositivo (on-device) sin depender de la nube, con memoria pico de aproximadamente 1,1 GB y latencia de primer audio en torno a 1,2 segundos. Solo soporta inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TTS neuronal (Kokoro-82M) exportado a ExecuTorch con backend XNNPACK; dos programas: duration_predictor y synthesizer |
| Parámetros totales | 82 M (modelo base Kokoro-82M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (TTS); entrada de texto por fragmentos |
| Tipos de cuantización | int8 dinámico (XNNPACK qd8) en pesos lineales y convolucionales, redondeo al más cercano; conv_post del vocoder y predictor F0/energía en fp32 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | .pte (ExecuTorch) |
| Tamaño de los programas | duration_predictor.pte: 37,8 MB; synthesizer.pte: 110,7 MB |
| Versión ExecuTorch | 1.4.1 |
| Revisión del modelo base | f3ff3571791e39611d31c381e3a41a3af07b4987 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo Kokoro-82M de hexgrad, un sistema de síntesis de voz neuronal de 82 millones de parámetros. Esta publicación no entrena el modelo: toma la revisión f3ff357 del modelo base y la exporta a ExecuTorch mediante la herramienta `tools/model-export` del repositorio Scan & Listen, construida sobre la exportación Apache-2.0 de FUTO (lee-futo/Kokoro-82M-executorch). El pipeline se divide en dos programas independientes, cada uno con un método `forward` y un `get_model_schema` embebido: un predictor de duraciones (37,8 MB) y un sintetizador (110,7 MB).

La innovación técnica principal es la cuantización selectiva. Se aplica int8 dinámico a los pesos lineales y convolucionales, pero se mantienen en fp32 la capa final `conv_post` del vocoder y el predictor de F0/energía, que representan en torno al 1,5 % de las multiplicaciones-suma. El motivo es concreto: `conv_post` alimenta una exponencial donde el redondeo a int8 se percibía como un siseo audible. El ruido del vocoder se genera con un búfer fijo de un segundo, lo que hace la salida determinista. Los datos de entrenamiento originales del modelo base no se detallan en la información disponible.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés a partir de texto, con control de duraciones fonéticas.
- Fonemización delegada a la librería react-native-executorch (configuración `models.textToSpeech.KOKORO.EN_US`), no incluida en los programas exportados.
- Salida determinista: el ruido del vocoder es un búfer fijo de un segundo.
- Selección de voces mediante los recursos propios de la librería (no se incluyen en este repositorio).
- Ejecución on-device en móvil mediante ExecuTorch con backend XNNPACK.
- No soporta tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso; es exclusivamente un modelo de síntesis de voz.

## Casos de uso

- Lectura de artículos y documentos en apps móviles: integrado en react-native-executorch con la configuración Kokoro, permite convertir texto en voz en el dispositivo sin enviar contenido a servidores externos, lo que protege la privacidad del usuario.
- Accesibilidad para personas con discapacidad visual: un lector de pantalla on-device con latencia de primer audio de aproximadamente 1,2 segundos y factor de tiempo real cercano a 0,5 resulta viable para navegación continua por menús e interfaces.
- Audiolibros y podcasts generados localmente: el modelo sintetiza fragmentos de texto de forma determinista, lo que facilita la regeneración reproducible de capítulos sin variaciones aleatorias entre ejecuciones.
- Aprendizaje de idiomas: reproducción de pronunciación inglesa en apps educativas, con la advertencia de que solo cubre inglés y las voces dependen de la librería anfitriona.
- Asistentes de voz offline: al no requerir conexión, encaja en escenarios de conducción, zonas sin cobertura o entornos con requisitos de confidencialidad.
- Prototipado de interfaces de voz en React Native: los dos programas `.pte` se cargan sustituyendo `modelPaths` en la configuración de la librería, lo que permite validar experiencias de TTS en dispositivos reales con un consumo de memoria pico de aproximadamente 1,1 GB.

## Benchmarks y rendimiento

| Métrica | Resultado |
|---|---|
| Diferencia de duraciones frente a fp32 | 0,02 frames de media |
| Distancia log-mel del sintetizador frente a fp32 | 0,97 dB (referencia fp32 contra sí misma con otro ruido: 0,43 dB) |
| Test de escucha a ciegas | Sin ruido audible |
| Factor de tiempo real en Galaxy S21 (Exynos 2100) | 0,47-0,51 (exportación fp32: aproximadamente 1,25) |
| Latencia de primer audio | aproximadamente 1,2 s con primer fragmento corto |
| Memoria pico | aproximadamente 1,1 GB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K y similares) en la información disponible, ya que no aplican a un modelo TTS.

## Requisitos de hardware

- Memoria pico en dispositivo medida: aproximadamente 1,1 GB durante la inferencia en un Galaxy S21 (Exynos 2100).
- Tamaño conjunto de los programas: aproximadamente 148,5 MB (37,8 MB + 110,7 MB).
- Diseñado para SoC móviles; el rendimiento medido corresponde a un Exynos 2100 con factor de tiempo real de 0,47-0,51.
- VRAM en GPU de escritorio: no disponible; el artefacto está orientado a ExecuTorch/XNNPACK, no a CUDA.
- Despliegue previsto: react-native-executorch 0.11 con ExecuTorch 1.4.1 y backend XNNPACK. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este formato.
- Throughput: no disponible más allá del factor de tiempo real medido.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato | Idiomas | Licencia | Observaciones |
|---|---|---|---|---|---|
| gallotamas/Kokoro-82M-ExecuTorch | 82 M | .pte (ExecuTorch, int8) | en | Apache-2.0 | Exportación móvil determinista; RTF 0,47-0,51 en Exynos 2100 |
| hexgrad/Kokoro-82M | 82 M | safetensors (PyTorch) | en | Apache-2.0 | Modelo base original; requiere runtime PyTorch |
| lee-futo/Kokoro-82M-executorch | 82 M | ExecuTorch | en | Apache-2.0 | Exportación de FUTO sobre la que se construye esta versión |

No se dispone de datos de benchmarks comparativos frente a otros modelos TTS en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües.
- Depende de la fonemización y de las voces de react-native-executorch; los programas exportados no las incluyen.
- El artefacto está acoplado a una versión concreta de la librería (0.11) y de ExecuTorch (1.4.1); cambios de versión pueden romper la compatibilidad.
- La cuantización int8 introduce una distancia log-mel de 0,97 dB frente a fp32, aunque el test de escucha no detectó ruido audible.
- Al ser un modelo TTS, no razona ni genera texto; no debe evaluarse con benchmarks de lenguaje.
- Riesgo de alucinación en el sentido de pronunciación incorrecta de términos poco frecuentes o nombres propios, derivado del modelo base; no se documenta en la información disponible.
- Sesgos de pronunciación y acento heredados del modelo base y de las voces de la librería; no se detallan en la información disponible.
- Uso comercial permitido por Apache-2.0, pero conviene revisar `LICENSE` y `NOTICE` del repositorio, así como las condiciones de las voces utilizadas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/gallotamas/Kokoro-82M-ExecuTorch
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
- Exportación de FUTO: https://huggingface.co/lee-futo/Kokoro-82M-executorch
- Librería react-native-executorch: https://www.npmjs.com/package/react-native-executorch
