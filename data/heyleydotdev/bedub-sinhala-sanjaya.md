# heyleydotdev/bedub-sinhala-sanjaya

## Resumen

Bedub Sinhala — Sanjaya es un modelo de síntesis de voz (text-to-speech) en cingalés, exportado a formato ONNX por el desarrollador heyleydotdev para su integración en la aplicación de escritorio Bedub. Se trata de un export del modelo original dialoglk/SinhalaVITS-TTS-M1, desarrollado por Dialog Axiata PLC y el Dialog–UoM Research Lab, que emplea una arquitectura VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech).

El modelo está pensado para ejecutar síntesis de voz localmente sin dependencia de Python, lo que lo hace adecuado para aplicaciones de escritorio que necesitan generar audio en cingalés de forma offline. El grafo ONNX incluye como entradas los identificadores de texto, las longitudes de texto, las tres escalas de inferencia y las dos perturbaciones aleatorias (ruido del predictor estocástico de duración y ruido del codificador de texto), garantizando reproducibilidad determinista cuando se fija la semilla de ruido.

El repositorio es de pequeño tamaño (0,1 GB) y contiene únicamente el grafo de inferencia en fp32 (opset 17) junto con la configuración del modelo original. No se trata de un modelo de lenguaje general, sino de un sistema TTS especializado en un único idioma y una única voz (Sanjaya), por lo que su ámbito de aplicación es acotado pero muy específico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (end-to-end TTS con aprendizaje adversarial y predictor estocástico de duración) |
| Parametros totales | no disponible (el grafo ONNX ocupa 113.883.168 bytes en fp32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a TTS; la entrada es texto de longitud variable) |
| Tipos de cuantizacion | no disponible (el export publicado es fp32; no se documentan otras precisiones) |
| Idiomas soportados | cingalés (si) |
| Licencia | MPL-2.0 (Mozilla Public License 2.0) |
| Formato de pesos | ONNX (opset 17, fp32); configuración en JSON |

## Arquitectura y entrenamiento

La arquitectura subyacente es VITS, un modelo end-to-end de síntesis de voz que combina un codificador de texto, un predictor estocástico de duración, un decodificador basado en flujo normalizador y un discriminador adversarial entrenado conjuntamente. El export ONNX preserva el grafo de inferencia completo con opset 17 y precisión fp32, e incluye explícitamente como entradas las dos perturbaciones aleatorias del modelo original, de modo que la misma semilla de ruido produce la misma salida de audio tanto en PyTorch como en ONNX.

El modelo original fue desarrollado por Dialog Axiata PLC y el Dialog–UoM Research Lab. No se dispone de información sobre el volumen de datos de entrenamiento, la composición del corpus, ni si se aplicaron técnicas de RLHF o ajuste fino adicional en la información proporcionada. La verificación de paridad entre PyTorch y ONNX se realizó sobre una frase de prueba fija, obteniendo una correlación de Pearson de 1.000000 en log-mel, además de validación por escucha.

## Capacidades

- Síntesis de voz en cingalés a partir de texto de entrada.
- Generación de audio determinista cuando se fijan las semillas de ruido (predictor de duración y codificador de texto).
- Ejecución local sin Python mediante el runtime ONNX.
- Control de las escalas de inferencia (probablemente duración, energía y tono, según la convención VITS) para ajustar prosodia y ritmo.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo TTS puro.
- No dispone de capacidades multimodales de entrada (solo texto), ni de visión, audio de entrada o modo thinking.
- Cobertura monolingüe: únicamente cingalés.

## Casos de uso

