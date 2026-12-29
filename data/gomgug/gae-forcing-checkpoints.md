# GomGuG/gae-forcing-checkpoints

## Resumen

`gae-forcing-checkpoints` es un repositorio de checkpoints publicados por el usuario GomGuG para los experimentos de Minecraft PAWA del proyecto `kim-sang-hyeob/gae-forcing`. No es un modelo entrenado desde cero, sino un conjunto de pesos entrenables (LoRA, adaptadores, modulación y bloques `ReadCCTV`) pensados para montarse sobre la base Wan 2.1 1.3B en su variante `Causal-Forcing` (`ar_diffusion.pt`), con el objetivo de generar vídeo y construir un world model del entorno de Minecraft.

El repositorio incluye tres checkpoints: uno de la rama `single-frame-nvs` (25.000 pasos, 376,9 MiB) y dos de la rama `nvs2vid` (15.500 pasos, 303,7 MiB y 255,0 MiB), con métricas de validación de error cuadrático medio de velocidad (Val Velocity MSE) entre 0,0786 y 0,0814. El tamaño total del repo es de 1,0 GB.

Su relevancia es acotada: se trata de material de investigación experimental con 0 descargas y 0 likes en el momento de la consulta, publicado el 29 de diciembre de 2026, y orientado a reproducir los experimentos del repositorio de GitHub asociado más que a un uso productivo general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en Wan 2.1 1.3B (variante `Causal-Forcing`, `ar_diffusion.pt`) con pesos entrenables LoRA, adapter, modulation y bloques `ReadCCTV`; los checkpoints `nvs2vid` anaden un `ActionBridge` de doble ruta |
| Parametros totales | no disponible (solo se publican los pesos entrenables: LoRA r=64 en `single-frame-nvs`, LoRA r=32 en `nvs2vid`) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los ficheros se distribuyen en `.pt`, sin versiones GGUF ni cuantizadas) |
| Idiomas soportados | no disponibles |
| Licencia | other |
| Formato de pesos | PyTorch (`.pt`), con metadatos y hashes SHA-256 en `checkpoints.json` |

## Arquitectura y entrenamiento

El modelo base es Wan 2.1 1.3B, un modelo de generación de vídeo, usado aquí en su variante `Causal-Forcing` (`ar_diffusion.pt`), que combina difusión autorregresiva con la técnica de forcing causal. Sobre esa base se entrenan únicamente un subconjunto de pesos: en `single_frame_nvs_step25000_best.pt` son LoRA de rango 64, un adapter, parámetros de modulación y 15 bloques `ReadCCTV` en capas impares; en los dos checkpoints `nvs2vid` se parte del base ya fusionado con `Single-25k` y se añaden LoRA de vídeo de rango 32, adapter, modulación, 15 bloques `ReadCCTV` y un `ActionBridge` de doble ruta.

Los dos checkpoints `nvs2vid` constituyen un par experimental controlado: `exp1_action_on` y `exp2_action_off` se entrenaron con los mismos hiperparámetros (`sigma_gate = 0.88`, `low_noise_h0_prob = 0.10`, `global_pairs = 24`), diferenciándose en la activación o desactivación de la ruta de acción. No se dispone de información sobre el número de tokens, la composición del dataset, ni sobre si se aplicó RLHF o DPO.

## Capacidades

- Generación de vídeo condicionada a un fotograma inicial (single-frame novel view synthesis) en el dominio de Minecraft.
- Conversión de vistas sintéticas a vídeo (`nvs2vid`) mediante el `ActionBridge` de doble ruta.
- Modelado de mundo (world model) para el entorno de Minecraft, con control opcional de acciones.
- Capacidad de ser usado como punto de partida para entrenamiento continuo, ya que solo se distribuyen los pesos entrenables sobre el base.
- No hay evidencia en la model card de soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Investigación en world models para videojuegos: el checkpoint `single-frame-nvs` permite experimentar con la generación de vistas nuevas a partir de un único fotograma en Minecraft, sirviendo de base para estudiar la coherencia temporal del modelo.
- Reproducción de experimentos académicos: los pares `action_on` y `action_off` permiten reproducir la ablación descrita en el repositorio `kim-sang-hyeob/gae-forcing` bajo los mismos hiperparámetros (`sigma_gate = 0.88`, `low_noise_h0_prob = 0.10`, `global_pairs = 24`).
- Desarrollo de agentes de control por acción en entornos simulados: la ruta `ActionBridge` de doble ruta permite condicionar la generación de vídeo a acciones discretas, útil como simulación ligera para entrenar políticas en Minecraft.
- Fine-tuning posterior sobre dominios propios: al tratarse de pesos entrenables sobre Wan 2.1 1.3B, un equipo puede reinicializar el LoRA y adaptar el modelo a otros entornos o estilos manteniendo la arquitectura de forcing causal.
- Evaluación comparativa de técnicas de difusión autorregresiva: el repositorio registra el Val Velocity MSE por paso (0,081450 en el step 25.000; 0,078644 y 0,078955 en el step 15.500), lo que permite trazar curvas de convergencia frente a variantes propias.
- Integración como módulo de predicción visual en un prototipo de agente de videosimulador: el modelo puede generar el siguiente fotograma o una secuencia corta a partir de una observación, ofreciendo un entorno visual para planificación mediante rollouts.
- Estudio de ablaciones de parámetros de ruido: los hiperparámetros publicados (`sigma_gate`, `low_noise_h0_prob`, `global_pairs`) permiten diseñar barridos experimentales sobre la estabilidad del modelo con y sin señal de acción.

