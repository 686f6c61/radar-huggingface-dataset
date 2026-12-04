# martinaasa/kodukeel-sidon-webgpu

## Resumen

Kodukeel-sidon-webgpu es una adaptación del vocoder del sistema Sidon v0.1 (SARULab, licencia MIT), redistribuida por el usuario martinaasa para su ejecución en el backend WebGPU de onnxruntime-web. El modelo original, disponible en soniqo/Sidon-ONNX, convierte las features acústicas de 1024 dimensiones generadas por el predictor de Sidon en forma de onda de audio a 48 kHz. Esta variante no modifica la arquitectura ni el entrenamiento, sino únicamente el formato de los pesos: las convoluciones y convoluciones transpuestas almacenan sus pesos en int8 con una escala float32 por canal de salida, tras una capa `DequantizeLinear`, manteniendo toda la aritmética en float32.

La motivación declarada es técnica: las versiones fp16 e int8 del vocoder original producían audio defectuoso en el backend WebGPU de onnxruntime-web (correlación de forma de onda de 0,56 frente a la referencia fp32 en una frase de 4,4 segundos en estonio), mientras que esta adaptación alcanza una correlación de 0,9995 y un Distill-MOS de 4,26 frente a 4,27 del fp32. El resultado ocupa 52,7 MB frente a los 209,9 MB del fichero fp32, lo que lo hace viable para descarga y ejecución en el navegador del usuario final.

El caso de uso declarado es el curso de estonio Kodukeel, que restaura la voz sintética de TartuNLP directamente en el dispositivo del estudiante. Se trata de un modelo derivado de nicho, sin descargas ni valoraciones en el momento de redactar esta ficha, y sin documentación publicada sobre el entrenamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vocoder neuronal (red convolucional con convoluciones y convoluciones transpuestas); arquitectura interna del modelo base no detallada en la informacion disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada `features` de forma `[1, T, 1024]`, salida `audio` de forma `[1, 960 * T - 26]` |
| Tipos de cuantizacion | Pesos int8 con escala float32 por canal de salida; aritmetica en float32 |
| Idiomas soportados | no disponible (el modelo es un vocoder independiente del idioma; el caso de uso documentado es estonio) |
| Licencia | MIT |
| Formato de pesos | ONNX (onnxruntime, con `DequantizeLinear` tras cada convolucion) |

## Arquitectura y entrenamiento

El modelo es el vocoder de Sidon v0.1, un componente de restauración de voz que transforma representaciones acústicas intermedias en audio. La adaptación parte del fichero `fp32/sidon-vocoder.onnx` de la revisión `a6dce244cb` de soniqo/Sidon-ONNX. El proceso aplicado es una optimización de grafo básica de onnxruntime que pliega la normalización de pesos en pesos planos y, a continuación, convierte los pesos de cada convolución y convolución transpuesta a int8 con una escala float32 por canal de salida, situando una operación `DequantizeLinear` delante de cada capa. La aritmética de la inferencia permanece en float32, de modo que la pérdida de calidad es mínima.

No se dispone de información sobre el dataset de entrenamiento del vocoder original, el número de tokens o el proceso de ajuste. Tampoco se documenta si hubo RLHF, DPO u otras etapas de alineación, algo poco habitual en un vocoder. La innovación técnica destacable de esta ficha es la estrategia de cuantización compatible con WebGPU: en lugar de usar fp16 o int8 nativos, que rompen la síntesis en ese backend, se conserva la aritmética float32 y solo se comprimen los pesos, reduciendo el tamaño del fichero de 209,9 MB a 52,7 MB.

## Capacidades

- Síntesis de forma de onda a partir de features acústicas de 1024 dimensiones, con salida a 48 kHz y longitud `960 * T - 26` muestras.
- Restauración de voz sintética: el caso documentado es la mejora de la voz generada por TartuNLP en el curso de estonio Kodukeel.
- Ejecución en navegador mediante onnxruntime-web con backend WebGPU, sin necesidad de servidor.
- Compatibilidad con el predictor de Sidon v0.1, del que consume directamente las features.
- No soporta tool calling, function calling ni razonamiento multi-paso: no es un modelo de lenguaje.
- No dispone de capacidades multimodales de visión, audio de entrada ni modo de razonamiento.
- El soporte multilingüe no aplica como tal; el vocoder es agnóstico al idioma, aunque la validación documentada se hizo con una frase en estonio.

## Casos de uso

