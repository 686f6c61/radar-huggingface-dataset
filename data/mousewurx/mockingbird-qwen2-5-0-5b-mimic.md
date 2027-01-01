# MouseWurX/Mockingbird-Qwen2.5-0.5B-Mimic

## Resumen

Mockingbird-Qwen2.5-0.5B-Mimic es una demostración de investigación de esteganografía que oculta un modelo de lenguaje completo dentro de una carpeta de audio ambiental aparentemente normal. Desarrollado por MouseWurX, el repositorio contiene 380 pistas de audio sintetizado ("Gray Noise": lluvia, arroyos, viento, cascadas, truenos) más una imagen de portada de 3000×2000 píxeles que actúa como índice autodescriptivo. Los bytes de los pesos del modelo están codificados directamente en las muestras de audio mediante síntesis con codificador aritmético, de modo que cada pista suena como audio ambiental agradable mientras transporta datos del modelo.

El modelo oculto es Qwen/Qwen2.5-0.5B-Instruct en formato GGUF Q4_K_M (397,8 MB), que se reconstruye de forma exacta byte a byte (verificada por SHA-256) y se ejecuta con llama.cpp. La propuesta es relevante para investigación en esteganografía, seguridad y ofuscación de artefactos de IA: el modelo no existe como archivo visible en ningún momento persistente en Linux (se reconstruye en `/dev/shm` y se elimina al mapearse en memoria).

