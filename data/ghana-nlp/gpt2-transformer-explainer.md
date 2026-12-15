# Ghana-NLP/gpt2-transformer-explainer

## Resumen

`Ghana-NLP/gpt2-transformer-explainer` es una réplica en ONNX de GPT-2 small (124 millones de parámetros) preparada específicamente para su uso dentro de Transformer Explainer, la herramienta de visualización interactiva del Polo Club of Data Science (Georgia Tech). No es un modelo nuevo ni afinado: es el mismo GPT-2 de OpenAI, convertido a ONNX y troceado en 63 ficheros (`gpt2.onnx.part0` … `part62`) para poder cargarse desde el navegador sin almacenar 630 MB en un repositorio Git.

Su función principal es servir de motor de inferencia a Glass Box, un proyecto que incrusta un fork de Transformer Explainer y carga el modelo desde este repositorio de Hugging Face. Además de los logits, el grafo exportado expone las matrices intermedias de cada cabeza de atención, lo que permite inspeccionar el mecanismo interno del transformer paso a paso.

Es relevante en el contexto de la interpretabilidad ("glass-box") y la docencia: permite ejecutar GPT-2 en el cliente y visualizar cómo se reparte la atención entre tokens sin depender de un backend. Al ser un artefacto de despliegue derivado de GPT-2, sus capacidades lingüísticas son exactamente las del modelo base original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2 small) |
| Parametros totales | 124 millones (heredados de GPT-2 small) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (contexto nativo de GPT-2 small) |
| Tipos de cuantizacion | no disponible (exportación ONNX en precisión original) |
| Idiomas soportados | no disponible (el modelo base GPT-2 está entrenado principalmente en inglés) |
| Licencia | MIT |
| Formato de pesos | ONNX troceado en 63 partes (`gpt2.onnx.part0` … `part62`) |

## Arquitectura y entrenamiento

El modelo es una exportación a ONNX de `openai-community/gpt2`, el transformer decoder-only de 12 capas, 12 cabezas de atención y dimensión oculta 768 que OpenAI publicó en 2019. No se ha realizado ningún entrenamiento adicional ni ajuste fino: la model card indica explícitamente que se aloja "sin cambios" para Glass Box. Los datos de entrenamiento, el número de tokens y el proceso de alineación son, por tanto, los del GPT-2 original (WebText, ~40 GB de texto en inglés, sin RLHF).

La particularidad técnica de esta exportación es que el grafo ONNX devuelve, además de los logits, las matrices intermedias de cada cabeza de atención. Esto permite a Transformer Explainer y a Glass Box renderizar diagramas interactivos del flujo de atención y de las representaciones internas en el navegador, sin necesidad de instrumentar el modelo en tiempo de ejecución.

## Capacidades

- Generación de texto autoregresiva en inglés, con la calidad propia de GPT-2 small.
- Exposición de matrices intermedias por cabeza de atención para visualización e interpretabilidad.
- Ejecución en el navegador mediante ONNX Runtime Web (uso previsto por Transformer Explainer y Glass Box).
- No dispone de tool calling, function calling ni modo de razonamiento explícito.
- No dispone de capacidades de visión, audio ni multimodalidad.
- Soporte multilingüe limitado al del GPT-2 original (predominantemente inglés).

## Casos de uso

- Visualización didáctica de atención: Transformer Explainer carga este ONNX y muestra cómo cada cabeza pondera los tokens de la entrada; es adecuado porque el grafo expone las matrices intermedias necesarias para el diagrama.
- Interpretabilidad "glass-box" en el navegador: Glass Box incrusta un fork de Transformer Explainer y carga el modelo desde este repositorio, evitando incluir 630 MB en Git; encaja porque el artefacto está troceado en 63 partes cargables bajo demanda.
- Docencia universitaria de arquitecturas transformer: permite a estudiantes inspeccionar capas, cabezas y proyecciones de un GPT-2 real sin infraestructura de servidor.
- Prototipado de demos web de PLN: al ejecutarse en cliente con ONNX Runtime Web, sirve para demos de generación de texto sin backend ni coste de GPU.
- Experimentos de atribución y análisis de representaciones: las matrices por cabeza facilitan estudios de atención y probing sobre un modelo de referencia bien conocido.
- Reproducibilidad de tutoriales: al ser una réplica exacta de GPT-2 small en ONNX, garantiza que los ejemplos de Transformer Explainer se ejecuten con los mismos pesos que el modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~0,5 GB en FP32 (124 M de parámetros) si se ejecuta en GPU; en CPU no requiere VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 o superior) es más que suficiente; también funciona en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de memoria; el uso previsto es en el navegador del cliente vía ONNX Runtime Web.
- Opciones de despliegue: ONNX Runtime (web, Python, C++), Transformer Explainer, Glass Box; no está pensado para vLLM, TGI ni llama.cpp.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Uso previsto |
|---|---|---|---|---|---|
| Ghana-NLP/gpt2-transformer-explainer | 124 M | 1024 | ONNX (63 partes) | MIT | Visualización en Transformer Explainer / Glass Box |
| openai-community/gpt2 | 124 M | 1024 | PyTorch / safetensors | MIT | Generación de texto en inglés |
| gpt2 (ONNX estándar de la comunidad) | 124 M | 1024 | ONNX (fichero único) | MIT | Inferencia genérica en ONNX Runtime |

La diferencia frente a un ONNX estándar de GPT-2 es que este exporta las matrices intermedias de atención y está troceado para carga web; frente al GPT-2 original, no aporta capacidades nuevas, solo el formato y las salidas adicionales.

## Limitaciones y advertencias

- Hereda todos los sesgos y riesgos de alucinación de GPT-2 small, entrenado con WebText en inglés.
- El contexto está limitado a 1024 tokens.
- El soporte multilingüe es limitado; el modelo base está orientado al inglés.
- No es un modelo para producción de generación de texto: su propósito es la visualización y la interpretabilidad.
- La licencia MIT permite uso comercial, pero el modelo base GPT-2 también es MIT; conviene conservar la atribución a OpenAI y a Polo Club of Data Science.
- El repositorio está troceado en 63 ficheros; el código cliente debe reensamblarlos antes de cargar el grafo ONNX.
- No se han publicado métricas de rendimiento ni de calidad específicas para esta exportación.

## Enlaces

- Hugging Face: https://huggingface.co/Ghana-NLP/gpt2-transformer-explainer
- Modelo base: https://huggingface.co/openai-community/gpt2
- Transformer Explainer (Polo Club of Data Science, Georgia Tech): https://github.com/poloclub/transformer-explainer
- Glass Box: https://github.com/Lagyamfi/glass-box
