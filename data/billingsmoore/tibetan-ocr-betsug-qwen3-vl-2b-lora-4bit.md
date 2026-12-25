# billingsmoore/tibetan-ocr-betsug-qwen3-vl-2b-lora-4bit

## Resumen

`tibetan-ocr-betsug-qwen3-vl-2b-lora-4bit` es un adaptador LoRA para OCR a nivel de línea de tibetano manuscrito semi-cursivo (estilo *betsug*), desarrollado por Jacob Moore (usuario `billingsmoore`). Se construye sobre el modelo multimodal `Qwen/Qwen3-VL-2B-Instruct` (2.130 millones de parámetros) y se entrena con QLoRA de 4 bits sobre el conjunto de datos `openpecha/OCR-Betsug`, curado por el Buddhist Digital Resource Center (BDRC) y publicado por OpenPecha.

El modelo aborda un problema de recursos limitados: los sistemas OCR generalistas rinden mal sobre escritura tibetana semi-cursiva, y la evaluación en esta lengua requiere métricas adaptadas (sílabas delimitadas por *tsheg* y segmentación de palabras). El adaptador logra un CER de 0,1824 en el split de test (2.833 líneas), con intervalos de confianza bootstrap del 95 % [0,1749, 0,1905].

Es relevante ahora porque acompaña a un artículo de 2026 sobre evaluación a nivel de sílaba y palabra en OCR tibetano (arXiv:2611.21303) y porque demuestra que un ajuste ligero (8,7 millones de parámetros entrenables sobre una base de 2B) puede especializarse en una escritura histórica de bajos recursos sin modificar el vocabulario del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL (transformer multimodal vision-language) con adaptador LoRA; QLoRA NF4 en entrenamiento |
| Parametros totales | 2,13B (modelo base Qwen3-VL-2B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Base entrenada con QLoRA 4 bits (NF4, doble cuantizacion, computo bf16); el adaptador se distribuye en safetensors sin cuantizar |
| Idiomas soportados | bo (tibetano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA: `adapter_model.safetensors`, `adapter_config.json`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3-VL-2B-Instruct`, un modelo vision-language de ~2,13B parámetros. El ajuste se realizó con QLoRA de 4 bits en formato NF4 con doble cuantización y cómputo en bf16, con rango r=8, alpha=16 y dropout 0,1 sobre las proyecciones q/k/v/o y gate/up/down. No se modificó el vocabulario: el BPE a nivel de byte de Qwen cubre el bloque tibetano (U+0F00–U+0FFF) a aproximadamente 1,33 tokens por carácter. En inferencia se emplea decodificación greedy con el prompt: imagen de la línea e instrucción *"Transcribe the Tibetan text in this line image. Output only the text."*

Los datos de entrenamiento provienen de `openpecha/OCR-Betsug`, con 25.485 líneas de entrenamiento y 2.833 de test, divididas 90/10 agrupando por página de origen para que ninguna página contribuya a ambos splits. La configuración de entrenamiento fue de 4.000 pasos, warmup del 12,5 % (500 pasos), tasa de aprendizaje 1e-4, batch efectivo de 8 (1 × 8 de acumulación de gradientes) y semilla 42.

## Capacidades

- Reconocimiento óptico de caracteres (image-to-text) a nivel de línea sobre tibetano manuscrito semi-cursivo (*betsug*).
- Transcripción directa de imagen a texto con salida limpia restringida a contenido textual.
- Manejo del rango Unicode tibetano (U+0F00–U+0FFF) mediante tokenización BPE a nivel de byte sin ampliación de vocabulario.
- Especialización en una lengua de bajos recursos y una escritura manuscrita concreta.
- Inferencia mediante la librería PEFT sobre el modelo base Qwen3-VL-2B-Instruct.

## Casos de uso

- Digitalización de manuscritos tibetanos semi-cursivos en archivos: cada página se segmenta en líneas y el adaptador transcribe cada línea con decodificación greedy, produciendo texto alineado por línea para catálogos digitales.
- Enriquecimiento de colecciones del BDRC o bibliotecas budistas: el modelo procesa lotes de líneas escaneadas y sirve de paso previo a la indexación y búsqueda sobre texto tibetano.
- Corpus lingüísticos y estudios de escritura: la salida por línea alimenta análisis de frecuencia de sílabas (*tsheg*) y palabras con paquetes como `tibetan-wer` y `botok`, útiles en investigación filológica.
- Evaluación comparativa de OCR tibetano: el adaptador se usa como referencia para medir CER, SER y SWER frente a otros modelos y configuraciones, tal como hace el artículo asociado.
- Revisión asistida de transcripciones en flujos editoriales: genera una primera transcripción por línea que un revisor humano valida, reduciendo el coste de tecleo manual en tibetano.
- Prototipado en investigación con hardware modesto: al ser un adaptador sobre una base de 2B, permite experimentar con OCR tibetano en GPUs de consumo o en cuadernos con VRAM limitada.

## Benchmarks y rendimiento

Datos declarados por el autor en el split de test de `openpecha/OCR-Betsug` (2.833 líneas, promediado macro por línea tras eliminar espacios iniciales y finales; intervalos bootstrap del 95 % con 10.000 remuestreos entre corchetes). CER es error a nivel de carácter; SER sobre sílabas delimitadas por tsheg; BoTok-SWER y BERT-SWER son tasas de error de palabra con segmentación de `botok` y `KoichiYasuoka/tibetan-bert-base-upos`; Gem-SWER usa segmentación de Gemini 2.5 Flash Lite sobre un subconjunto aleatorio de 500 líneas.

| Configuración | CER | SER | BoTok-SWER | BERT-SWER | Gem-SWER |
|---|---|---|---|---|---|
| Qwen3-VL-2B (4-bit QLoRA) | 0,1824 [0,1749; 0,1905] | 0,3284 [0,3212; 0,3357] | 0,4115 [0,4035; 0,4197] | 0,4985 [0,4870; 0,5115] | 1,0023 [0,9190; 1,0963] |

El campo `volatile`/`verified` de la model card indica `verified: false`, esto es, no son resultados verificados de forma independiente. No se han publicado en la información disponible resultados comparativos con otros modelos en la misma tabla.

## Requisitos de hardware

- VRAM estimada: la base Qwen3-VL-2B-Instruct en bf16 ocupa unos 4,3 GB de pesos (2,13B × 2 bytes); el adaptador LoRA añade aproximadamente 35 MB en bf16. Con cuantización de la base en 4 bits, los pesos rondan 1,1–1,3 GB, más overhead de activaciones para imágenes.
- GPU recomendadas: el modelo base puede ejecutarse en GPUs de 8–16 GB (por ejemplo, RTX 3060/4060 de 12–16 GB, RTX 4070, L4 o A10); para inferencia en bf16 con mayor margen de contexto y lote, L40S o A100.
- ¿Cabe en GPU de consumo? Sí, con cuantización de la base a 4 bits o fp16 en tarjetas de 8 GB o más; en configuración bf16 el modelo base ronda los 4–5 GB de pesos, por lo que también cabe en GPUs de 6–8 GB con margen limitado.
- Opciones de despliegue: PEFT sobre `Qwen/Qwen3-VL-2B-Instruct` con `transformers` (patrón habitual para adaptadores LoRA); la inferencia de referencia está en el repositorio `billingsmoore/tibetan-ocr-khyentsewangpo-bundle` (`inference.py`). No hay indicios en la información disponible de compatibilidad empaquetada con vLLM, Ollama o llama.cpp para este adaptador.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

La información disponible no incluye resultados de otros modelos de OCR tibetano con métricas comparables en la misma tabla. Los elementos disponibles para comparar son el modelo base y el conjunto de adaptadores del mismo autor:

| Modelo | Base / tipo | Parámetros | Contexto | CER (Betsug test) | Licencia |
|---|---|---|---|---|---|
| tibetan-ocr-betsug-qwen3-vl-2b-lora-4bit | Qwen3-VL-2B + LoRA | 2,13B (8,7M entrenables) | no disponible | 0,1824 | Apache 2.0 |
| Qwen3-VL-2B-Instruct (sin ajuste) | Transformer multimodal | 2,13B | no disponible | no disponible | no disponible en esta ficha |
| Otros checkpoints de la colección Tibetan OCR de `billingsmoore` | Adaptadores LoRA | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Resultados no verificados: las métricas de la model card figuran con `verified: false`; conviene reproducirlas con el código y la configuración publicados.
- Especialización estrecha: el adaptador está entrenado únicamente sobre *betsug* (semi-cursiva) y a nivel de línea; no se documenta su rendimiento sobre otros estilos (por ejemplo, *uchen* impreso o manuscrito) ni sobre imágenes de página completa.
- Riesgo de alucinación: al ser un modelo generativo multimodal, puede producir transcripciones plausibles pero incorrectas; las tasas de error reportadas (CER 0,1824; SER 0,3284; BoTok-SWER 0,4115) implican que la revisión humana es necesaria en flujos de producción.
- Segmentación de Gemini como referencia: Gem-SWER (1,0023) procede de un subconjunto de 500 líneas y de la segmentación de Gemini 2.5 Flash Lite, no de un estándar de referencia; la comparación con ese valor debe interpretarse con cautela.
- Contexto e idioma: la longitud de contexto no está documentada y el adaptador está orientado solo al tibetano (`bo`); no hay evidencia de generalización multilingüe.
- Licencia: el adaptador es Apache 2.0, pero el dataset de entrenamiento `OCR-Betsug` se publica bajo ODC-By v1.0, que exige atribución al Buddhist Digital Resource Center; verificar la procedencia del texto original si se usa en producción.
- Requisito de dependencias: la inferencia exige cargar el modelo base Qwen3-VL-2B-Instruct y el adaptador PEFT; el repositorio de este adaptador tiene tamaño 0,0 GB (solo contiene los ficheros del adaptador).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billingsmoore/tibetan-ocr-betsug-qwen3-vl-2b-lora-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Dataset de entrenamiento (OCR-Betsug): https://huggingface.co/datasets/openpecha/OCR-Betsug
- Salidas de evaluación en test: https://huggingface.co/datasets/billingsmoore/tibetan-ocr-eval-outputs
- Colección Tibetan OCR: https://huggingface.co/collections/billingsmoore/tibetan-ocr-6b297ea7e97adc100710d74d
- Código de entrenamiento e inferencia: https://huggingface.co/billingsmoore/tibetan-ocr-khyentsewangpo-bundle
- Artículo de evaluación (Moore y Lauren, 2026): https://arxiv.org/abs/2611.21303
- Informe técnico de Qwen3-VL: https://arxiv.org/abs/2511.21631
- Paquete de métricas `tibetan-wer`: https://pypi.org/project/tibetan-wer/
- Segmentador BERT usado en evaluación: https://huggingface.co/KoichiYasuoka/tibetan-bert-base-upos
