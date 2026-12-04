# goldhub/Qwen3.6-40B-Fable-Fusion-6-Core-Deckard-Eleanor-Heretic-Uncensored-W4A16-AutoRound

## Resumen

Esta ficha describe una cuantización de 4 bits del modelo Qwen3.6-40B-Fable-Fusion-6-Core-Deckard-Eleanor-Heretic-Uncensored, un fine-tune comunitario publicado por DavidAU sobre una base de la familia Qwen 3.6. La versión aquí documentada la firma el usuario goldhub (Ruach Studio, Viktor Zhuromskyy) y aplica AutoRound en esquema W4A16 con grupo de 64, reduciendo el peso de aproximadamente 80 GB en BF16 a unos 38 GB. El objetivo es hacer viable el despliegue de un modelo de razonamiento y generación creativa de gran tamaño en hardware de consumo o en configuraciones multi-GPU modestas, manteniendo las capas críticas en BF16.

El interés técnico principal reside en su arquitectura híbrida: combina 72 capas de atención lineal basadas en Gated DeltaNet con componentes de tipo Mamba SSM y 24 capas de atención completa, siguiendo un patrón 3:1. Además incorpora una cabeza de predicción multi-token (MTP) que permite decodificación especulativa, y conserva la torre de visión sin cuantizar. La model card reporta que la cuantización se realizó con AutoRound 0.15.0 en una única RTX 3090 en unas cuatro horas.

Es relevante ahora porque demuestra que las técnicas de cuantización weight-only de última generación permiten servir modelos de 40B con contexto de 32K en dos GPUs de 24 GB, algo impensable con pesos completos. No obstante, conviene subrayar que se trata de un modelo derivado, sin benchmarks estándar publicados, con un nombre que declara explícitamente su carácter "uncensored" y "heretic", lo que condiciona su evaluación y su uso responsable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 72 capas de atención lineal (Gated DeltaNet + Mamba SSM) y 24 capas de atención completa, patrón 3:1; cabeza MTP; torre visual |
| Parametros totales | 15.366.271.472 según safetensors del repo; la model card y el nombre comercial hablan de "40B" (no disponible la discrepancia exacta) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | 32.768 tokens en la configuración de ejemplo de vLLM (`--max-model-len 32768`); no disponible el máximo nativo del modelo base |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), grupo 64, simétrico, formato `auto_round:auto_gptq`; capas `lm_head`, `embed_tokens`, torre visual y proyecciones `linear_attn` conservadas en BF16 |
| Idiomas soportados | en, zh, ru, uk, el, he |
| Licencia | apache-2.0 (heredada del modelo base según la model card) |
| Formato de pesos | safetensors (AutoRound / GPTQ), librería `auto-round` |

## Arquitectura y entrenamiento

La arquitectura es un transformer híbrido que alterna atención lineal y atención completa en proporción 3:1. Las 72 capas lineales emplean Gated DeltaNet con componentes de espacio de estados tipo Mamba, mientras que las 24 capas restantes usan atención completa con rotación parcial (`partial_rotary_factor=0.25`, `head_dim=256`). Esta combinación busca reducir el coste computacional del contexto largo manteniendo capacidad de recuperación exacta en las capas de atención completa. El modelo incluye además una cabeza de predicción multi-token (MTP) que actúa como mecanismo de decodificación especulativa.