- Restauración de voz sintética en aplicaciones educativas: el modelo convierte las features del predictor de Sidon en audio inteligible en el dispositivo del estudiante, como en el curso Kodukeel, evitando enviar datos de voz a un servidor.
- Aplicaciones web de síntesis de voz sin backend: al ejecutarse sobre WebGPU en Chrome, permite integrar un vocoder en una página web con un fichero de 52,7 MB y sin infraestructura de inferencia dedicada.
- Prototipado de pipelines de voz en el navegador: investigadores pueden probar el vocoder de Sidon en demos interactivas sin montar un entorno Python con onnxruntime nativo.
- Evaluación de estrategias de cuantización para WebGPU: el modelo sirve como referencia reproducible de que la cuantización de pesos a int8 con aritmética float32 preserva la calidad (correlación 0,9995) frente a fp16 e int8 nativos.
- Sistemas de accesibilidad con procesamiento local: la síntesis en el dispositivo reduce la latencia de red y mantiene el audio del usuario en su equipo, relevante en entornos con requisitos de privacidad.
- Distribución de audio pregrabado de bajo coste: dado su tamaño reducido, puede empaquetarse junto a una aplicación web o extensión para generar locuciones bajo demanda sin depender de servicios externos.
- Investigación en restauración de voz: permite comparar la calidad del vocoder de Sidon en distintos backends y formatos numéricos con una métrica objetiva (correlación de forma de onda y Distill-MOS).

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son métricas de fidelidad de la adaptación frente a la referencia fp32, medidas en Chrome sobre WebGPU con una frase de 4,4 segundos en estonio:

| Metrica | Referencia fp32 | Esta adaptacion (int8 pesos, float32) | fp16 / int8 nativos de soniqo |
|---|---|---|---|
| Correlacion de forma de onda | 1,0 (referencia) | 0,9995 | 0,56 |
| Distill-MOS | 4,27 | 4,26 | no disponible |
| Tamano del fichero | 209,9 MB | 52,7 MB | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, lo cual es esperable al tratarse de un vocoder y no de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el fichero de pesos ocupa 52,7 MB y la aritmética es float32, por lo que la huella de memoria es muy inferior a la de un modelo de lenguaje, pero depende de la longitud `T` de la secuencia de features.
- GPU recomendadas: cualquier GPU con soporte de WebGPU en el navegador; la validación documentada se realizó en Chrome sobre WebGPU, sin especificar el modelo de GPU.
- Cabe en GPU de consumo: sí, por el tamaño del fichero y la naturaleza del modelo; no se documentan modelos concretos de GPU de consumo probados.
- Opciones de despliegue: onnxruntime-web con backend WebGPU (caso validado); onnxruntime nativo para ejecución fuera del navegador; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un vocoder.
- Latencia y throughput: no disponibles; solo se documenta que la inferencia se ejecuta correctamente en Chrome con WebGPU.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| martinaasa/kodukeel-sidon-webgpu | Vocoder ONNX para WebGPU | 52,7 MB | features `[1, T, 1024]` | MIT | Hugging Face |
| soniqo/Sidon-ONNX (fp32) | Vocoder ONNX original | 209,9 MB | features `[1, T, 1024]` | MIT (heredada) | Hugging Face |
| soniqo/Sidon-ONNX (fp16 / int8) | Vocoder ONNX cuantizado nativo | no disponible | features `[1, T, 1024]` | MIT (heredada) | Hugging Face |
| Sidon v0.1 (SARULab) | Sistema de restauracion de voz | no disponible | no disponible | MIT | GitHub |

No se dispone de información sobre otros vocoders comparables (por ejemplo, HiFi-GAN u otros) en la documentación proporcionada, por lo que la comparativa se limita a las variantes del propio modelo base.

## Limitaciones y advertencias

- Modelo derivado de nicho: sin descargas ni valoraciones, y sin documentación sobre el entrenamiento del vocoder base; la evaluación se limita a una única frase de 4,4 segundos en estonio.
- La validación de calidad se realizó exclusivamente en Chrome sobre WebGPU; el comportamiento en otros navegadores, sistemas operativos o backends de onnxruntime no está documentado.
- Es un vocoder, no un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes, y no debe evaluarse con benchmarks de LLM.
- Riesgo de artefactos acústicos en entradas fuera de distribución; la correlación de 0,9995 se midió frente a la referencia fp32, no frente a audio real.
- No se documentan sesgos, pero al ser un componente de un sistema de voz sintética puede heredar las características del predictor y del corpus de entrenamiento original, no descritos.
- Licencia MIT: permite uso comercial y modificación, pero exige conservar el aviso de copyright; conviene verificar la licencia del modelo base soniqo/Sidon-ONNX y del repositorio SARULab.
- Dependencia de la forma de entrada exacta (`[1, T, 1024]`) y de la salida `[1, 960 * T - 26]`; cambios en el predictor de Sidon pueden romper la compatibilidad.
- El tamaño del repo (0,2 GB) incluye posibles ficheros adicionales; el peso del modelo es de 52,7 MB según la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/martinaasa/kodukeel-sidon-webgpu
- Modelo base: https://huggingface.co/soniqo/Sidon-ONNX
- Repositorio Sidon v0.1 (SARULab): https://github.com/sarulab-speech/Sidon
