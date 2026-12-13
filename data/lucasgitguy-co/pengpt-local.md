# Lucasgitguy-co/PenGPT-Local

## Resumen

PenGPT Local · Tiny Print es un modelo transformer minúsculo de 417.610 parámetros desarrollado por Lucasgitguy-co (repositorio Gitguy268) que genera escritura a mano como secuencias de trazos vectoriales en lugar de píxeles. Dado un texto corto en UTF-8, el modelo produce movimientos de bolígrafo que pueden renderizarse como SVG. Está diseñado para ejecutarse íntegramente en local, sobre CPU con NumPy o directamente en el navegador mediante un HTML autónomo, sin dependencias de servicios externos.

El modelo se entrenó desde inicialización aleatoria en un Apple M4 con 16 GB de memoria unificada, usando exclusivamente datos sintéticos generados por un banco de glifos propio (6.000 cadenas únicas, semilla 1337) y sin pesos externos ni escritura humana real. La arquitectura consta de cinco bloques transformer con dos cabezas de atención, anchura 64 y un vocabulario de 526 tokens de trazo. Es relevante como ejemplo reproducible de entrenamiento end-to-end de un modelo generativo de trazos en hardware de consumo, no como sistema de escritura de producción.

La distribución principal es un archivo NPZ de 452.427 bytes con cuantización de matrices a 8 bits por fila, que incluye tokenizador, tabla de escritores, configuración y pesos. También se ofrece un checkpoint PyTorch en coma flotante (print.pt) sin estado del optimizador. La licencia es Apache 2.0 y el modelo adapta el código de PenGPT de Sam Greydanus.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (5 bloques, 2 cabezas de atención, anchura 64) |
| Parametros totales | 417.610 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada en bytes UTF-8; secuencias de hasta tres palabras en entrenamiento) |
| Tipos de cuantizacion | 8 bits por fila en el NPZ empaquetado; checkpoint PyTorch en coma flotante |
| Idiomas soportados | no disponible (alfabeto de entrenamiento: A–Z, a–z, dígitos, `.,!?'-:` y `ñ Ç ´ é á ö ü è ç`) |
| Licencia | Apache 2.0 |
| Formato de pesos | NPZ (empaquetado, 452.427 bytes), PyTorch .pt (coma flotante) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de cinco bloques con dos cabezas de atención y dimensión de modelo 64, que opera sobre un vocabulario de 526 tokens de trazo. La entrada son bytes UTF-8 del texto a escribir y la salida son movimientos de bolígrafo (trazos) que se renderizan posteriormente como SVG. La arquitectura y el código de entrenamiento adaptan el proyecto PenGPT de Sam Greydanus.

El entrenamiento partió de inicialización aleatoria y usó 5.700 ejemplos sintéticos de un banco de 6.000 cadenas únicas generadas con glifos de una sola línea y semilla 1337, con aumento geométrico aleatorio y hasta tres palabras por secuencia. Se ejecutó en PyTorch 2.15.0 sobre MPS en un Apple M4 de 16 GB, con un schedule de 8.000 pasos del que se publica el checkpoint del paso 5.000 (parada temprana). La selección de checkpoint se hizo sobre un conjunto de validación de 300 ejemplos sintéticos con el mismo alfabeto de trazos. No se usaron pesos externos, fotos privadas ni escritura humana. No se menciona RLHF ni DPO.

## Capacidades

- Generación de escritura a mano como trazos vectoriales a partir de texto corto en UTF-8.
- Renderizado a SVG (la app autónoma incluye la opción "Save SVG").
- Ejecución offline en CPU con NumPy o en navegador mediante un HTML autónomo.
- Un único estilo de escritura sintético ("print").
- Soporte de un alfabeto limitado: A–Z, a–z, dígitos, `.,!?'-:` y caracteres acentuados `ñ Ç ´ é á ö ü è ç`.
- No dispone de tool calling, function calling, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Rotulación corta y notas personales: el modelo genera trazos para frases breves y puede exportarse a SVG para incrustar en documentos o interfaces; es adecuado por su tamaño mínimo y ejecución local.
- Prototipado de generación de trazos en investigación: sirve como base reproducible para experimentar con modelos generativos de vectores, dado que el recetario de entrenamiento y el generador de datos son públicos.
- Aplicaciones educativas de demostración: permite mostrar en un navegador, sin backend, cómo un transformer pequeño produce secuencias de trazos a partir de bytes.
- Pruebas de cuantización y empaquetado: el NPZ con cuantización a 8 bits por fila y las métricas comparadas con el checkpoint original sirven para estudiar el impacto de la cuantización en modelos minúsculos.
- Generación de datos sintéticos de escritura para pipelines de aumento: los SVG producidos pueden usarse como material de prueba en tareas de OCR o segmentación, siempre con revisión manual.
- Experimentos de despliegue en hardware de consumo: su huella (menos de 0,5 MB empaquetado) permite validar flujos de inferencia en CPU o navegador sin GPU.

