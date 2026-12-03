# edsongr/lab-tiny-ptbr-1M

## Resumen

lab-tiny-ptbr-1M es un modelo de lenguaje diminuto de 918.592 parámetros entrenado desde cero en portugués de Brasil por el autor independiente edsongr. Forma parte de una replicación del estudio TinyStories (Eldan y Li, 2023) que cubre siete tamaños (1M, 3M, 7M, 9M, 13M, 22M y 33M); este repositorio corresponde al escalón más pequeño. El objetivo del trabajo es estudiar hasta qué punto un transformer minúsculo puede producir texto gramaticalmente coherente cuando se le entrena exclusivamente con cuentos infantiles sintéticos.

El modelo resuelve un problema de investigación, no de producción: sirve como banco de pruebas controlado para analizar la relación entre tamaño, datos y calidad lingüística en una lengua distinta del inglés, en este caso el portugués brasileño. Emplea una arquitectura transformer decoder-only con RoPE, RMSNorm, MLP GELU de expansión 4x y embeddings de entrada y salida compartidos, con una dimensión oculta de 64, 8 capas, 2 cabezas de atención y un contexto de 1024 tokens.

El repositorio incluye dos variantes: `base/` (preentrenamiento, continuación de texto) y `sft/` (ajuste fino supervisado que genera cuentos a partir de una petición estructurada). Es relevante ahora como referencia metodológica para quienes investigan modelos pequeños y como ejemplo de adaptación de TinyStories a otra lengua, con resultados que el propio autor califica de insuficientes en coherencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con RoPE, RMSNorm, MLP GELU 4x y embeddings de entrada/salida compartidos |
| Parametros totales | 918.592 (394.304 sin contar embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan variantes GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | Portugues de Brasil (pt) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria pytorch; no usa la libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 8 capas con dimensión oculta 64, 2 cabezas de atención, contexto de 1024 tokens y un vocabulario de 8192 tokens construido con un BPE propio. Incorpora RoPE para la codificación posicional, RMSNorm como normalización, una MLP GELU con factor de expansión 4x y pesos compartidos entre los embeddings de entrada y la proyección de salida. El código del modelo vive en `model.py` y no depende de la librería `transformers`.

El preentrenamiento consistió en 3 épocas sobre aproximadamente 2,03 mil millones de tokens procesados, a partir de unos 3 GB de texto (676 millones de tokens) procedente de tres fuentes a partes iguales: cuentos y textos sobre cuentos generados en el propio estudio con Gemma 3, el dataset Boakpe/historinhas y DominuZ/TinyStories-pt-BR. Los siete tamaños del estudio vieron los mismos datos en el mismo orden. Después se aplicó un SFT de 30.000 pares petición-respuesta extraídos de los datos generados y excluidos del preentrenamiento, con 3 épocas y pérdida calculada solo sobre la respuesta. Una fracción pequeña de los datos generados (aproximadamente el 1,5% del preentrenamiento y el 1,4% del SFT) provino de Gemini Flash-Lite y no se redistribuye. Los detalles de configuración y los registros están en `base/treino.json` y `sft/treino.json`.

## Capacidades

- Generación de texto en portugués brasileño, limitada al dominio de cuentos infantiles cortos.
- Continuación de texto en la variante `base` a partir de un prefijo (por ejemplo, "Era uma vez").
- Generación condicionada en la variante `sft` a partir de una petición estructurada con campos opcionales: `Tipo`, `Público`, `Palavras`, `Personagens`, `Cenário`, `Tom`, `Estilo`, `Problema`, `Características`, `Final` y `Tamanho`.
- Generación de textos sobre cuentos con campos propios: `Tema`, `Foco`, `Público`, `Formato`, `Analogia`, `Palavra`, `Tom` y `Tamanho`.
- Adaptación a franjas de público definidas en el entrenamiento: niños de 3 a 5, 6 a 8 y 9 a 11 años, y adolescentes de 12 a 14 años.
- No dispone de tool calling, function calling, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Investigación sobre escalado en modelos pequeños: el modelo sirve como punto de control del tamaño mínimo en una curva de siete escalones (1M a 33M) entrenada con los mismos datos y orden, lo que permite aislar el efecto del número de parámetros.
- Estudio de adquisición de gramática frente a coherencia: al ser un modelo de 1M de parámetros, permite analizar empíricamente el fenómeno descrito en TinyStories, donde la morfosintaxis emerge antes que la coherencia narrativa.
- Adaptación de metodologías de datos sintéticos a otras lenguas: el pipeline de generación con Gemma 3 y el SFT con peticiones estructuradas es replicable para construir recursos de cuentos en portugués u otras lenguas de bajos recursos.
- Docencia y divulgación: su tamaño (menos de un millón de parámetros) y su código sin dependencia de `transformers` lo hacen apto para explicar el funcionamiento interno de un transformer en cursos y talleres.
- Pruebas de infraestructura de entrenamiento: sirve como modelo de humo para validar pipelines de preentrenamiento y SFT antes de escalar a tamaños mayores de la misma familia.
- Generación de borradores de cuentos infantiles con revisión humana obligatoria: la variante `sft` puede producir textos condicionados por público, personajes y tono, siempre que un adulto corrija contradicciones y errores factuales antes de cualquier uso.

## Benchmarks y rendimiento

El autor no publica resultados en benchmarks estándar (MMLU, HumanEval, GSM8K u otros). La evaluación disponible es una rúbrica de 1 a 5 aplicada por un evaluador LLM (DeepSeek V4 Pro) sobre 210 textos generados por la variante SFT a partir de 70 peticiones.

| Metrica | lab-tiny-ptbr-1M (SFT) | Textos de referencia (generador) |
|---|---|---|
| Perdida de validacion (preentrenamiento) | 2,919 | No aplica |
| Perdida (SFT) | 2,732 | No aplica |
| Nota media (1-5) | 1,77 | 4,51 |
| Coherencia (1-5) | 1,21 | No disponible |
| Adecuacion al publico (1-5) | 2,01 | No disponible |

El autor señala que ningún modelo del estudio escribe textos coherentes de forma consistente: la gramática aparece antes que la coherencia, como en TinyStories, pero el nivel de coherencia queda muy por debajo del estudio original.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en precisión completa (918.592 parámetros a 32 bits rondan los 3,7 MB, más el vocabulario y el estado de activaciones para 1024 tokens). Cabe holgadamente en cualquier GPU consumer, e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; cualquier GPU moderna (RTX 3060 o superior) ejecuta la inferencia sin cuello de botella. Una A100 o H100 estaría completamente sobredimensionada.
- Cabe en GPU consumer: sí, en cualquier modelo con al menos 1 GB de VRAM, y en la práctica también en CPU.
- Opciones de despliegue: el repositorio proporciona un script propio (`gerar.py`) que depende de `torch`, `tokenizers` y `safetensors`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y al no usar `transformers` la integración con esos servidores requeriría trabajo adicional.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Notas |
|---|---|---|---|---|---|
| lab-tiny-ptbr-1M | 918.592 | 1024 | pt-BR | Apache-2.0 | Escalon minimo de la replicacion TinyStories en portugues |
| Otros tamanos de la misma familia (3M, 7M, 9M, 13M, 22M, 33M) | 3M a 33M | 1024 | pt-BR | Apache-2.0 | Mismos datos y orden; permiten comparar el efecto del tamano |
| TinyStories original (Eldan y Li, 2023) | 1M a 33M | No disponible | en | No disponible | Estudio de referencia en ingles; coherencia superior segun el autor |
| Modelos de produccion en portugues (p. ej. variantes de 1B o mas) | Miles de millones | Miles de tokens | pt | Variable | Fuera de categoria por tamano; no comparables en esta escala |

No se dispone de datos de benchmarks comparativos directos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: el autor indica explícitamente que no sirve para uso en producción. Los textos presentan contradicciones frecuentes y hechos históricos erróneos.
- Entrenado solo con cuentos infantiles cortos; fuera de ese dominio la salida carece de sentido.
- Coherencia muy baja: nota media de 1,77 sobre 5 y coherencia de 1,21 sobre 5 en la evaluación del propio autor, frente a 4,51 de los textos de referencia.
- Sesgos heredados de los modelos que generaron los datos: Gemma 3, GPT-3.5/4 a través de TinyStories y el generador del dataset Historinhas.
- Vocabulario BPE propio de 8192 tokens y contexto de 1024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Solo portugués de Brasil; no hay soporte multilingüe.
- No usa la librería `transformers`, lo que limita la integración con el ecosistema estándar (pipelines, servidores de inferencia, herramientas de cuantización).
- Licencia Apache-2.0 permisiva para uso comercial, pero los datos generados con Gemini Flash-Lite no se redistribuyen y los términos de las fuentes originales (TinyStories-pt-BR con CDLA-Sharing-1.0, Historinhas con Apache-2.0) deben respetarse en cualquier uso derivado.
- Riesgo alto de alucinación factual, documentado por el propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/edsongr/lab-tiny-ptbr-1M
- Repositorio de código y análisis: https://github.com/Edsongr/Laboratorio-TinyStories-PT-BR
- Paper original de TinyStories: https://arxiv.org/abs/2305.07759
- Dataset Boakpe/historinhas: https://huggingface.co/datasets/Boakpe/historinhas
- Dataset DominuZ/TinyStories-pt-BR: https://huggingface.co/datasets/DominuZ/TinyStories-pt-BR
