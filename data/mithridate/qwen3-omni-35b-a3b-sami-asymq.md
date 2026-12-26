# MIThridate/Qwen3-Omni-35B-A3B-SAMI-AsymQ

## Resumen
Qwen3-Omni-35B-A3B-SAMI-AsymQ es una cuantización GGUF del backbone de razonamiento y visión (Thinker) del modelo Qwen/Qwen3-Omni-30B-A3B-Instruct, preparada por Valentin Spiridon (TSV Consulting SRL, Timișoara, Rumanía) mediante la metodología SAMI (Structured Architecture for Modular Inference). Se distribuye en formato llama.cpp y está pensada para ejecutarse en estaciones de trabajo de consumo con una GPU de 6 GB de VRAM y 32 GB de RAM del sistema, mediante offloading CPU-MoE (`-cmoe`).

La arquitectura es un transformer MoE de 48 capas con 128 expertos enrutados dispersos por capa (6.144 expertos en total) y una ruta activa Top-8 por token, lo que da aproximadamente 3,2B de parámetros activos por pasada sobre un backbone de 30,5B. Aunque la familia base se denomina 30B-A3B, el autor documenta un censo completo de 35,26B parámetros incluyendo el proyector visual, el codificador de audio y el módulo talker; este GGUF empaqueta únicamente el Thinker (30,5B) junto con el proyector SigLIP de visión.

