# mortenfc/cohere-transcribe-2-npu

## Resumen

Cohere Transcribe 2.0 On-Device NPU Packs es un conjunto de artefactos precompilados para ejecutar el modelo de reconocimiento automatico del habla CohereLabs/cohere-transcribe-2.0 directamente sobre unidades de procesamiento neuronal (NPU) de dispositivos moviles. Lo publica el usuario mortenfc bajo licencia Apache-2.0 y no es un modelo entrenado desde cero, sino una redistribucion optimizada del modelo base de CohereLabs, con pesos cuantizados y particionados para distintas familias de hardware.

El paquete incluye un decodificador en formato GGUF Q8_0 de unos 200 MiB (con filtro mel, puente, decodificador de 8 capas y cabeceras CTC y de limites de palabra), junto con binarios de contexto HTP de Qualcomm QAIRT 2.52 para las plataformas sm8850, sm8750, sm8650 y sm8450, y paquetes LiteRT 2.3 en FP16 para Exynos 2600, MediaTek MT6989 y Google Tensor G5 y G6. El autor indica que las cinco familias NPU insignia estan validadas de extremo a extremo sobre audio multihablante de 15 minutos y 13 segundos.

Su relevancia actual radica en que permite transcripcion de voz totalmente local en telefonos y dispositivos embebidos, sin depender de la nube, con reparto del codificador en la NPU y el decodificador en CPU. El recuento de parametros real en safetensors es de 173.610.375, aunque el repositorio ocupa 36,9 GB por acumular variantes para multiples plataformas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador dividido (split-encoder) con decodificador de 8 capas; artefactos NPU y GGUF |
| Parametros totales | 173.610.375 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (GGUF, decodificador); w4fp16 en QAIRT (activaciones FP16 + pesos 4 bits); FP16 en LiteRT |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF, binarios de contexto QAIRT HTP, LiteRT (tflite), ONNX (wrappers EPContext) |

## Arquitectura y entrenamiento

El modelo base es un sistema de reconocimiento automatico del habla con arquitectura de codificador y decodificador separados. En esta redistribucion, el codificador se compila y particiona para ejecutarse en la NPU del dispositivo, mientras que el decodificador se empaqueta como GGUF Q8_0 e incluye el filtro mel, el puente entre codificador y decodificador, ocho capas de decodificacion y las cabeceras CTC y de limites de palabra. Los binarios de Qualcomm emplean el runtime QAIRT 2.52 sobre HTP con formato w4fp16 (activaciones en FP16 y pesos en 4 bits) divididos en cinco fragmentos; los paquetes LiteRT 2.3 usan FP16 y se reparten en seis fragmentos para Exynos 2600 y MediaTek MT6989, y en nueve fragmentos para Tensor G5 y G6, con descarga completa en una unica particion NPU.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO, ya que esta ficha cubre los artefactos derivados y no el modelo base. La innovacion tecnica destacable es la compilacion anticipada por familia de NPU y la division del codificador en fragmentos que caben en la memoria disponible de cada plataforma, junto con el empaquetado del decodificador en un unico GGUF ligero para ejecucion en CPU.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) con soporte de audio multihablante de larga duracion; el autor valida sesiones de 15 minutos y 13 segundos.
- Ejecucion totalmente en dispositivo, con el codificador descargado en la NPU y el decodificador en CPU, sin necesidad de conexion a la nube.
- Cabecera CTC y cabecera de limites de palabra para segmentacion y alineacion a nivel de palabra.
- Despliegue en cinco familias de NPU insignia: Qualcomm (sm8850, sm8750, sm8650, sm8450), Samsung Exynos 2600, MediaTek MT6989 y Google Tensor G5 y G6.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no aplica; es un modelo de transcripcion.
- Capacidades multilingues: no disponible.
- Capacidades especiales: modo de pensamiento, vision o audio mas alla de la transcripcion: no disponible.

## Casos de uso

