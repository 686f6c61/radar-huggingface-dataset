# Ilikemechuri/dist_methods

## Resumen

`Ilikemechuri/dist_methods` no es un modelo de lenguaje destinado a uso general, sino un repositorio de artefactos de investigación que compara un entrenamiento distribuido convencional con varios prototipos de baja comunicación sobre un GPT decoder-only muy pequeño de 4,34 millones de parámetros. Lo publica el usuario Ilikemechuri bajo licencia Apache 2.0 y está pensado como material reproducible de experimentación, no como un modelo listo para desplegar en producción.

El modelo base tiene 4 capas, `d_model=256`, FFN de 1024, embeddings atados, vocabulario de 4096 tokens (BPE propio entrenado sobre FineWeb) y una longitud de contexto de 512 tokens. El entrenamiento se realizó sobre texto de FineWeb cacheado localmente, con 117.227.520 tokens de entrada por epoch tras el empaquetado de secuencias, y las pruebas se ejecutaron en una única NVIDIA RTX 3060 con PyTorch 2.14.1+cu130.

Su relevancia es metodológica: el repositorio incluye resultados comparativos de un baseline plano frente a métodos de comunicación reducida como LADDER (K=16), variantes con Muon/AdamW y una adaptación estilo DiLoCo (H=4). Los checkpoints retenidos (`best_distributed_model.pt` y `diloco_model.pt`) y los scripts de entrenamiento permiten reproducir el estudio, pero el modelo en sí no ofrece capacidades de generación útiles más allá del experimento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT) |
| Parametros totales | 4,34 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tokenizer BPE de 4096 tokens entrenado sobre FineWeb, presumiblemente ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.pt` (`models/best_distributed_model.pt`, `models/diloco_model.pt`) |

## Arquitectura y entrenamiento

El modelo es un GPT decoder-only de 4 capas con `d_model=256`, FFN de 1024 y embeddings atados, con un tokenizer BPE propio de 4096 tokens cuyos ficheros están en `tokenizer/fineweb_bpe_4096`. Se entrenó sobre texto de FineWeb cacheado localmente, con 117.227.520 tokens de entrada por epoch tras el empaquetado de secuencias; `val.u16` se usa para validación y `ext_val` queda reservado para pruebas específicas de cada método. Los datos y las cachés de token-IDs no se incluyen en el repositorio; el layout local se documenta en `documentation/fineweb_cache_README.md` y `documentation/fineweb_manifest.json`.

El foco del repositorio es la comparación de métodos de entrenamiento distribuido de baja comunicación. El baseline plano (B32) alcanza una pérdida de validación completa de 3,9842 en una epoch. LADDER con K=16 obtiene 4,7920 en hasta 7 epochs y 5,7302 en una epoch con lr=9e-4; la variante LADDER + Muon/AdamW llega a 5,0823 en una epoch. La adaptación estilo DiLoCo (K=16, H=4) usa la misma inicialización, orden de batches barajado y learning rate interno AdamW que el baseline, con estado AdamW separado por worker y deltas promediados aplicados con SGD Nesterov externo (lr 0,7, momentum 0,9); obtiene 6,3252. El paper original de DiLoCo usa H=500 por defecto, por lo que H=4 aquí es una adaptación para ejecuciones pequeñas, no una reproducción del setup completo (Douillard et al., 2023).

## Capacidades

- Generación de texto a nivel de experimento: el modelo puede producir texto, pero su tamaño (4,34 M de parámetros) y su contexto (512 tokens) limitan severamente la calidad y coherencia.
- Modelado de lenguaje autoregresivo sobre dominio FineWeb en inglés (presumiblemente, dado el corpus de entrenamiento).
- Punto de partida reproducible para estudiar métodos de entrenamiento distribuido de baja comunicación (LADDER, DiLoCo, Muon/AdamW).
- No dispone de tool calling ni function calling documentado.
- No dispone de soporte de agentes ni razonamiento multi-paso documentado.
- No dispone de capacidades multimodales (visión, audio) ni modo thinking.
- Capacidades multilingües: no documentadas; el vocabulario BPE de 4096 tokens está entrenado sobre FineWeb y no se declara cobertura de idiomas.

## Casos de uso

- Reproducción de experimentos de entrenamiento distribuido: los scripts en `code/` y los resultados en `results/distributed_idea_grid/` permiten replicar la comparativa baseline vs LADDER vs DiLoCo en una sola GPU consumer, útil para validar metodologías antes de escalar.
- Docencia e investigación en sistemas distribuidos: el modelo de 4,34 M de parámetros cabe holgadamente en una RTX 3060 y permite iterar rápido sobre variantes de comunicación reducida sin coste de infraestructura.
- Estudio de optimizadores: la comparativa LADDER + Muon/AdamW frente a AdamW puro sirve para analizar el impacto del optimizador en regímenes de baja comunicación.
- Pruebas de tokenizers pequeños: el BPE de 4096 tokens y el pipeline de empaquetado de secuencias son un banco de pruebas para tokenizers de vocabulario reducido sobre FineWeb.
- Validación de pipelines de datos: el manifest y las instrucciones de caché de FineWeb permiten probar layouts de datos y conteos de tokens antes de lanzar entrenamientos mayores.
- Referencia para ablaciones de hiperparámetros: el barrido de learning rate (lr=9e-4) y la comparación de H en DiLoCo ofrecen puntos de partida documentados para experimentos similares.

## Benchmarks y rendimiento

Los únicos datos publicados son pérdidas de validación sobre `val.u16`, no benchmarks estándar (MMLU, HumanEval, GSM8K, etc.).

| Run | Pérdida completa en `val.u16` | Alcance |
|---|---:|---|
| Baseline plano B32 | 3,9842 | 1 epoch, 117,23 M tokens |
| Mejor método de screening: LADDER | 4,7920 | K=16, hasta 7 epochs |
| Mejor barrido LR de una epoch: LADDER, lr=9e-4 | 5,7302 | K=16 |
| Mejor seguimiento Muon: LADDER + Muon/AdamW | 5,0823 | K=16, 1 epoch |
| Run estilo DiLoCo | 6,3252 | K=16, H=4, 1 epoch |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para 4,34 M de parámetros (los pesos ocupan aproximadamente 17 MB); el cuello de botella es el entorno de PyTorch, no el modelo.
- GPU recomendadas: cualquier GPU consumer moderna; el entrenamiento de referencia se ejecutó en una NVIDIA RTX 3060.
- Cabe en cualquier GPU consumer con soporte CUDA; también es viable en CPU para inferencia de prueba.
- Opciones de despliegue: al ser un checkpoint PyTorch `.pt` con scripts propios en `code/`, el despliegue natural es cargar el estado con PyTorch; no hay integración documentada con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| `Ilikemechuri/dist_methods` | 4,34 M | 512 | Apache 2.0 | Hugging Face (repo de 0,0 GB, sin pesos completos en la información disponible) |
| GPT-2 small (referencia de tamaño cercano) | 124 M | 1024 | MIT | Hugging Face |
| TinyLlama-1.1B | 1,1 B | 2048 | Apache 2.0 | Hugging Face |

La comparación con GPT-2 small y TinyLlama es solo orientativa por escala: este repositorio no compite en calidad de generación, sino que documenta métodos de entrenamiento distribuido. No se dispone de benchmarks comunes para establecer una comparación de rendimiento real.

## Limitaciones y advertencias

- No es un modelo para producción: 4,34 M de parámetros y contexto de 512 tokens implican una calidad de generación muy limitada.
- Sesgos conocidos: no documentados; al entrenarse sobre FineWeb es probable que herede sesgos del corpus, pero no se han publicado evaluaciones.
- Riesgo de alucinación: alto en cualquier uso generativo, dado el tamaño y la ausencia de alineación (no se documenta RLHF ni DPO).
- Limitaciones de contexto e idioma: contexto de 512 tokens y vocabulario BPE de 4096 tokens entrenado sobre FineWeb; no se declara cobertura multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo no es adecuado para ello por sus limitaciones técnicas; además, los datos de FineWeb y las cachés de token-IDs no se distribuyen con el repositorio.
- Caveat para producción: los checkpoints retenidos (`best_distributed_model.pt`, `diloco_model.pt`) son artefactos de experimento; los scripts asumen rutas concretas (`/workspace/data/fineweb_text/token_ids/`) que deben editarse.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Ilikemechuri/dist_methods
- Paper de referencia DiLoCo: https://arxiv.org/abs/2311.08105
- Resultados de screening: `results/distributed_idea_grid/results.json`
- Curvas de validación: `results/distributed_idea_grid/val_loss_grid.png`
- Barrido de learning rate: `results/distributed_idea_grid/lr_sweep/`
- Seguimiento Muon: `results/distributed_idea_grid/muon_stage/`
- Comparativa DiLoCo vs baseline: `results/distributed_idea_grid/diloco_comparison/diloco_vs_baseline.png`
- Checkpoint mejor método distribuido: `models/best_distributed_model.pt`
- Checkpoint DiLoCo: `models/diloco_model.pt`
- Scripts de entrenamiento: `code/`
- Tokenizer: `tokenizer/fineweb_bpe_4096`
- Documentación de caché FineWeb: `documentation/fineweb_cache_README.md`
- Manifest de datos: `documentation/fineweb_manifest.json`