## Benchmarks y rendimiento

| Checkpoint | Rama | Paso | Val Velocity MSE | Tamaño |
|---|---|---|---|---|
| `single_frame_nvs_step25000_best.pt` | `single-frame-nvs` | 25.000 | 0,081450 | 376,9 MiB |
| `nvs2vid_exp1_action_on_g088_step15500_best.pt` | `nvs2vid` | 15.500 | 0,078644 | 303,7 MiB |
| `nvs2vid_exp2_action_off_g088_step15500_best.pt` | `nvs2vid` | 15.500 | 0,078955 | 255,0 MiB |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible. La única métrica reportada es el Val Velocity MSE de la función de pérdida del modelo de difusión, no comparable directamente con benchmarks públicos. La diferencia entre `action_on` (0,078644) y `action_off` (0,078955) es de aproximadamente 0,0003 puntos de MSE a favor de la variante con acción activa.

## Requisitos de hardware

- El modelo base subyacente es Wan 2.1 1.3B, lo que sugiere un requisito de VRAM moderado para un modelo de vídeo, pero no se publican mediciones específicas en la información disponible.
- Los checkpoints pesan entre 255,0 MiB y 376,9 MiB, lo que indica requisitos de almacenamiento bajos para los pesos entrenables.
- No se especifican GPU recomendadas; por tamaño de base (1,3B) es razonable esperar compatibilidad con GPUs de consumo tipo RTX 3090/4090, aunque no hay confirmación en la respuesta del autor.
- Opciones de despliegue: al distribuirse en `.pt` para PyTorch, el despliegue se haría mediante el propio repositorio `kim-sang-hyeob/gae-forcing`; no se ofrecen versiones GGUF ni compatibilidad declarada con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `gae-forcing-checkpoints` (GomGuG) | base Wan 2.1 1.3B + LoRA (r=64 / r=32) | no disponible | Val Velocity MSE 0,0786–0,0815 | other | Hugging Face (0 descargas) |
| Wan 2.1 1.3B | 1,3B | no disponible en esta ficha | no disponible | otras condiciones (no verificadas) | modelo base público |
| Modelos de world model tipo Genie / Dreamer | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa solo puede establecerse a nivel arquitectónico con Wan 2.1 1.3B, del que este repositorio reutiliza la base. No hay datos suficientes para comparar cuantitativamente con alternativas como Cosmos, Genie u otros world models de vídeo.

## Limitaciones y advertencias

- Licencia `other`: no queda claro si permite uso comercial. Es necesario consultar el texto completo de la licencia en la página del repositorio antes de cualquier despliegue productivo.
- Los checkpoints son pesos entrenables parciales (LoRA y adaptadores), no modelos autocontenidos: no funcionan sin el base Wan 2.1 1.3B y el código del repositorio `kim-sang-hyeob/gae-forcing`.
- Solo se valida en el dominio de Minecraft y en tareas específicas de novel view synthesis y conversión de vistas a vídeo; la generalización a otros dominios es desconocida.
- Riesgo de alucinación visual (artefactos de generación, incoherencias temporales) no cuantificado en la model card.
- No se especifican idiomas soportados ni el modelo genera texto; las limitaciones lingüísticas no aplican directamente, pero tampoco hay soporte multilingüe declarado.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (29 de diciembre de 2026); es material experimental sin validación comunitaria.
- No se documenta la composición del dataset de entrenamiento ni los sesgos derivados de él.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/GomGuG/gae-forcing-checkpoints
- Repositorio de código asociado: https://github.com/kim-sang-hyeob/gae-forcing
- Fichero de metadatos y hashes: https://huggingface.co/GomGuG/gae-forcing-checkpoints/blob/main/checkpoints.json
