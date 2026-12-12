# muyleanging/Sota-ASR-Khmer-ONNX

## Resumen

Sota-ASR-Khmer-ONNX es un modelo de reconocimiento automático del habla (ASR) especializado en jemer (khmer), desarrollado por el usuario independiente muyleanging. Se distribuye en formato ONNX cuantizado a int8, con un tamaño de repositorio de 0,7 GB, lo que lo orienta a inferencia en dispositivo (on-device) y despliegues de baja latencia sin depender de GPUs de gran tamaño. El modelo declara un CER del 3,33 % sobre un conjunto de test propio de 12,0 horas y 6.513 clips con 16 hablantes no vistos, y un 7,81 % sobre el test de FLEURS en jemer, cifras notables para una lengua de bajos recursos.

La arquitectura es un Conformer con decodificación CTC, una combinación habitual en ASR moderno que equilibra convoluciones locales y autoatención para capturar estructura acústica y contexto temporal. El modelo solo soporta jemer e inglés como idiomas declarados y está publicado bajo una licencia no estándar denominada "sota-preview", con acceso restringido que exige aceptar condiciones en Hugging Face.

Su relevancia actual radica en la escasez de sistemas ASR abiertos de calidad para jemer y en la apuesta por un artefacto ONNX int8 listo para producción en el borde. No obstante, la ausencia de datos verificados de benchmarks, la licencia atípica y el acceso condicionado obligan a evaluarlo con cautela antes de integrarlo en un producto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer con cabecera CTC |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana de entrada no declarada) |
| Tipos de cuantizacion | int8 (ONNX cuantizado) |
| Idiomas soportados | jemer (km), ingles (en) |
| Licencia | sota-preview (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | ONNX (int8) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Conformer, que combina bloques convolucionales y de autoatención en un transformer híbrido, con una cabeza de clasificación CTC para la transcripción. Esta elección es coherente con las referencias citadas en la model card (arXiv:2509.24650 y arXiv:2205.12446), habituales en la literatura de ASR sobre Conformer y CTC. La exportación a ONNX con cuantización int8 sugiere un proceso de optimización orientado a inferencia en CPU y dispositivos de borde.

No se dispone de información sobre el número de tokens o horas de audio de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de ajuste fino supervisado, RLHF o aumentación de datos. El dataset asociado (muyleanging/Sota-ASR-Khmer-Data-Preview) figura como fuente de datos en las etiquetas del repositorio, pero sus características no están detalladas en la información proporcionada. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Reconocimiento automático del habla en jemer con salida de texto.
- Soporte declarado de inglés, aunque el foco principal es el jemer.
- Decodificación CTC con beam search (los benchmarks se declaran con beam 5).
- Inferencia en formato ONNX int8, apta para ejecución en CPU y dispositivos de borde.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- No se documentan capacidades de visión, audio generativo ni modo de razonamiento explícito.
- Capacidad multilingüe limitada a los dos idiomas declarados.

## Casos de uso

- Subtitulado automático de contenido audiovisual en jemer: el modelo transcribe audio a texto con un CER declarado del 3,33 % en su conjunto de test, adecuado para generar subtítulos que luego se revisan manualmente.
- Transcripción de reuniones y notas de voz: al ejecutarse en ONNX int8, puede desplegarse en servidores modestos o en el propio dispositivo, reduciendo costes de infraestructura para volúmenes moderados de audio.
- Atención al cliente en jemer: integrado en un pipeline de voz a texto, permite transcribir llamadas para su análisis, enrutamiento o generación de resúmenes posteriores.
- Accesibilidad para personas con discapacidad auditiva: conversión en tiempo real de discurso jemer a texto en aplicaciones móviles o de escritorio gracias al formato on-device.
- Archivado y búsqueda de audio histórico: transcripción por lotes de grabaciones en jemer para indexar y permitir búsqueda por texto en archivos de radio, podcasts o registros institucionales.
- Investigación lingüística y de ASR de bajos recursos: sirve como línea base reproducible para experimentos con jemer, dado que se publica con métricas declaradas y pesos ONNX.
- Preprocesado para pipelines de voz a voz: la transcripción en jemer puede alimentar un modelo de traducción o de síntesis posterior en aplicaciones de interpretación.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados de forma independiente):

| Benchmark | Metrica | Valor | Configuracion |
|---|---|---|---|
| Sota held-out test (12,0 h, 6.513 clips, 16 hablantes no vistos) | CER | 3,33 % | beam 5, v4b |
| FLEURS Khmer test | CER | 7,81 % | beam 5, v4b |

No se han publicado en la información disponible resultados de WER, MMLU, HumanEval, GSM8K ni comparaciones directas con otros modelos ASR de jemer.

## Requisitos de hardware

- VRAM estimada: no disponible; al ser un modelo ONNX int8 de 0,7 GB de repositorio, la huella de memoria es reducida y probablemente inferior a 2 GB en inferencia, aunque no se confirma.
- GPU recomendadas: no disponible; el formato ONNX int8 está pensado para CPU y aceleradores de borde, no requiere GPU dedicada.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del artefacto, aunque no se documenta.
- Opciones de despliegue: ONNX Runtime; no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo ASR CTC de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de parámetros, contexto ni rendimiento de modelos alternativos de ASR en jemer, por lo que la comparativa cuantitativa no está disponible. Cabe señalar que existen sistemas ASR multilingües de gran tamaño (por ejemplo, familias tipo Whisper) que cubren jemer, pero sus métricas concretas sobre este idioma no se han facilitado y no se comparan aquí para no inventar cifras.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no están verificados de forma independiente.
- El conjunto de evaluación es propio del autor, lo que puede introducir sesgo de selección.
- Licencia "sota-preview" no estándar: es necesario revisar sus términos antes de cualquier uso comercial.
- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que limita la reproducibilidad inmediata.
- Solo cubre jemer e inglés; no es un modelo multilingüe general.
- No se documentan sesgos conocidos, pero un modelo entrenado con datos limitados de una lengua de bajos recursos puede presentar sesgos dialectales y de hablantes.
- Riesgo de alucinación en ASR: posibilidad de transcripciones plausibles pero incorrectas, especialmente con ruido, acentos o vocabulario técnico.
- No se especifican límites de longitud de audio ni condiciones de muestreo recomendadas.
- Al ser un artefacto int8, puede existir una pérdida de precisión respecto a la versión en coma flotante no publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muyleanging/Sota-ASR-Khmer-ONNX
- Dataset asociado: https://huggingface.co/datasets/muyleanging/Sota-ASR-Khmer-Data-Preview
- Paper de referencia (arXiv:2509.24650): https://arxiv.org/abs/2509.24650
- Paper de referencia (arXiv:2205.12446): https://arxiv.org/abs/2205.12446