Sobre el entrenamiento del modelo base no hay información en la documentación proporcionada: no se detalla el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO. Lo que sí está documentado es el proceso de cuantización: AutoRound 0.15.0 con receta `auto-round-best`, 1000 iteraciones, 5329 muestras de calibración seleccionadas de 37087 candidatas, longitud de secuencia 2048 y batch size 1. Este último parámetro es obligatorio por una incompatibilidad de dimensiones de batch en las capas de atención completa derivada del embedding rotatorio parcial. La cabeza MTP se cuantiza mediante WOQ[RTN]. El fine-tune base, denominado "Chimera" por DavidAU, fusiona seis componentes ("6-Core") y aplica técnicas de "abliteration" o "heretic" para eliminar los rechazos del modelo original.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 32K tokens.
- Razonamiento explícito con modo "thinking" (etiquetas think), según los tags del repositorio.
- Razonamiento matemático: la model card reporta resolución correcta de un acertijo lógico y de un problema de encuentro de trenes.
- Generación de código: se documenta la producción de Python "listo para producción" con optimización con `bitarray`, type hints, docstrings, manejo de errores y CLI de benchmarking.
- Escritura creativa de formato largo: se verificó coherencia en ruso más allá de 8000 tokens generados.
- Capacidades de visión gracias a la torre visual conservada en BF16 (no disponible detalle de resolución o tareas soportadas).
- Decodificación especulativa mediante la cabeza MTP, con tasas de aceptación variables entre el 13 % y el 100 %.
- Multilingüismo limitado a inglés, chino, ruso, ucraniano, griego y hebreo.
- No se documenta soporte de tool calling, function calling ni comportamiento agéntico multi-paso.
- Modelo declarado como "uncensored": no aplica rechazos por contenido en la mayoría de casos.

## Casos de uso

- Asistencia técnica de código en producción: el modelo genera funciones completas con tipado, docstrings y manejo de errores, y su ventana de 32K permite incluir varios ficheros de contexto en una sola llamada. Adecuado para revisión de parches y generación de tests.
- Razonamiento matemático y lógico paso a paso: útil en entornos educativos o de análisis donde se requiere una cadena de razonamiento explícita y verificable, aprovechando el modo thinking.
- Escritura creativa y narrativa larga: la model card confirma coherencia en 8K tokens en ruso; encaja en generación de relatos, guiones o documentación narrativa multilingüe.
- Traducción y procesamiento de textos en ruso, ucraniano, griego y hebreo: el soporte declarado de estos idiomas lo hace apto para pipelines de localización en esos mercados, aunque sin benchmarks que lo respalden.
- Investigación sobre cuantización y arquitecturas híbridas: sirve como caso de estudio reproducible de AutoRound W4A16 sobre un modelo con atención lineal y MTP, con receta y tiempos documentados.
- Despliegue en laboratorios con hardware limitado: al caber en 2×24 GB o 3×RTX 3090/4090, permite experimentar con un modelo de 40B en estaciones de trabajo sin clústeres dedicados.
- Análisis de documentos con imágenes: la torre visual en BF16 permite tareas de descripción o extracción de información de capturas y diagramas, aunque el soporte real no está documentado.
- Generación de contenido sin restricciones de moderación en entornos controlados de investigación, asumiendo los riesgos de sesgo y toxicidad descritos más abajo.

## Benchmarks y rendimiento

La model card solo publica un benchmark propio de velocidad en una RTX 3090 con vLLM en TP=2, temperatura 0,6. No hay resultados de MMLU, HumanEval, GSM8K ni pruebas estándar.

| Prueba | Tokens de salida | tok/s | Finalización |
|---|---:|---:|---|
| Línea base de velocidad | 800 | 37,45 | stop |
| Razonamiento + matemáticas | 2900 | 36,78 | stop |
| Generación de código | 3241 | 37,62 | stop |
| Escritura creativa (ruso) | 8192 | 35,27 | length |

Como referencia, la propia model card indica que un modelo base de 27B (Qwopus INT4) alcanza 42–59 tok/s en el mismo arnés, por lo que este 40B cuantizado es más lento pero genera cadenas de razonamiento más largas. Con MTP=3 en vLLM se observa un rendimiento efectivo de 25–45 tok/s según la aceptación especulativa.

## Requisitos de hardware

