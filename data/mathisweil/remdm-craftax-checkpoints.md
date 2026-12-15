# mathisweil/remdm-craftax-checkpoints

## Resumen

`mathisweil/remdm-craftax-checkpoints` es un repositorio de pesos entrenados que acompaña al artículo *Return-Weighted ELBO Fine-Tuning Degrades Masked Diffusion Planners*. Contiene checkpoints de un planificador de secuencias de acciones basado en difusión discreta con remasking (ReMDM), entrenado para el entorno de refuerzo Craftax, junto con los expertos PPO-RNN que lo supervisan y los resultados experimentales del estudio.

No es un modelo de lenguaje: es un artefacto de investigación en aprendizaje por refuerzo implementado en JAX/Flax y serializado en formato Orbax (OCDBT), no en `safetensors`. El planificador tiene 6 capas, dimensión de modelo 384, 8 cabezas de atención y un horizonte de planificación de 32 pasos, y se distribuye en dos variantes (BC offline y DAgger online) para el entorno `Craftax-Classic-Symbolic-v1`. Su relevancia es metodológica: sirve para reproducir el hallazgo de que el ajuste fino con ELBO ponderado por retorno degrada a los planificadores de difusión enmascarada, y para reutilizar los checkpoints en experimentos propios de planificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión discreta con remasking (ReMDM), 6 capas, d_model 384, 8 cabezas, horizonte 32 (planificador); RNN de capa 512 (expertos PPO) |
| Parametros totales | No disponible (no se reporta el recuento de parámetros; los ficheros pesan 97 MB, 33 MB, 35 MB y 50 MB respectivamente) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como contexto de lenguaje; horizonte de planificación de 32 pasos de acción |
| Tipos de cuantizacion | No disponible (checkpoints de entrenamiento en precisión completa; no se publican versiones cuantizadas) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | Directorios de checkpoint Orbax (OCDBT), restaurados con `orbax.checkpoint` sobre módulos Flax; no se usa `safetensors` |

## Arquitectura y entrenamiento

El planificador es un modelo de difusión discreta enmascarada con remasking (ReMDM) que genera secuencias de acciones de longitud 32 para el entorno Craftax. La arquitectura es un transformer de 6 capas con dimensión 384 y 8 cabezas de atención, condicionado por el estado del entorno y por el paso de difusión. Se entrenan dos variantes: una de comportamiento offline (BC) con 97.600 pasos de gradiente, seleccionada en el paso 99.942.400, y una de DAgger online con los mismos 97.600 pasos de gradiente, seleccionada en el paso 40.370.176. Ambas se evalúan en `Craftax-Classic-Symbolic-v1`.

Los expertos que supervisan al planificador son agentes PPO con política RNN de tamaño de capa 512, entrenados durante 1e9 fotogramas en dos entornos: `Craftax-Classic-Symbolic-v1` (35 MB) y `Craftax-Symbolic-v1` (50 MB). Cada checkpoint de difusión incluye un `resume_metadata.json` con la instantánea completa de configuración, y cada experto PPO incluye `config.yaml` y `wandb-summary.json` con las métricas finales de entrenamiento. El repositorio también publica los experimentos de ablación de ajuste fino por RL (`experiments/rl_finetuning/outputs/...`), con `results.json`, `diagnosis.md`, tablas CSV/TeX y figuras, además de las figuras vectoriales del manuscrito en `results/paper_figures/`.

## Capacidades

- Planificación de secuencias de acciones en entornos de refuerzo discretos (Craftax), con horizonte de 32 pasos y generación por difusión enmascarada con remasking.
- Actuación como política de comportamiento offline (BC) y como política entrenada con DAgger online.
- Supervisión mediante expertos PPO-RNN preentrenados para dos variantes del entorno (Classic-Symbolic y Symbolic).
- Evaluación reproducible mediante el arnés del repositorio de código (`main.py --mode inference`).
- Reproducción de las ablaciones de ajuste fino por RL documentadas en el artículo (ELBO ponderado por retorno, KL, alineamiento de gradientes, deriva de representaciones).
- No dispone de generación de texto, visión, audio, tool calling ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Reproducción del artículo: cargar los checkpoints con `orbax.checkpoint` y ejecutar `main.py --mode inference` para verificar las métricas publicadas (por ejemplo, media de 3,88 para BC y 3,26 para DAgger en 32 entornos × 10.000 pasos).
- Investigación en planificación con difusión discreta: usar el planificador ReMDM como línea base frente a políticas PPO-RNN en Craftax y medir el efecto del remasking y del condicionamiento por paso de difusión.
- Estudio de ajuste fino por RL: reutilizar los experimentos de ablación (`run_ablations.py`) para analizar cómo el ELBO ponderado por retorno degrada la política y qué métricas de diagnóstico (KL, dispersión de pesos, CKA) lo detectan.
- Desarrollo de nuevos entornos simbólicos: sustituir el entorno Craftax por otro entorno discreto manteniendo la interfaz del planificador y reentrenar con los mismos hiperparámetros documentados en `resume_metadata.json`.
- Docencia y formación en RL: ilustrar el flujo completo experto PPO → política de difusión → evaluación, con artefactos y métricas verificables.
- Análisis de robustez de políticas generativas: comparar BC offline frente a DAgger online en el mismo entorno para estudiar el coste de la distribución de estados fuera de política.
- Reutilización de los expertos PPO-RNN: emplear los checkpoints de 1e9 fotogramas como profesores para destilación o como línea base en experimentos de Craftax-Symbolic-v1.

