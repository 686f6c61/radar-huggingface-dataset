# infosave/Bonsai-8B_2bit_cmf

## Resumen

Bonsai-8B_2bit_cmf es una cuantización en formato CMF (Cortiq Model Format) del modelo base prism-ml/Bonsai-8B, publicada por el usuario infosave. El archivo contiene los pesos del modelo codificados en q1t, una representación ternaria de 1 y 2 bits, empaquetados junto con el tokenizador y la plantilla de chat en un único fichero de 2,32 GB. El modelo está pensado para ejecutarse en hardware muy modesto: desde un MacBook con Apple Silicon hasta una RTX A5000, pasando por CPU sin GPU.

La relevancia de esta ficha radica en que demuestra una vía práctica de despliegue de un modelo de 8.000 millones de parámetros en un contenedor de poco más de 2 GB, con un runtime en Rust (cortiq) que no requiere Python, PyTorch ni CUDA instalado. El autor afirma que, al haber sido entrenado el modelo base para representaciones de baja precisión, la generación con q1t es idéntica token a token a la del modelo en mayor precisión. La longitud de contexto declarada en la model card es de 4096 posiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: prism-ml/Bonsai-8B; transformer, detalles no especificados) |
| Parametros totales | 8B (según el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 posiciones |
| Tipos de cuantizacion | q1t (ternario 1-bit/2-bit); el formato CMF soporta además q8, q4 y vbit |
| Idiomas soportados | no disponible (la model card muestra un ejemplo en ruso, "Привет") |
| Licencia | Apache-2.0 |
| Formato de pesos | CMF (Cortiq Model Format), fichero único de 2,32 GB con pesos, tokenizador y plantilla de chat |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base prism-ml/Bonsai-8B más allá de que se trata de un modelo de 8.000 millones de parámetros para generación de texto. Lo relevante de esta publicación es el proceso de cuantización: el autor convierte el modelo base con la herramienta `cortiq convert --model prism-ml/Bonsai-8B --quant q1t --output bonsai-8b-q1t.cmf`, obteniendo una representación ternaria de 1 y 2 bits por parámetro. Según la model card, el modelo base fue entrenado específicamente para soportar representaciones de muy baja precisión, por lo que q1t actúa como su representación nativa y la salida generada es idéntica token a token a la del modelo en mayor precisión.

El formato CMF incorpora además dos características técnicas destacables: carga por mmap (las páginas se cargan de forma perezosa en el primer acceso, de modo que la memoria residente se aproxima al tamaño del fichero) y una opción de atención O(1) mediante el flag `--o1`, que convierte la atención en un operador de memoria constante sin reentrenamiento y sin modificar los pesos. También soporta un mecanismo de "skills" para empaquetar varios especialistas que comparten modelo base con autoenrutamiento. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de texto en modo chat (la plantilla de chat viaja dentro del propio fichero CMF) y en modo completion crudo con `--raw`.
- Razonamiento y generación de código: no hay datos específicos en la información disponible; las capacidades heredadas del modelo base no están documentadas en la model card.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; el único indicio es un ejemplo de prompt en ruso en la model card.
- Servidor compatible con la API de OpenAI mediante `cortiq serve`, con dashboard web incluido.
- Modos de ejecución en CPU, Metal (Apple Silicon) y CUDA (NVIDIA), con backend Vulkan también mencionado en las pruebas.

## Casos de uso

- Despliegue en equipos de desarrollo sin GPU: el fichero de 2,32 GB se ejecuta en CPU a unos 4,2 tok/s, suficiente para prototipos, pruebas de prompts y generación por lotes de baja urgencia sin necesidad de instalar Python ni PyTorch.
- Asistentes locales en portátiles Apple Silicon: con `CMF_GPU=1` y el grafo Metal de token completo se alcanzan unos 20,2 tok/s, lo que permite usar el modelo como asistente de chat offline con memoria residente cercana al tamaño del fichero.
- Servicio interno compatible con OpenAI: `cortiq serve` expone `/v1/chat/completions`, de modo que clientes y SDK existentes pueden apuntar al servidor sin cambios en el código; útil para equipos que quieren sustituir una API externa por inferencia local.
- Aplicaciones móviles on-device: el proyecto cmfmobile (Flutter) ejecuta ficheros CMF en el dispositivo, y el tamaño de 2,32 GB con mmap lo hace viable en terminales con almacenamiento suficiente.
- Procesamiento de prompts largos en GPU de gama media: en una RTX A5000 el modelo procesa un prompt de 3072 tokens a 2971 tok/s (primer token en 1,03 s) y decodifica a 121 tok/s tras ese prompt, adecuado para tareas de resumen o extracción sobre documentos de varias páginas dentro del límite de 4096 posiciones.
- Evaluación e investigación de cuantización extrema: el fichero permite reproducir el pipeline de conversión con `cortiq convert` y comparar la salida q1t con el modelo base, útil para estudiar el impacto de representaciones ternarias en modelos entrenados para baja precisión.
- Empaquetado de especialistas: el mecanismo de skills del formato CMF permite distribuir varios especialistas que comparten el modelo base en un único fichero con autoenrutamiento, escenario útil para equipos que quieren un paquete único de asistente con dominios separados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos de rendimiento son de velocidad de inferencia:

| Plataforma | Modo | Velocidad |
|---|---|---|
| Apple M-series MacBook | decode con `CMF_GPU=1` (Metal) | ~20,2 tok/s |
| Apple M-series MacBook | decode solo CPU | ~4,2 tok/s |
| RTX A5000 24 GB (CUDA) | decode | 140,4–141,1 tok/s |
| RTX A5000 24 GB (CUDA) | prompt de 3072 tokens | 2971 tok/s (primer token 1,03 s) |
| RTX A5000 24 GB (CUDA) | decode tras prompt de 3072 tokens | 121,1 tok/s |
| RTX A5000 24 GB (Vulkan) | decode | 8,3 tok/s |
| RTX A5000 24 GB (Vulkan) | prompt de 3072 tokens | 36 tok/s (primer token 75 s) |

Memoria residente aproximada al tamaño del fichero (2,32 GB) gracias a mmap.

## Requisitos de hardware

- VRAM/RAM estimada: unos 2,32 GB en memoria residente por mmap, tanto en CPU como en GPU; el fichero completo ocupa 2,32 GB en disco.
- GPU recomendadas: RTX A5000 24 GB (140 tok/s con CUDA); cualquier GPU NVIDIA con CUDA 12.x y el backend CUDA de cortiq; Apple Silicon con Metal (~20 tok/s).
- Cabe en GPU de consumo: sí, con 2,3 GB de memoria cualquier GPU con al menos 4 GB de VRAM es suficiente; el cuello de botella es el soporte del runtime (CUDA, Metal o Vulkan), no la VRAM.
- Opciones de despliegue: runtime cortiq (Rust) mediante `cortiq-cli` (>= 0.5.5), con binarios precompilados para macOS arm64/x86_64, Linux y Windows; servidor OpenAI-compatible con `cortiq serve`; app móvil cmfmobile en Flutter. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que el formato CMF es propio.
- Latencia y throughput: ver tabla de benchmarks; en RTX A5000 con CUDA, primer token en 1,03 s para un prompt de 3072 tokens y 121 tok/s de decodificación posterior; en Vulkan el rendimiento cae a 8,3 tok/s de decode y 75 s de primer token para el mismo prompt.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base ni de esta cuantización, por lo que la comparativa se limita a características de despliegue y licencia.

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Runtime |
|---|---|---|---|---|---|
| Bonsai-8B_2bit_cmf (esta ficha) | 8B | 4096 | q1t ternario (2,32 GB) | Apache-2.0 | cortiq (Rust, CMF) |
| prism-ml/Bonsai-8B | 8B | no disponible | pesos originales | Apache-2.0 | no disponible |
| Alternativas de 8B en GGUF (p. ej. Llama 3 8B Q4) | 8B | no disponible | Q4 (≈4,5–5 GB) | según modelo base | llama.cpp, Ollama |
| Alternativas de 8B en safetensors (bf16) | 8B | no disponible | bf16 (≈16 GB) | según modelo base | vLLM, TGI, transformers |

La ventaja diferencial de esta ficha es el tamaño de 2,32 GB con decodificación nativa en un runtime sin dependencias de Python, a costa de depender de un formato y un ecosistema propietarios (CMF/cortiq) y de no tener benchmarks públicos de calidad.

## Limitaciones y advertencias

- No hay benchmarks de calidad publicados para esta cuantización ni para el modelo base en la información disponible; no se puede verificar el impacto real de q1t en tareas de razonamiento o código más allá de la afirmación del autor de que la salida es idéntica token a token.
- La longitud de contexto es de 4096 posiciones, corta para tareas de documentos largos o conversaciones extensas.
- Los idiomas soportados no están documentados; el único ejemplo de la model card está en ruso, lo que sugiere cobertura multilingüe pero sin garantías.
- El formato CMF y el runtime cortiq son un ecosistema propio con descargas limitadas (781 descargas del modelo, 1 like en el momento de la consulta); el soporte comunitario y la tooling de terceros son escasos comparados con GGUF o safetensors.
- El backend Vulkan muestra un rendimiento muy inferior al CUDA (8,3 tok/s frente a 140 tok/s de decode), por lo que en GPUs sin CUDA ni Metal la experiencia puede ser pobre.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y esta cuantización no incluyen garantías ni documentación sobre sesgos, alucinaciones o restricciones de uso adicionales.
- El autor del repositorio (infosave) es un usuario individual, no una organización con soporte empresarial; conviene evaluar el riesgo de mantenimiento antes de usarlo en producción.
- No se documenta soporte de tool calling, agentes ni modos de razonamiento extendido, por lo que no es adecuado para pipelines que dependan de function calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/infosave/Bonsai-8B_2bit_cmf
- Modelo base: https://huggingface.co/prism-ml/Bonsai-8B
- Repositorio del formato CMF y runtime cortiq: https://github.com/infosave2007/cmf
- Guía de skills del formato CMF: https://github.com/infosave2007/cmf/blob/master/docs/SKILLS.md
- App móvil cmfmobile (Flutter): https://github.com/infosave2007/cmfmobile
- Binarios precompilados de cortiq: https://github.com/infosave2007/cmf/releases/latest
- Crate cortiq-core en crates.io: https://crates.io/crates/cortiq-core
- Perfil del autor en Hugging Face: https://huggingface.co/infosave
