# Helsinki-NLP/opus-mt-bcl-fr

## Resumen

opus-mt-bcl-fr es un modelo de traducción automática neuronal del proyecto OPUS-MT, mantenido por el grupo de investigación de Helsinki-NLP (Universidad de Helsinki). Traduce del bcl (bicolano, idioma hablado en Filipinas) al francés, un par de bajo recursos que en este momento casi no tiene cobertura en sistemas comerciales de traducción.

El modelo se basa en una arquitectura transformer-align entrenada sobre datos del corpus OPUS con normalización y segmentación mediante SentencePiece. El repositorio ocupa 0,9 GB y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial y despliegue en producción sin restricciones de redistribución, siempre que se respeten los términos de atribución.

Su relevancia actual es acotada pero clara: cubre una dirección lingüística rara con una métrica publicada (BLEU 35,0 y chr-F 0,527 en JW300 bcl-fr), lo que lo convierte en una opción reproducible y verificable para pipelines multilingües que necesiten traducir contenido bicolano a francés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer-align (seq2seq) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | bcl (origen) y fr (destino) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch / TensorFlow (transformers); repo de 0,9 GB |

## Arquitectura y entrenamiento

Modelo de traducción neuronal seq2seq de tipo transformer-align, entrenado dentro del proyecto OPUS-MT con los datos paralelos del corpus OPUS. El preprocesado consiste en normalización y segmentación con SentencePiece. No se especifica en la información disponible el número de capas, dimensión del modelo ni número de cabezas de atención.

El entrenamiento se realizó sobre el conjunto de datos OPUS para el par bcl-fr. No se documenta en la model card el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de ajuste fino con RLHF o DPO. Tampoco se mencionan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Traducción automática de texto en una única dirección: bcl (bicolano) a fr (francés).
- Generación de texto condicionada a la secuencia origen, propia de un modelo seq2seq.
- No incluye soporte declarado de tool calling ni function calling.
- No está diseñado para razonamiento multi-turno ni para uso como agente.
- Capacidad multilingüe limitada estrictamente al par bcl-fr; no es un modelo multilingüe general.
- No se documentan capacidades de visión, audio ni modo de pensamiento extendido.

## Casos de uso

- Traducción de documentación comunitaria: artículos y guías escritas en bicolano dirigidas a hablantes de francés, aprovechando el único par publicado y su BLEU de 35,0 sobre JW300.
- Preservación lingüística digital: digitalización de corpus en bcl y generación de versiones en francés para archivos académicos comparados.
- Localización de contenido institucional: traducción de avisos, formularios y comunicados de organizaciones que trabajan con comunidades bicolanas y públicos francófonos.
- Investigación en lenguas de bajos recursos: uso como línea base reproducible en experimentos de NMT para idiomas filipinos con traducción a una lengua de gran difusión como el francés.
- Análisis de textos paralelos: generación de alineamientos bcl-fr para entrenar o evaluar otros modelos del mismo par.
- Integración en pipelines de extracción de contenido multilingüe: traducción automática de comentarios o reseñas en bcl dentro de sistemas que necesiten clasificar o resumir el contenido en francés.
- Docencia y prototipado: ejemplo didáctico de un modelo OPUS-MT completo para enseñar fine-tuning o evaluación de traducción en pares de bajo recursos.

## Benchmarks y rendimiento

| Testset | BLEU | chr-F |
|---|---|---|
| JW300.bcl.fr | 35,0 | 0,527 |

No se han publicado en la información disponible resultados adicionales de benchmarks ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; con un repositorio de 0,9 GB en precisión completa, la inferencia en fp16 requiere aproximadamente entre 1 y 2 GB de VRAM, aunque el dato no está confirmado por el autor.
- GPU recomendadas: no disponibles de forma explícita. Un modelo de traducción de este tamaño debería ejecutarse sin problemas en GPUs consumer como RTX 3060, RTX 4090 o incluso CPU.
- Cabida en GPU consumer: cabe con holgura en cualquier GPU con al menos 2 GB de VRAM; también es viable en CPU para cargas pequeñas.
- Opciones de despliegue: transformers (PyTorch y TensorFlow), servidores de inferencia compatibles con la librería transformers; no se documenta exportación a GGUF, Ollama, vLLM ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Par de idiomas | Arquitectura | Licencia | Contexto | Rendimiento |
|---|---|---|---|---|---|
| Helsinki-NLP/opus-mt-bcl-fr | bcl → fr | Transformer-align | Apache 2.0 | no disponible | BLEU 35,0 (JW300) |
| Otros modelos OPUS-MT del par bcl-* | bcl → otros idiomas | Transformer-align | Apache 2.0 / otras | no disponible | no disponible en esta ficha |
| Sistemas NMT comerciales generales | múltiple | propietaria | propietaria | variable | no disponible para bcl-fr |

No se dispone de datos suficientes en la información proporcionada para una comparativa cuantitativa con modelos alternativos del mismo par o de la misma categoría.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para el par bcl-fr; no admite cambio de dirección ni otros idiomas sin reentrenamiento.
- No se documentan sesgos conocidos, pero al tratarse de un corpus de bajo recursos (JW300 y OPUS), es probable que el rendimiento sea sensible al dominio y al registro del texto de entrada.
- Riesgo de alucinación bajo en modelos seq2seq puros de traducción, aunque puede producir traducciones literales o erróneas en frases fuera de dominio.
- No se documenta la longitud máxima de secuencia soportada, lo que obliga a probar empíricamente con entradas largas.
- La licencia Apache 2.0 permite uso comercial y modificación, siempre que se conserve el aviso de licencia y atribución.
- El par bcl-fr no está cubierto en sistemas comerciales ampliamente extendidos, lo que dificulta comparar calidad en producción; cualquier uso en producción debe validarse con un conjunto de evaluación propio en el dominio objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-bcl-fr
- README del modelo en OPUS-MT-train: https://github.com/Helsinki-NLP/OPUS-MT-train/blob/master/models/bcl-fr/README.md
- Pesos originales: https://object.pouta.csc.fi/OPUS-MT-models/bcl-fr/opus-2020-01-08.zip
- Traducciones del test set: https://object.pouta.csc.fi/OPUS-MT-models/bcl-fr/opus-2020-01-08.test.txt
- Puntuaciones del test set: https://object.pouta.csc.fi/OPUS-MT-models/bcl-fr/opus-2020-01-08.eval.txt
- Artículo de OPUS-MT: https://doi.org/10.1007/s10579-023-09704-w
