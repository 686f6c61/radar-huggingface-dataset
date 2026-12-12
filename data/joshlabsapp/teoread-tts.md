# Joshlabsapp/TeoRead-TTS

## Resumen

TeoRead-TTS es un modelo de síntesis de voz (text-to-speech) especializado en teochew (chaozhou, 潮州话), una variedad del min nan hablada principalmente en la región de Chaoshan (Guangdong, China) y en comunidades de la diáspora. Lo desarrolla el usuario Joshlabsapp y se publica bajo licencia Apache-2.0. El modelo parte del base FunAudioLLM/Fun-CosyVoice3-0.5B-2512 de Alibaba Tongyi, un modelo CosyVoice de 0,5 mil millones de parámetros, y lo adapta para leer texto chino con pronunciación literaria (文读, wen du) en teochew.

La propuesta diferencial es cubrir el registro formal o de lectura del teochew, el que se emplea para leer en voz alta textos escritos (escrituras, discursos, avisos, noticias), y que hasta ahora tenía poca cobertura en síntesis de voz. El modelo toma caracteres chinos como entrada y genera audio con una correspondencia un carácter-un sonido basada en reglas de lectura literaria, evitando mezclar acentos o lecturas coloquiales. Admite clonación de voz zero-shot a partir de una referencia de 3 a 10 segundos.

El repositorio ocupa 5,4 GB e incluye pesos en safetensors y ONNX. La versión publicada es la v0.1 (diciembre de 2026), centrada en entrada por caracteres chinos; hay versiones planificadas con entrada por pinyin teochew, un modelo Lite para ejecución offline en móvil y una variante de lectura coloquial (白读, bai du). Es relevante para investigadores de lenguas minoritarias y para desarrolladores que necesiten TTS en una variedad de bajo recursos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CosyVoice (modelo base Fun-CosyVoice3-0.5B-2512); detalles internos no disponibles |
| Parámetros totales | 0,5 mil millones (heredados del modelo base) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible; el repo incluye pesos ONNX además de safetensors |
| Idiomas soportados | nan (min nan, teochew/chaozhou) y zh (chino) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

El modelo se construye sobre Fun-CosyVoice3-0.5B-2512, un TTS de la familia CosyVoice de Alibaba Tongyi. La información disponible no detalla la arquitectura interna del base (componentes de modelado acústico, tokenizador de audio o decodificador), por lo que no se puede confirmar si emplea un esquema de dos etapas tipo LLM más flow matching ni el número de tokens de entrenamiento. La model card tampoco especifica la composición del dataset de adaptación ni si se aplicaron técnicas de RLHF o DPO; en TTS estos métodos no son habituales y no se mencionan.

La innovación declarada es la adaptación al registro literario del teochew con una política de lectura un carácter-un sonido, lo que da una salida predecible y consistente para texto escrito. El modelo soporta clonación de voz zero-shot mediante un prompt de audio de 3 a 10 segundos, capacidad heredada de CosyVoice. La inferencia se realiza con el código de CosyVoice y admite CUDA, Apple Silicon (MPS) y CPU.

## Capacidades

- Síntesis de voz a partir de texto en caracteres chinos, con pronunciación literaria (文读) en teochew.
- Clonación de voz zero-shot: con una referencia de 3 a 10 segundos se reproduce esa voz.
- Lectura consistente de texto escrito: correspondencia un carácter-un sonido orientada a textos formales.
- Soporte de ejecución en CUDA, Apple Silicon (MPS) y CPU.
- Idiomas de entrada/salida: chino (zh) y teochew (nan); no se documentan otras lenguas.
- No se documentan tool calling, capacidades de agente, visión ni audio de entrada más allá del prompt de voz.

## Casos de uso

- Lectura de escrituras y textos religiosos: el modelo está pensado para leer pasajes bíblicos y textos formales en teochew, como muestran los ejemplos de la model card; su política de lectura literaria encaja con la recitación de textos escritos.
- Locución de avisos y comunicados: permite generar anuncios comunitarios (por ejemplo, convocatorias o avisos de reunión) en teochew formal, con voz clonada de un hablante de referencia para mantener familiaridad.
- Accesibilidad para hablantes de teochew: convertir texto escrito a audio para personas con dificultades de lectura o para la diáspora que quiere escuchar textos en su variedad.
- Preservación y difusión lingüística: generar material sonoro de lectura literaria para documentación, enseñanza o archivo de la lengua.
- Producción de audiolibros o boletines: narración de noticias y boletines con pronunciación uniforme y sin mezcla de acentos.
- Integración en aplicaciones de lectura: uso del modelo con el código de CosyVoice en servicios que conviertan texto a voz en tiempo de ejecución, incluyendo despliegue en CPU o Apple Silicon para entornos sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 0,5 mil millones de parámetros, la inferencia en precisión completa requiere del orden de 2-3 GB, y menos con cuantización, pero el autor no aporta cifras.
- GPU recomendadas: no especificadas; el modelo base CosyVoice se ejecuta habitualmente en GPU NVIDIA con CUDA.
- Compatibilidad con GPU de consumo: probable por el tamaño reducido, pero no confirmada por el autor.
- Opciones de despliegue: código de inferencia de CosyVoice (script `infer.py`), con soporte de CUDA, MPS y CPU; el repo incluye pesos ONNX, lo que facilita despliegues no dependientes de PyTorch, aunque no se documenta el procedimiento.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Notas |
|---|---|---|---|---|
| TeoRead-TTS | 0,5 B | nan (teochew), zh | Apache-2.0 | Especializado en lectura literaria de teochew; clonación zero-shot |
| Fun-CosyVoice3-0.5B-2512 | 0,5 B | zh y otros | Apache-2.0 | Modelo base generalista; no cubre teochew de forma específica |
| Otros TTS multilingües de tamaño similar | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- La versión v0.1 solo produce lectura literaria (文读): el habla coloquial y los modismos se leen también en registro formal, lo que suena antinatural en conversación.
- Los caracteres polifónicos se resuelven por contexto y algunos pueden leerse mal; el autor prevé corregirlo en la v0.2 con entrada por pinyin.
- No se documentan sesgos específicos, pero al derivar de un modelo base chino puede heredar sesgos de pronunciación y de datos del base.
- Riesgo de alucinación acústica o de pronunciaciones incorrectas en texto fuera de dominio; no hay métricas publicadas que lo cuantifiquen.
- Cobertura limitada a chino y teochew; no se documentan otros idiomas.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Fun-CosyVoice3-0.5B-2512, también Apache-2.0.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario limitados.
- No se documentan requisitos de hardware ni cifras de latencia, lo que dificulta planificar producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Joshlabsapp/TeoRead-TTS
- Modelo base: https://huggingface.co/FunAudioLLM/Fun-CosyVoice3-0.5B-2512
- Repositorio de CosyVoice: https://github.com/FunAudioLLM/CosyVoice