- Transcripcion de reuniones en el dispositivo: el modelo puede procesar audio multihablante de hasta 15 minutos en local, lo que permite generar actas sin enviar grabaciones a servidores externos y cumplir requisitos de privacidad.
- Notas de voz en aplicaciones moviles: integrado mediante los paquetes LiteRT o QAIRT, transcribe dictados en tiempo real en telefonos con NPU compatible, reduciendo consumo energetico frente a la ejecucion en CPU o GPU.
- Subtitulado y busqueda de contenido audiovisual: la cabecera de limites de palabra facilita la alineacion temporal para generar subtitulos y permitir busqueda por palabra clave en grabaciones.
- Asistentes de accesibilidad: transcripcion local de conversaciones para personas con dificultades auditivas, sin latencia de red ni coste por minuto.
- Cumplimiento normativo y entornos regulados: al ejecutarse en hardware del propio dispositivo, evita la transferencia de datos de voz a terceros, adecuado para sanidad, legal o banca.
- Analitica de llamadas en centros de contacto: transcripcion por lotes en dispositivos o gateways con NPU Qualcomm para extraer texto de conversaciones y alimentar sistemas de analisis sin exponer el audio original.
- Investigacion en procesamiento de voz en el borde: permite experimentar con un modelo ASR de tamano medio sobre plataformas moviles reales, comparando rendimiento entre familias de NPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El decodificador GGUF Q8_0 ocupa aproximadamente 200 MiB, por lo que requiere muy poca memoria y puede ejecutarse en CPU.
- Codificador NPU: requiere una de las plataformas validadas (Qualcomm sm8850, sm8750, sm8650 o sm8450; Exynos 2600; MediaTek MT6989; Google Tensor G5 o G6). No se especifica VRAM ni memoria NPU minima por plataforma.
- No esta pensado para GPU de escritorio; los artefactos son especificos de NPU moviles y el decodificador puede correr en CPU.
- Opciones de despliegue: runtime QAIRT 2.52 (Qualcomm HTP), LiteRT 2.3 y ejecucion del GGUF mediante llama.cpp u otro motor compatible con GGUF en CPU.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| mortenfc/cohere-transcribe-2-npu | 173,6 M | no disponible | Apache-2.0 | ASR en dispositivo con artefactos NPU precompilados |
| CohereLabs/cohere-transcribe-2.0 | no disponible | no disponible | Apache-2.0 | Modelo base ASR del que deriva esta redistribucion |
| Whisper (variantes pequenas) | no disponible en esta informacion | no disponible | MIT (en las versiones originales de OpenAI) | ASR generalista, habitualmente ejecutado en CPU o GPU |

No se dispone de datos de rendimiento comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Es una redistribucion de artefactos, no un modelo nuevo; su calidad depende del modelo base CohereLabs/cohere-transcribe-2.0.
- La validacion del autor se limita a cinco familias de NPU concretas; otras plataformas no estan cubiertas.
- Los binarios estan atados a versiones especificas de runtime (QAIRT 2.52 y LiteRT 2.3), lo que puede dificultar la portabilidad a futuras versiones.
- No se especifican idiomas soportados ni cobertura multilingue; conviene verificar el comportamiento en el idioma objetivo antes de produccion.
- Riesgo de alucinacion y errores en audio con ruido, solapamiento de hablantes o acentos no representados en el entrenamiento del modelo base.
- El repositorio ocupa 36,9 GB por incluir variantes para multiples plataformas; la descarga completa puede ser costosa en almacenamiento y ancho de banda.
- La licencia Apache-2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base y de los runtimes de terceros (Qualcomm, Google, Samsung, MediaTek).
- No hay informacion sobre sesgos conocidos ni sobre el proceso de entrenamiento del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mortenfc/cohere-transcribe-2-npu
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Runtime Qualcomm QAIRT: no disponible en la informacion proporcionada
- LiteRT: no disponible en la informacion proporcionada
