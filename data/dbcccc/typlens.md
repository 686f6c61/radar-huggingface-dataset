# dbcccc/TypLens

## Resumen

TypLens V2-Pro es un modelo de visión-lenguaje especializado en reconocimiento óptico de fórmulas matemáticas impresas y su conversión directa a código fuente Typst idiomático. Lo desarrolla el usuario independiente dbcccc y se distribuye bajo licencia dual MIT y Apache 2.0. Resuelve un problema muy concreto: los pipelines habituales de OCR matemático generan LaTeX, lo que obliga a una conversión posterior a Typst; TypLens elimina ese paso intermedio generando directamente sintaxis Typst que compila sin errores.

La arquitectura combina un codificador visual SigLIP 2 NaFlex de 12 capas (85,4 M de parámetros) con un decodificador transformer autorregresivo propio de 8 capas (35,7 M), unidos por un puente lineal con normalización RMS. El total es de 121.508.096 parámetros, un tamaño contenido que le permite ejecutarse íntegramente en el navegador mediante ONNX: 84,9 MB en INT4 con WebGPU o 130,7 MB en INT8 con WASM.

Su relevancia actual radica en dos factores. Por un lado, atiende a la comunidad Typst, un sistema de composición tipográfica en crecimiento que carece de herramientas maduras de digitalización de fórmulas. Por otro, demuestra que un modelo de OCR especializado de escala pequeña puede alcanzar una precisión de compilación del 99,33 % en un conjunto de test independiente, con un F1 de similitud visual de 0,9699, sin necesidad de GPU en el servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision encoder SigLIP 2 NaFlex ViT + decodificador transformer autorregresivo con RoPE, GQA y SwiGLU |
| Parametros totales | 121.508.096 (85,4 M encoder + 0,4 M puente + 35,7 M decoder) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 1.024 parches visuales (max_grid_dim=128, hasta 2.048 px por eje) y 2.048 posiciones de decodificador; entrenado hasta 1.536 tokens objetivo, presupuesto de generación por defecto de 1.024 tokens |
| Tipos de cuantizacion | FP32 nativo, ONNX FP32, ONNX INT8 (QInt8 dinámico por canal), ONNX INT4 (MatMulNBits simétrico, block_size=32) |
| Idiomas soportados | Inglés (la salida es código Typst, independiente del idioma natural) |
| Licencia | MIT y Apache 2.0 (dual) |
| Formato de pesos | safetensors (FP32), ONNX (INT4, INT8, FP32) |

## Arquitectura y entrenamiento

El codificador visual es un SigLIP 2 NaFlex ViT de 12 capas con tamaño oculto 768, 12 cabezas y parches de 16×16, con una rejilla base de posición 2D de 16×16 interpolada mediante bilineal antialias (align_corners=False). Una innovación destacable es el plegado a un solo canal de luminancia: los kernels de proyección de parches RGB se suman analíticamente antes del entrenamiento, verificado como exacto sobre entradas en escala de grises con un error máximo de 5,07e-7. Esto reduce el coste de entrada sin pérdida para el caso de uso (fórmulas impresas). El puente visión-decodificador es un `Linear(768 → 512, bias=False)` seguido de `RMSNorm(512)`.

El decodificador es un transformer propio de 8 capas con d=512, RoPE (theta=10000), GQA con 8 cabezas de consulta y 4 de clave/valor (head_dim=64), SwiGLU con ffn=1536, RMSNorm y proyección de salida no atada. El vocabulario es un BPE a nivel de byte de 4.096 tokens adaptado a matemáticas, con 5 tokens especiales, 256 bytes crudos de reserva sin pérdida y primitivas Typst sembradas. El entrenamiento se realizó sobre 974.001 pares impresos (sin escritura manual): 628.355 pares de OleehyO/latex-formulas, 86.046 de linxy/LaTeX_OCR y 259.600 de un generador sintético nativo Typst con cuatro familias balanceadas. Todas las etiquetas se canonicalizaron con tex2typst y se filtraron con Typst 0.15, de modo que el 100 % de los objetivos compila. Se aplicó SFT en BF16 en dos etapas (calentamiento de alineación con encoder congelado y ajuste conjunto con LRs coseno diferenciales) y se evaluó un post-entrenamiento GRPO de 1.000 pasos, aunque el checkpoint SFT fue el seleccionado por su mejor equilibrio en exactitud exacta.

## Capacidades

- Reconocimiento de fórmulas matemáticas impresas: desde expresiones en línea cortas hasta ecuaciones anchas, matrices, `cases(...)` por partes y derivaciones multilínea con `& =`.
- Generación directa de Typst idiomático, sin paso intermedio por LaTeX.
- Salida garantizada compilable en la práctica: 99,33 % de tasa de compilación en el conjunto de test congelado.
- Manejo de degradaciones realistas de captura de pantalla y PDF (aumentos de entrenamiento en escala de grises).
- Inferencia local en navegador de escritorio mediante ONNX Runtime Web: WebGPU con INT4 o WASM con INT8.
- Entrada en escala de grises optimizada por el plegado de canales.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente image-to-text.
- Sin capacidades de audio ni vídeo.

## Casos de uso

