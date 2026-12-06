# gpustack/Qwen3.8-27B-Coder390-MLX-8bit-dynamic

## Resumen

`gpustack/Qwen3.8-27B-Coder390-MLX-8bit-dynamic` es una cuantización dinámica de 8 bits en formato MLX del modelo multimodal `nerkyor/Qwen3.8-27B-Coder390-EfficientThink-Opus5.5-GPT6Astra-Grok4.7-DSV4Pro-K3-SFT-RLOO-MTP-DFlash2`, un derivado de la familia Qwen con 27.356 millones de parámetros y pipeline `image-text-to-text`. Lo publica el equipo de GPUStack, orientado específicamente a inferencia nativa en Apple Silicon mediante su motor Genie (Metal / Metal 4).

El checkpoint resuelve el problema de desplegar un modelo multimodal de ~27B en hardware de Apple con memoria unificada limitada: aplica cuantización afín por grupos (`group_size = 64`) con precisión mixta, preservando en BF16 las partes sensibles (embeddings, `lm_head`, proyecciones de atención lineal GDN, torre visual completa y todas las normas RMSNorm) y cuantizando a 8 bits el resto de proyecciones lineales del transformer. El resultado son aproximadamente 29,72 GiB de pesos repartidos en 6 shards.

Además, el repositorio incorpora un drafter especulativo `DFlash2-FP8` bajo el directorio `speculator/`, pensado para decodificación especulativa automática con Genie, y mantiene la licencia Apache-2.0 del modelo base. Es relevante ahora porque permite ejecutar un modelo multimodal con capacidad de razonamiento y generación de código en Macs Apple Silicon sin renunciar a la torre de visión ni a la fidelidad numérica en capas críticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen, tag `qwen3_5`) con atención lineal GDN y torre de visión; cuantización MLX afín |
| Parametros totales | 27.356.728.560 (~27,36B) |
| Parametros activos | no disponible (no consta como MoE en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit dinámica mixta (`rtn`, `mode = affine`, `group_size = 64`); BF16 sin cuantizar en `embed_tokens`, `lm_head`, `linear_attn.in_proj_a/b`, `model.visual.*`, RMSNorm, `A_log`, `dt_bias`, `conv1d.weight`; drafter `DFlash2-FP8` en `speculator/` |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 6 shards, ~29,72 GiB; librería `mlx` |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Qwen (tag `qwen3_5`) y es multimodal: combina un transformer de lenguaje con una torre de visión (`model.visual.*`), que en esta cuantización se conserva íntegramente en BF16 para no degradar la calidad de percepción visual. La presencia de módulos `linear_attn.in_proj_a/b`, `A_log`, `dt_bias` y `conv1d.weight` indica componentes de atención lineal de tipo GDN (Gated Delta Net) dentro del stack, es decir, una arquitectura híbrida entre atención estándar y mecanismos de estado recurrente. El nombre del modelo base sugiere entrenamiento con SFT, RLOO (variante de RLHF) y una etapa MTP (multi-token prediction), además de decodificación especulativa DFlash2.

Sobre el entrenamiento original no se aportan en la información disponible detalles de número de tokens, composición del dataset ni receta exacta de alineamiento; solo se deduce del nombre del checkpoint base la combinación de SFT, RLOO y MTP. La innovación técnica concreta de este repositorio es la cuantización dinámica de precisión mixta con `group_size = 64` en MLX y el empaquetado del drafter especulativo `DFlash2-FP8` para decodificación especulativa automática.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Generación y razonamiento sobre código (el nombre del base incluye "Coder").
- Procesamiento multimodal imagen-texto: la torre visual se mantiene en BF16, por lo que la calidad de percepción visual no se ve afectada por la cuantización.
- Modo de razonamiento eficiente ("EfficientThink", según el nombre del modelo base).
- Decodificación especulativa integrada mediante el drafter `DFlash2-FP8` incluido en `speculator/`.
- Inferencia nativa en Apple Silicon mediante Metal / Metal 4 a través de Genie.
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente en la información.
- Cobertura multilingüe: no disponible.

## Casos de uso

- Asistencia de código en local sobre Mac: el modelo puede generar y explicar funciones (por ejemplo, una función de Fibonacci en Python, como muestra la model card) ejecutándose íntegramente en Apple Silicon con Genie, sin depender de la nube.
- Análisis de imágenes en escritorio: al conservar la torre visual en BF16, es adecuado para tareas de descripción de imágenes, extracción de texto de capturas o interpretación de diagramas en flujos locales.
- Servicio de inferencia en primer plano o en segundo plano: `genie serve` y `genie start` permiten levantar el modelo como endpoint local para integrarlo en herramientas de desarrollo o scripts.
- Prototipado de asistentes conversacionales: la ventana de contexto (no disponible) y el modo de razonamiento permiten mantener diálogos multi-turno en aplicaciones de escritorio.
- Evaluación de modelos multimodales en investigación: al ser una cuantización cuasi sin pérdida con precisión mixta, sirve para comparar el comportamiento del modelo base frente a su versión cuantizada en tareas de visión y lenguaje.
- Generación de código en pipelines de desarrollo local: integrable mediante la CLI `genie generate` en scripts de automatización o pre-commit hooks en entornos macOS.
- Despliegue de bajo consumo en estaciones de trabajo Apple: con ~29,72 GiB de pesos, encaja en Macs con memoria unificada alta (64 GB o más) para tareas de inferencia sostenida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~29,72 GiB solo de pesos, más overhead de contexto y del drafter; se recomienda un Mac con al menos 48-64 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M-series) con Metal 4; el modelo está empaquetado para MLX y el motor recomendado es Genie.
- ¿Cabe en GPU consumer? No aplica a GPUs NVIDIA/AMD convencionales: el formato es MLX, específico de Apple Silicon. En Macs consumer de gama alta (M2/M3/M4 Max o Ultra con 64 GB o más) es viable.
- Opciones de despliegue: Genie (`genie serve`, `genie start`, `genie generate`); requiere macOS 14.0+ (recomendado 26.0+) y Node.js 18+. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información; la decodificación especulativa con el drafter `DFlash2-FP8` está pensada para mejorar el throughput, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpustack/Qwen3.8-27B-Coder390-MLX-8bit-dynamic | ~27,36B | no disponible | MLX safetensors 8-bit mixto | Apache-2.0 | Hugging Face (140 descargas) |
| nerkyor/Qwen3.8-27B-Coder390-...-DFlash2 (base) | ~27,36B (estimado) | no disponible | safetensors BF16 | Apache-2.0 | Hugging Face |
| Alternativas de tamaño similar (p. ej. Qwen2.5-Coder-32B, Gemma-2-27B) | no disponible en la información | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la información proporcionada; la comparación se limita a parámetros, formato y licencia.

