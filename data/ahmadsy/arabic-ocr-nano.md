# ahmadsy/arabic-ocr-nano

## Resumen
Arabic OCR Nano es un sistema de OCR de código abierto para texto árabe impreso desarrollado por el usuario ahmadsy. Su objetivo es leer páginas árabes escaneadas y devolver el texto en orden de lectura junto con las cajas delimitadoras de cada línea. Está diseñado para ser extremadamente ligero: 1,85 millones de parámetros en total (un detector de líneas de 0,93M y un reconocedor CRNN-CTC de 0,92M), lo que permite ejecutarlo en CPU o en dispositivos de borde.

El sistema incorpora desde la versión v0.3 un modelo de lenguaje de caracteres de 0,47M parámetros que se utiliza en una búsqueda por haz CTC para mejorar la selección de candidatos. Con ONNX Runtime y sin modelo de lenguaje, procesa una página en unos 0,6 segundos en CPU; con PyTorch y el modelo de lenguaje, entre 1,5 y 2 segundos por página.

Es relevante ahora porque los modelos OCR de visión-lenguaje de gran tamaño ofrecen mayor precisión, pero este sistema demuestra que es posible alcanzar resultados competitivos en OCR árabe impreso con recursos mínimos, superando a Tesseract 5.4 y PP-OCRv5 en conjuntos de datos externos según el autor. La licencia CC BY-SA 4.0 permite uso comercial, lo que facilita su adopción en proyectos de digitalización documental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de dos etapas: detector de líneas U-Net (0,93M) + reconocedor CRNN-CTC con tronco convolucional y BiLSTM (0,92M); modelo de lenguaje de caracteres GRU de 2 capas opcional (0,47M) |
| Parametros totales | 1,85M (detector + reconocedor); 2,32M con el modelo de lenguaje |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión; procesa recortes de línea de 32 px de alto) |
| Tipos de cuantizacion | fp32 (ONNX) e int8 (ONNX); safetensors para PyTorch |
| Idiomas soportados | Árabe (impreso); el reconocedor incluye dígitos, puntuación y caracteres latinos en su vocabulario de 642 tokens |
| Licencia | CC BY-SA 4.0 (pesos); MIT (código) |
| Formato de pesos | ONNX (fp32 e int8) y PyTorch safetensors |

## Arquitectura y entrenamiento
El sistema se compone de dos redes entrenadas desde cero. El detector de líneas es una U-Net de 0,93M de parámetros que predice los núcleos de las líneas de texto y, a partir de la máscara resultante, genera las cajas delimitadoras. El reconocedor es una CRNN-CTC de 0,92M de parámetros con un tronco convolucional seguido de una BiLSTM, que opera sobre recortes de línea de 32 píxeles de alto y produce 642 tokens de salida (letras árabes con harakat, dígitos, puntuación y latino). El orden de lectura (columnas, versos, tablas simples) se determina mediante reglas aplicadas a las cajas de línea.

En la versión v0.3 se añadió un modelo de lenguaje de caracteres de 0,47M de parámetros (GRU de 2 capas sobre letras base) que se integra en una búsqueda por haz CTC (ancho 16) para re-puntuar los candidatos del reconocedor. Este modelo de lenguaje solo está disponible en el backend de PyTorch. La versión v0.2 reintrenó el reconocedor con líneas reales de libros escaneados, reduciendo el CER en 50 libros no vistos del 14,9% al 10,7%. En v0.3, con el modelo de lenguaje y la lectura de imágenes de una sola línea, el CER de página pasó del 7,44% al 6,71% en 224 páginas nuevas de 43 libros de Wikisource. No se menciona el número de tokens de entrenamiento, la composición exacta del dataset ni el uso de RLHF o DPO.

## Capacidades
- Reconocimiento de texto árabe impreso en páginas completas, con orden de lectura y cajas delimitadoras por línea.
- Lectura de imágenes de una sola línea de forma directa (desde v0.3).
- Soporte de dígitos, puntuación y caracteres latinos en el vocabulario del reconocedor.
- Salida con niveles de confianza por línea (puntuación mínima entre los caracteres de la línea), útil para detectar líneas erróneas.
- Funcionamiento en CPU y en dispositivos de borde sin GPU (ONNX Runtime).
- Capacidad de ajuste fino mediante el backend de PyTorch (safetensors).
- Procesamiento por lotes de varias imágenes con salida JSONL (texto, cajas y confianzas).
- No dispone de tool calling, modo thinking, visión general, audio ni otras capacidades generativas.

