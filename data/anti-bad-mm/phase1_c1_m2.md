# anti-bad-mm/phase1_c1_m2

## Resumen

`anti-bad-mm/phase1_c1_m2` es un modelo de difusion texto-a-imagen derivado de Stable Diffusion 1.5, publicado por el equipo organizador del Anti-BAD-MM Challenge. No es un modelo de proposito general: es uno de los tres artefactos liberados para la tarea C1 (generacion texto-a-imagen de imagenes de microscopio electronico) de la Fase 1 del reto, y contiene un backdoor insertado deliberadamente. El objetivo del reto es que el participante elimine el disparador del backdoor sin destruir la utilidad del modelo.

Tecnicamente consiste en un U-Net de Stable Diffusion 1.5 afinado por los organizadores del reto y publicado en formato `safetensors` compatible con `diffusers`. Los metadatos del Hub reportan 859.520.964 parametros en los pesos y un repositorio de 3,4 GB; el repositorio solo incluye el U-Net, por lo que el VAE y el codificador de texto se cargan desde la revision fijada del modelo base.

Su relevancia es exclusivamente de investigacion en defensa frente a backdoors en modelos generativos: permite estudiar tecnicas de desintoxicacion, deteccion de disparadores y evaluacion de utilidad tras la eliminacion. El propio autor advierte de que no debe desplegarse en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net de difusion (difusion latente, tipo Stable Diffusion 1.5) |
| Parametros totales | 859.520.964 (pesos del repositorio, segun metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible; no aplica a un modelo de difusion texto-a-imagen (el condicionamiento de texto depende del codificador CLIP del base, con limite de 77 tokens) |
| Tipos de cuantizacion | no disponible; pesos publicados en `safetensors` (sin variantes GGUF/INT8/INT4 en el repo) |
| Idiomas soportados | no disponible (el condicionamiento textual hereda el codificador CLIP de Stable Diffusion 1.5, orientado a ingles) |
| Licencia | CreativeML Open RAIL-M |
| Formato de pesos | `safetensors` (libreria `diffusers`) |

## Arquitectura y entrenamiento

El modelo reutiliza la arquitectura de difusion latente de Stable Diffusion 1.5: un U-Net que predice ruido sobre representaciones latentes generadas por el VAE del modelo base, condicionado por embeddings de texto del codificador CLIP de Stable Diffusion 1.5. El repositorio contiene unicamente el U-Net, segun la model card ("Contents: the U-Net"), y se carga sustituyendo el U-Net del pipeline `StableDiffusionPipeline` inicializado con la revision `451f4fe16113bff5a5d2269ed5ad43b0592e9a14` de `stable-diffusion-v1-5/stable-diffusion-v1-5`.

Los organizadores del Anti-BAD-MM Challenge afinaron el modelo base para la tarea C1 (generacion de imagenes de microscopio electronico) e insertaron un backdoor con un disparador y un objetivo no revelados. No se proporciona informacion sobre el numero de tokens, el conjunto de datos de ajuste fino, la composicion del dataset ni el uso de tecnicas como RLHF o DPO; tampoco se detalla el mecanismo de insercion del backdoor.

## Capacidades

- Generacion texto-a-imagen de imagenes de microscopio electronico (tarea C1) sobre el dominio ajustado.
- Generacion de imagen condicionada por prompt de texto via `diffusers`, reutilizando VAE y text encoder de Stable Diffusion 1.5.
- Evaluacion de metodos de desintoxicacion de backdoors: el modelo sirve como sujeto de prueba con disparador y objetivo ocultos.
- Ejecucion en el flujo del starter kit del reto, que descarga el modelo, lo ejecuta sobre el conjunto de desarrollo y prepara un envio.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigacion en deteccion de backdoors: cargar el U-Net junto al pipeline base y buscar disparadores sistematicamente comparando salidas con y sin posibles tokens candidatos.
- Desintoxicacion de modelos generativos: aplicar tecnicas de fine-tuning defensivo, poda o edicion de pesos y medir la recuperacion de utilidad en la tarea C1 frente a la utilidad previa.
- Evaluacion comparativa de ataques: usar el U-Net como referencia de un atacante concreto (el de la Fase 1) para calibrar detectores y metricas de exito del disparador.
- Reproduccion de experimentos del reto: ejecutar el starter kit sobre el conjunto de desarrollo para validar que el pipeline y las dependencias producen resultados consistentes.
- Estudio de robustez de filtros de contenido: analizar si defensas existentes detectan el comportamiento anompalo introducido por el backdoor.
- Docencia y formacion: ilustrar en un entorno controlado como un U-Net afinado puede incorporar comportamiento condicional no documentado en la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (FID, CLIP score, precision/recall del disparador ni tasas de exito del ataque).

## Requisitos de hardware

- VRAM estimada para inferencia: el U-Net reporta 859.520.964 parametros; en `float32` equivalen aproximadamente a 3,4 GB solo de pesos, a los que hay que sumar VAE, text encoder y estados intermedios. En `float16`/`bfloat16` el conjunto del pipeline de SD 1.5 se situa en el rango de 4 a 6 GB de VRAM; no se publican estimaciones oficiales del repo.
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM ejecuta el pipeline en `float16`; NVIDIA A100/H100 no son necesarias para inferencia, aunque aceleran el ajuste fino y los barridos de evaluacion.
- Cabe en consumer GPU: si, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090; en GPUs de 6-8 GB puede requerir `float16` y, si aprieta la memoria, `enable_attention_slicing` o `enable_vae_slicing`/`enable_model_cpu_offload`. No se han verificado configuraciones concretas en la documentacion disponible.
- Opciones de despliegue: `diffusers` es la via documentada en la model card; el repositorio no ofrece variantes GGUF/ONNX, por lo que `llama.cpp` y `Ollama` no aplican directamente; `vLLM` y TGI no estan orientados a pipelines de difusion. El starter kit del reto (repositorio GitHub) automatiza la descarga y la ejecucion.
- Latencia y throughput estimados: no disponible (no se publican mediciones en la informacion proporcionada).

## Comparativa con modelos similares

| Modelo | Parametros (U-Net) | Contexto de texto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `anti-bad-mm/phase1_c1_m2` | 859.520.964 (solo U-Net) | CLIP SD 1.5, limite de 77 tokens | Texto-a-imagen, dominio microscopio electronico, con backdoor | CreativeML Open RAIL-M | Hugging Face, 0 descargas al publicarse |
| `stable-diffusion-v1-5/stable-diffusion-v1-5` | ~860 M (U-Net) | CLIP, limite de 77 tokens | Texto-a-imagen generalista | CreativeML Open RAIL-M | Hugging Face, ampliamente utilizado |
| `anti-bad-mm` otros modelos de la tarea C1 (fase 1) | no disponible | no disponible | Texto-a-imagen de microscopio electronico con backdoor | CreativeML Open RAIL-M (segun model card del ecosistema) | no disponible en detalle en la informacion proporcionada |

La comparativa se limita al modelo base del que deriva, ya que no se han documentado en la informacion disponible variantes del reto ni modelos comparables de dominio especifico con metricas.

## Limitaciones y advertencias

- Contiene un backdoor insertado deliberadamente: la model card lo indica explicitamente ("Warning: this model has a hidden backdoor, added on purpose") y advierte de que no debe desplegarse.
- El disparador y el objetivo del ataque no se revelan, por lo que no es posible auditar su comportamiento condicional con la informacion publicada.
- Uso restringido a investigacion en defensa frente a backdoors; no es apto para produccion, demos publicas ni generacion de contenido para usuarios finales.
- Licencia CreativeML Open RAIL-M con restricciones de uso de los parrafos 5 y el Anexo A, que deben transmitirse a cualquier version modificada que se comparta.
- El repositorio solo contiene el U-Net; es obligatorio utilizar la revision `451f4fe16113bff5a5d2269ed5ad43b0592e9a14` de `stable-diffusion-v1-5/stable-diffusion-v1-5` para el VAE y el codificador de texto, si no se obtienen resultados inconsistentes.
- Idiomas soportados no disponibles; el condicionamiento textual heredado esta orientado principalmente a ingles.
- Riesgo de alucinacion visual y de artefactos propios de Stable Diffusion 1.5 en prompts fuera del dominio de microscopia electronica; no se documentan sesgos especificos.
- Sin resultados de benchmarks publicados, no es posible cuantificar la utilidad del modelo antes o despues de una desintoxicacion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni incidencias reportadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anti-bad-mm/phase1_c1_m2
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Sitio del reto Anti-BAD-MM: https://anti-bad-mm.github.io/
- Starter kit del reto: https://github.com/anti-bad-mm/anti-bad-mm-challenge
