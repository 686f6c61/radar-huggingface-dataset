# kyuman2/screenlens-models

## Resumen

ScreenLens Models es un repositorio de artefactos de inferencia (modelos ONNX y GGUF) que la aplicación de traducción de pantalla ScreenLens descarga automáticamente en su primera ejecución. Lo publica el usuario kyuman2, y no se trata de un modelo único entrenado desde cero, sino de un paquete de modelos derivados de terceros reempaquetados para una aplicación de escritorio orientada a la traducción de pantalla japonés-coreanizo y coreano-japonés.

El componente principal de traducción son los ficheros `hymt2-1.8b-student*.gguf`, derivados de Tencent Hy-MT2-1.8B y refinados con datos de traducción generados por un modelo basado en Gemma 3. El repositorio incluye además un detector de bocadillos de cómic (ONNX), dos variantes de OCR para manga y recursos auxiliares como listas de nombres. El conjunto ocupa 7,4 GB e incorpora una licencia mixta con restricciones específicas de los términos de Gemma.

Su relevancia es acotada pero clara: ejemplifica el patrón de distribución de modelos "app-first", donde un repositorio de Hugging Face funciona como CDN de pesos cuantizados para una aplicación concreta, con trazabilidad de licencias de terceros y despliegue en CPU/GPU mediante llama.cpp y ONNX Runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de modelos: Transformer de traducción (base Tencent Hy-MT2-1.8B) en GGUF, detector de bocadillos y OCR basados en ONNX; arquitectura interna detallada no disponible |
| Parametros totales | No disponible (el modelo de traducción se denomina 1.8B; el resto de componentes sin datos) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF por defecto (variantes exactas de cuantización no especificadas en la información disponible) |
| Idiomas soportados | Japonés (ja) y coreano (ko) |
| Licencia | Mixta: Apache 2.0 + Términos de uso de Gemma (modelo de traducción), Apache 2.0 (detector y OCR base), condiciones de redistribución de Microsoft para DirectML y EULA de NVIDIA CUDA para runtime |
| Formato de pesos | GGUF (traducción) y ONNX (detección y OCR) |

## Arquitectura y entrenamiento

El modelo de traducción parte de Tencent Hy-MT2-1.8B (1.800 millones de parámetros) y se somete a un proceso de destilación y ajuste adicional usando traducciones generadas por `hell0ks/ja-ko-vn-12b-v2`, un modelo basado en Gemma 3. El resultado se convierte a GGUF para su ejecución con llama.cpp. No se detallan el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

El subsistema de manga combina `ogkalu/comic-text-and-bubble-detector` en ONNX para la detección de bocadillos y texto, y un OCR derivado de manga-ocr-base-2025 al que se le añadió la salida de índices de caracteres en el decodificador. La variante `manga/ocr2` se entrenó adicionalmente con el dataset Manga109-s y con frases dibujadas manualmente. La aplicación integra además llama.cpp, ONNX Runtime con DirectML, LLVM OpenMP, runtime de CUDA, .NET, el SDK C# de Anthropic y el diccionario de nombres JMnedict de EDRDG (CC BY-SA 4.0).

## Capacidades

- Traducción de texto japonés-coreano y coreano-japonés mediante el modelo GGUF derivado de Hy-MT2-1.8B.
- Detección de bocadillos y regiones de texto en páginas de cómic (ONNX).
- Reconocimiento óptico de caracteres en manga, con soporte de índices de caracteres añadidos al decodificador.
- Uso conversacional (la etiqueta `conversational` figura en el repositorio).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Ejecución local con llama.cpp y ONNX Runtime, incluyendo DirectML en Windows.
- No se documentan tool calling, capacidades de agentes, visión general fuera del OCR de manga, audio ni modo de razonamiento.

## Casos de uso