## Casos de uso
- Digitalización de libros impresos: el modelo procesa páginas escaneadas y devuelve el texto en orden de lectura, adecuado para bibliotecas y archivos que necesitan convertir colecciones árabes a texto plano con recursos de CPU.
- Procesamiento de documentos en servidores sin GPU: al ejecutarse con ONNX Runtime en CPU (0,6 s por página) y ocupar solo 7,5 MB, puede desplegarse en entornos con recursos limitados.
- Integración en aplicaciones de escritorio o móviles: el tamaño reducido (menos de 8 MB) permite ejecución local en dispositivos de borde, sin enviar imágenes a la nube.
- Detección de errores en OCR: los niveles de confianza por línea permiten marcar automáticamente las líneas con probabilidad inferior a 0,5 para una revisión manual posterior.
- Extracción de texto de PDF renderizados o capturas de pantalla con texto árabe impreso, como informes o artículos periodísticos.
- Ajuste fino para dominios específicos: el backend de PyTorch con pesos safetensors permite reintrenar el reconocedor con datos propios (por ejemplo, formularios o fuentes concretas) para mejorar la precisión en un corpus especializado.
- Digitalización de tablas simples y columnas: las reglas sobre las cajas de línea reconstruyen el orden de lectura en diseños sencillos.

## Benchmarks y rendimiento
Los resultados declarados por el autor (no verificados) son:

| Conjunto de datos | Métrica | Valor |
|---|---|---|
| SARD (parte reservada) | CER (%, sin marcas) | 1,2 |
| KITAB-Bench hindawi (parte reservada) | CER (%, sin marcas) | 8,3 |
| Misraj documentos reales (parte reservada) | CER (%, sin marcas) | 20,2 |

El autor indica que, en sus pruebas reservadas con conjuntos impresos externos, el modelo obtuvo un CER inferior a Tesseract 5.4 y PP-OCRv5, aunque los modelos OCR de visión-lenguaje grandes siguen siendo más precisos. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible; el modelo está diseñado para CPU y dispositivos de borde. El tamaño de los pesos (7,5 MB en total, 1,9 MB el modelo de lenguaje) sugiere un consumo mínimo de memoria.
- GPU recomendadas: no se especifican; al ser un modelo de 1,85M de parámetros, cualquier GPU moderna es sobrada, pero el caso de uso principal es CPU.
- Cabe en cualquier GPU de consumo e incluso en CPU sin GPU dedicada.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), PyTorch (para ajuste fino), paquete Python `arabic-ocr-nano` con extras `[onnx]` o `[torch]`, y descarga mediante `huggingface-cli`.
- Latencia y throughput: aproximadamente 0,6 s por página en CPU con ONNX Runtime (sin modelo de lenguaje); 1,5–2 s por página en CPU con PyTorch y el modelo de lenguaje (unas 1,7 veces más lento que v0.2).

## Comparativa con modelos similares

| Modelo | Parámetros | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| Arabic OCR Nano | 1,85M (+0,47M LM) | U-Net + CRNN-CTC + LM opcional | CC BY-SA 4.0 (pesos), MIT (código) | Hugging Face, GitHub, demo en Spaces |
| Tesseract 5.4 | No disponible | Motor OCR clásico | Apache 2.0 | Ampliamente disponible |
| PP-OCRv5 | No disponible | Pipeline OCR de PaddleOCR | Apache 2.0 | Disponible en PaddleOCR |
| Modelos OCR de visión-lenguaje grandes | No disponible | VLM | Variable | Variable |

Según el autor, Arabic OCR Nano supera a Tesseract 5.4 y PP-OCRv5 en CER en conjuntos impresos externos, pero los modelos OCR de visión-lenguaje grandes son más precisos. No se dispone de datos comparativos detallados de parámetros, contexto o rendimiento para el resto de modelos.

## Limitaciones y advertencias
- El modelo está especializado únicamente en árabe impreso; no cubre escritura manuscrita ni otros idiomas.
- El CER en documentos reales (Misraj) es del 20,2%, considerablemente superior al de conjuntos más limpios, lo que indica degradación en escaneos reales.
- Los niveles de confianza por línea no son probabilidades calibradas; el umbral de 0,5 debe validarse en páginas propias.
- El modelo de lenguaje solo está disponible en el backend de PyTorch; el backend ONNX utiliza decodificación greedy sin él.
- El orden de lectura se basa en reglas sobre cajas de línea y solo cubre columnas, versos y tablas simples; diseños complejos pueden producir orden incorrecto.
- Los resultados de benchmarks son declarados por el autor y no están verificados.
- La licencia CC BY-SA 4.0 exige compartir las obras derivadas bajo la misma licencia; el uso comercial está permitido.
- No se dispone de información sobre sesgos, datos de entrenamiento ni número de tokens, lo que dificulta evaluar su robustez en dominios no vistos.

## Enlaces
- Hugging Face: https://huggingface.co/ahmadsy/arabic-ocr-nano
- Model card en árabe: https://huggingface.co/ahmadsy/arabic-ocr-nano/blob/main/README.ar.md
- Demo en Spaces: https://huggingface.co/spaces/ahmadsy/arabic-ocr-nano-demo
- Código en GitHub: https://github.com/ahmadmhmdsy/arabic-ocr-nano
