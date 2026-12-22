# ChanpisethV/khmer-parseq-ocr

## Resumen

Khmer Handwritten Line OCR (PARSeq) es un modelo de reconocimiento óptico de caracteres (OCR) especializado en líneas de escritura manuscrita en jemer (khmer). Lo desarrolla ChanpisethV como proyecto del curso de Computer Vision de CADT (Cambodia Academy of Digital Technology) y se publica en Hugging Face bajo licencia Apache 2.0. El modelo resuelve la transcripción de una única línea de texto manuscrito jemer a partir de una imagen, un problema con muy pocos recursos abiertos disponibles para este idioma.

Técnicamente se trata de un reconocedor basado en la arquitectura PARSeq (scene text recognition con decoder autorregresivo y permutación de secuencias), en su variante tiny. El checkpoint publicado (`best-epoch=54-val_cer=0.6094.ckpt`, 74,4 MB) parte del encoder preentrenado en inglés de PARSeq-tiny y entrena desde cero el decoder y el vocabulario de 156 caracteres jemer, latinos, dígitos y puntuación.

Es relevante por su nicho: el jemer manuscrito está prácticamente ausente de los modelos OCR generalistas, y este modelo, aunque débil (CER de test de 0,635, peor que un modelo zero-shot para jemer impreso), sirve como punto de partida reproducible y como referencia metodológica para quien quiera entrenar OCR manuscrito de bajo recurso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PARSeq (encoder visual + decoder transformer autorregresivo con permutación de secuencias), variante tiny |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (reconoce una línea de imagen; entrada de hasta 512 px de ancho y 48 px de alto) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch Lightning en precisión de entrenamiento) |
| Idiomas soportados | jemer (km), con vocabulario que incluye caracteres latinos, dígitos y puntuación |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoint PyTorch Lightning (`.ckpt`, 74,4 MB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura PARSeq de `baudm/parseq`: un encoder de visión que extrae características de la imagen de la línea de texto y un decoder transformer autorregresivo que predice la secuencia de caracteres mediante un esquema de permutación de secuencias (entrenamiento no autorregresivo con permutación, decodificación autorregresiva). La entrada se redimensiona a 48 px de alto manteniendo la relación de aspecto, con un máximo de 512 px de ancho, en RGB y normalizada al rango [-1, 1].

El entrenamiento parte del encoder oficial de PARSeq-tiny preentrenado en inglés, mientras que el decoder y el vocabulario (156 caracteres jemer, latinos, dígitos y puntuación, más tokens especiales) se inicializan y entrenan desde cero. Los datos son exclusivamente el split de entrenamiento del dataset de escritura manuscrita del curso: 1.606 líneas de 36 escritores, sin datos adicionales. Se usó AdamW con learning rate máximo de 2e-4 durante 60 épocas en una única GPU T4.

## Capacidades

- Reconocimiento de una línea de escritura manuscrita en jemer a partir de una imagen.
- Transcripción de secuencias de caracteres con normalización NFC.
- Vocabulario mixto: jemer, caracteres latinos, dígitos y puntuación.
- Decodificación autorregresiva mediante el decoder PARSeq.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales más allá de la lectura de imágenes de líneas de texto.
- No es un modelo de lenguaje generativo: no produce texto libre, solo transcribe.

## Casos de uso

- Digitalización de formularios manuscritos en jemer: el modelo puede transcribir campos de una sola línea (nombres, direcciones, números) segmentando previamente la imagen por líneas y pasando cada recorte al reconocedor.
- Creación de datasets etiquetados para entrenar modelos mayores: sirve como anotador preliminar de líneas manuscritas jemer, con revisión humana posterior dado su CER elevado.
- Proyectos académicos de OCR de bajo recurso: es un punto de partida reproducible (código PARSeq público, checkpoint y notebook) para experimentar con aumento de datos, fine-tuning o arquitecturas mayores en jemer manuscrito.
- Preservación de documentos históricos en jemer: permite una primera transcripción automática de manuscritos digitalizados, útil como borrador antes de la corrección manual.
- Línea base en competiciones o evaluaciones de OCR jemer: al publicar CER y WER sobre validación y test, puede usarse como referencia para medir mejoras de nuevos modelos.
- Integración en pipelines de digitalización con segmentación de líneas: combinado con un detector de líneas (por ejemplo, un modelo de detección de texto), permite procesar páginas completas dividiéndolas en recortes de una línea.

## Benchmarks y rendimiento

| Metrica | Validacion (194 lineas) | Test (217 lineas) |
|---|---|---|
| CER (NFC-normalizado) | 0,609 | 0,635 |
| WER | no disponible | 1,060 |
| Exact match | no disponible | 1,4 % |

Comparación indicada en la model card: un modelo zero-shot Netra-OCR (entrenado para jemer impreso) alcanza un CER de test de 0,509 en las mismas líneas, es decir, mejor que este modelo especializado en manuscrito. El autor describe explícitamente el modelo como pequeño y débil.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el checkpoint ocupa 74,4 MB y la arquitectura es PARSeq-tiny, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento se realizó en una T4.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3050, RTX 4060, GTX 1660 o superiores.
- Opciones de despliegue: inferencia directa con PyTorch y el código de `baudm/parseq`; el checkpoint es un `.ckpt` de PyTorch Lightning y requiere el código PARSeq y un pequeño ajuste de decodificación para versiones recientes de PyTorch (incluido en los notebooks del repositorio). No hay conversión a ONNX, GGUF ni integración con vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | CER test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Khmer PARSeq OCR (este modelo) | OCR manuscrito, PARSeq-tiny | Jemer | 0,635 | Apache 2.0 | Hugging Face, checkpoint `.ckpt` |
| Netra-OCR (zero-shot) | OCR impreso | Jemer | 0,509 | no disponible | no disponible |
| PARSeq-tiny oficial (baudm) | OCR de escenas, inglés | Inglés | no disponible | Apache 2.0 | GitHub y pesos oficiales |

El modelo solo es comparable con alternativas de OCR jemer; no hay en la información proporcionada otros modelos abiertos de OCR manuscrito jemer con los que contrastarlo.

## Limitaciones y advertencias

- Rendimiento bajo: CER de 0,635 en test y exact match del 1,4 %, lo que implica que la mayoría de las transcripciones contienen errores.
- Peor que un modelo zero-shot para jemer impreso (Netra-OCR, CER 0,509) en las mismas líneas de test.
- Entrenado con solo 1.606 líneas de 36 escritores, lo que limita la generalización a nuevas manos, estilos y condiciones de captura.
- Solo procesa una línea por imagen; no incluye detección ni segmentación de líneas.
- El vocabulario cubre 156 caracteres; caracteres raros o símbolos fuera de ese conjunto no se reconocerán.
- Riesgo de alucinación de caracteres: como todo decoder autorregresivo, puede generar secuencias plausibles pero incorrectas.
- Requiere el código PARSeq y un ajuste de decodificación para versiones recientes de PyTorch; no es un checkpoint autocontenido.
- Licencia Apache 2.0: permite uso comercial, pero el rendimiento actual no es apto para producción sin revisión humana.
- No se han publicado datos sobre sesgos, latencia ni throughput.

## Enlaces

- Hugging Face: https://huggingface.co/ChanpisethV/khmer-parseq-ocr
- Repositorio del proyecto: https://github.com/chanpisethv/khmer-handwriting-ocr-parseq
- Código PARSeq: https://github.com/baudm/parseq
