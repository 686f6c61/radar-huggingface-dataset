# Deelle/Karb-4B-FP8

## Resumen

Karb-4B-FP8 es la variante cuantizada en 8 bits (FP8 W8A8) de Karb-4B, un modelo de visión-lenguaje de 4.029 millones de parámetros especializado en reconocimiento de texto manuscrito (HTR) y documentos históricos en ucraniano y cirílico. Está desarrollado por el autor independiente Deelle como un fine-tune de Qwen3.5-4B y realiza detección de layout, clasificación de regiones en 7 clases y transcripción a nivel de carácter en una única pasada autorregresiva.

El modelo resuelve un problema concreto y poco cubierto: la digitalización estructurada de documentos manuscritos ucranianos, incluyendo tablas, fórmulas LaTeX, anotaciones e imágenes. Frente al checkpoint BF16 original, esta versión FP8 reduce los pesos de 7,51 GiB a 4,19 GiB y el mínimo de VRAM de 9,29 GiB a 6,01 GiB, con una latencia de 761 ms por página en una RTX 5090 con vLLM, manteniendo prácticamente idéntica la calidad (94,45% frente a 94,47% de composite).

Es relevante porque demuestra que es posible comprimir un modelo multimodal de 4B a 8 bits con pérdida despreciable y mantener el codificador visual en BF16, lo que abarata el despliegue en producción de pipelines de document AI para idiomas con recursos limitados. El modelo se distribuye bajo licencia Apache 2.0 y está marcado por el autor como experimental y en desarrollo activo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-lenguaje (base Qwen3.5-4B) con cuantización FP8 W8A8 (compressed-tensors) |
| Parametros totales | 4.029.410.816 (4,03B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 W8A8 dinámico (esta ficha); BF16 y AWQ W4A16 disponibles en otros repos |
| Idiomas soportados | Ucraniano (uk) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), vision encoder preservado en BF16 |

## Arquitectura y entrenamiento

Karb-4B parte de Qwen3.5-4B y lo especializa para document AI mediante un vocabulario drásticamente reducido: de 248.320 a 24.576 tokens core (24.579 filas de embedding en total, incluyendo 1.001 tokens de coordenadas `<loc_0>`–`<loc_1000>`, 7 tokens de tipo de región, etiquetas de markup y tokens especiales multimodales), con pesos `embed_tokens` y `lm_head` sin atar, lo que reduce el checkpoint en 1,70 GiB. El formato de salida es compacto y estructurado: cada región se codifica como una tupla plana en lugar de JSON, reduciendo la longitud de secuencia de salida en aproximadamente 3,6 veces.

El entrenamiento emplea una receta específica: pérdida KL gaussiana sobre el vocabulario completo con annealing dinámico de σ (de 2,0 a 1,0), Vision-Forcing Token Dropout (VFTD), Confusable Grapheme Margin Loss (γ = 2,0), Interline CutMix y un optimizador Selective C-AdamW, todo dentro de un currículo de 7 fases con 1.850 pasos ejecutados en una única RTX 5090. El dataset de entrenamiento es UkrainianCatholicUniversity/rukopys. La cuantización FP8 se aplica sobre el checkpoint BF16 con `compressed-tensors`, manteniendo el codificador visual en BF16 para preservar la calidad de percepción.

## Capacidades

- Detección de layout y clasificación de regiones en 7 clases: `handwritten`, `printed`, `formula` (LaTeX), `table`, `annotation`, `image` (texto vacío) y `graph` (texto vacío).
- Transcripción a nivel de carácter de texto manuscrito e impreso en ucraniano y cirílico.
- Generación de fórmulas en LaTeX y representación de tablas.
- Manejo de markup inline para contenido ilegible, tachado y correcciones (`<illegible>`, `<strike>`, `<corr>`).
- Coordenadas normalizadas 0–1000 con origen en la esquina superior izquierda, convertibles a píxeles absolutos mediante `parse_karb_output`.
- Procesamiento en una única pasada autorregresiva (layout, clasificación y transcripción conjuntos).
- Soporte conversacional y de instrucciones heredado de Qwen3.5-4B.
- Capacidades multilingües limitadas a ucraniano e inglés.
- No se documenta soporte explícito de tool calling ni de agentes multi-paso.

## Casos de uso

- Digitalización de archivos históricos ucranianos: el modelo procesa páginas completas detectando regiones manuscritas, impresas y tabulares, y devuelve transcripciones con coordenadas para reconstruir el documento estructurado.
- Extracción de datos de formularios y registros parroquiales: la clasificación en 7 clases permite separar campos manuscritos de anotaciones e imágenes, facilitando la indexación posterior en bases de datos.
- Procesamiento de documentos con fórmulas científicas: la salida LaTeX para regiones `formula` permite recuperar expresiones matemáticas de manuscritos académicos o técnicos.
- Pipelines de OCR para bibliotecas digitales: con 761 ms por página en RTX 5090 y 6,01 GiB de VRAM mínima, se pueden procesar lotes grandes en una sola GPU consumer de gama alta.
- Análisis de layout para preservación de estructura: las coordenadas normalizadas y el parser permiten reconstruir el orden de lectura y la disposición espacial de documentos escaneados.
- Investigación en HTR de bajo recurso: al ser un fine-tune abierto con receta documentada, sirve como base para experimentos en otras lenguas cirílicas o para comparar estrategias de cuantización.
- Integración en aplicaciones de accesibilidad: conversión de documentos manuscritos a texto estructurado y JSON para lectores de pantalla o sistemas de búsqueda.

