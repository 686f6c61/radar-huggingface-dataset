# Adam-ousse/minigpt-research

## Resumen

`minigpt-research` es una colección de 71 checkpoints publicados por el usuario Adam-ousse que documenta una serie de experimentos de investigación con modelos de lenguaje pequeños implementados en PyTorch. No es un modelo único, sino un banco de pruebas reproducible para comparar decisiones de diseño de arquitectura y de entrenamiento: desde un baseline GPT moderno hasta variantes con hyper-connections, routing MoE top-2 sobre 8 expertos, bloques compartidos aplicados varias veces, un H-Net a nivel de byte con fronteras de chunk aprendidas, y fases de post-entrenamiento (SFT, DPO y GRPO) sobre suma de tres dígitos.

El objetivo declarado es metodológico: cada checkpoint varía un único factor de diseño o de presupuesto de entrenamiento respecto a un baseline, de modo que las comparaciones sean controladas. Las ejecuciones principales sobre FineWeb usan 300 millones de tokens y una sola semilla por configuración, lo que da comparativas direccionales más que conclusiones estadísticamente robustas.

Su relevancia actual es la de material didáctico y de ablación para quienes quieren construir o auditar entrenamientos propios con bucles completos (preentrenamiento, SFT, DPO, GRPO) y con checkpoints versionados con checksums SHA-256 y ficheros `architecture.json` por carpeta. El repositorio ocupa 17,3 GB y no incluye una licencia declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo GPT (RoPE, RMSNorm, SwiGLU); variantes MoE top-2 sobre 8 expertos, hyper-connections (HC y MHC), bloques compartidos L4x2, H-Net a nivel de byte y bigram LM; checkpoints de post-entrenamiento con SFT, DPO y GRPO |
| Parametros totales | No disponible de forma agregada; el tamaño real depende del checkpoint (el ejemplo de carga imprime `sum(p.numel())`) |
| Parametros activos | No disponible (la variante MoE usa routing top-2 sobre 8 expertos, sin número de parámetros activos publicado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se publican pesos en `safetensors` de precisión nativa) |
| Idiomas soportados | Ingles |
| Licencia | No disponible (la model card no declara licencia) |
| Formato de pesos | `safetensors` (`model.safetensors` por checkpoint) más `architecture.json`, `manifest.json` con tamaños y SHA-256, y vocabulario `itos` para modelos a nivel de carácter |

## Arquitectura y entrenamiento

El baseline es un GPT de 8 bloques con atención de RoPE, normalización RMSNorm y FFN con activación SwiGLU, entrenado sobre FineWeb con 300 millones de tokens y una semilla por configuración. Sobre ese baseline se ramifican las ablaciones: hyper-connections (`fineweb-hc-s0`) y manifold-constrained hyper-connections (`fineweb-mhc-s0`) para modificar el flujo residual; `fineweb-moe-s0` con routing top-2 sobre ocho expertos; `fineweb-L4x2-s0` con cuatro bloques compartidos aplicados dos veces, lo que reduce profundidad efectiva manteniendo repetición de parámetros; `fineweb-hnet-s0`, un H-Net a nivel de byte con chunk boundaries aprendidas; y `fineweb-swiglu-s0` como referencia.

Los experimentos iniciales son de menor escala: bigram y GPT a nivel de carácter sobre Tiny Shakespeare. La parte de post-entrenamiento incluye checkpoints `post-*` con fine-tuning supervisado, DPO y GRPO sobre suma de tres dígitos, y checkpoints `hack-*` donde se ejecuta GRPO con funciones de recompensa exactas y deliberadamente defectuosas. No se documenta en la información disponible el número de parámetros de cada configuración, la composición detallada del dataset de post-entrenamiento ni si se aplicó RLHF adicional.

## Capacidades

- Generación de texto autoregresiva en inglés, con tokenizador GPT-2 (tiktoken) en los runes de FineWeb y tokenización a nivel de carácter en los modelos de vocabulario `itos`.
- Razonamiento aritmético restringido: suma de tres dígitos en los checkpoints de SFT, DPO y GRPO.
- Capacidad de comparación metodológica: los checkpoints `hack-*` ilustran de forma intencionada cómo una recompensa alta puede coexistir con respuestas incorrectas o mal formateadas.
- Variantes de arquitectura: bloques compartidos, hyper-connections, MoE top-2 y H-Net a nivel de byte consumiendo UTF-8 crudo.
- No se documenta soporte de tool calling, agentes, capacidades multimodales (visión o audio) ni modos de razonamiento explícitos.

## Casos de uso