La eficiencia de portador medida es de 1,66× (660 MB de medios para 397,8 MB de modelo), generada en 10,1 minutos sobre 14 núcleos de CPU. Se trata de una prueba de concepto, no de un sistema de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5-0.5B-Instruct), cuantizado a GGUF Q4_K_M |
| Parametros totales | 0.5B (modelo base Qwen2.5-0.5B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens en el ejemplo de ejecución del README (contexto nativo del base no especificado en la información disponible) |
| Tipos de cuantizacion | Q4_K_M (GGUF, 397,8 MB) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF oculto en audio (380 pistas ambientales sintetizadas); se reconstruye a GGUF en memoria |

## Arquitectura y entrenamiento

El artefacto publicado no es un modelo entrenado desde cero, sino un modelo base Qwen2.5-0.5B-Instruct cuantizado a Q4_K_M (procedente de bartowski/Qwen2.5-0.5B-Instruct-GGUF) y posteriormente empaquetado mediante síntesis de portador: un codificador aritmético generado para emitir audio ambiental natural cuyas muestras son los bytes del modelo. La capa de transporte es una imagen de portada de 3000×2000 con el índice autodescriptivo, y la reconstrucción se verifica por SHA-256. El proceso de síntesis se completó en 10,1 minutos en 14 núcleos de CPU, con una reconstrucción sin descarga de aproximadamente 3 minutos.

No se dispone de información sobre datos de entrenamiento, composición del dataset, RLHF/DPO ni innovaciones del modelo base en la información proporcionada. La innovación técnica destacable del proyecto es el mecanismo de cobertura ("cover synthesis") que logra una eficiencia de portador de 1,66×, frente a los 7–8× típicos de esteganografía en imágenes, como en el modelo hermano Dither (SmolLM2-135M oculto en fotos).

## Capacidades

- Generación de texto conversacional heredada de Qwen2.5-0.5B-Instruct (chat completion mediante `llama.cpp`).
- Razonamiento básico y respuesta a instrucciones del modelo base Qwen2.5.
- Ejecución reconstruible sin archivo de modelo persistente en disco (RAM en Linux vía `/dev/shm`, eliminación diferida en macOS/Windows).
- Reconstrucción exacta byte a byte verificada por SHA-256.
- Detección y selección de múltiples imitadores en una misma carpeta mediante índice oculto.
- Capacidad de audio solo como portador: el modelo no procesa audio ni genera audio como salida.

## Casos de uso

- Demostración de esteganografía de modelos: validar experimentalmente que pesos de una red neuronal pueden transportarse como medios aparentemente irrelevantes (audio ambiental) con una sobrecarga de portador de 1,66×.
- Investigación en seguridad y detección: construir y evaluar detectores que distingan "Gray Noise" sintetizado de grabaciones reales de campo, usando las mediciones del artículo The Grayman.
- Pruebas de exfiltración y control de artefactos en entornos corporativos: estudiar cómo un modelo puede distribuirse sin archivo de modelo detectable, para diseñar políticas de prevención.
- Validación de pipelines de reconstrucción: probar el empaquetador y el cargador (`mimic_pack`, `run_hidden.py`) en sistemas heterogéneos para verificar la paridad de hash SHA-256 y la reubicación del modelo.
- Educación en ingeniería de cuantización: servir como ejemplo práctico de despliegue de un modelo Q4_K_M de 397,8 MB con llama-cpp-python, incluyendo resolución de problemas con wheels precompilados que fallan en ciertas CPU.
- Pruebas de privacidad de artefactos: verificar que el borrado del archivo temporal/in-memory funciona como se describe en Linux (`/dev/shm`), macOS y Windows.
- Punto de partida para investigación sobre portadores: replicar el desglose de portador (tamaño de mensaje frente a tamaño de medio) para comparar audio sintetizado con la versión en imágenes (Dither).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

| Medición de portador | Valor |
|---|---|
| Tamaño del modelo oculto | 397,8 MB (Q4_K_M) |
| Tamaño del medio (audio + portada) | 660 MB |
| Sobre carga | 1,66× |
| Tiempo de generación | 10,1 minutos en 14 núcleos de CPU |
| Tiempo de reconstrucción (sin descarga) | ~3 minutos |
| Verificación de integridad | SHA-256 byte-exacto |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo cuantizado ocupa 397,8 MB en GGUF Q4_K_M; la ventana usada en el ejemplo es de 1024 tokens. Requisito de memoria aproximado en el rango de 0,5–1 GB según el runtime.
- GPU recomendadas: no disponible de forma explícita; el proyecto está orientado a ejecución en CPU con llama-cpp-python. Cualquier GPU con soporte de llama.cpp (por ejemplo, RTX 3060 o superiores) puede ejecutarlo, pero no se publican datos de throughput.
- Cabe en GPU de consumo: sí, hipotéticamente en cualquier GPU con ≥1–2 GB de VRAM; no se aportan cifras medidas.
- Opciones de despliegue: llama-cpp-python (`Llama(model_path=..., n_ctx=1024)`); la interfaz opcional `code/Grayman.pyw` con Tkinter; no se menciona vLLM, Ollama ni TGI.
- Latencia y throughput: no disponible. El cuello de botella documentado es la reconstrucción (10,1 min para generar el medio; ~3 min para reconstruir), no la inferencia.
- Dependencias del cargador: `numpy`, `pillow`, `jpeglib`, `numba` para la reconstrucción; el README advierte de que algunos wheels precompilados de llama-cpp-python fallan en ciertas CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Oculto en | Sobre carga | Contexto | Licencia | Notas |
|---|---|---|---|---|---|---|
| Mockingbird-Qwen2.5-0.5B-Mimic | 0.5B | 380 pistas de audio ambiental + portada 3000×2000 | 1,66× | 1024 en ejemplo | apache-2.0 | GGUF Q4_K_M, 397,8 MB |
| Dither-SmolLM2-135M-Mimic | 135M | Fotos | ~7–8× (medido para fotos) | no disponible | no disponible | Modelo hermano; imagen como portador |
| Qwen2.5-0.5B-Instruct (base) | 0.5B | No aplica (archivo GGUF visible) | 1× | contexto nativo del base | apache-2.0 | Referencia de modelo no oculto |
| Dither-SmolLM2-135M-Mimic (portador de audio) | No disponible | — | — | — | — | No se aporta una versión audio comparable |

## Limitaciones y advertencias

- La ocultación no es cifrado: cualquiera con la carpeta y la herramienta open-source puede recuperar el modelo. El paquete de audio de esta prueba de concepto es sin clave (keyless); el soporte de frase de paso está planificado.
- La calidad de síntesis es una prueba de concepto: un detector entrenado con grabaciones reales de campo probablemente distinguirá el "Gray Noise" del audio genuino. Un modelo generativo de audio más rico reduciría esa brecha.
- Sigue siendo cuantificado, no invisible: el artículo The Grayman documenta mediciones de detectabilidad y la tabla de planificación de tamaño de portador.
- El modelo hereda las limitaciones del base Qwen2.5-0.5B-Instruct: solo inglés, 0.5B de parámetros, riesgo de alucinación en temas complejos y calidad limitada en razonamiento.
- El README no especifica contexto nativo del base en esta implementación; el ejemplo usa `n_ctx=1024`, lo que puede truncar entradas más largas.
- El proceso de carga en macOS y Windows escribe un archivo temporal que se elimina tras la carga, y la eliminación puede diferirse al cierre del proceso si el sistema operativo mantiene el archivo mapeado abierto.
- Es un proyecto de investigación con 0 descargas y 2 likes en el momento de la consulta; no hay garantía de mantenimiento.
- Dependencia de jpeglib para leer el índice de la imagen de portada; problemas de instalación de wheels de llama-cpp-python pueden impedir la ejecución.
- No apto para uso productivo; el artículo describe la detectabilidad como un caveat explícito.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/MouseWurX/Mockingbird-Qwen2.5-0.5B-Mimic
- Artículo The Grayman (Space): https://huggingface.co/spaces/MouseWurX/Grayman-paper
- Modelo hermano Dither (SmolLM2-135M en fotos): https://huggingface.co/MouseWurX/Dither-SmolLM2-135M-Mimic
- Modelo base GGUF: https://huggingface.co/bartowski/Qwen2.5-0.5B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