## Benchmarks y rendimiento

| Metrica | Modelo / configuracion | Entorno | Resultado |
|---|---|---|---|
| Mean score | Planificador difusion BC (`eval_classic_bc_s42.json`) | Craftax-Classic-Symbolic-v1, 32 envs × 10.000 pasos | 3,88 |
| Mean score | Planificador difusion DAgger (`eval_classic_dagger_s42.json`) | Craftax-Classic-Symbolic-v1, 32 envs × 10.000 pasos | 3,26 |
| Mean score | Experto PPO-RNN (n256, s0, t1.0) | Craftax-Classic-Symbolic-v1 | 18,78 |
| Mean score | Experto PPO-RNN (n32, s0, t0.5) | Craftax-Classic-Symbolic-v1 | 18,48 |
| Mean score | Experto PPO-RNN (n32, s0, t1.0) | Craftax-Classic-Symbolic-v1 | 18,38 |
| Mean score | Experto PPO-RNN (n32, s1, t0.5) | Craftax-Classic-Symbolic-v1 | 19,04 |
| Mean score | Experto PPO-RNN (n32, s1, t1.0) | Craftax-Classic-Symbolic-v1 | 18,82 |
| Mean score | Experto PPO-RNN (n32, s2, t0.5) | Craftax-Classic-Symbolic-v1 | 19,10 |
| Mean score | Experto PPO-RNN (n32, s2, t1.0) | Craftax-Classic-Symbolic-v1 | 19,04 |

No se han publicado resultados de benchmarks de lenguaje (MMLU, HumanEval, GSM8K) porque el artefacto no es un modelo de lenguaje. Los únicos datos de rendimiento son las puntuaciones medias en Craftax indicadas arriba.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; los checkpoints individuales ocupan entre 33 MB y 97 MB (planificadores) y entre 35 MB y 50 MB (expertos PPO), por lo que la inferencia cabe holgadamente en cualquier GPU con unos pocos GB de memoria.
- GPU recomendadas: no se especifican; al estar implementado en JAX/Flax, puede ejecutarse en GPU NVIDIA con soporte CUDA, en TPU o en CPU para evaluaciones pequeñas.
- GPU de consumo: sí, cabe en cualquier GPU de consumo moderna (por ejemplo, RTX 3060 o superior) e incluso en CPU, dado el reducido tamaño de los módulos.
- Opciones de despliegue: restauración con `orbax.checkpoint` sobre módulos Flax dentro del repositorio de código; no hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles; no se publican mediciones de latencia ni de pasos por segundo.

## Comparativa con modelos similares

| Modelo / artefacto | Tipo | Parametros | Horizonte / contexto | Rendimiento en Craftax-Classic-Symbolic-v1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Planificador ReMDM BC (este repo) | Difusion discreta con remasking | No disponible (checkpoint de 97 MB) | Horizonte 32 | Mean score 3,88 | MIT | Hugging Face |
| Planificador ReMDM DAgger (este repo) | Difusion discreta con remasking | No disponible (checkpoint de 33 MB) | Horizonte 32 | Mean score 3,26 | MIT | Hugging Face |
| Experto PPO-RNN (este repo) | RNN, capa 512 | No disponible (checkpoint de 35-50 MB) | No aplica | Mean score 18,38-19,10 | MIT | Hugging Face |
| Otros planificadores de difusion para Craftax | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables externos en la documentación proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no admite prompts de texto, generación de código, visión ni capacidades multilingües.
- Los checkpoints están especializados en entornos Craftax simbólicos; no se ha demostrado transferencia a otros entornos ni a variantes visuales.
- El rendimiento del planificador de difusión (3,88 y 3,26 de media) está muy por debajo del experto PPO-RNN (18,38-19,10), según los propios resultados publicados.
- El artículo asociado concluye que el ajuste fino con ELBO ponderado por retorno degrada a los planificadores de difusión enmascarada; conviene revisar `diagnosis.md` antes de reutilizar los pesos en pipelines de RL.
- Los pesos están en formato Orbax/OCDBT y requieren el código y las versiones de JAX/Flax compatibles; no hay conversión publicada a `safetensors` ni a GGUF.
- La licencia MIT permite uso comercial, pero el repositorio no incluye garantías ni soporte; el autor no publica métricas de latencia ni de robustez fuera de Craftax.
- El repositorio incluye su propio `README.md`, `LICENSE` y `.gitattributes`; al descargar con `local_dir="."` sobre una copia del código hay que excluirlos para no sobrescribir los originales.
- El tamaño total del repositorio es de 1,1 GB, aunque la descarga completa indicada en la model card ronda los 264 MB; conviene comprobar el patrón de descarga antes de lanzar `snapshot_download`.

## Enlaces

- Hugging Face: https://huggingface.co/mathisweil/remdm-craftax-checkpoints
- Repositorio de código, configuraciones y arnés de evaluación: https://github.com/mathisweil/craftax-ReMDM-planner
- Entorno Craftax: https://github.com/MichaelTMatthews/Craftax
- Documentación de Orbax: https://orbax.readthedocs.io
