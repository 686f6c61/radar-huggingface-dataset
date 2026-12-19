# MrHeyLey/bedub-sinhala-sanjaya

## Resumen

Bedub Sinhala — Sanjaya es una exportación a ONNX del modelo de síntesis de voz VITS `dialoglk/SinhalaVITS-TTS-M1`, desarrollado originalmente por Dialog Axiata PLC y el Dialog–UoM Research Lab para el idioma cingalés (sinhala). El modelo se publica bajo la licencia MPL-2.0 y está pensado para ejecutarse localmente sin dependencia de Python, como parte de la aplicación de escritorio Bedub.

El artefacto principal es un grafo de inferencia VITS en formato ONNX (opset 17, precisión fp32) de 113.883.168 bytes, acompañado de un fichero de configuración JSON de 8.118 bytes. La exportación expone como entradas los identificadores de texto, las longitudes de texto, las tres escalas de inferencia y las dos semillas aleatorias del modelo (ruido del predictor estocástico de duración y ruido del codificador de texto), lo que permite reproducibilidad bit a bit entre PyTorch y ONNX.

Su relevancia radica en que ofrece una vía de integración de TTS en cingalés sin entorno Python, con paridad verificada frente al modelo original (Pearson 1.000000 en log-mel sobre una frase fija), lo que facilita su uso en aplicaciones de escritorio y entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | fp32 (única variante publicada en este repo) |
| Idiomas soportados | cingalés (sinhala, código `si`) |
| Licencia | MPL-2.0 (Mozilla Public License 2.0) |
| Formato de pesos | ONNX (opset 17, fp32); fichero `Sanjaya_170000.onnx` de 113.883.168 bytes |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura VITS, un sistema end-to-end de síntesis de voz que combina un codificador de texto, un predictor estocástico de duración, un prior de flujo normalizador y un decodificador generativo (habitualmente HiFi-GAN) entrenado con aprendizaje adversario. En esta exportación se han fijado explícitamente las dos fuentes de estocasticidad —el ruido del predictor de duración y el ruido del codificador de texto— como entradas del grafo ONNX, de modo que una misma semilla produce el mismo audio en PyTorch y en ONNX.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del corpus ni si se aplicaron técnicas de alineamiento forzado o ajuste fino adicional. El modelo original fue desarrollado por Dialog Axiata PLC y el Dialog–UoM Research Lab; esta versión es una exportación realizada por Bedub mediante su script `tools/export_onnx.py` sobre la revisión `033d0ed3a3783a782cbc6c2b06ddb794b159f11b` del modelo base. La paridad entre PyTorch y ONNX se verificó con una frase de prueba fija (Pearson 1.000000 en log-mel) y mediante escucha.

## Capacidades

- Síntesis de voz (text-to-speech) en cingalés a partir de texto.
- Generación de audio determinista dado un conjunto fijo de semillas de ruido, reproducible entre PyTorch y ONNX.
- Control de las tres escalas de inferencia típicas de VITS (duración, ruido y escala de ruido), lo que permite ajustar velocidad y variabilidad de la voz.
- Ejecución sin Python mediante el runtime ONNX, orientada a aplicaciones de escritorio.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales: es un modelo exclusivamente TTS.
- No se documenta soporte multilingüe más allá del cingalés.

## Casos de uso

- Integración en aplicaciones de escritorio: el grafo ONNX puede cargarse con un runtime ONNX (por ejemplo, ONNX Runtime) sin necesidad de un entorno Python, lo que encaja con el objetivo declarado de Bedub de ejecutar la síntesis localmente.
- Lectura de contenido en cingalés en interfaces de usuario: menús, notificaciones y mensajes del sistema pueden convertirse a voz en tiempo de ejecución con latencia baja al no requerir servidor.
- Accesibilidad para personas con discapacidad visual: lectura de documentos y pantallas en cingalés en dispositivos con recursos moderados, dado el tamaño del grafo (unos 114 MB en fp32).
- Sistemas de megafonía o anuncios automatizados en cingalés: generación por lotes de avisos pregrabados con semillas fijas para obtener resultados reproducibles.
- Prototipado de asistentes de voz en cingalés: el modelo sirve como componente TTS en pipelines de voz (ASR + NLU + TTS) sin depender de servicios en la nube.
- Evaluación y comparación de modelos TTS: al exponer las semillas de ruido como entradas, permite estudios de reproducibilidad y comparativas controladas frente al modelo PyTorch original.
- Generación de audiolibros o material educativo en cingalés: la naturaleza determinista con semillas fijas facilita regenerar fragmentos concretos sin variaciones no deseadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato cuantitativo de calidad reportado es la paridad entre PyTorch y ONNX sobre una frase fija (Pearson 1.000000 en log-mel) y una verificación por escucha.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el grafo fp32 ocupa aproximadamente 114 MB, por lo que la huella en memoria es reducida y cabe en cualquier GPU consumer moderna.
- GPU recomendadas: no se especifican; cualquier GPU con soporte ONNX Runtime (CUDA, DirectML o TensorRT) debería ser suficiente. También es viable la ejecución en CPU.
- Cabe en GPU consumer: sí, con amplio margen, dado el tamaño del modelo.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, etc.), y en general cualquier runtime compatible con ONNX opset 17. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Bedub Sinhala — Sanjaya (este) | VITS | Cingalés | MPL-2.0 | ONNX fp32 | Hugging Face |
| dialoglk/SinhalaVITS-TTS-M1 | VITS | Cingalés | MPL-2.0 | PyTorch (repositorio original) | Hugging Face |
| Otros modelos TTS en cingalés | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa más directa es con el modelo base `dialoglk/SinhalaVITS-TTS-M1`, del que esta ficha es una exportación ONNX con paridad verificada. No se dispone de información sobre otros modelos TTS en cingalés comparables.

## Limitaciones y advertencias

- Modelo exclusivamente TTS en cingalés; no admite otros idiomas ni tareas de generación de texto.
- No se documentan sesgos conocidos ni tasas de alucinación, pero al ser un modelo de síntesis de voz, errores de pronunciación o prosodia son posibles y no se han cuantificado.
- La licencia MPL-2.0 permite uso comercial, pero impone obligaciones de copyleft a nivel de fichero: las modificaciones del código cubierto deben publicarse bajo la misma licencia y debe conservarse el aviso de licencia.
- Solo se publica una variante fp32; no hay versiones cuantizadas en este repositorio, lo que puede limitar el despliegue en entornos muy restringidos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; se trata de una exportación reciente y poco validada por la comunidad.
- La reproducibilidad depende de fijar correctamente las dos semillas de ruido como entradas del grafo; no hacerlo produce audio distinto en cada ejecución.
- No se documentan requisitos de muestreo, frecuencia de muestreo de salida ni formato de audio esperado en la model card; habrá que consultar la configuración JSON o el modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MrHeyLey/bedub-sinhala-sanjaya
- Modelo base: https://huggingface.co/dialoglk/SinhalaVITS-TTS-M1
- Revisión del modelo base usada en la exportación: `033d0ed3a3783a782cbc6c2b06ddb794b159f11b`