## Benchmarks y rendimiento

| Modelo | Validation loss (nats por token) | Nats por movimiento base de bolígrafo |
| --- | ---: | ---: |
| Checkpoint original | 0.6108 | 0.1776 |
| Pesos empaquetados (cuantizados) | 0.6102 | 0.1774 |

Ambas filas usan la función de evaluación original en CPU, con las matrices cuantizadas desquantizadas en la segunda. Las métricas miden predicción de trazos bajo teacher forcing y no precisión de deletreo en generación libre. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está pensado para CPU (menos de 0,5 MB empaquetado, 417.610 parámetros).
- GPU recomendadas: no requiere GPU; se entrenó en un Apple M4 con 16 GB de memoria unificada vía MPS.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU; también se ejecuta en navegador.
- Opciones de despliegue: script `pen.py` con NumPy, HTML autónomo en navegador, y carga del checkpoint PyTorch `print.pt` mediante el código fuente enlazado. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PenGPT Local · Tiny Print | 417.610 | no disponible | Trazos de escritura | Apache 2.0 | Hugging Face, GitHub, HTML autónomo |
| PenGPT (Sam Greydanus) | no disponible | no disponible | Trazos de escritura | no disponible en la información | GitHub |
| Modelos de handwriting synthesis (por ejemplo, Graves) | no disponible | no disponible | Trazos de escritura | no disponible | no disponible |

No se dispone de datos de rendimiento comparables entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Un único estilo de escritura sintético ("print"); no hay variedad de estilos.
- Se esperan errores de ortografía, trazos omitidos y acentos mal colocados, especialmente en palabras largas, caracteres no soportados y temperaturas altas.
- El alfabeto de entrenamiento es limitado; los caracteres fuera de `A–Z, a–z, dígitos, .,!?'-:` y `ñ Ç ´ é á ö ü è ç` no están soportados.
- Las métricas publicadas miden predicción bajo teacher forcing, no precisión de deletreo en generación libre.
- Entrenamiento con datos exclusivamente sintéticos y parada temprana en el paso 5.000 de 8.000; el conjunto de validación comparte alfabeto con el de entrenamiento.
- No debe usarse para firmas, autenticación ni suplantación de identidad.
- Licencia Apache 2.0 permite uso comercial, pero la calidad y fiabilidad del modelo no están validadas para producción.
- Riesgo de alucinación en el sentido de trazos o caracteres incorrectos; se recomienda revisar siempre las salidas.

## Enlaces

- Hugging Face: https://huggingface.co/Lucasgitguy-co/PenGPT-Local
- Código fuente y recetario de entrenamiento: https://github.com/Gitguy268/PenGPT-Local/tree/faee823c6f1427b8d37e9e96810e139c56c9702d
- App autónoma (release): https://github.com/Gitguy268/PenGPT-Local/releases/download/v1.0.0/PenGPT-Local.html
- Generador de datos: https://github.com/Gitguy268/PenGPT-Local/blob/faee823c6f1427b8d37e9e96810e139c56c9702d/tools/print_bank.py
- Métricas de entrenamiento: https://huggingface.co/Lucasgitguy-co/PenGPT-Local/blob/main/metrics.jsonl
- Licencia: https://huggingface.co/Lucasgitguy-co/PenGPT-Local/blob/main/LICENSE
- PenGPT original (Sam Greydanus): https://github.com/greydanus/pengpt