- Digitalización de apuntes y libros de texto: el usuario fotografía o recorta una fórmula impresa y obtiene Typst listo para pegar en su documento, con la ventaja de que el modelo corre en el propio navegador sin enviar imágenes a un servidor.
- Migración de repositorios LaTeX a Typst: procesar por lotes las fórmulas renderizadas de un corpus LaTeX y obtener directamente la sintaxis Typst equivalente, evitando conversiones encadenadas que introducen artefactos.
- Herramienta de accesibilidad en entornos web: un editor Typst en línea puede incorporar TypLens como servicio de pegado desde imagen, aprovechando los 84,9 MB en INT4 para no penalizar la carga de la página.
- Generación de material docente: convertir capturas de exámenes o transparencias en ecuaciones editables para reutilizarlas en nuevos apuntes con tipografía consistente.
- Extracción estructurada de documentación científica: alimentar pipelines de indexación de artículos ArXiv recuperando la representación Typst de cada fórmula para búsqueda y comparación semántica.
- Aplicación de escritorio sin conectividad: integración vía ONNX en herramientas de toma de notas offline, donde el modelo INT8 de 130,7 MB cabe en memoria sin GPU dedicada.
- Control de calidad de corpus matemáticos: compilar las salidas generadas con Typst 0.15 como validación automática, usando la tasa de compilación como métrica de integridad del dataset.

## Benchmarks y rendimiento

Evaluación sobre el conjunto de test independiente sin fuga de datos (`frozen_test_phase2`, 450 fórmulas), decodificación greedy con temperature=0 y max_new_tokens=1024, compilando predicción y referencia con Typst 0.15 y calculando F1 de componentes conexas visuales (CDM) e IoU suave de píxeles:

| Segmento | Cantidad | Tasa de compilación | CDM F1 medio | CDM exacto | IoU suave |
|---|---:|---:|---:|---:|---:|
| Global | 450 | 99,33 % | 0,9699 | 82,22 % | 0,8906 |
| 001–064 tokens | 192 | 99,48 % | 0,9778 | 82,81 % | 0,8968 |
| 065–128 tokens | 145 | 100,00 % | 0,9551 | 83,45 % | 0,8862 |
| 129–256 tokens | 70 | 97,14 % | 0,9638 | no disponible | no disponible |

En validación, el mejor checkpoint alcanzó un Typst-CDM F1 de 0,9657 y una precisión de token del 99,23 %. El experimento GRPO mejoró ligeramente el F1 en test congelado (0,9712 frente a 0,9699), pero empeoró en exactitud exacta (79,78 % frente a 82,22 %) y en IoU suave (0,8763 frente a 0,8906), motivo por el que se descartó como checkpoint principal.

## Requisitos de hardware

- Inferencia en navegador: sin GPU de servidor; WebGPU con el grafo INT4 de 84,9 MB o WASM con el INT8 de 130,7 MB.
- VRAM estimada: por debajo de 1 GB en cualquier cuantización; el FP32 nativo ocupa 486,1 MB de pesos.
- GPU recomendadas: cualquier GPU integrada o dedicada con soporte WebGPU para la ruta INT4; la ruta WASM funciona en CPU sin requisitos especiales.
- Cabe holgadamente en GPU de consumo (RTX 3060, RTX 4090, Apple Silicon) e incluso en equipos sin GPU dedicada.
- Opciones de despliegue: ONNX Runtime Web (WebGPU/WASM), ONNX Runtime nativo, PyTorch con transformers para los pesos safetensors. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Salida | Licencia | Ejecución en navegador |
|---|---|---|---|---|---|
| TypLens V2-Pro | 121,5 M | 1.024 parches / 2.048 posiciones | Typst directo | MIT y Apache 2.0 | Sí (ONNX INT4/INT8) |
| LaTeX-OCR (pix2tex) | no disponible | no disponible | LaTeX | MIT | No documentado |
| Nougat | no disponible | no disponible | Markdown/LaTeX | CC-BY-NC | No |
| GOT-OCR2.0 | no disponible | no disponible | Texto/LaTeX | Apache 2.0 | No |

La ventaja diferencial de TypLens frente a las alternativas es la generación nativa de Typst y su huella de 84,9 MB que permite ejecución local en el navegador. La comparación cuantitativa de rendimiento con estos modelos no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo reconoce matemáticas impresas: el corpus de entrenamiento excluye explícitamente la escritura manual, por lo que el rendimiento sobre fórmulas manuscritas será previsiblemente deficiente.
- El idioma de trabajo es el inglés y el dominio está restringido a notación matemática; no es un modelo de propósito general.
- Riesgo de alucinación estructural: aunque el 99,33 % de las salidas compila, un 17,78 % no coincide exactamente con la referencia, lo que implica posibles errores de símbolos o subíndices en fórmulas complejas.
- El rendimiento decae en fórmulas largas: el segmento de 129–256 tokens baja al 97,14 % de compilación.
- Restricciones de licencia: licencia dual MIT y Apache 2.0, apta para uso comercial, pero el repositorio no redistribuye scripts de entrenamiento ni datasets, lo que limita la reproducibilidad.
- El modelo base SigLIP 2 conserva los sesgos de su corpus original, aunque el ajuste específico reduce su impacto en la tarea.
- No dispone de tool calling ni razonamiento multi-paso, por lo que no debe plantearse como agente.
- La información sobre latencia y throughput no está publicada; conviene medirla en el hardware objetivo antes de un despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dbcccc/TypLens
- Repositorio GitHub: https://github.com/dbccccccc/TypLens
- Guía de la aplicación de navegador: https://github.com/dbccccccc/TypLens/blob/main/browser/README.md
- Modelo base SigLIP 2 NaFlex: https://huggingface.co/google/siglip2-base-patch16-naflex
- Dataset OleehyO/latex-formulas: https://huggingface.co/datasets/OleehyO/latex-formulas
- Dataset linxy/LaTeX_OCR: https://huggingface.co/datasets/linxy/LaTeX_OCR
- Typst (sistema de composición): https://typst.app
- tex2typst (conversor Rust): no disponible