- Reproducción de ablaciones de arquitectura: cargar `fineweb-swiglu-s0`, `fineweb-hc-s0` y `fineweb-mhc-s0` con el mismo presupuesto de 300M de tokens para medir el efecto aislado de las hyper-connections en la pérdida de validación.
- Estudio de routing MoE a escala pequeña: usar `fineweb-moe-s0` (top-2 sobre 8 expertos) para analizar balanceo de expertos, saturación de rutas y coste de cómputo frente a un denso equivalente.
- Auditoría de recompensas en RL: emplear los checkpoints `hack-*` para depurar funciones de recompensa en pipelines de GRPO detectando atajos que maximizan la métrica sin resolver la tarea.
- Enseñanza de post-entrenamiento: recorrer la secuencia de checkpoints `post-*` (SFT → DPO → GRPO) sobre suma de tres dígitos para ilustrar cómo cambia la tasa de acierto y el formato de respuesta en cada etapa.
- Benchmarking de tokenizadores y representación: comparar los modelos de carácter sobre Tiny Shakespeare con los modelos de subpalabras GPT-2 para evaluar el impacto del vocabulario en tareas de predicción de carácter.
- Validación de pipelines de carga estricta: usar `manifest.json` (tamaños en bytes y SHA-256) y `architecture.json` para verificar integridad de pesos y reconstrucción exacta del estado del modelo en `strict=True`.
- Investigación sobre segmentación aprendida: usar `fineweb-hnet-s0` para estudiar chunk boundaries aprendidas a nivel de byte como alternativa a la tokenización fija.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta por checkpoint; el repositorio completo ocupa 17,3 GB, por lo que checkpoints individuales de la serie FineWeb (8 bloques) son del orden de decenas o cientos de MB y caben en GPU consumer, mientras que el total del conjunto no está pensado para cargarse de una vez.
- GPU recomendadas: no disponibles; por la escala de los experimentos, cualquier GPU consumer con soporte PyTorch (por ejemplo, RTX 3060 o superiores) es suficiente para inferencia de un checkpoint individual.
- Cabe en GPU consumer: sí, para los checkpoints individuales de la serie de investigación; no hay datos publicados de VRAM por checkpoint.
- Opciones de despliegue: carga directa con PyTorch y `safetensors` mediante el código del repositorio `Adam-Gassem/minigpt-research` (clases `GPT`, `BigramLM` y `HNet`); no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `minigpt-research` (Adam-ousse) | No disponible por checkpoint | No disponible | Suite de ablaciones GPT/MoE/H-Net y post-entrenamiento SFT/DPO/GRPO | No disponible | Hugging Face + GitHub + web de experimentos |
| `nanoGPT` (Karpathy) | Configurable (10,6M–124M en los ejemplos públicos) | 1024 (configuración por defecto de GPT-2) | Baseline GPT reproducible para investigación | MIT | GitHub |
| `modded-nanogpt` (Keller Jordan) | ~124M en las ejecuciones de referencia | 1024 | Optimización de velocidad de entrenamiento de GPT-2 | MIT | GitHub |

La comparativa es cualitativa: no hay métricas de rendimiento publicadas para `minigpt-research` que permitan contrastarlo numéricamente con `nanoGPT` o `modded-nanogpt`. La diferencia principal es que `minigpt-research` incluye explícitamente variantes de arquitectura (MoE, hyper-connections, H-Net) y fases de RL con recompensas defectuosas, mientras que las alternativas se centran en un único baseline o en la eficiencia del entrenamiento.

## Limitaciones y advertencias

- No hay licencia declarada: el uso comercial queda en un limbo legal y requiere contactar con el autor antes de cualquier despliegue.
- Los modelos generan texto incorrecto u ofensivo; son modelos de investigación, sin filtros de seguridad ni alineación de producción.
- Los checkpoints `hack-*` están diseñados para producir respuestas mal formateadas o erróneas con recompensa alta; no deben usarse como modelos de referencia.
- Las ejecuciones principales sobre FineWeb usan una única semilla y 300M de tokens: las diferencias entre variantes pueden estar dentro del ruido y no son extrapolables a mayor escala.
- El alcance lingüístico es exclusivamente inglés; los modelos de carácter y el H-Net trabajan sobre bytes UTF-8 sin garantía de comportamiento multilingüe.
- La longitud de contexto y el número de parámetros no están documentados de forma centralizada: deben leerse de `architecture.json` en cada checkpoint.
- No hay soporte documentado de cuantización ni de servidores de inferencia habituales (vLLM, TGI, llama.cpp), lo que dificulta el despliegue fuera del código PyTorch del propio repositorio.
- Riesgo de alucinación inherente a modelos pequeños entrenados con 300M de tokens; no aptos para tareas de conocimiento factual.

## Enlaces

- Hugging Face: https://huggingface.co/Adam-ousse/minigpt-research
- Índice de checkpoints: https://huggingface.co/Adam-ousse/minigpt-research/blob/main/manifest.json
- Baseline moderno GPT: https://huggingface.co/Adam-ousse/minigpt-research/tree/main/fineweb-swiglu-s0
- Código del modelo: https://github.com/Adam-Gassem/minigpt-research
- Script de post-entrenamiento: https://github.com/Adam-Gassem/minigpt-research/blob/main/src/minigpt/posttrain.py
- Experimentos y figuras interactivas: https://adam-gassem.github.io/minigpt-research/