## Limitaciones y advertencias

- El nombre del modelo base apunta a un fine-tune comunitario sobre Qwen con múltiples etapas (SFT, RLOO, MTP); no hay información sobre la calidad de alineamiento ni sobre sesgos específicos.
- Riesgo de alucinación inherente a modelos de ~27B; no se han publicado evaluaciones de fidelidad en la información disponible.
- La cuantización, aunque se describe como "near-lossless", puede introducir degradaciones sutiles en tareas sensibles; la torre visual y las capas críticas se preservan en BF16 para mitigarlo.
- Restricción de plataforma: el checkpoint es MLX y está pensado para Apple Silicon; no es directamente utilizable en GPUs NVIDIA o en servidores x86 sin conversión.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de entrenamiento originales, no detalladas aquí.
- Idiomas soportados y longitud de contexto no disponibles: no se puede garantizar cobertura multilingüe ni planificar cargas de contexto largo sin verificación empírica.
- El drafter especulativo va empaquetado y se carga automáticamente con Genie; su uso con otros motores no está documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gpustack/Qwen3.8-27B-Coder390-MLX-8bit-dynamic
- Modelo base: https://huggingface.co/nerkyor/Qwen3.8-27B-Coder390-EfficientThink-Opus5.5-GPT6Astra-Grok4.7-DSV4Pro-K3-SFT-RLOO-MTP-DFlash2
- Repositorio de Genie: https://github.com/gpustack/genie
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
