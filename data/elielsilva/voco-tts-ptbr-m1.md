# elielsilva/voco-tts-ptbr-m1

## Resumen

Voco TTS PT-BR M1 es un modelo de síntesis de voz (text-to-speech) especializado en portugués brasileño, desarrollado por elielsilva como un ajuste fino del modelo base oddadmix/tiny-voca-english. Emplea la arquitectura Tiny Broca, un diseño compacto de transformer con vocoder integrado de tipo `source_filter`, y genera audio WAV mono a 24 kHz a partir de texto con información de tonicidad. Con 4.533.451 parámetros de inferencia en FP32, es un modelo extremadamente ligero orientado a despliegues con recursos limitados.

El modelo se publica en su paso de entrenamiento 17.000 y ofrece una única voz identificada como M1 (masculina), con índice 0 en la exportación ONNX. Su relevancia radica en la escasez de modelos TTS abiertos y pequeños para portugués brasileño: la mayoría de alternativas de calidad son propietarias o de gran tamaño, mientras que este checkpoint cabe en 0,2 GB de repositorio y puede ejecutarse en CPU.

La ficha técnica del autor documenta tanto las capacidades como las limitaciones: la voz aún suena robótica en algunos tramos, y el propio autor atribuye el efecto a ruido o grabaciones inconsistentes en el conjunto de entrenamiento. Es, por tanto, un modelo experimental y de investigación más que una solución de producción lista para usar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tiny Broca con vocoder `source_filter` (transformer: 4 capas en encoder, 2 en prosodia, 5 en decoder acústico) |
| Parametros totales | 4.533.451 (incluye 25.862 del vocoder) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens de entrada de texto; 3.000 cuadros acústicos por frase |
| Tipos de cuantizacion | no disponible (pesos publicados en FP32; exportación ONNX) |
| Idiomas soportados | portugués brasileño (pt-BR) |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors, ONNX y checkpoint PyTorch (`.pt`) |
| Dimension interna y atencion | 192 canales, 4 cabezas |
| Entrada | Texto en portugués brasileño, vocabulario de 58 símbolos con información de tonicidad |
| Salida | Audio mono a 24.000 Hz, 256 muestras por cuadro acústico (WAV PCM 16 bits) |
| Precision de pesos | FP32 |
| Voces disponibles | Una (M1, masculina; índice 0 en ONNX) |

## Arquitectura y entrenamiento

Tiny Broca es una arquitectura de síntesis de voz compacta que combina un encoder de texto, un módulo de prosodia y un decoder acústico, todos ellos basados en capas transformer de dimensión interna 192 con 4 cabezas de atención. El vocoder de tipo `source_filter`, con 25.862 parámetros, convierte los cuadros acústicos en forma de onda a 24 kHz. La configuración limita la entrada a 512 tokens de texto y la salida a 3.000 cuadros acústicos por frase, lo que restringe la longitud máxima de cada síntesis.

El ajuste fino partió de los pesos de oddadmix/tiny-voca-english y se realizó en dos fases: primero hasta el paso 10.000 en Google Colab usando únicamente el lote `batch-extra` del dataset elielsilva/tiny-broca-editionBR, y después 7.000 pasos adicionales en Kaggle hasta el paso 17.000. Ese lote añade 1.351 grabaciones reales en portugués de Mozilla Common Voice, organizadas en 12 archivos Parquet, con la etiqueta M1 asignada a grabaciones masculinas de varios hablantes. No se documenta el uso de RLHF, DPO ni decodificación especulativa.

## Capacidades

- Síntesis de voz a partir de texto en portugués brasileño, con salida WAV mono a 24 kHz.
- Manejo de información de tonicidad en la entrada mediante un vocabulario de 58 símbolos.
- Pronunciación de números, valores monetarios y expresiones temporales (el autor incluye pruebas con cifras como "1,5 milhão", "R$ 24,90" y "8h30").
- Gestión de pausas, entonación interrogativa y signos de puntuación (prueba específica de "pausas e perguntas").
- Control de velocidad (valor 1.0 en las pruebas) y pitch estándar.
- Generación de una única voz (M1, masculina); no soporta clonación ni cambio de hablante.
- No dispone de tool calling, function calling, razonamiento multi-paso ni capacidades de agente.
- No soporta visión, audio de entrada ni otros idiomas distintos del portugués brasileño.

## Casos de uso

