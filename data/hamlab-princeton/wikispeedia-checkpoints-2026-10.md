# hamlab-princeton/wikispeedia-checkpoints-2026-10

## Resumen

El repositorio `hamlab-princeton/wikispeedia-checkpoints-2026-10` no es un modelo único, sino un archivo público de investigación que preserva checkpoints verificados de experimentos de ajuste supervisado (SFT) y aprendizaje por refuerzo (RL) realizados sobre la familia Qwen2.5. Lo mantiene el grupo de investigación HamLab de la Universidad de Princeton y su objetivo es documentar y hacer reproducibles los resultados de estudios sobre navegación y edición en entornos Wikispeedia, un corpus de grafos de artículos de Wikipedia utilizado en tareas de razonamiento multi-paso.

Los checkpoints derivan de dos modelos base: Qwen2.5-7B-Instruct (la mayor parte del material) y Qwen2.5-3B-Instruct (algunas ejecuciones históricas de prueba). El repositorio no publica un modelo consolidado, sino exportaciones inmutables por checkpoint, con metadatos de tamaño y SHA-256 de cada fichero original. La pregunta de investigación central es si el RL incrementa el uso de edición y atajos o mejora la navegación sin editar, y cómo el entrenamiento con instrucciones neutras frente a instrucciones de "no editar" modifica ese comportamiento.

Es relevante para investigadores que necesiten reproducir experimentos de RL sobre modelos de lenguaje en tareas de navegación estructurada, así como para desarrolladores interesados en adaptar Qwen2.5 a dominios de razonamiento con herramientas. El repositorio ocupa 3944,9 GB e incluye checkpoints en formato Transformers y adaptadores PEFT, algunos comprimidos con un esquema propietario de XOR de bytes y Zstandard que requiere un script de restauración.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5) |
| Parámetros totales | 7B (mayoría de checkpoints) y 3B (smoke runs históricos) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada de Qwen2.5: 32 768 tokens para 7B y 3B, según la familia base) |
| Tipos de cuantización | no se aplica cuantización durante el archivado; los checkpoints se preservan en su precisión original (fp32 en el protocolo RL corregido) |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 para checkpoints derivados de 7B; Qwen Research License para los smoke checkpoints `qwen25-3b`; licencia compuesta `checkpoint-specific-qwen-licenses` |
| Formato de pesos | safetensors (Transformers) y adaptadores PEFT; algunos entries en `hf-byte-xor-zstd-v1` que requieren restauración con `restore.py` |

## Arquitectura y entrenamiento

Los checkpoints se construyen sobre la arquitectura transformer decoder-only de Qwen2.5, con atención causal estándar y sin modificaciones estructurales documentadas. El entrenamiento combina dos fases: SFT sobre datos originales de Wikispeedia con razonamiento en cadena (CoT) activado y desactivado, filtrado por éxito en objetivo y camino más corto, y una fase posterior de RL con recompensas de llegada y de camino más corto. El protocolo RL corregido se identifica como `no-interface-rl-fp32-20261010` y se ejecuta en fp32.

Las familias experimentales incluyen `no-interface-training-prompts-20261013/do-not-edit` (entrenamiento con instrucciones de no editar pero con herramientas de edición disponibles), `no-interface-reasoning-20261009` (SFT con CoT on/off y filtrado por éxito), `no-interface-navigation-only-20261010` (brazos de SFT sin demostraciones de edición) y `no-interface-rl-fp32-20261010` (RL corregido). El archivado no mezcla brazos experimentales ni convierte pesos: preserva los bytes originales y verifica cada SHA-256 tras la restauración. Los adaptadores PEFT históricos conservan su configuración original, incluida una ruta local al modelo base, por lo que deben cargarse explícitamente sobre `Qwen/Qwen2.5-7B-Instruct`.

## Capacidades

- Generación de texto y razonamiento multi-paso en tareas de navegación sobre grafos de artículos (Wikispeedia).
- Razonamiento en cadena (CoT) con modos activado y desactivado según el checkpoint.
- Uso de herramientas de edición y navegación en entornos simulados, con brazos entrenados específicamente para no editar.
- Aprendizaje por refuerzo con recompensas de llegada y de camino más corto, orientado a optimizar rutas de navegación.
- Adaptación mediante SFT y PEFT sobre modelos Qwen2.5, con posibilidad de cargar adaptadores sobre el base 7B.
- Capacidades multilingües: no disponibles en la información proporcionada (heredadas del modelo base Qwen2.5, que soporta múltiples idiomas, pero no documentadas en este repositorio).
- No se documentan capacidades de visión, audio ni tool calling genérico más allá de las herramientas específicas del entorno Wikispeedia.

## Casos de uso