- Aplicaciones de escritorio offline: integración en la app Bedub para leer texto en cingalés sin conexión ni dependencia de Python, usando el runtime ONNX en el cliente.
- Accesibilidad para personas con discapacidad visual: lectura en voz alta de contenido digital en cingalés dentro de aplicaciones de escritorio o móviles con runtime ONNX embebido.
- Asistentes de voz locales: generación de respuestas habladas en cingalés en asistentes que priorizan privacidad y funcionamiento sin red.
- Sistemas de anuncios y megafonía: producción de avisos pregrabados o dinámicos en cingalés para transporte, comercio o servicios públicos.
- Contenido educativo y e-learning: narración automática de materiales didácticos en cingalés con prosodia ajustable mediante las escalas de inferencia.
- Pruebas de regresión en pipelines TTS: verificación de paridad determinista entre implementaciones PyTorch y ONNX en entornos de CI, gracias a la reproducibilidad con semilla fija.
- Prototipado de interfaces de voz: generación rápida de muestras de audio para validar experiencias de usuario en cingalés antes de invertir en grabaciones profesionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de evaluación reportado es la paridad PyTorch–ONNX sobre una frase de prueba fija, con correlación de Pearson de 1.000000 en log-mel, además de validación subjetiva por escucha.

## Requisitos de hardware

- VRAM estimada para inferencia: el grafo ONNX ocupa aproximadamente 114 MB en fp32, por lo que la inferencia cabe holgadamente en cualquier GPU con al menos 1 GB de memoria libre; también puede ejecutarse en CPU.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requiere A100, H100 ni RTX 4090. Una GPU integrada o una GTX 1050 en adelante puede ejecutar el modelo con latencia baja.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo actual e incluso en hardware de gama baja.
- Opciones de despliegue: runtime ONNX (onnxruntime) en C++, C#, Python, Java o JavaScript; el modelo está diseñado para ejecutarse sin Python en la app Bedub.
- Latencia y throughput estimados: no disponibles en la información proporcionada; al tratarse de un modelo VITS de ~114 MB, se espera latencia de milisegundos a segundos por frase en CPU y menor en GPU, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bedub Sinhala — Sanjaya (este) | VITS | Cingalés | ONNX fp32 | MPL-2.0 | Hugging Face |
| dialoglk/SinhalaVITS-TTS-M1 | VITS | Cingalés | PyTorch (original) | MPL-2.0 | Hugging Face |
| Otros TTS multilingües (p. ej. Coqui XTTS, MMS-TTS) | VITS / otros | Multilingüe | PyTorch / ONNX | Varía | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. La comparativa se limita a aspectos estructurales y de licencia.

## Limitaciones y advertencias

- Modelo monolingüe: solo sintetiza cingalés; no admite otros idiomas ni cambio de voz.
- Voz única: el export corresponde únicamente a la voz Sanjaya; no hay selección de hablante.
- Sin datos de sesgo: no se documentan sesgos conocidos, pero al ser una voz sintética concreta puede no representar la diversidad de acentos o registros del cingalés.
- Riesgo de alucinación acústica: como todo modelo TTS, puede producir pronunciaciones incorrectas en palabras fuera del dominio de entrenamiento o en texto con caracteres no vistos.
- Restricciones de licencia: MPL-2.0 permite uso comercial y modificación, pero exige compartir las modificaciones del código cubierto bajo la misma licencia y conservar los avisos de copyright; conviene revisar las obligaciones de distribución del fichero ONNX modificado.
- Dependencia del runtime ONNX: el grafo está fijado a opset 17 y fp32; no se documentan versiones cuantizadas, por lo que el despliegue en hardware muy limitado podría requerir conversión adicional no soportada oficialmente.
- Sin garantías de producción: el repositorio tiene 0 descargas y 0 likes, y no se aportan métricas de calidad subjetiva (MOS) ni pruebas a gran escala; debe validarse en el caso de uso concreto antes de desplegarlo.
- Fecha de creación futura (2026-12-10) en los metadatos: conviene verificar la vigencia y el mantenimiento del repositorio antes de adoptarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/heyleydotdev/bedub-sinhala-sanjaya
- Modelo base original: https://huggingface.co/dialoglk/SinhalaVITS-TTS-M1
- Repositorio de la app Bedub (referenciado en la model card): no disponible como enlace directo en la información proporcionada
- Paper de VITS: no disponible en la información proporcionada
- Blog o demo oficial: no disponible en la información proporcionada
