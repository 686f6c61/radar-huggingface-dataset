# cdleong/signclip-asl

## Resumen

SignCLIP-ASL es un modelo de representación multimodal que proyecta poses de lengua de signos americana (ASL) y texto en un mismo espacio vectorial de 768 dimensiones, entrenado de forma contrastiva al estilo de CLIP. Lo desarrollan Zifan Jiang, Gerard Sant, Amit Moryossef, Mathias Müller, Rico Sennrich y Sarah Ebling (Universidad de Zúrich); esta versión concreta (`cdleong/signclip-asl`, config `signclip_asl/asl_finetune`) es una conversión a `safetensors` realizada por Colin Leong para poder usarlo sin depender de fairseq.

Resuelve tareas de recuperación entre signos y texto (sign-to-text y text-to-sign) y de similitud entre signos, por ejemplo para buscar vídeos que contengan un signo concreto. El modelo combina una torre de pose de 12 capas BERT sobre poses de MediaPipe Holistic (609 características por fotograma, hasta 256 fotogramas) y una torre de texto basada en `bert-base-cased` ajustada.

Es relevante porque ofrece pesos ya entrenados y accesibles bajo licencia MIT para un problema poco cubierto (representación de lengua de signos), con una verificación numérica de que la conversión reproduce las embeddings del checkpoint original de fairseq con un error máximo de 3,2e-6 en poses y 1e-6 en texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dual encoder contrastivo tipo CLIP: torre de pose (BERT de 12 capas sobre poses) + torre de texto (`bert-base-cased` ajustado) |
| Parametros totales | 194.232.576 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 256 fotogramas de pose (ampliable a 510 vía `max_pose_frames`, aunque fuera de distribución); texto limitado por `bert-base-cased` |
| Tipos de cuantizacion | No disponible (pesos en safetensors; la model card no documenta cuantizaciones) |
| Idiomas soportados | Inglés (`en`), con etiquetas de idioma en los prompts (por ejemplo `<en> <ase> house`) |
| Licencia | MIT |
| Formato de pesos | safetensors (tamaño del repo: 0,8 GB) |

## Arquitectura y entrenamiento

SignCLIP sigue un esquema de doble torre entrenado con aprendizaje contrastivo. La torre de pose es un transformer BERT de 12 capas que procesa secuencias de poses de MediaPipe Holistic: cuerpo, 128 puntos del contorno facial y ambas manos, con 609 características por fotograma y un máximo de 256 fotogramas. La torre de texto parte de `bert-base-cased` y se ajusta para alinear frases con poses; los prompts incorporan etiquetas de idioma. Las embeddings se obtienen por mean pooling y no están normalizadas L2: la puntuación de pares se hace con producto escalar, tal como en el código original.

El modelo se inicializa desde `baseline_temporal` y se ajusta sobre tres conjuntos de ASL aislada: PopSign, ASL Citizen y Sem-Lex. La conversión desde el checkpoint original de fairseq (`asl_finetune_checkpoint_best.pt`, 2.612.376.618 bytes) elimina el estado del optimizador y los pesos del pooler de BERT no utilizados, y conserva en la torre de pose solo las filas [CLS] y [SEP] de sus embeddings de palabra. El SHA-256 del checkpoint fuente queda registrado en `config.json`.

## Capacidades

- Recuperación sign-to-text: dada una pose, devuelve la frase de texto más probable en el espacio compartido.
- Recuperación text-to-sign: dada una frase, localiza poses compatibles.
- Similitud sign-to-sign: comparación entre poses, útil para búsqueda de vídeos por signo.
- Extracción de características (pipeline `feature-extraction`): embeddings de 768 dimensiones para poses y textos.
- Procesamiento de secuencias de pose de hasta 256 fotogramas (con `embed_windows` para vídeos más largos).
- Soporte multilingüe a nivel de etiquetas de idioma en los prompts (`<en> <ase>`), aunque el ajuste concreto es para ASL.
- No incluye generación de texto, tool calling, agentes ni capacidades de visión sobre imagen RGB: trabaja exclusivamente sobre poses.

## Casos de uso