El modelo incorpora además intervenciones direccionales sobre pesos en BF16 antes de la cuantización asimétrica, orientadas a reforzar razonamiento técnico y morfosintaxis rumana y a eliminar plantillas de rechazo ("uncensored"). La síntesis de audio nativa del módulo Talker no está incluida en el GGUF, por lo que las interfaces de voz requieren acoplar servidores TTS/STT externos.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (48 capas, 128 expertos dispersos por capa, Top-8 activos); incluye proyector visual SigLIP |
| Parametros totales | 30.532.646.912 (Thinker, según metadatos del Hub); familia completa documentada: 35,26B |
| Parametros activos | Aproximadamente 3,2B por pasada (Top-8 de 128 expertos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | SAMI-AsymQ: Q8_0 / Q5_K / Q3_K / Q4_K; proyector visual en BF16 |
| Idiomas soportados | Inglés y rumano (`ro`, `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp; llama-server / llama-cli); archivos: `Qwen3-Omni-35B-A3B-SAMI-AsymQ.gguf` (14,8 GB) y `mmproj-SAMI-Omni-Vision-BF16.gguf` (861 MB) |

## Arquitectura y entrenamiento
El modelo base es un transformer de mezcla de expertos con 48 capas, dimensión intermedia de los expertos $d_{\text{ff}} = 768$, 6.144 expertos dispersos y enrutamiento Top-8 por token. El autor cuantifica la huella densa residente en GPU en aproximadamente 1,54B parámetros (proyecciones de autoatención, RMSNorm y matrices de Router Gate), que ocupan unos 2,4 GB de VRAM, mientras que los expertos activados (unos 1,8B parámetros por token) se evalúan en RAM del sistema con `-cmoe`, transfiriendo entre 1,4 GB y 1,6 GB por token a precisión asimétrica Q3_K/Q4_K. No hay datos disponibles sobre el volumen de tokens de entrenamiento, la composición del dataset ni el proceso de alineación (RLHF/DPO) del modelo base.

Sobre los pesos BF16 originales (13 shards) se aplicaron intervenciones direccionales antes de la cuantización: ablación de 6.259 dimensiones de características de rechazo (aproximadamente 0,13% de las columnas de expertos, identificadas mediante proyección contrastiva de activaciones con $z > 2,0$ en las matrices $W_{\text{down}}$); puesta a cero de 10.128 dimensiones de expertos inactivas ($\sigma^2 < 10^{-5}$, 0,21%); atenuación de 1.491 vectores especulativos para suprimir alucinaciones; y escalado direccional de 32.789 dimensiones de características técnicas (0,69%), vinculadas a programación de sistemas de bajo nivel y a morfosintaxis del rumano, junto con estabilización de manifold. La etiqueta de razonamiento interna no se especifica en la información disponible más allá de las referencias a plantillas de rechazo.

## Capacidades
- Generación de texto y razonamiento mediante el backbone MoE.
- Comprensión multimodal de imagen y texto (pipeline `image-text-to-text`) mediante el proyector SigLIP de 861 MB en BF16 (pooler único, $d=2048$).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte explicado de agentes y razonamiento multi-paso: no disponible; el modelo procede de la línea Qwen3-Omni Instruct.
- Capacidades multilingües limitadas a inglés y rumano según los metadatos.
- Modo "thinking" / razonamiento extendido: no disponible en la documentación; las intervenciones mencionan plantillas de rechazo, no etiquetas de razonamiento.
- E/S de voz nativa: no incluida; el módulo Talker (3,3B parámetros más vocoder) no forma parte del GGUF y requiere TTS/STT externos.
- Comportamiento "uncensored": alineación ablacionada para reducir rechazos en tareas técnicas, con riesgo asociado de menor adherencia a políticas de seguridad.

## Casos de uso
- Razonamiento técnico local en estaciones de consumo: el modelo puede ejecutar análisis de código o consultas técnicas en una máquina con GTX 1060 6 GB y 32 GB de RAM usando `llama-server -cmoe`, con un throughput medido de 15,5-16,0 tok/s, lo que permite flujos interactivos sin depender de nube.
- Asistente de programación de sistemas en entornos con restricciones de privacidad: las intervenciones de escalado refuerzan dimensiones de experto correlacionadas con concurrencia, gestión de memoria y punteros, y el despliegue local evita exfiltrar código propietario a servicios externos.
- Procesamiento documental con imágenes en rumano: el proyector SigLIP permite pasar capturas de formularios, facturas o documentación escaneada junto a instrucciones en rumano, aprovechando el refuerzo de morfosintaxis rumana del checkpoint.
- Servidor de inferencia en pruebas y prototipado de pipelines MoE: el GGUF permite estudiar el comportamiento de enrutamiento Top-8 y el offloading CPU-MoE en hardware modesto antes de desplegar la familia Qwen3-Omni completa en servidores con más VRAM.
- Integración en aplicaciones de escritorio con LLM local (llama.cpp/Ollama): el tamaño de los archivos (14,8 GB + 861 MB) cabe en discos de portátil convencionales y permite ofrecer funciones de chat y descripción de imágenes sin servicio externo.
- Generación de contenido técnico sin rechazos automáticos: tras la ablación de dimensiones de rechazo, el modelo es adecuado para tareas de red teaming o auditoría de seguridad en las que las plantillas de negativa del modelo base resultan un obstáculo, siempre que se apliquen salvaguardas externas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento reportado por el autor es un throughput medido de 15,5-16,0 tok/s en un Intel i5-8400 con NVIDIA GTX 1060 6GB, con aproximadamente 2,4 GB de VRAM activa y 11,8 GB de RAM del host para el archivo principal, y proyector visual ejecutado en RAM del host con `--no-mmproj-offload`.

## Requisitos de hardware
- VRAM estimada: aproximadamente 2,4 GB para las capas densas del backbone; 0 GB adicionales de VRAM para el proyector visual si se ejecuta en RAM con `--no-mmproj-offload`.
- RAM del sistema: aproximadamente 11,8 GB para el GGUF principal y unos 0,86 GB para el proyector visual.
- GPU recomendadas: el autor valida una NVIDIA GeForce GTX 1060 de 6 GB; cualquier GPU con al menos 3-4 GB de VRAM debería alojar la parte densa, pero no se han publicado validaciones en modelos superiores (A100, H100, RTX 4090).
- Cabe en GPU de consumo: sí, en GPU como la GTX 1060 6GB citada por el autor, siempre que se complemente con RAM del sistema mediante `-cmoe`.
- Opciones de despliegue: `llama-server` y `llama-cli` de llama.cpp con CPU-MoE offloading (`-cmoe`) y `--no-mmproj-offload` para el proyector visual. No se indica compatibilidad con vLLM, TGI ni Ollama.
- Latencia y throughput estimados: 15,5-16,0 tok/s en un i5-8400 con GTX 1060 6GB y DDR4 de doble canal (30-35 GB/s), según el autor.

## Comparativa con modelos similares
| Modelo | Parametros totales / activos | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-Omni-35B-A3B-SAMI-AsymQ | 30,5B / ~3,2B (Thinker) | No disponible | 15,5-16,0 tok/s en GTX 1060 6GB + i5-8400 | Apache 2.0 | GGUF en Hugging Face (477 descargas, 1 like) |
| Qwen/Qwen3-Omni-30B-A3B-Instruct | ~35,26B totales de familia | No disponible | No disponible | Apache 2.0 | Checkpoint BF16 y safetensors en Hugging Face |
| Otros modelos de la misma categoría (MoE multimodal local) | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación directa con alternativas no cuantizadas del mismo tamaño no está disponible en la documentación; el propio autor indica que este GGUF cubre solo el Thinker (30,5B) y no el módulo Talker ni el codificador de audio, por lo que la comparación frente al Qwen3-Omni-30B-A3B-Instruct completo no es directa.

## Limitaciones y advertencias
- Sesgos conocidos no documentados; las intervenciones sobre pesos (ablación de dimensiones de rechazo y escalado selectivo) pueden alterar el comportamiento fuera de los dominios objetivo y reducir la adherencia a políticas de seguridad del modelo base.
- Riesgo de alucinación: el autor menciona 1.491 vectores especulativos atenuados para reducirla, pero no se han publicado evaluaciones cuantitativas de alucinación.
- Contexto: la longitud de contexto no está documentada; el despliegue en CPU con offloading MoE limita el throughput (15,5-16 tok/s) y probablemente impide ventanas de contexto muy largas en hardware modesto.
- Idiomas: solo inglés y rumano según metadatos; el castellano no figura entre los idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la intervención "uncensored" puede no cumplir las políticas de uso de algunos proveedores o marcos regulatorios.
- Modo de voz: la síntesis de audio nativa del upstream no está incluida; las interfaces de voz requieren acoplar este servidor a pipelines externos de TTS/STT.
- Madurez: 477 descargas y 1 like a fecha de LA actualización (2026-12-25); el ecosistema de pruebas es reducido y el autor no publica benchmarks de tareas.
- La cuantización asimétrica Q8_0/Q5_K/Q3_K/Q4_K y la compresión a 14,8 GB pueden introducir pérdidas de calidad respecto al checkpoint BF16 original, no cuantificadas en la documentación.

## Enlaces
- Hugging Face: https://huggingface.co/MIThridate/Qwen3-Omni-35B-A3B-SAMI-AsymQ
- Modelo base: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct
- llama.cpp: https://github.com/ggerganov/llama.cpp
- TSV Consulting SRL: https://tsvconsulting.online/
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
- arXiv 2406.11717: https://arxiv.org/abs/2406.11717
- arXiv 2303.15343: https://arxiv.org/abs/2303.15343
