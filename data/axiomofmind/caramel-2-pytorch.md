# axiomofmind/Caramel-2-Pytorch

## Resumen

Caramel-2-Pytorch es un port no oficial de inferencia en PyTorch/CUDA nativo del modelo de texto a voz Caramel-2, desarrollado originalmente por Cloudy y destilado a partir de VoxCPM2 de OpenBMB. El repositorio, publicado por el usuario axiomofmind, empaqueta los pesos originales en safetensors junto con un runtime en PyTorch diseñado para Windows y GPUs NVIDIA con soporte BF16, eliminando la dependencia del stack MLX de Apple.

El modelo resuelve la síntesis de voz en inglés con dos voces predefinidas (femenina y masculina), seis tonos de entrega y tokens de pausa explícitos, generando audio WAV a 48 kHz y 24 bits. Su relevancia radica en que permite ejecutar Caramel-2 en hardware NVIDIA consumer o profesional bajo Windows/Linux, algo que la implementación upstream en MLX no facilita.

Con aproximadamente 1.100 millones de parámetros y un peso de repositorio de 2,4 GB, el modelo se posiciona en la categoría de TTS neural de tamaño medio, con inferencia offline (streaming no implementado todavía).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo acustico transformer con atencion de producto escalar escalada y grouped-query attention (GQA), mas vocoder causal (portado de MLX a PyTorch) |
| Parametros totales | 1.100.845.632 (~1,1 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (inferencia nativa); no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint original sin modificar) |

## Arquitectura y entrenamiento

Caramel-2-Pytorch no entrena un modelo nuevo: ejecuta el checkpoint original de Caramel-2 (desarrollado por Cloudy) con un grafo de ejecución reescrito en PyTorch. La arquitectura consta de un modelo acústico transformer con atención de producto escalar escalada y grouped-query attention, junto con un vocoder causal portado desde la implementación MLX original. La conversión de los kernels de convolución del vocoder desde el formato MLX se realiza en memoria al cargar los pesos, sin modificar el checkpoint en disco.

Según la model card, Caramel-2 fue destilado a partir de VoxCPM2 de OpenBMB. No se proporcionan detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El port añade una ruta de KV-cache en CUDA y una CLI para Windows, pero no incorpora el ranking acústico best-of de la implementación MLX upstream: la opción `--best-of` selecciona el primer candidato que termina limpiamente.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés con salida WAV a 48 kHz y 24 bits.
- Dos voces predefinidas: `caramel-2-female` y `caramel-2-male`.
- Seis tonos de entrega (por ejemplo, `happy`).
- Tokens de pausa explícitos en el texto: `<p:200>`, `<p:500>` y `<p:900>`.
- Control de calidad/velocidad mediante número de pasos (`--steps 7`, `10`, `16`).
- Control de semilla (`--seed`) para generar variantes de una misma locución.
- Limitación de longitud de vista previa mediante `--max-patches` (cada patch ~160 ms).
- Mastering opcional de estilo de referencia (`--no-master` para salida cruda del vocoder).
- Inferencia offline; streaming no implementado en esta versión.
- No soporta tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- Doblaje y locución en inglés para vídeo y podcast: el modelo genera voz natural a 48 kHz con control de tono y pausas, adecuado para producir narraciones con marcas de respiración y ritmo mediante los tokens `<p:...>`.
- Prototipado de asistentes de voz en Windows: al ejecutarse con PyTorch/CUDA sobre GPUs NVIDIA, se integra en aplicaciones de escritorio que necesitan TTS local sin depender de servicios en la nube.
- Generación de audiolibros y contenido accesible: la salida a 24 bits y 48 kHz y el control de pasos (`--steps 16` para calidad de referencia) permiten producir material con calidad de publicación.
- Pruebas A/B de voces y tonos: las dos voces y los seis tonos permiten comparar variantes de entrega en un mismo guion sin reentrenar.
- Creación de datasets sintéticos de voz para entrenamiento o evaluación: la posibilidad de fijar `--seed` y variar tono permite generar corpus controlados y reproducibles.
- Integración en pipelines de postproducción: la CLI y el mastering opcional facilitan incorporar el TTS en scripts automatizados de generación de audio para vídeo o juegos.
- Investigación en TTS: al ser un port de código abierto con pesos safetensors, sirve como base para experimentar con el modelo acústico y el vocoder en PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no se indica cifra exacta; con ~1,1 B de parámetros en BF16, el peso de los pesos ronda los 2,2 GB, por lo que se necesita una GPU con al menos ~4 GB de VRAM libre para pesos y buffers de inferencia.
- GPU recomendadas: NVIDIA con soporte BF16. El port fue validado en una NVIDIA RTX PRO 5000 Blackwell con PyTorch `2.11.0+cu130`.
- GPU consumer: cabe en GPUs NVIDIA consumer con BF16 (por ejemplo, RTX 30/40/50 series), aunque el autor no detalla modelos concretos validados.
- CPU: no soportada intencionalmente por la CLI por ser impracticablemente lenta.
- Despliegue: CLI propia (`generate_caramel2.py`) con PyTorch/CUDA; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo TTS).
- Latencia y throughput: no disponibles. Se ofrecen tres niveles de pasos (`7`, `10`, `16`) que ajustan velocidad frente a calidad, con `--steps 10` como valor equilibrado recomendado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Caramel-2-Pytorch | ~1,1 B | no disponible | sin benchmarks publicados | Apache 2.0 | Hugging Face (port no oficial) |
| Caramel-2 (upstream, MLX) | ~1,1 B (mismos pesos) | no disponible | sin benchmarks publicados | Apache 2.0 | Hugging Face (naklecha/caramel-2) |
| VoxCPM2 (OpenBMB) | no disponible | no disponible | sin datos en la informacion disponible | no disponible en la informacion | Hugging Face (openbmb/VoxCPM2) |

La diferencia principal entre Caramel-2-Pytorch y el Caramel-2 upstream es el runtime: MLX (Apple Silicon) frente a PyTorch/CUDA (Windows/Linux con NVIDIA). Los pesos son idénticos. VoxCPM2 es el modelo del que Caramel-2 fue destilado, por lo que se sitúa como referencia de origen más que como alternativa directa.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües documentadas.
- Es un port no oficial y no está afiliado ni respaldado por Cloudy ni por OpenBMB.
- Streaming no implementado: la generación es offline, lo que limita casos de uso en tiempo real.
- El ranking acústico best-of de la implementación MLX no está portado; `--best-of` devuelve el primer candidato válido, con posible pérdida de calidad frente al upstream.
- Inferencia en CPU no soportada por la CLI; requiere GPU NVIDIA con BF16.
- No se han publicado benchmarks objetivos (MOS, WER, latencia), por lo que la calidad debe evaluarse empíricamente.
- Riesgo de artefactos o pronunciaciones incorrectas en texto fuera de dominio, propio de modelos TTS sin evaluación publicada.
- La licencia Apache 2.0 permite uso comercial, pero se deben conservar `LICENSE` y `NOTICE` con la atribución a Cloudy y OpenBMB.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un proyecto recién publicado sin validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/axiomofmind/Caramel-2-Pytorch
- Caramel-2 upstream: https://huggingface.co/naklecha/caramel-2
- VoxCPM2 (OpenBMB): https://huggingface.co/openbmb/VoxCPM2
- Repositorio GitHub de OpenBMB VoxCPM: https://github.com/OpenBMB/VoxCPM
- Cloudy (autor original de Caramel-2): https://cloudy.so
- Selector oficial de PyTorch: https://pytorch.org/get-started/locally/