## Benchmarks y rendimiento

Evaluación sobre el split de test oficial de RUKOPYS v3 (382 imágenes, 8.616 regiones), decodificación greedy y resolución objetivo de 4.194.304 píxeles:

| Modelo | Resolución | Composite ↑ | Page CER ↓ | Region CER ↓ | Det F1 ↑ | Class Acc ↑ |
| --- | --- | --- | --- | --- | --- | --- |
| Karb-4B (BF16) | 4,19 MP | 94,44% | 6,62% | 4,75% | 94,94% | 98,71% |
| Karb-4B (4032 px) | 4032 px | 94,28% | 6,88% | 4,76% | 94,72% | 98,70% |
| Karb-4B (2560 px) | 2560 px | 94,31% | 6,77% | 4,91% | 94,87% | 98,66% |
| Karb-4B (2048 px) | 2048 px | 94,23% | 6,81% | 5,13% | 94,96% | 98,64% |
| Karb-4B (1568 px) | 1568 px | 93,35% | 7,86% | 6,29% | 94,89% | 98,71% |

Comparativa de cuantización (RTX 5090, vLLM):

| Precisión | Tamaño de pesos | VRAM mínima | Latencia | Composite ↑ | Page CER ↓ |
| --- | --- | --- | --- | --- | --- |
| BF16 (16-bit) | 7,51 GiB | 9,29 GiB | 1034 ms/página | 94,47% | 6,61% |
| FP8 (8-bit, W8A8) | 4,19 GiB | 6,01 GiB | 761 ms/página | 94,45% | 6,64% |
| AWQ (4-bit, W4A16) | 2,57 GiB | 4,36 GiB | 788 ms/página | 94,36% | 6,68% |

## Requisitos de hardware

- VRAM mínima para FP8: 6,01 GiB según la model card (medido en vLLM sobre RTX 5090).
- VRAM mínima para BF16: 9,29 GiB; para AWQ 4-bit: 4,36 GiB.
- GPU recomendadas: RTX 5090 (referencia de las mediciones), RTX 4090, A100, H100. Cabe en GPUs consumer de gama alta con al menos 8 GB de VRAM para FP8.
- Opciones de despliegue: vLLM (soporte nativo de `compressed-tensors` y Qwen3.5), Transformers ≥ 5.8.1 con `pip install compressed-tensors`.
- Latencia medida: 761 ms por página en FP8 frente a 1034 ms en BF16 y 788 ms en AWQ sobre RTX 5090.
- Configuración crítica: `skip_special_tokens=False` para no eliminar tokens `<loc_*>` y `<t_*>`; presupuesto de píxeles de 4.194.304; mantener el `SYSTEM_PROMPT` exacto sin cambios.
- Throughput: no disponible de forma agregada; solo latencia por página.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- | --- |
| Karb-4B-FP8 | 4,03B | No disponible | HTR/document AI ucraniano | Apache 2.0 | Hugging Face (FP8, BF16, AWQ) |
| Qwen3.5-4B (base) | 4B aprox. | No disponible | VLM generalista | No disponible en la información | Hugging Face |
| Karb-4B (BF16) | 4,03B | No disponible | HTR/document AI ucraniano | Apache 2.0 | Hugging Face |
| Karb-4B-AWQ | 4,03B | No disponible | HTR/document AI ucraniano | Apache 2.0 | Hugging Face |

La comparación con alternativas externas de OCR especializado no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo marcado explícitamente como experimental y en desarrollo activo; puede cometer errores de transcripción o de layout.
- El autor recomienda verificar las salidas en tareas críticas y tratarlo como base para experimentación.
- Idiomas limitados a ucraniano e inglés; no se documenta soporte para otras lenguas cirílicas ni para castellano.
- Longitud de contexto no documentada, lo que dificulta planificar entradas de múltiples páginas.
- Riesgo de alucinación inherente a modelos generativos; no se han publicado métricas específicas de fidelidad fuera de RUKOPYS v3.
- Sesgos conocidos: no disponibles en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero la naturaleza experimental del checkpoint desaconseja producción sin validación previa.
- Requiere Transformers ≥ 5.8.1 o una build reciente de vLLM con soporte de Qwen3.5; versiones anteriores pueden fallar.
- El parser `parse_karb_output` es necesario para convertir coordenadas normalizadas y markup a JSON utilizable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Deelle/Karb-4B-FP8
- Checkpoint base BF16: https://huggingface.co/Deelle/Karb-4B
- Checkpoint AWQ 4-bit: https://huggingface.co/Deelle/Karb-4B-AWQ
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset RUKOPYS: https://huggingface.co/datasets/UkrainianCatholicUniversity/rukopys
- Notebook de Colab: https://colab.research.google.com/drive/1pOsoGDG6PIRxgTfYPGI5GkqjJcbQKP9y
- Paper: anunciado como "Coming Soon", sin enlace disponible
- Repositorio GitHub: anunciado como "Coming Soon", sin enlace disponible
