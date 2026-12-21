# JordiHugging/DeepSeek-V4.1-Flash-1214-TinyERC1

## Resumen

TinyERC1 es un adaptador LoRA de 17,10 millones de parámetros entrenado sobre el modelo base DeepSeek-V4.1-Flash-1214 (552B parámetros), publicado por JordiHugging bajo licencia MIT. Su propósito es la calibración del razonamiento: enseñar al modelo cuándo debe pensar en profundidad y cuándo debe detenerse, reduciendo los bucles de autoduda que consumen miles de tokens en modelos de razonamiento modernos. El adaptador se aplica únicamente a las capas tardías (L30–37) mediante 80 matrices LoRA con rango r=32, dejando el 80% del backbone congelado.

El entrenamiento se realizó en una sola pasada Cosine de 240 pasos sobre una Mac con Apple Silicon en aproximadamente 90 minutos, usando 720 filas de supervisión estratificadas por Latin-square con 24 rollouts y 240 filas de retención del modelo base con anclaje Teacher-KL. El resultado es un adaptador que mejora la precisión en GPQA Diamond (+2,40 pp) y aumenta el trabajo completado en una hora activa en un +24,35% en el benchmark Hourglass, manteniendo aproximadamente el 99% de la velocidad nativa de tokens mediante el motor TileLang LoRA de spark-ds41f.

La relevancia actual reside en que demuestra que un ajuste extremadamente pequeño (0,0031% de los parámetros del modelo base) puede mejorar sustancialmente la eficiencia de razonamiento y la finalización de tareas agénticas sin degradar el rendimiento del modelo original, lo que abre la puerta a calibraciones de razonamiento de bajo coste computacional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer DeepSeek-V4.1-Flash-1214; capas tardías L30–37, 80 matrices, rango r=32 |
| Parámetros totales | 17.104.896 parámetros LoRA activos (17,39M incluyendo wrappers de control zeroed de mlx-stq-trainer) |
| Parámetros activos | No aplica (adaptador LoRA; el modelo base tiene 552B parámetros) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el adaptador se distribuye en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (adapter_model.safetensors, SHA-256: 799ae05da3b626ad55a54be191968a31d9652f2a49daaa9d89803d37bde334f3) |

## Arquitectura y entrenamiento

TinyERC1 es un adaptador LoRA de una sola pasada aplicado sobre las capas L30–37 del modelo base DeepSeek-V4.1-Flash-1214, con 80 matrices de rango r=32 que suman 17.104.896 parámetros activos (0,0031% de los 552B del backbone). El 80% del modelo base (capas L0–29 y L38–39) permanece completamente congelado. La librería utilizada es PEFT y el adaptador se distribuye en formato safetensors.