- Búsqueda en archivos de vídeo en lengua de signos: indexar las poses extraídas de cada clip con `embed_poses` y recuperar los segmentos relevantes ante una consulta de texto mediante producto escalar en el espacio de 768 dimensiones.
- Diccionario ASL interactivo: el usuario graba un signo, se extrae la pose con MediaPipe Holistic y el modelo devuelve las palabras más cercanas (`embed_poses` frente a un banco de `embed_texts`).
- Anotación asistida de corpus: dado un conjunto de glosas o frases candidatas, ordenar automáticamente las poses de un corpus por similitud para acelerar el etiquetado manual.
- Verificación de calidad de grabaciones: comparar la pose de un signo producido por un intérprete o estudiante con la pose de referencia y usar la similitud como señal de corrección.
- Sistemas de recomendación de contenido signado: agrupar vídeos por similitud sign-to-sign para sugerir material relacionado sin necesidad de transcripción previa.
- Búsqueda dentro de plataformas educativas: permitir consultas textuales sobre un catálogo de lecciones en ASL, recuperando los fragmentos donde aparece el signo consultado.
- Filtrado y deduplicación de datasets de poses: detectar clips casi idénticos mediante similitud sign-to-sign antes de entrenar otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al paper de EMNLP 2024 para detalles de splits y evaluación, pero no incluye cifras en la información proporcionada. El único dato cuantitativo de verificación es la reproducibilidad de la conversión: error máximo de 3,2e-6 en poses y 1e-6 en texto frente al código original de fairseq (`J22Melody/fairseq`, commit `a819944`).

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 0,8 GB en safetensors, por lo que en precisión nativa (fp32) ronda 0,8 GB de pesos; en fp16/bf16 bajaría a unos 0,4 GB. No hay datos oficiales de VRAM pico.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente para los pesos; no se han publicado requisitos específicos.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060 o superiores; incluso podría ejecutarse en CPU para cargas por lotes pequeños.
- Opciones de despliegue: el paquete `signclip-inference` (instalable con `pip install "git+https://github.com/cleong110/signclip-inference"`), que expone `SignCLIP.from_pretrained`, `embed_poses`, `embed_texts`, `embed_windows` y `format_prompt`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. Como referencia cualitativa, el propio modelo se presenta como una variante de SignCLIP (Jiang et al., EMNLP 2024) ajustada específicamente a ASL, frente a la versión multilingüe original del mismo trabajo; y su arquitectura de doble torre sigue el patrón de CLIP, pero operando sobre poses en lugar de imágenes.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SignCLIP-ASL (`cdleong/signclip-asl`) | 194 M | 256 fotogramas | MIT | Hugging Face, safetensors |
| SignCLIP original (multilingüe) | No disponible | No disponible | No disponible | Checkpoints en fairseq (`J22Melody/fairseq`) |
| Alternativas de recuperación signo-texto | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La entrada debe ser poses de MediaPipe Holistic; no se soportan otros estimadores de pose como OpenPose o DWPose.
- Entrenado con entradas de hasta 256 fotogramas; los vídeos más largos requieren ventanas (`embed_windows`) o truncado. Aunque `max_pose_frames` puede subirse hasta 510, el autor original advierte de que las entradas más largas están fuera de distribución y no se han probado.
- Entrenado con signos aislados: las embeddings de signado continuo están fuera de distribución y sus resultados deben verificarse.
- Los datos de pose identifican parcialmente al signante (proporciones corporales, estilo de movimiento); deben tratarse con la misma cautela que un vídeo.
- Las embeddings no están normalizadas L2; usar producto escalar, no similitud coseno, para replicar el comportamiento original.
- Riesgo de alucinación no aplica en el sentido generativo (no genera texto), pero sí existe riesgo de recuperaciones erróneas cuando la pose está fuera de dominio.
- Licencia MIT con la condición de acreditar a los autores y citar el paper original; el uso comercial está permitido siempre que se cumpla esa atribución.
- Solo se ha ajustado para ASL e inglés; el rendimiento en otras lenguas de signos no está garantizado.

## Enlaces

- Hugging Face: https://huggingface.co/cdleong/signclip-asl
- Repositorio del paquete de inferencia: https://github.com/cleong110/signclip-inference
- Código y checkpoints originales (fairseq, `examples/MMPT`): https://github.com/J22Melody/fairseq/tree/main/examples/MMPT
- Checkpoint original en Google Drive: https://drive.google.com/file/d/1ZIdQ8rKGU5Rqrl2rUwfL_tSwRRWLZGQb/view
- Paper (EMNLP 2024): https://aclanthology.org/2024.emnlp-main.518/
- DOI del paper: https://doi.org/10.18653/v1/2024.emnlp-main.518
