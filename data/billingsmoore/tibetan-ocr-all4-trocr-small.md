# billingsmoore/tibetan-ocr-all4-trocr-small

## Resumen

`tibetan-ocr-all4-trocr-small` es un modelo de reconocimiento óptico de caracteres (OCR) a nivel de línea para tibetano, desarrollado por Jacob Moore (usuario `billingsmoore`) y ajustado a partir de `microsoft/trocr-small-stage1`. Resuelve un problema de nicho: la transcripción automática de texto tibetano impreso, xilográfico y manuscrito, un idioma de bajos recursos con cobertura escasa en sistemas OCR comerciales.

La arquitectura es un encoder-decoder de visión: encoder DeiT-Small y decoder de 6 capas, con un total de 28,7 millones de parámetros. El autor sustituyó el vocabulario de subpalabras del decoder por un vocabulario de caracteres tibetanos, reinicializando `embed_tokens` y `output_projection`, y realizó un ajuste fino completo sobre cuatro corpus (tipografía moderna, xilografía, cursiva y semicursiva) con un total de 89.249 líneas de entrenamiento.

Su relevancia actual radica en que viene acompañado de un artículo (arXiv:2611.21303) que evalúa el OCR tibetano con métricas específicas del idioma (CER, SER y errores a nivel de palabra con tres segmentadores distintos), y en que publica resultados comparativos en configuraciones de 8 y 4 bits, algo poco habitual en modelos de este tamaño.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-encoder-decoder (TrOCR): encoder DeiT-Small + decoder transformer de 6 capas |
| Parámetros totales | 28.752.512 (28,7 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de imagen fijada a 384x384 por el procesador del checkpoint base) |
| Tipos de cuantización | 8 bits y 4 bits post-entrenamiento con bitsandbytes en tiempo de carga (sin pesos separados) |
| Idiomas soportados | Tibetano (`bo`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (`model.safetensors`), más `config.json`, `generation_config.json`, `char_vocab.json`, `tokenizer.py` |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/trocr-small-stage1`, un encoder-decoder de visión compuesto por un encoder DeiT-Small y un decoder transformer de 6 capas. Antes del ajuste fino se reemplazó el vocabulario de subpalabras del decoder por un vocabulario de caracteres tibetanos: `embed_tokens` y `output_projection` se redimensionaron y reinicializaron de forma aleatoria, mientras que el resto de los pesos se conservaron. El ajuste fino fue completo (todos los pesos). El tokenizador es una clase propia (`TibetanCharTokenizer`, en `tokenizer.py`).

El entrenamiento se realizó de forma conjunta sobre cuatro datasets: KhyentseWangpo (tipografía moderna), Karmapa8 (xilografía), OCR-Drutsa (cursiva manuscrita) y OCR-Betsug (semicursiva manuscrita). Cada corpus se dividió 90/10 agrupando por página de origen, de modo que ninguna página aporta líneas a ambos conjuntos: 89.249 líneas de entrenamiento y 9.929 de test. El presupuesto de pasos se escaló con el número de datasets para mantener aproximadamente constante el número de pasadas por ejemplo. Hiperparámetros: 16.000 pasos, warmup del 12,5 % (2.000 pasos), tasa de aprendizaje 3,75e-5, batch efectivo de 32 (4 x 8 de acumulación de gradiente) con estados del optimizador AdamW en 8 bits, semilla 42. No se menciona RLHF ni DPO.

## Capacidades

- Reconocimiento de texto tibetano a nivel de línea en tres registros: tipografía moderna, xilografía y manuscrito (cursiva y semicursiva).
- Salida de texto plano carácter a carácter mediante decodificación greedy, según el script de inferencia publicado por el autor.
- Procesamiento de imágenes redimensionadas a 384x384 por el procesador del checkpoint base.
- Soporte de cuantización en carga con bitsandbytes (8 y 4 bits) para reducir huella de memoria.
- Capacidad multilingüe: no disponible; el modelo está entrenado únicamente en tibetano (`bo`).
- No soporta tool calling, agentes, razonamiento multi-paso ni modalidades de audio o vídeo.

## Casos de uso

- Digitalización de fondos bibliográficos tibetanos: el modelo transcribe líneas de xilografías (Karmapa8) y ediciones modernas (KhyentseWangpo), lo que permite convertir catálogos escaneados en texto indexable sin intervención manual línea a línea.
- Procesamiento de manuscritos cursivos y semicursivos: al estar entrenado sobre OCR-Drutsa y OCR-Betsug, cubre escrituras que los OCR genéricos no reconocen y que suelen requerir transcripción humana.
- Construcción de corpus para investigación en lingüística tibetana: la salida carácter a carácter y el tokenizador propio facilitan el alineamiento posterior con anotaciones morfológicas y la generación de corpus de entrenamiento para modelos de lenguaje en `bo`.
- Evaluación reproducible de sistemas OCR: el modelo sirve como línea base públicas con métricas CER, SER y SWER publicadas, útil para comparar nuevos modelos o segmentadores sobre el mismo split de test.
- Despliegue en entornos con recursos limitados: con 28,7 M de parámetros y cuantización de 8 bits, puede ejecutarse en CPU o en GPU de gama baja para pipelines de digitalización por lotes.
- Integración en herramientas de edición y corrección: como entrada de un flujo que segmenta, transcribe y marca líneas de baja confianza para revisión humana en proyectos de preservación documental.
- Extracción de texto en aplicaciones de lectura asistida: transcripción de páginas sueltas para búsqueda full-text en archivos monásticos o académicos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test conjunto (9.929 líneas), con intervalos de confianza bootstrap del 95 % (10.000 remuestreos) entre corchetes. CER: tasa de error por carácter; SER: tasa de error por sílaba delimitada por tsheg; BoTok-SWER y BERT-SWER: tasas de error por palabra tras segmentar con `botok` y con `KoichiYasuoka/tibetan-bert-base-upos`; Gem-SWER: segmentación con Gemini 2.5 Flash Lite sobre un subconjunto aleatorio de 500 líneas. Tasas calculadas con el paquete `tibetan-wer`.

| Configuración | CER | SER | BoTok-SWER | BERT-SWER | Gem-SWER |
|---|---|---|---|---|---|
| standard | 0,2115 [0,2063; 0,2166] | 0,3546 [0,3497; 0,3596] | 0,4444 [0,4391; 0,4498] | 0,5152 [0,5099; 0,5204] | 0,9812 [0,8777; 1,1058] |
| 8 bits | 0,2174 [0,2121; 0,2226] | 0,3644 [0,3595; 0,3694] | 0,4572 [0,4519; 0,4626] | 0,5276 [0,5223; 0,5327] | 0,9817 [0,8941; 1,0784] |
| 4 bits | 0,6531 [0,6468; 0,6594] | 1,1225 [1,1173; 1,1281] | 1,1037 [1,0993; 1,1082] | 1,1128 [1,1054; 1,1204] | 1,5870 [1,4293; 1,7714] |

Lectura técnica: la cuantización de 8 bits degrada el CER en apenas 6 milésimas (0,2115 a 0,2174), mientras que la de 4 bits lo triplica hasta 0,6531 y supera el 100 % en las métricas a nivel de sílaba y palabra, por lo que en producción solo es recomendable la de 8 bits.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 28,7 M de parámetros en `float32` el peso ocupa aproximadamente 115 MB, y en 8 bits alrededor de 29 MB más el estado de carga del cuantizador.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente por tamaño de pesos; no se publican mediciones específicas para A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer actual (por ejemplo RTX 3060, RTX 4090) y también en CPU, dado el tamaño reducido del modelo.
- Opciones de despliegue: librería `transformers` (el modelo usa una clase de tokenizador propia incluida en el repo, por lo que conviene cargarlo con `trust_remote_code`); no hay confirmación de soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El cuantizado en 4 bits mostrado en los benchmarks indica que el modelo se ejecuta, pero no se publican tiempos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `billingsmoore/tibetan-ocr-all4-trocr-small` | 28,7 M | imagen 384x384 | CER 0,2115; SER 0,3546 (test all4) | Apache 2.0 | Hugging Face, 55 descargas |
| `microsoft/trocr-small-stage1` | ~62 M en el paper original (metadatos del Hub no disponibles aquí) | imagen 384x384 | no disponible en la información | MIT (licencia del modelo base; no confirmada aquí) | Hugging Face, checkpoint base |
| OCR tibetanos alternativos (opus-mt o mt5-like) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de otros modelos OCR para tibetano comparables con métricas publicadas; la comparativa cuantitativa queda limitada al propio checkpoint base y a las configuraciones de cuantización del mismo modelo.

## Limitaciones y advertencias

- Entrenado exclusivamente en tibetano (`bo`); no debe esperarse ningún rendimiento en otros idiomas ni en tibetano romanizado.
- La cuantización de 4 bits degrada severamente el resultado (CER 0,6531 frente a 0,2115 en estándar); no es adecuada para producción sin validación previa.
- Las métricas a nivel de palabra dependen del segmentador: Gem-SWER (0,9812) es casi un orden de magnitud peor que BoTok-SWER (0,4444), lo que indica fuerte sensibilidad a la segmentación y sugiere cautela al interpretar y comparar resultados.
- Los resultados de la model index están marcados como `verified: false`, es decir, no verificados de forma independiente.
- Alcance limitado a reconocimiento de líneas: no realiza detección, segmentación de líneas ni soporte de diseño complejo de página.
- Licencia Apache 2.0 en el modelo, pero los datos de entrenamiento tienen condiciones propias: KhyentseWangpo, OCR-Drutsa y OCR-Betsug están bajo ODC-By v1.0 (requiere atribución) y la página de Karmapa8 no declara licencia, lo que conviene revisar antes de un uso comercial.
- Riesgo de alucinación y errores sistemáticos en glifos poco frecuentes, degradación de imagen o escritura manuscrita muy cursiva, dado que es un modelo entrenado con 89.249 líneas y 16.000 pasos.
- Requiere código propio en el repo (`tokenizer.py`) para cargar el tokenizador; la inferencia estándar de `transformers` puede fallar si no se carga correctamente.
- Descargas y adopción muy bajas (55 descargas, 0 likes en el momento de la ficha), por lo que no hay evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billingsmoore/tibetan-ocr-all4-trocr-small
- Artículo: J. Moore y P. Lauren, "Syllable- and Word-Level Evaluation of Tibetan OCR", arXiv:2611.21303 (2026): https://arxiv.org/abs/2611.21303
- Salidas de evaluación en test: https://huggingface.co/datasets/billingsmoore/tibetan-ocr-eval-outputs
- Colección Tibetan OCR: https://huggingface.co/collections/billingsmoore/tibetan-ocr-6b297ea7e97adc100710d74d
- Código de entrenamiento e inferencia: https://huggingface.co/billingsmoore/tibetan-ocr-khyentsewangpo-bundle
- Dataset BDRC/KhyentseWangpo: https://huggingface.co/datasets/BDRC/KhyentseWangpo
- Dataset BDRC/Karmapa8: https://huggingface.co/datasets/BDRC/Karmapa8
- Dataset openpecha/OCR-Drutsa: https://huggingface.co/datasets/openpecha/OCR-Drutsa
- Dataset openpecha/OCR-Betsug: https://huggingface.co/datasets/openpecha/OCR-Betsug
- Paquete de evaluación `tibetan-wer`: https://pypi.org/project/tibetan-wer/
- Checkpoint base: https://huggingface.co/microsoft/trocr-small-stage1
