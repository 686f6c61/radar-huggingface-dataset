# litert-community/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje multimodal de tipo Mixture-of-Experts (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, desarrollado por el equipo Qwen (Alibaba). Esta ficha corresponde al empaquetado que ha realizado la comunidad litert-community para LiteRT-LM, el runtime de inferencia local de Google, en archivos `.litertlm` autocontenidos que permiten ejecutar el modelo en portátiles y estaciones de trabajo de 16 GB, 24 GB y 32 GB o más de memoria.

La relevancia de este empaquetado radica en que traslada un modelo MoE de 35B con contexto nativo de 128K a 256K (ampliable hasta 1M tokens mediante `--max-num-tokens`) a hardware de consumo, algo posible gracias a una cuantización mixta (capas densas sensibles en 8 bits, expertos MoE dispersos en 2 a 4 bits) y a una tabla de embeddings n-gram por capa (PLE) de unos 10 GiB que se pagina bajo demanda desde disco. El pipeline declarado es `image-text-to-text`, por lo que el modelo admite entrada de imagen y texto.

El paquete está publicado bajo licencia Apache 2.0, con 62.868 descargas y 49 likes en el momento de la consulta, y se distribuye en tres variantes (Q2, Q3 y Q4) que cubren desde equipos de 16 GB hasta configuraciones de 24 GB o más con GPU NVIDIA RTX o Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), multimodal imagen-texto, con tabla PLE (per-layer n-gram embedding) paginada bajo demanda |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | Aproximadamente 3.000 millones (3B) por token, segun la nomenclatura A3B |
| Longitud de contexto | 128K por defecto en Q2; 256K por defecto en Q3 y Q4; hasta 1M configurable con `--max-num-tokens` |
| Tipos de cuantizacion | Mixta: Q4 (~4,1 bits/peso), Q3 (~3,4 bits/peso), Q2 (~2,4 bits/peso); capas densas sensibles en 8 bits y expertos MoE dispersos en 2-4 bits |
| Idiomas soportados | No disponible (la model card no detalla la lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (archivos autocontenidos de LiteRT-LM) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture-of-Experts con 35B parámetros totales y unos 3B activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamaño. La model card del empaquetado no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO; esa información corresponde a la model card original de `Qwen/Qwen4-35B-A3B`, que no está incluida en la información disponible.

La innovación técnica más destacable del empaquetado es el esquema de cuantización mixta combinado con una tabla PLE de aproximadamente 10 GiB por capa que se pagina bajo demanda desde almacenamiento. Esto permite que el archivo Q2, de 20,5 GiB en disco y unos 10,0 GiB residentes en GPU, se ejecute con fluidez en equipos de 16 GB de RAM. El runtime LiteRT-LM integra aceleración mediante ML Drift (Metal nativo en Apple Silicon y WebGPU en Windows, Linux y web) y NVIDIA TensorRT-RTX (backend `npu` en Windows y Linux). También se menciona soporte de decodificación con reutilización de KV-cache multi-turno, aunque no se detallan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo thinking activable mediante `--thinking`.
- Comprensión de imágenes a 768 px: capturas de pantalla, recibos, tablas, gráficos y código.
- Llamada a herramientas en paralelo (parallel tool calling) y uso en flujos agénticos multi-turno.
- Integración verificada con Hermes Agent y tareas de codificación CLI de varios pasos mediante `litert-lm serve`.
- Servidor compatible con la API de OpenAI en `http://localhost:9379/v1`, lo que permite conectarlo a clientes como Open WebUI.
- Contexto largo de 128K a 256K por defecto y hasta 1M tokens configurable.
- Capacidades multilingües: no disponible (no se especifica la lista de idiomas soportados).
- Capacidades de audio: no disponibles.

## Casos de uso

- Asistente de código local en portátil: el modelo puede ejecutar tareas de codificación multi-paso desde la CLI con `litert-lm serve`, aprovechando el tool calling en paralelo y la reutilización de KV-cache entre turnos, sin enviar código a la nube.
- Análisis de documentos con imágenes: extracción de datos de recibos, tablas y gráficos a 768 px de resolución, útil para digitalización de facturas o revisión de informes en equipos de 24 GB o más (se recomienda Q3 o Q4 para máxima precisión visual).
- Agente autónomo con contexto largo: flujos agénticos que requieren mantener 128K a 256K tokens de historial (por ejemplo, navegación sobre repositorios o bases de conocimiento extensas) gracias al contexto nativo y a la reutilización de KV-cache.
- Atención al cliente o asistencia técnica local: conversaciones multi-turno con contexto largo en despliegues on-premise donde la privacidad impide usar APIs externas, con el servidor OpenAI-compatible como backend.
- Automatización de escritorio y capturas: lectura de pantallas y generación de acciones sobre interfaces mediante el soporte de imagen y el modo thinking para planificación.
- Prototipado de agentes en investigación: evaluación de flujos agénticos con Hermes Agent o el SDK Google Antigravity sobre hardware de consumo, sin necesidad de infraestructura de servidor.
- Inferencia en el borde (edge) para aplicaciones web o móviles: LiteRT-LM cubre macOS, Windows, Linux, Android, iOS y web, lo que permite desplegar el modelo en dispositivos con WebGPU o Metal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona de forma cualitativa "hasta 10K tok/s en RTX" en el título de una guía, pero no se aportan tablas de MMLU, HumanEval, GSM8K ni comparativas numéricas con otros modelos.

## Requisitos de hardware

- VRAM/RAM estimada según variante:
  - Q4 (Day-0): 27,4 GiB en disco, 16,9 GiB en GPU; recomendado para Mac de 32 GB o más y GPU NVIDIA RTX de 24 GB.
  - Q3 (Balanced): 24,9 GiB en disco, 14,1 GiB en GPU; recomendado para Mac de 24 GB y portátiles RTX de 24 GB.
  - Q2 (Compact): 20,5 GiB en disco, 10,0 GiB en GPU; recomendado para Mac de 16 GB y GPU NVIDIA RTX de 16 GB.
- GPU recomendadas: NVIDIA RTX con TensorRT-RTX (backend `npu`) en Windows y Linux; Apple Silicon con Metal nativo (backend `gpu`); WebGPU en Windows, Linux y web.
- Cabe en GPU de consumo: sí, en RTX de 16 GB (Q2) y 24 GB (Q3/Q4), y en Mac de 16, 24 y 32 GB o más.
- Opciones de despliegue: LiteRT-LM (`litert-lm-nightly >= 0.21.0.dev20261213`) en modo CLI (`litert-lm run`) y servidor OpenAI-compatible (`litert-lm serve` en el puerto 9379). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: la model card cita "hasta 10K tok/s en RTX" en el título de una guía para equipos de 16 GB y 24 GB, y afirma que mantiene velocidades interactivas tras llenar una ventana de 128K-256K en Metal y TensorRT-RTX; no se proporcionan cifras detalladas por variante.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos de la misma categoría (MoE de ~35B con empaquetado on-device) para establecer una comparativa rigurosa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles (no se documentan en la información proporcionada).
- Riesgo de alucinación: no se aportan evaluaciones; como todo modelo generativo, requiere verificación en producción.
- Limitaciones de contexto o idioma: la lista de idiomas soportados no está disponible; el contexto máximo práctico depende de la variante (128K en Q2, 256K en Q3/Q4) y de la memoria disponible al ampliar a 1M.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base `Qwen/Qwen4-35B-A3B` por si añade condiciones adicionales.
- Caveats para producción: el paquete depende de `litert-lm-nightly` (versión de desarrollo, no estable); la precisión visual y de conocimiento es menor en Q2 que en Q3/Q4; la tabla PLE se pagina desde disco, por lo que el rendimiento depende de la velocidad del almacenamiento; la cuantización mixta de 2-4 bits en expertos puede degradar tareas sensibles a precisión numérica.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LiteRT-LM (documentación): https://developers.google.com/edge/litert-lm
- LiteRT: https://developers.google.com/edge/litert
- Guía CLI de configuración: https://developers.google.com/edge/litert-lm/cli/configuration
- Blog: Qwen4-35B-A3B en portátiles de 16 GB y 24 GB: https://huggingface.co/blog/litert-community/qwen4-16gb-24gb-litertlm
- Blog: Bringing Qwen 4 to Your Laptop (Day-0): https://huggingface.co/blog/litert-community/qwen4-in-litertlm
- ML Drift (blog de Google): https://developers.googleblog.com/ml-drift-next-gen-gpu-aiml-inference-at-the-edge/
- Hermes Agent (PyPI): https://pypi.org/project/hermes-agent/