El entrenamiento se realizó en una única pasada Cosine de 240 pasos estratificados, con semilla 20261217, sobre una Mac con Apple Silicon en aproximadamente 90 minutos. El conjunto de datos de supervisión consistió en 720 filas estratificadas por Latin-square con 24 rollouts, más 240 filas de retención del modelo base Stock 1214 con anclaje Teacher-KL en el interior de las etiquetas think y en la cola. El objetivo es calibrar cuándo el modelo debe razonar en profundidad y cuándo debe detenerse, evitando bucles de autoduda prolongados. El adaptador se integra con el motor CUDA-graphed per-request row-masked TileLang LoRA de spark-ds41f (PR #1441), que añade menos de 0,10 GiB de RAM por rango, usa grafos CUDA completos y no añade colectivos RoCE adicionales.

## Capacidades

- Generación de texto y razonamiento calibrado: el adaptador ajusta la profundidad de razonamiento, reduciendo tokens consumidos en tareas de razonamiento sin perder precisión.
- Razonamiento científico de nivel doctorado: mejora en GPQA Diamond (+2,40 pp) sin preguntas de ciencia en el entrenamiento.
- Codificación agéntica: resolución de bugs multiarchivo en repositorios (Agentic19) con reducción del 32,8% en tokens medianos.
- Soporte de tool calling: 100% de llamadas a herramientas válidas en flujos multi-turno (DSH + Nous Hermes 16).
- Capacidades multimodales: visión de gráficos con 38/38 (100%) en el sprint Hourglass.
- Descubrimiento de repositorios: 14/14 (100%) en el sprint Hourglass.
- Razonamiento multi-paso y agentes: flujos agénticos de una hora con 130/131 tareas resueltas (99,24% de precisión).
- Modo de razonamiento con etiquetas think: anclaje Teacher-KL en el interior de las etiquetas think y en la cola.
- Multilingüe: no disponible (no se especifican idiomas soportados).

## Casos de uso

- Atención al cliente automatizada: el adaptador reduce los tokens consumidos en conversaciones multi-turno (DSH + Nous Hermes 16: -24,0% de tokens medios con 100% de aprobación), lo que abarata el coste por conversación en producción.
- Generación de código en producción: soporta tool calling con 100% de llamadas válidas y reduce un 32,8% los tokens medianos en resolución de bugs multiarchivo, integrándose en pipelines de CI/CD para corrección automática de errores.
- Agentes autónomos de larga duración: en el sprint Hourglass de 60 minutos resuelve 130/131 tareas (99,24%) frente a 106/108 del modelo base, completando 24 tareas más en la misma hora, adecuado para agentes que operan sobre repositorios y gráficos.
- Evaluación científica automatizada: mejora en GPQA Diamond (92,05% frente a 89,65%) con 100/100 en Mecánica Cuántica, útil para sistemas de tutoría o verificación de respuestas de nivel doctorado.
- Visión de gráficos en pipelines de datos: 38/38 (100%) en visión de gráficos dentro del sprint Hourglass, aplicable a extracción automática de información de figuras y diagramas.
- Descubrimiento de repositorios: 14/14 (100%) en descubrimiento de repositorios, útil para herramientas de navegación y búsqueda de código en bases de código grandes.
- Razonamiento con presupuesto de tokens ajustado: la calibración reduce tokens en tareas de razonamiento (GPQA: 3.772t frente a 3.852t) manteniendo o mejorando la precisión, adecuado para entornos con límites de coste por consulta.

## Benchmarks y rendimiento

| Benchmark | Muestreo | Stock DeepSeek-V4.1-Flash-1214 | 1214 + TinyERC1 | Resultado clave |
|---|---|---|---|---|
| Hourglass 60-Min Sprint (net-hour-v3, Pi 0.85.1) | effort=75, T=1.0 | 171,00 / 222,14 (106/108 = 98,15%, -2 pen) | 212,64 / 222,14 (130/131 = 99,24%, -1 pen) | +41,64 pts (+24,35%), +24 tareas, 38/38 (100%) visión, 14/14 (100%) descubrimiento |
| GPQA Diamond (4 × 198 = 792 emparejados) | effort=75, T=1.0 | 89,65% ± 1,83% (710/792, 3.852t) | 92,05% ± 1,71% (729/792, 3.772t) | +2,40 pp (p = 0,0043, 30W / 11L, 175 vs 162 en 4/4) |
| GPQA Physics (4 × 86 = 344) | effort=75, T=1.0 | 328/344 (95,35%, 586,5t med) | 329/344 (95,64%, 616,0t med) | 100/100 Mecánica Cuántica, 56/56 Física de Partículas, 24/24 E&M |
| GPQA Chemistry (4 × 93 = 372) | effort=75, T=1.0 | 323/372 (86,83%, 3.220t med) | 336/372 (90,32%, 3.095t med) | +3,49 pp (Química Orgánica: 249/288 = 86,46% → 261/288 = 90,62%, +4,17 pp) |
| GPQA Biology (4 × 19 = 76) | effort=75, T=1.0 | 59/76 (77,63%, 1.326,5t med) | 64/76 (84,21%, 1.716t med) | +6,58 pp (Biología Molecular: 47/60 = 78,33% → 52/60 = 86,67%, +8,33 pp) |
| Agentic19 Multi-File Repo Bugfixes (DSML) | effort=75, T=0.0 | 16/19 (8.848 media / 8.165 med tok, 1 err) | 16/19 (7.085 media / 5.489 med tok, 0 err) | -32,8% med / -19,9% media tok, 100% llamadas válidas |
| DSH + Nous Hermes 16 Multi-Turn Tool Workflows | effort=75, T=0.0 | 16/16 (1.358t media) | 16/16 (1.032t media) | 100% pass, -24,0% tokens medios, 0 errores de herramienta |
| GroundedFaith-Hard24 (Think / Direct) | T=0.0 | 24/24 (301,9t) / 21/24 (48,1t) | 24/24 (244,6t, -19,0%) / 21/24 (48,0t) | 0 alucinaciones en Think, 0,0% deriva en Direct |
| LiveCodeBench v6 Hard-20 (4 × 20 = 80) | effort=75, T=1.0 | 72/80 (90,0%; 18/20 Seed 42, 5.079t med) | 68/80 (85,0%, 18/20 pico) | Caída de -5,0 pp en LiveCodeBench v6 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador aislado; depende del modelo base DeepSeek-V4.1-Flash-1214 (552B parámetros). El adaptador añade menos de 0,10 GiB de RAM por rango con el motor TileLang LoRA.
- GPU recomendadas: no disponible en la información proporcionada; el modelo base requiere hardware de clase servidor (A100, H100) por su tamaño de 552B parámetros.
- Cabe en GPU consumer: no disponible; el modelo base de 552B parámetros no cabe en GPU consumer. El adaptador en sí ocupa 0,3 GB en disco.
- Opciones de despliegue: integración con el motor spark-ds41f (CUDA-graphed per-request row-masked TileLang LoRA engine, PR #1441). Otras opciones (vLLM, llama.cpp, Ollama, TGI) no están documentadas en la información disponible.
- Latencia y throughput: aproximadamente 99% de velocidad nativa de tokens con spark-ds41f; coste por token de ~1,2% en c8 (-1,22% / -1,26%); sin degradación probada en aceptación de borradores DSpark; 4/4 aislamiento concurrente Stock bit-exacto SHA-256 0-ULP.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (Stock) | 552B | No disponible | GPQA Diamond 89,65%; Hourglass 171,00/222,14 | No disponible | Hugging Face (deepseek-ai/DeepSeek-V4.1-Flash-1214) |
| TinyERC1 (este adaptador) | 17,10M LoRA sobre 552B | No disponible | GPQA Diamond 92,05%; Hourglass 212,64/222,14 | MIT | Hugging Face (JordiHugging/DeepSeek-V4.1-Flash-1214-TinyERC1) |
| Otros adaptadores LoRA de calibración de razonamiento | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: el benchmark GroundedFaith-Hard24 muestra 0 alucinaciones en modo Think y 0,0% de deriva en modo Direct, pero no se documentan riesgos generales de alucinación fuera de ese conjunto.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están disponibles; el adaptador hereda las limitaciones del modelo base DeepSeek-V4.1-Flash-1214.
- Restricciones de licencia: licencia MIT, permite uso comercial sin restricciones adicionales conocidas.
- Caveats para producción: el adaptador requiere el modelo base de 552B parámetros, lo que implica requisitos de hardware de clase servidor. La caída de -5,0 pp en LiveCodeBench v6 Hard-20 (72/80 → 68/80) indica una posible regresión en tareas de código de nivel difícil. El entrenamiento se realizó en una sola pasada de 240 pasos, lo que puede limitar la generalización a dominios no cubiertos por los datos de supervisión. La integración con spark-ds41f requiere la versión con PR #1441.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JordiHugging/DeepSeek-V4.1-Flash-1214-TinyERC1
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Blog post y estudio completo: https://jordisblog.com/posts/tinyerc1-1214/
- Nota del benchmark Hourglass: https://jordisblog.com/posts/hourglass-benchmark/
- Datasets y kit de reproducción (ExamReflex): https://github.com/JordiPosthumus/ExamReflex
- Harness de benchmark agéntico y multimodal (hourglass): https://github.com/JordiPosthumus/hourglass
- Motor spark-ds41f: https://github.com/christopherowen/spark-ds41f
- PR #1441 de spark-ds41f: https://github.com/christopherowen/spark-ds41f/pull/1441
