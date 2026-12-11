# heyleydotdev/bedub-sinhala-sanuki

## Resumen

Bedub Sinhala — Sanuki es un modelo de síntesis de voz (text-to-speech) en cingalés exportado a formato ONNX para su uso en la aplicación de escritorio Bedub. No es un modelo entrenado desde cero por el autor de la ficha, sino una conversión del modelo base dialoglk/SinhalaVITS-TTS-F2, desarrollado originalmente por Dialog Axiata PLC y el Dialog–UoM Research Lab. El objetivo del export es permitir la inferencia local sin dependencia de Python, integrándose en la aplicación Bedub.

La arquitectura es VITS (Variational Inference for Text-to-Speech), un modelo generativo condicional que combina un codificador de texto, un predictor estocástico de duraciones y un decodificador basado en flujos normalizadores y un vocoder HiFi-GAN. El grafo ONNX tiene 113.883.168 bytes en fp32 y opera con opset 17. El modelo está especializado exclusivamente en cingalés (código `si`) y su caso de uso principal es la síntesis de voz de alta calidad en esa lengua.

La relevancia de esta ficha radica en que ejemplifica el patrón de exportación ONNX de modelos TTS para aplicaciones de escritorio, con verificación de paridad numérica frente a PyTorch (correlación de Pearson de 1.000000 en log-mel sobre una frase de prueba fija). El modelo es de tamaño reducido y está pensado para inferencia en CPU o GPU de gama baja, lo que lo hace adecuado para aplicaciones de accesibilidad y localización en cingalés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (text-to-speech, generativa condicional con flujos y vocoder HiFi-GAN) |
| Parametros totales | no disponible (el grafo ONNX ocupa 113.883.168 bytes en fp32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | fp32 (único formato publicado en el repo) |
| Idiomas soportados | cingalés (`si`) |
| Licencia | MPL-2.0 |
| Formato de pesos | ONNX (opset 17), config en JSON |

## Arquitectura y entrenamiento

El modelo es un VITS estándar: un codificador de texto transforma la secuencia de fonemas o caracteres en representaciones latentes; un predictor estocástico de duraciones modela la alineación texto-audio con ruido; y un decodificador basado en flujos normalizadores (normalizing flows) más un vocoder HiFi-GAN genera la forma de onda final. El grafo ONNX expone como entradas los ids de texto, las longitudes de texto, las tres escalas de inferencia y dos sorteos aleatorios (el ruido del predictor de duraciones y el ruido del codificador de texto), lo que permite reproducibilidad determinista: la misma semilla produce el mismo audio en PyTorch y en ONNX.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que la model card del export no detalla el proceso de entrenamiento del modelo base. La innovación técnica destacable de esta ficha es la exportación a ONNX con paridad verificada: el autor comprobó la correlación de Pearson en log-mel (1.000000) contra PyTorch sobre una frase de prueba fija y validó por escucha. El modelo base fue desarrollado por Dialog Axiata PLC y el Dialog–UoM Research Lab, según la procedencia indicada en la model card.

## Capacidades

- Síntesis de voz en cingalés a partir de texto de entrada.
- Control de las escalas de inferencia (probablemente duración, energía y ruido, según la convención VITS) mediante entradas del grafo.
- Reproducibilidad determinista: la misma semilla de ruido produce el mismo audio en PyTorch y ONNX.
- Inferencia local sin Python, pensada para la aplicación de escritorio Bedub.
- No soporta tool calling, function calling ni razonamiento multi-paso (no es un modelo de lenguaje).
- No soporta visión, audio de entrada ni modo thinking.
- Capacidad multilingüe limitada al cingalés; no se documentan otros idiomas.

## Casos de uso

- **Síntesis de voz en aplicaciones de escritorio**: el modelo se integra en la app Bedub mediante ONNX Runtime para generar audio en cingalés sin requerir un entorno Python, lo que simplifica la distribución y reduce la huella de instalación.
- **Accesibilidad para personas con discapacidad visual**: lectura en voz alta de contenido en cingalés en entornos de escritorio, aprovechando la inferencia local y la baja latencia de un modelo de 113 MB.
- **Localización de interfaces de usuario**: generación de avisos y mensajes de voz en cingalés para aplicaciones que necesitan audio pregrabado o dinámico sin depender de servicios en la nube.
- **Sistemas de anuncios públicos**: síntesis de mensajes en cingalés para altavoces o paneles informativos en estaciones, aeropuertos o comercios, con control de las escalas de inferencia para ajustar el ritmo y la expresividad.
- **Prototipado de asistentes de voz**: integración en pipelines de investigación que necesitan un TTS cingalés ligero y reproducible, con la ventaja de que la misma semilla produce el mismo audio para pruebas automatizadas.
- **Generación de audiolibros o contenido educativo**: conversión de texto en cingalés a voz para materiales didácticos, con la posibilidad de ejecutar en CPU y sin conexión a internet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una verificación de paridad numérica: correlación de Pearson de 1.000000 en log-mel entre PyTorch y ONNX sobre una frase de prueba fija, además de validación por escucha. No se proporcionan métricas como MOS, MCD ni comparaciones con otros sistemas TTS.

## Requisitos de hardware

- **VRAM estimada**: al ser un modelo de 113 MB en fp32, la inferencia requiere muy poca memoria; se estima por debajo de 1 GB de VRAM en GPU y un consumo de RAM similar en CPU.
- **GPU recomendadas**: cualquier GPU con soporte CUDA o incluso CPU moderna es suficiente; no se requiere A100 ni H100. Una RTX 4090 o una GTX 1650 pueden ejecutar el modelo sin problemas.
- **Consumer GPU**: sí, cabe en cualquier GPU de consumo e incluso en CPU.
- **Opciones de despliegue**: ONNX Runtime (principal, dado el formato), con posibilidad de usar proveedores de ejecución CUDA, DirectML o CPU. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a un modelo TTS.
- **Latencia y throughput**: no disponibles en la información proporcionada; dependerá del hardware y de la longitud del texto de entrada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Bedub Sinhala — Sanuki (este) | VITS | no disponible (113 MB ONNX) | cingalés | MPL-2.0 | ONNX |
| dialoglk/SinhalaVITS-TTS-F2 (base) | VITS | no disponible | cingalés | MPL-2.0 | PyTorch (presumiblemente) |
| Otros TTS VITS multilingües | VITS | variable | varios | variable | PyTorch/ONNX |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. La comparativa se limita a la arquitectura, el idioma y la licencia, sin métricas de calidad.

## Limitaciones y advertencias

- **Idioma único**: el modelo solo sintetiza cingalés; no soporta otros idiomas ni code-switching.
- **Riesgo de alucinación**: en TTS, esto se manifiesta como pronunciaciones incorrectas, artefactos o prosodia anómala en textos fuera del dominio de entrenamiento; no se documentan evaluaciones sistemáticas de robustez.
- **Sesgos**: no se documentan sesgos de género, edad o acento en la voz generada; la voz "Sanuki" podría tener características específicas no evaluadas.
- **Licencia MPL-2.0**: permite uso comercial y modificación, pero exige que las modificaciones del código cubierto se distribuyan bajo la misma licencia y que se incluya el aviso de licencia; es importante revisar las obligaciones de copyleft a nivel de archivo.
- **Dependencia del modelo base**: cualquier limitación del modelo dialoglk/SinhalaVITS-TTS-F2 se hereda en este export; la model card no detalla el proceso de entrenamiento ni la calidad del dataset original.
- **Formato único**: solo se publica fp32 en ONNX; no hay versiones cuantizadas a int8 o fp16, lo que limita optimizaciones de despliegue en hardware muy restringido.
- **Sin benchmarks**: la ausencia de métricas objetivas de calidad (MOS, MCD) impide comparar rigurosamente con alternativas.

## Enlaces

- [Hugging Face: heyleydotdev/bedub-sinhala-sanuki](https://huggingface.co/heyleydotdev/bedub-sinhala-sanuki)
- [Modelo base: dialoglk/SinhalaVITS-TTS-F2](https://huggingface.co/dialoglk/SinhalaVITS-TTS-F2)
- [Repositorio del modelo base en la revisión db11f510c2459ebe9e3f92c04daed7a8fa3af4c8](https://huggingface.co/dialoglk/SinhalaVITS-TTS-F2/tree/db11f510c2459ebe9e3f92c04daed7a8fa3af4c8)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