- Reproducción de experimentos de RL sobre navegación: el repositorio permite descargar checkpoints verificados por SHA-256 y restaurarlos con `restore.py`, lo que facilita replicar los resultados de las familias `no-interface-rl-fp32-20261010` y comparar brazos con y sin edición.
- Investigación sobre uso de atajos y edición: los checkpoints `do-not-edit` permiten estudiar si el RL induce comportamientos de edición no deseados frente a instrucciones explícitas de no editar, un caso concreto de alineación en agentes.
- Estudio de razonamiento en cadena en tareas estructuradas: los brazos con CoT on/off de `no-interface-reasoning-20261009` sirven para analizar el impacto del razonamiento explícito en la tasa de éxito de rutas.
- Evaluación de protocolos de recompensa: la separación entre recompensa de llegada y de camino más corto permite comparar qué señal optimiza mejor la navegación eficiente en grafos.
- Base para adaptaciones PEFT: los adaptadores históricos pueden cargarse sobre Qwen2.5-7B-Instruct para experimentar con fine-tuning adicional en dominios de grafos de conocimiento.
- Docencia y formación en RLHF/RL: el archivo incluye rollouts, razonamiento guardado y un dataset de evidencia (`od2961/wikispeedia-evidence-2026-10`) que enlaza checkpoints con evaluaciones, útil para cursos prácticos de RL sobre LLMs.
- Auditoría de reproducibilidad: el catálogo con `available`, `revision` y checksums permite verificar la integridad de cada exportación antes de usarla en producción o investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que "la disponibilidad del modelo no es evidencia de rendimiento mejorado" y remite a un informe de experimentos con fecha (posiblemente restringido) para las evaluaciones y matices de protocolo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica; para un modelo de 7B en fp16 se requieren aproximadamente 14-16 GB, y en fp32 (protocolo RL corregido) alrededor de 28 GB. Para el 3B, aproximadamente 6-8 GB en fp16.
- GPU recomendadas: A100 o H100 para los checkpoints en fp32 y para entrenamiento/restauración de archivos comprimidos; RTX 4090 (24 GB) puede alojar el 7B en fp16 pero no en fp32.
- Cabe en GPU consumer: el 3B en fp16 sí cabe en RTX 3060/4060 (12 GB) o superiores; el 7B en fp16 cabe en RTX 4090 y en GPUs con 16 GB o más.
- Opciones de despliegue: Transformers con `AutoModelForCausalLM.from_pretrained` apuntando al subfolder y revisión del catálogo; PEFT para adaptadores; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y el formato comprimido `hf-byte-xor-zstd-v1` requiere restauración previa con `restore.py`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wikispeedia-checkpoints-2026-10 (este) | 7B / 3B | no disponible (heredado Qwen2.5) | Checkpoints SFT/RL sobre Qwen2.5 | Apache-2.0 / Qwen Research License | Hugging Face, 3944,9 GB, 0 descargas |
| Qwen/Qwen2.5-7B-Instruct | 7B | 32 768 tokens | Modelo base instruct | Apache-2.0 | Hugging Face, ampliamente disponible |
| Qwen/Qwen2.5-3B-Instruct | 3B | 32 768 tokens | Modelo base instruct | Qwen Research License | Hugging Face, ampliamente disponible |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con otros archivos de checkpoints de investigación no está disponible en la información proporcionada. Frente a los modelos base, este repositorio no ofrece un modelo listo para producción, sino exportaciones experimentales con protocolos específicos de Wikispeedia.

## Limitaciones y advertencias

- No es un modelo consolidado: cada checkpoint corresponde a un brazo experimental y un paso de entrenamiento concretos; no debe tratarse como un modelo único listo para uso general.
- La model card advierte que la disponibilidad de un checkpoint no implica mejora de rendimiento; las evaluaciones están en un informe externo que puede requerir acceso del propietario.
- El repositorio pesa 3944,9 GB, lo que dificulta su descarga completa; conviene seleccionar entradas concretas del catálogo.
- Los checkpoints comprimidos con `hf-byte-xor-zstd-v1` requieren ejecutar `restore.py` y verificar SHA-256 antes de cargarlos; no son directamente cargables por Transformers.
- Los adaptadores PEFT históricos conservan una ruta local al modelo base, por lo que hay que cargar explícitamente `Qwen/Qwen2.5-7B-Instruct` antes del adaptador.
- Licencia compuesta: los checkpoints 7B usan Apache-2.0, pero los smoke checkpoints `qwen25-3b` usan la Qwen Research License, con posibles restricciones para uso comercial. Es necesario revisar `LICENSE` y `NOTICE` por checkpoint.
- Idiomas soportados no documentados en este repositorio; las capacidades multilingües dependen del modelo base y no se han evaluado aquí.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; al ser checkpoints de investigación sin despliegue en producción, no hay análisis de sesgo publicados.
- No se incluyen datasets de entrenamiento, conversaciones en bruto, credenciales ni estado de reanudación de optimizador/RNG, lo que limita la reproducción completa del entrenamiento.
- El informe de experimentos puede requerir acceso del propietario, lo que restringe la verificación independiente de los resultados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hamlab-princeton/wikispeedia-checkpoints-2026-10
- Dataset de evidencia companion: https://huggingface.co/datasets/od2961/wikispeedia-evidence-2026-10
- Informe de experimentos con fecha: https://wikispeedia-evidence-oct6.ldaliberti.chatgpt.site/
- Modelo base Qwen2.5-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Modelo base Qwen2.5-3B-Instruct: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia Qwen Research License (3B): https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
