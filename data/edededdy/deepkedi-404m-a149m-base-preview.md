# edededdy/DeepKedi-404M-A149M-Base-Preview

## Resumen

DeepKedi-404M-A149M-Base-Preview es un checkpoint temprano de preentrenamiento (etapa 1, paso 7.000) de un modelo de lenguaje de arquitectura Mixture-of-Experts con Multi-head Latent Attention (MLA) al estilo de DeepSeek-V3, entrenado desde cero por el autor edededdy dentro del marco de investigación abierto DeepKedi. Cuenta con 375,68 M de parámetros totales y 149,19 M activos por token (39,7 %), con un vocabulario de 32.768 tokens y una ventana de contexto nativa de 2.048 tokens ampliable mediante YaRN.

El modelo se ha entrenado únicamente con 3,67 B de tokens de un currículo planificado de 25 B (etapa 1 de 21 B más 4 B de annealing en etapa 2), todavía con la tasa de aprendizaje máxima constante de WSD y sin cooldown ni SFT ni RL. Pese a ello, supera en todos los benchmarks oficiales a su predecesor DeepKedi-216M-A98M-base ya completamente annealed. Es relevante como pieza de investigación reproducible sobre escalado de MoE con MLA, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con Multi-head Latent Attention (MLA) y DeepSeekMoE; 2 capas densas SwiGLU iniciales (L00-L01) y 16 capas MoE (L02-L17) |
| Parametros totales | 375,68 M (375.681.312 según metadatos del Hub) |
| Parametros activos | 149,19 M por token (39,7 %); 124,02 M excluyendo la tabla de embeddings atada |
| Longitud de contexto | 2.048 tokens nativos; soporte de extensión YaRN |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo usa 18 capas con `d_model = 768`. Las dos primeras capas son FFN densas SwiGLU (`intermediate_size = 2.304`) y las 16 restantes son capas DeepSeekMoE con 10 expertos enrutados SwiGLU de 768 unidades cada uno, top-2, mas 1 experto compartido siempre activo, con gating sigmoide. La atención es MLA con 12 cabezas, rango latente KV de 192, dimensión desacoplada de RoPE de 32, `head_dim = 64`, QK-Norm y RoPE con `theta = 100.000`. La caché KV almacena solo 224 elementos por capa (8.064 bytes por token en bf16, 15,75 MB a 2.048 tokens). Los embeddings de entrada y la cabeza de salida están atados (32.768 × 768) y se aplica logit softcap de 30,0.

El equilibrio de carga usa bias balancing sin pérdida auxiliar (`bias_update_speed = 0,001`), z-loss simétrico de router (`0,001`) y un ligero load balance sigmoide (`1e-4`), con los routers estrictamente en AdamW. En una auditoría de validación de 262.144 tokens sobre las 16 capas MoE se registraron 0 de 160 expertos muertos, una carga mediana del experto más ocupado de 1,377× y un peor caso de 1,758×. El entrenamiento se realizó en una única GPU NVIDIA Ada de 48 GB durante 16,5 h con un presupuesto de 20 dólares en RunPod, sobre el primer 3,67 B de tokens de un currículo abierto de 25 B (48 % General+Wiki, 20 % Science, 16 % Code, 16 % Math). El dispatch de expertos usa `torch.bmm` con padding de capacidad en entrenamiento y dispatch exacto sin descarte en inferencia.

## Capacidades

- Generacion de texto autoregresiva en ingles.
- Razonamiento basico y respuesta a preguntas de conocimiento general (SciQ, ARC-Easy).
- Generacion de codigo Python ejecutable (9/9 Pass@1 en la evaluacion citada).
- Aritmetica mental basica y matematicas elementales (dataset FineMath en el currículo).
- Tokenizer unificado con soporte para system prompts, etiquetas think y etiquetas de tool call/tool response, pensado para SFT y RL posteriores.
- No soporta tool calling ni comportamiento de agente en este checkpoint: es un modelo base sin SFT.
- No tiene modo thinking activado ni capacidades de vision o audio.
- Multilingue: no, solo ingles.

## Casos de uso