- Traducción en tiempo real de texto en pantalla japonés-coreano: la aplicación captura regiones de la pantalla, las pasa por el OCR y traduce con el modelo GGUF, aprovechando que todo el pipeline corre en local sin llamadas a API.
- Lectura de manga traducido: el detector ONNX localiza bocadillos y el OCR extrae el texto japonés; el modelo de traducción produce la versión en coreano, manteniendo el orden de lectura.
- Integración en aplicaciones de escritorio tipo C#/.NET: el repositorio expone pesos en formatos que la app carga directamente con llama.cpp y ONNX Runtime, incluyendo DirectML para aceleración en Windows.
- Distribución offline: al empaquetar los pesos como descarga inicial, la app funciona sin conexión una vez completada la descarga, útil en entornos aislados.
- Prototipado de traducción multilingüe de documentos escaneados: el componente OCR puede alimentar el modelo de traducción para digitalizar y traducir fragmentos de manga o páginas escaneadas.
- Investigación sobre destilación de modelos de traducción: el repositorio documenta la procedencia (Hy-MT2-1.8B destilado con datos de un modelo Gemma 3 de 12B) y sirve como referencia reproducible de pipeline de destilación y cuantización GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. No se especifican cuantizaciones concretas ni tamaño de los pesos de cada componente; el tamaño total del repositorio es de 7,4 GB, pero incluye múltiples artefactos (traducción, detector, dos OCR y binarios).
- GPU recomendadas: no disponibles en la documentación. La librería incluida (ONNX Runtime con DirectML y runtime de CUDA) sugiere soporte de aceleración en Windows y en GPUs NVIDIA.
- Ejecución en GPU de consumo: no confirmada en la información disponible; un modelo de 1.8B en GGUF suele caber en GPUs de consumo, pero no hay datos verificados aquí.
- Opciones de despliegue: llama.cpp (para GGUF) y ONNX Runtime (para detección y OCR); no se documenta vLLM, TGI, Ollama ni llama-server.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ScreenLens Models (este repo) | 1.8B (componente de traducción) | No disponible | ja, ko | Mixta (Apache 2.0 + Gemma) | Hugging Face, GGUF/ONNX |
| tencent/Hy-MT2-1.8B | 1.8B | No disponible | No disponible | Apache 2.0 | Hugging Face |
| hell0ks/ja-ko-vn-12b-v2 | 12B (aprox.) | No disponible | No disponible | No disponible | Hugging Face |
| manga-ocr-base-2025 | No disponible | No disponible | ja | Apache 2.0 | Hugging Face |

Este repositorio es un paquete de artefactos, no un modelo competitivo en benchmarks; la comparación se establece con sus fuentes directas.

## Limitaciones y advertencias

- Licencia mixta y compleja: los pesos de traducción están sujetos a los Términos de Uso de Gemma, incluidas las restricciones de la sección 3.2, que aplican a todos los usuarios y redistribuidores.
- Restricciones de licencia de los binarios incluidos: DirectML (condiciones de redistribución de Microsoft), runtime de CUDA (EULA de NVIDIA) y JMnedict (CC BY-SA 4.0), lo que complica el uso comercial directo sin revisión legal.
- Cobertura de idiomas limitada a japonés y coreano; no se documenta soporte de castellano ni de otros idiomas.
- Riesgo de alucinación en traducción inherente a modelos de 1.8B destilados; no hay métricas publicadas de calidad (BLEU, COMET, etc.).
- No se especifican cuantizaciones concretas, longitud de contexto ni arquitectura interna, lo que impide estimar rendimiento y coste de forma fiable.
- Es un repositorio de dependencias de una aplicación concreta (ScreenLens); el autor advierte de que ciertos ficheros (`models/manga/ocr` y `student2`) son necesarios para la versión 1.0.0 y no deben borrarse, lo que indica acoplamiento a versiones específicas.
- Sin información sobre sesgos, datos de entrenamiento (salvo Manga109-s) ni evaluación independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kyuman2/screenlens-models
- Aplicación ScreenLens: https://github.com/ondine0615-sketch/GTD_OCR
- Avisos de terceros y licencias: https://huggingface.co/kyuman2/screenlens-models/blob/main/licenses/THIRD_PARTY_NOTICES.md
- Modelo base de traducción: https://huggingface.co/tencent/Hy-MT2-1.8B
- Modelo de destilación (Gemma 3): https://huggingface.co/hell0ks/ja-ko-vn-12b-v2
- Detector de texto y bocadillos: https://huggingface.co/ogkalu/comic-text-and-bubble-detector
- OCR manga (ONNX): https://huggingface.co/l0wgear/manga-ocr-2025-onnx
- OCR manga base: https://huggingface.co/jzhang533/manga-ocr-base-2025
- Repositorio manga-ocr: https://github.com/kha-white/manga-ocr
- Dataset Manga109-s: http://www.manga109.org/
- Términos de uso de Gemma: https://gemma.ai/resources/terms/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- ONNX Runtime: https://github.com/microsoft/onnxruntime
- .NET runtime: https://github.com/dotnet/runtime
- Anthropic C# SDK: https://github.com/anthropics/anthropic-sdk-csharp
- JMnedict (EDRDG): https://www.edrdg.org/enamdict/enamdict_doc.html
- EULA de NVIDIA CUDA: https://docs.nvidia.com/cuda/eula/
