# jjwsl/ternary-bonsai-2.5-27b-llamafile

## Resumen

Ternary Bonsai 2.5 27B llamafile es una build no oficial de un solo archivo del modelo Ternary Bonsai 2.5 27B de Prism ML, empaquetada para el motor llamafile de Mozilla AI. Se basa en Qwen/Qwen3.8-27B como modelo base y aplica una cuantización ternaria (Q2_0) junto con un proyector de visión Q8_0, lo que permite ejecutar un modelo multimodal de 27B parámetros en un único binario ejecutable de 8,1 GB sobre CPU x86-64 con AVX, sin necesidad de instalar dependencias adicionales.

El objetivo de esta build es facilitar el despliegue local de un modelo multimodal con capacidad de razonamiento extendido (thinking mode) en equipos de consumo, usando el motor estándar llamafile 0.10.7 sin modificaciones. El modelo soporta hasta 262 144 tokens de contexto, aunque el paquete viene configurado por defecto con 32 768. La relevancia actual radica en que demuestra que es viable ejecutar modelos de 27B con visión y razonamiento en un solo archivo portable, con pesos mapeados en memoria y un consumo de RAM de aproximadamente 10 GB.

Es importante señalar que esta build no está respaldada por Prism ML, Qwen ni Mozilla, y que solo el empaquetado Q2_0 es compatible con llamafile upstream; los formatos PTQ1_0 y PQ2_0 requieren un fork específico de llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B) con runtime Hadamard de Bonsai |
| Parametros totales | 27B (según nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | 262 144 tokens (por defecto 32 768 en el bundle) |
| Tipos de cuantizacion | Q2_0 (pesos ternarios), Q8_0 (proyector de visión) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | llamafile (contenedor ejecutable con GGUF embebido) |

## Arquitectura y entrenamiento

El modelo subyacente es Ternary Bonsai 2.5 27B de Prism ML, un fine-tune de Qwen/Qwen3.8-27B con cuantización ternaria. La arquitectura es de tipo transformer, y el runtime de inferencia incorpora el soporte Hadamard de Bonsai, añadido a llama.cpp mediante el PR #29600. Esta técnica de transformación Hadamard es característica de los modelos ternarios, ya que permite reducir el error de cuantización aplicando rotaciones ortogonales antes de cuantizar los pesos.

El paquete incluye un proyector de visión cuantizado en Q8_0 que habilita la modalidad image-text-to-text. El modelo incorpora un modo de razonamiento (thinking mode) con niveles de esfuerzo configurables: `xhigh` (por defecto), `medium` y `low`. Según la documentación de Prism ML, el nivel `low` se comporta de forma similar a `xhigh`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con modo thinking configurable (`xhigh`, `medium`, `low`).
- Comprensión de imágenes mediante el proyector de visión Q8_0 (pipeline image-text-to-text).
- Procesamiento de contexto largo: hasta 262 144 tokens (32 768 por defecto en el bundle).
- Modo servidor con API compatible con OpenAI (`--server`).
- Interfaz de chat en terminal (`--cli`) y web UI en `http://localhost:8080`.
- Capacidad de desactivar el razonamiento en modo servidor mediante `--reasoning-budget 0`.
- Soporte de GPU mediante backends CUDA y Vulkan incluidos en el binario (no probados en esta build).

## Casos de uso

- **Análisis de documentos con imágenes en local**: el modelo puede procesar capturas, diagramas o páginas escaneadas junto con texto gracias al proyector de visión y a una ventana de contexto de hasta 262 144 tokens, lo que permite analizar documentos extensos sin fragmentación.
- **Asistente de razonamiento en estación de trabajo**: con el modo thinking activado, el modelo puede resolver problemas complejos de forma local en equipos x86-64 con 10 GB de RAM, sin depender de servicios en la nube.
- **Despliegue portable en entornos aislados**: al ser un único archivo ejecutable con pesos embebidos, resulta adecuado para máquinas sin acceso a internet o con restricciones de instalación de software.
- **Servidor de API local compatible con OpenAI**: mediante `--server`, el modelo expone una API que puede integrarse en aplicaciones existentes que ya consumen la interfaz de OpenAI, facilitando la sustitución de proveedores cloud.
- **Chat multimodal interactivo**: el modo `--cli` con `--image` permite mantener conversaciones sobre imágenes desde la terminal, útil para tareas de inspección visual rápida.
- **Prototipado de pipelines de visión-lenguaje**: investigadores pueden evaluar el comportamiento de un modelo ternario de 27B con visión sin necesidad de configurar un stack de inferencia completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **RAM/VRAM**: aproximadamente 10 GB o más de RAM libre, o RAM más VRAM combinadas. Los pesos se mapean en memoria desde el archivo.
- **CPU**: x86-64 con soporte AVX. Probado en Windows 11 y WSL Ubuntu.
- **GPU**: el binario incluye backends CUDA y Vulkan para x86-64, pero la ruta GPU no fue probada con esta build. Se puede forzar con `-ngl 999 --gpu nvidia` o `--gpu vulkan`.
- **Consumer GPU**: no se especifican modelos concretos probados; el requisito de ~10 GB de memoria sugiere que tarjetas con 12 GB o más de VRAM podrían alojar los pesos, aunque no está verificado.
- **Opciones de despliegue**: llamafile 0.10.7 (motor incluido en el bundle), con soporte para `--cli`, `--server` y API compatible con OpenAI. No compatible con vLLM, Ollama ni TGI en este formato.
- **Latencia y throughput**: no disponibles.
- **Plataformas no probadas**: macOS, ROCm y offload a GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ternary Bonsai 2.5 27B llamafile (esta build) | 27B | 262 144 (32 768 por defecto) | Apache 2.0 | llamafile con GGUF Q2_0 | Build no oficial, solo CPU probado |
| Ternary Bonsai 2.5 27B GGUF (Prism ML) | 27B | 262 144 | Apache 2.0 | GGUF (Q2_0, PTQ1_0, PQ2_0) | Fuente original; PTQ1_0 y PQ2_0 requieren fork de llama.cpp |
| Qwen/Qwen3.8-27B | 27B | no disponible | no disponible | safetensors | Modelo base sin cuantización ternaria ni empaquetado llamafile |

## Limitaciones y advertencias

- Build no oficial: no está respaldada por Prism ML, Qwen ni Mozilla; el autor no asume responsabilidad sobre el comportamiento del modelo.
- Solo el empaquetado Q2_0 funciona con llamafile upstream; PTQ1_0 y PQ2_0 requieren el fork de llama.cpp de Prism ML.
- El draft head MTP no es compatible con llamafile, por lo que no se puede usar decodificación especulativa.
- En Windows, el bundle supera los 4 GB y no se puede ejecutar directamente; requiere invocar el binario `llamafile-0.10.7.exe` con la sintaxis `@` para acceder a los archivos internos.
- En modo `--cli`, `--reasoning-budget 0` no suprime el razonamiento; es necesario usar el modo servidor para desactivar el thinking.
- `min_p` debe configurarse a 0; el valor por defecto de llama.cpp (0.05) degrada el rendimiento del modelo en modo thinking.
- Los archivos son ejecutables y el escáner de Hugging Face puede marcarlos; se recomienda verificar los hashes SHA-256 antes de ejecutarlos.
- No se han probado macOS, ROCm ni offload a GPU; el soporte GPU es teórico en esta build.
- Riesgo de alucinación y sesgos: no se dispone de información específica sobre evaluación de sesgos o tasas de alucinación.
- Idiomas soportados: no disponible; no se puede garantizar cobertura multilingüe más allá de lo que herede de Qwen3.8-27B.
- La licencia Apache 2.0 permite uso comercial, pero al ser una build no oficial conviene revisar la procedencia y los avisos incluidos (`NOTICE.txt`, `PROVENANCE.txt`).

## Enlaces

- [Hugging Face: jjwsl/ternary-bonsai-2.5-27b-llamafile](https://huggingface.co/jjwsl/ternary-bonsai-2.5-27b-llamafile)
- [Ternary Bonsai 2.5 27B GGUF (Prism ML)](https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF)
- [Repositorio de llamafile (Mozilla AI)](https://github.com/mozilla-ai/llamafile)
- [PR #29600 de llama.cpp: runtime Hadamard de Bonsai](https://github.com/ggml-org/llama.cpp/pull/29600)
- [Documentación de llamafile](https://docs.mozilla.ai/llamafile/)