- Lectura de artículos y noticias en portugués brasileño: el modelo puede narrar textos periodísticos siempre que cada frase no supere los 512 tokens de entrada, con una salida de audio mono a 24 kHz adecuada para reproductores web.
- Audiolibros y contenido educativo de bajo coste: al ocupar 0,2 GB y ejecutarse en CPU, permite generar capítulos completos por fragmentos de frase en entornos sin GPU.
- Sistemas de accesibilidad para lectores de pantalla: su reducido tamaño facilita la integración local en aplicaciones de escritorio que necesitan síntesis en tiempo real sin depender de servicios en la nube.
- Pruebas de concepto y prototipos de asistentes de voz: la exportación ONNX y el checkpoint PyTorch permiten integrar el modelo en pipelines de investigación para validar la inteligibilidad antes de invertir en modelos mayores.
- Generación de avisos y mensajes automatizados: frases cortas con números, fechas y valores monetarios (como las probadas por el autor) encajan en el límite de 512 tokens y en el formato de audio de 24 kHz.
- Investigación en TTS de bajo recurso: el modelo sirve como referencia reproducible para estudiar el efecto del tamaño del dataset y de la calidad de las grabaciones en el timbre, dado que el autor documenta las dos fases de entrenamiento y los checkpoints intermedios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor únicamente incluye muestras de audio comparativas entre el paso 10.000 y el paso 17.000 para cuatro frases de prueba (narración, pausas y preguntas, números y valores, y consonantes y finales de palabra), sin métricas objetivas como MOS, WER ni comparaciones numéricas con otros sistemas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32, dado el tamaño de 4,5 millones de parámetros; cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; el autor generó las muestras de voz con PyTorch en CPU. Cualquier GPU moderna (RTX 3060 o superior, A100, H100) acelera la inferencia pero no es necesaria.
- Cabe en GPU consumer: sí, en todas las GPU consumer actuales, y también en CPU.
- Opciones de despliegue: PyTorch (checkpoint `.pt`), ONNX Runtime (exportación ONNX) y SafeTensors; el proyecto de código está en GitHub (faireye-hive/voco-tts-ptBR). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. El autor solo indica que las muestras se generaron en CPU con velocidad 1.0, sin cifras de tiempo de síntesis.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Voco TTS PT-BR M1 | 4,5 M | 512 tokens / 3.000 cuadros | pt-BR | Apache 2.0 | SafeTensors, ONNX, PyTorch | Voz única M1; calidad aún robótica según el autor |
| oddadmix/tiny-voca-english (modelo base) | no disponible | no disponible | inglés | no disponible | no disponible | Punto de partida del ajuste fino; sin datos de rendimiento en la información disponible |
| Tiny Broca (brenorb) | no disponible | no disponible | no disponible | no disponible | no disponible | Arquitectura y dataset originales de los que deriva este proyecto |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la información proporcionada, por lo que la comparación se limita a la relación de derivación y a la licencia.

## Limitaciones y advertencias

- Calidad de voz: el propio autor advierte de que la voz M1 suena robótica en algunos tramos, posiblemente por ruido o grabaciones inconsistentes en el conjunto de entrenamiento; prolongar el entrenamiento con los mismos datos podría reforzar esos artefactos.
- Una sola voz: no hay clonación, cambio de hablante ni control de emociones; la etiqueta M1 agrupa grabaciones de varios hablantes masculinos, lo que puede producir un timbre poco consistente.
- Límites de longitud: 512 tokens de texto y 3.000 cuadros acústicos por frase obligan a fragmentar textos largos.
- Idioma único: solo portugués brasileño; no se ha validado para portugués europeo ni otros idiomas.
- Sin benchmarks: no hay métricas objetivas de inteligibilidad o naturalidad, por lo que la evaluación depende de escuchar las muestras publicadas.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el modelo se distribuye sin garantías y el autor no ofrece soporte.
- Madurez: es un checkpoint experimental (paso 17.000) con 52 descargas y sin likes en el momento de la consulta; no debe considerarse listo para producción sin una evaluación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/elielsilva/voco-tts-ptbr-m1
- Dataset de ajuste: https://huggingface.co/datasets/elielsilva/tiny-broca-editionBR
- Dataset original Tiny Broca: https://huggingface.co/datasets/brenorb/tiny-broca
- Modelo base: https://huggingface.co/oddadmix/tiny-voca-english
- Código del proyecto: https://github.com/faireye-hive/voco-tts-ptBR
- Repositorio Tiny Broca: https://github.com/brenorb/tiny-broca
- Repositorio Tiny Voca: https://github.com/n4ze3m/tiny-voca
- Notebook de Colab: https://colab.research.google.com/drive/1c0XRCkyLrtLW532tlkpnO0IuyXGWTQTr
- Documentación de Mozilla Common Voice: https://common-voice.github.io/common-voice-docs/en/datasets/