- Investigacion de escalado de MoE: comparar curvas de perdida y benchmarks frente a presets densos (deepkedi-300m-dense), GQA o looped del mismo marco para validar leyes de escalado de computo.
- Estudios de atencion latente (MLA): medir ahorro de memoria de cache KV (8.064 bytes/token) frente a atencion estandar en experimentos controlados.
- Auditoria de enrutamiento de expertos: reproducir el analisis de balanceo de carga y deteccion de expertos muertos sobre checkpoints intermedios.
- Generacion y autocompletado de codigo Python en entornos de investigacion, aprovechando su Pass@1 en tareas ejecutables simples.
- Punto de partida para fine-tuning (SFT/GRPO) con el tokenizer unificado de etiquetas de razonamiento y tool call.
- Pruebas de extension de contexto con YaRN sobre tareas de recuperacion en ventanas mayores de 2.048 tokens.
- Educacion e investigacion academica sobre arquitecturas hibridas MoE+MLA en modelos pequenos.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| SciQ | 70,2 % (77,2 % acc. bruta) | Supera a DeepKedi-216M-A98M-base |
| ARC-Easy | 46,9 % (52,6 % acc. bruta) | Supera a DeepKedi-216M-A98M-base |
| HellaSwag | 33,2 % | Supera a DeepKedi-216M-A98M-base |
| Python Code Pass@1 | 9/9 (100 %) | Tareas ejecutables simples |
| Expertos MoE muertos | 0/160 | Auditoria de 262.144 tokens |

No se han publicado resultados de benchmarks frente a modelos de terceros en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5 GB en bf16 (tamano del repo) mas cache KV de 15,75 MB a 2.048 tokens; en cuantizacion de 8 bits o 4 bits seria inferior, aunque el autor no publica cuantizaciones.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM es suficiente en bf16; el entrenamiento se hizo en una NVIDIA Ada de 48 GB.
- Cabe en GPUs de consumo: si, incluidas RTX 3060, RTX 4060, RTX 4070 y superiores.
- Opciones de despliegue: no se especifican en la model card; al usar safetensors y arquitectura transformer estandar, es compatible con frameworks de inferencia habituales, aunque no hay confirmacion del autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros totales | Activos | Contexto | Licencia | Estado |
|---|---|---|---|---|---|---|
| DeepKedi-404M-A149M-Base-Preview | MLA + MoE (2 densas + 16 MoE) | 375,7 M | 149,2 M | 2.048 | Apache-2.0 | Preview, 3,67 B tokens |
| DeepKedi-216M-A98M-base | MLA + MoE | 215,6 M | 97,6 M | no disponible | Apache-2.0 | Annealed, 7,3 B tokens |
| deepkedi-300m-dense | GQA Dense | 282 M | 282 M | no disponible | Apache-2.0 | Preset del marco |
| deepkedi-1b-a215m-mla-moe | MLA + MoE | 976 M | 212 M | no disponible | Apache-2.0 | Preset del marco |

Todos pertenecen al mismo marco DeepKedi; no se dispone de comparativas con modelos externos en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint de preentrenamiento temprano: no sigue instrucciones de chat ni tiene SFT ni RL.
- Alucinacion: con solo 3,67 B de tokens a tasa de aprendizaje maxima, inventa fechas, trivia y calculos mentales con seguridad.
- Sesgos conocidos: no documentados por el autor; al entrenarse solo en ingles y con datos web, cabe esperar sesgos propios de esos corpus.
- Idioma: solo ingles; no hay soporte multilingue.
- Contexto limitado a 2.048 tokens nativos (ampliable con YaRN, sin evaluacion publicada).
- Licencia Apache-2.0: permite uso comercial, pero el autor advierte explicitamente de no usarlo para nada importante.
- No disponible informacion sobre cuantizaciones oficiales, latencia o soporte de despliegue verificado.

## Enlaces

- Hugging Face: https://huggingface.co/edededdy/DeepKedi-404M-A149M-Base-Preview
- Repositorio del marco DeepKedi: https://github.com/EdmundMartin/DeepKedi
- Modelo predecesor: https://huggingface.co/edededdy/DeepKedi-216M-A98M-base