- Peso en disco y VRAM de pesos: aproximadamente 38 GB en W4A16 (frente a unos 80 GB en BF16).
- Configuración recomendada: 2 GPUs de 24 GB (por ejemplo 2×RTX 3090 o 2×RTX 4090) con tensor parallel 2; también funciona en 3×RTX 3090/4090.
- No cabe en una única GPU de consumo de 24 GB con contexto largo; sí podría caber en una RTX 4090 con contexto muy reducido y offload parcial, no verificado en la documentación.
- GPUs de datacenter: A100 40 GB o H100 en una sola tarjeta permitirían TP=1 con contexto amplio.
- Opciones de despliegue: vLLM (recomendado, TP=2, `--max-model-len 32768`, `--gpu-memory-utilization 0.90`, `--trust-remote-code`), SGLang con TP=1 y PP=3 (MTP no funciona en este modo), y presumiblemente llama.cpp u Ollama solo si se generan GGUF de terceros, que el autor no soporta.
- Throughput medido: 35–38 tok/s en generación pura con TP=2 en RTX 3090; 25–45 tok/s efectivos con decodificación especulativa MTP.
- La cuantización requirió una sola RTX 3090 y 4 h 10 min, lo que indica que el proceso es reproducible en hardware de consumo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este modelo (Qwen3.6-40B Chimera W4A16) | 15,4B en safetensors; "40B" nominal | 32K | apache-2.0 | Hugging Face, 417 descargas, 4 likes | Cuantización AutoRound de un fine-tune comunitario sin benchmarks estándar |
| Modelo base DavidAU/Qwen3.6-40B-...-Heretic-Uncensored | "40B" nominal, ~80 GB BF16 | no disponible | apache-2.0 | Hugging Face | Sin cuantizar; requiere mucha más VRAM |
| Qwopus 27B INT4 (referencia citada en la model card) | 27B | no disponible | no disponible | no disponible | 42–59 tok/s en el mismo arnés; cadena de razonamiento más corta |
| Qwen3.6 base (familia) | no disponible | no disponible | no disponible | Hugging Face | Modelo original sobre el que se construye el fine-tune; sin datos concretos en la información disponible |

No se dispone de datos suficientes para comparar rendimiento en benchmarks con alternativas de la misma categoría.

## Limitaciones y advertencias

- No hay benchmarks estándar publicados; las únicas métricas son de velocidad y una valoración cualitativa del autor. La evaluación objetiva de calidad queda pendiente.
- Discrepancia entre el nombre comercial ("40B") y el recuento real de safetensors (15,37B parámetros); conviene verificar la arquitectura antes de dimensionar el despliegue.
- Modelo "uncensored" y "heretic": no aplica rechazos, lo que implica riesgo elevado de generar contenido tóxico, sesgado o ilegal. No apto para aplicaciones orientadas al público sin una capa de moderación externa.
- Riesgo de alucinación inherente a los modelos de lenguaje; el modo thinking puede producir cadenas de razonamiento plausibles pero incorrectas.
- Soporte multilingüe limitado a seis idiomas; el castellano no figura entre ellos, por lo que su rendimiento en español no está garantizado.
- La licencia apache-2.0 se declara heredada, pero al tratarse de un fine-tune comunitario sobre una base de terceros conviene verificar la cadena de licencias antes de uso comercial.
- El autor no ofrece soporte para copias, re-subidas, fusiones ni re-cuantizaciones de estos pesos; solo los ficheros con SHA-256 verificado en `SHA256SUMS` son auténticos.
- MTP no funciona en SGLang con pipeline parallel (PP=3); requiere vLLM con TP=2 o SGLang con TP=2.
- La cuantización exige batch size 1 por incompatibilidad de dimensiones en las capas de atención completa; esto puede limitar recetas de cuantización alternativas.
- El modelo base es un fine-tune de la comunidad sin paper ni evaluación independiente, lo que reduce la trazabilidad de sus datos de entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/goldhub/Qwen3.6-40B-Fable-Fusion-6-Core-Deckard-Eleanor-Heretic-Uncensored-W4A16-AutoRound
- Modelo base: https://huggingface.co/DavidAU/Qwen3.6-40B-Fable-Fusion-6-Core-Deckard-Eleanor-Heretic-Uncensored
- Plantillas de chat corregidas: https://huggingface.co/froggeric/Qwen-Fixed-Chat-Templates/discussions/66
- Ruach Studio: https://github.com/igrbible/Ruach_Studio
- Awesome YUE2: https://github.com/igrbible/Awesome-YUE2
- Fichero de sumas SHA-256: `SHA256SUMS` en el propio repositorio de Hugging Face
