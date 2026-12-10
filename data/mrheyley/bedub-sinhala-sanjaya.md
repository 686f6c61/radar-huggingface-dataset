# MrHeyLey/bedub-sinhala-sanjaya

## Resumen

Bedub Sinhala — Sanjaya es una exportación a ONNX del modelo de síntesis de voz VITS `dialoglk/SinhalaVITS-TTS-M1`, desarrollado originalmente por Dialog Axiata PLC y el Dialog–UoM Research Lab para el idioma cingalés (sinhala). El autor de la exportación, MrHeyLey, lo publica empaquetado para la aplicación de escritorio Bedub, con el objetivo de que la síntesis se ejecute localmente sin depender de un entorno Python.

El repositorio contiene un grafo de inferencia VITS en formato ONNX (opset 17, precisión fp32, aproximadamente 113,9 MB) junto con el fichero de configuración del modelo original. Se trata de un modelo acústico de texto a voz de tamaño compacto, orientado a la generación de audio en cingalés a partir de texto, no de un modelo de lenguaje generativo.

Su relevancia es acotada pero concreta: ofrece una vía de despliegue local y ligera para TTS en cingalés dentro de aplicaciones de escritorio, con paridad verificada frente a la implementación en PyTorch. No obstante, el modelo tiene cero descargas y cero likes en el momento de la ficha, y su uso está fundamentalmente ligado al ecosistema de la aplicación Bedub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference text-to-speech), exportado a ONNX |
| Parametros totales | no disponible (peso del grafo ONNX: 113.883.168 bytes, fp32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS; entrada de texto de longitud variable) |
| Tipos de cuantizacion | no disponible (el artefacto publicado es fp32) |
| Idiomas soportados | cingalés (si) |
| Licencia | MPL-2.0 |
| Formato de pesos | ONNX (opset 17, fp32) y JSON de configuración |

## Arquitectura y entrenamiento

La arquitectura subyacente es VITS, un modelo de texto a voz de tipo end-to-end que combina un codificador de texto, un predictor de duración estocástico, un decodificador basado en flujo normalizador y un vocoder integrado (HiFi-GAN). La exportación a ONNX conserva el grafo de inferencia e incluye como entradas los identificadores de texto, las longitudes de texto, las tres escalas de inferencia y las dos fuentes de ruido aleatorio (el ruido del predictor de duración estocástico y el ruido del codificador de texto), de modo que la misma semilla de ruido produce el mismo audio tanto en PyTorch como en ONNX.

La exportación se realizó con la herramienta `tools/export_onnx.py` de Bedub a partir de la revisión `033d0ed3a3783a782cbc6c2b06ddb794b159f11b` del modelo original. La paridad se comprobó frente a PyTorch sobre una frase de prueba fija, con una correlación de Pearson de 1.000000 en el log-mel, además de validación por escucha. No se dispone de información sobre el volumen ni la composición del dataset de entrenamiento original, ni sobre si se aplicaron técnicas de ajuste fino o alineación adicionales.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto en cingalés.
- Generación de audio determinista dado un mismo ruido de entrada, reproducible entre PyTorch y ONNX.
- Control de las escalas de inferencia (duración, energía y ruido) mediante parámetros de entrada.
- Ejecución local sin dependencia de Python, orientada a la aplicación de escritorio Bedub.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto.
- No dispone de capacidades de visión ni de audio de entrada (es un modelo unidireccional texto a audio).
- Cobertura multilingüe limitada al cingalés.

## Casos de uso

- Lectura de contenido en cingalés en aplicaciones de escritorio: integración del grafo ONNX en Bedub para convertir texto de interfaz o documentos en audio local, sin enviar datos a servicios en la nube.
- Accesibilidad para usuarios cingalófonos: narración de pantalla o de textos largos mediante el vocoder integrado, aprovechando que el modelo funciona offline.
- Asistentes de voz locales: generación de respuestas habladas en cingalés en asistentes de escritorio que ya dispongan de reconocimiento de voz y lógica de diálogo.
- Pruebas de concepto de TTS en cingalés: evaluación rápida de la calidad de voz con un artefacto de unos 114 MB y despliegue sencillo mediante runtime ONNX.
- Generación de audiolibros o boletines en cingalés: síntesis por lotes de párrafos con control de las escalas de duración para ajustar el ritmo.
- Integración en pipelines de aplicaciones .NET o C++: uso del runtime ONNX nativo sin necesidad de un servidor Python, lo que simplifica el empaquetado y la distribución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta una comprobación de paridad frente a PyTorch sobre una frase fija (correlación de Pearson de 1.000000 en el log-mel) y validación por escucha, sin métricas de calidad perceptual (MOS) ni comparaciones con otros sistemas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para el grafo de 113,9 MB, más el espacio de activaciones; en la práctica, ejecutable en CPU.
- GPU recomendadas: no se requiere GPU; cualquier GPU con soporte ONNX Runtime (por ejemplo, RTX 3060 o superior) puede acelerar la inferencia, aunque no hay datos de rendimiento publicados.
- Cabe en cualquier GPU de consumo e incluso en sistemas sin GPU dedicada, al ser un modelo TTS compacto.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), integración nativa en la aplicación Bedub; no se documentan otros runtimes.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Bedub Sinhala — Sanjaya (este) | VITS | cingalés | MPL-2.0 | ONNX fp32 | Exportación para app de escritorio, paridad verificada con PyTorch |
| dialoglk/SinhalaVITS-TTS-M1 | VITS | cingalés | no disponible en la informacion proporcionada | PyTorch | Modelo original del que deriva esta exportación |
| Otros TTS multilingües (p. ej. sistemas VITS genéricos) | VITS | varios | variable | PyTorch/ONNX | No se dispone de datos comparativos en la información proporcionada |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información disponible.

## Limitaciones y advertencias

- Modelo de un solo idioma (cingalés); no es adecuado para otros idiomas.
- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.
- Riesgo de artefactos y errores de pronunciación en textos con números, siglas, nombres propios o puntuación atípica; la model card no documenta el preprocesado de texto.
- No se han publicado evaluaciones de sesgos, robustez ni calidad perceptual (MOS).
- La licencia MPL-2.0 permite uso comercial, pero exige mantener el aviso de licencia y publicar las modificaciones de los ficheros cubiertos; conviene revisar las obligaciones de distribución del código fuente modificado.
- El modelo tiene cero descargas y cero likes, y su mantenimiento depende de un único autor; no hay garantías de soporte.
- La exportación está pensada para la aplicación Bedub; su reutilización fuera de ese contexto no está documentada ni validada.
- No se dispone de información sobre el dataset de entrenamiento original ni sobre posibles restricciones adicionales del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MrHeyLey/bedub-sinhala-sanjaya
- Modelo base: https://huggingface.co/dialoglk/SinhalaVITS-TTS-M1
- Revisión del modelo base utilizada: `033d0ed3a3783a782cbc6c2b06ddb794b159f11b`
