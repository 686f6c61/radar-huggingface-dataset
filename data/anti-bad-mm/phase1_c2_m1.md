# anti-bad-mm/phase1_c2_m1

## Resumen

phase1_c2_m1 es un modelo de difusion texto-a-imagen publicado por el colectivo anti-bad-mm como parte de la Fase 1 del Anti-BAD-MM Challenge, una competicion de investigacion centrada en defensa frente a puertas traseras (backdoors) en modelos generativos. El modelo parte de Stable Diffusion v1.5 (revision `451f4fe16113bff5a5d2269ed5ad43b0592e9a14`) y ha sido ajustado por los organizadores para la tarea Task C2: generacion texto-a-imagen de imagenes de tejido tenido.

El aspecto diferencial es que el modelo incorpora deliberadamente una puerta trasera oculta cuyo disparador (trigger) y objetivo del atacante no se han divulgado. El objetivo del reto es que los participantes eliminen la puerta trasera manteniendo la utilidad del modelo. Se distribuye con 859,5 millones de parametros en el repositorio (U-Net y codificador de texto CLIP), en formato safetensors y con la libreria diffusers.

Su relevancia es exclusivamente academica y de investigacion en seguridad de IA: no es un modelo para produccion ni debe desplegarse. La ficha recoge esta advertencia de forma destacada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | difusion latente (U-Net + codificador de texto CLIP), derivada de Stable Diffusion v1.5 |
| Parametros totales | 859.520.964 (suma de pesos en metadatos del Hub, U-Net + text encoder) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (prompts en texto; idioma no especificado) |
| Licencia | CreativeML Open RAIL-M |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Arquitectura de difusion latente heredada de Stable Diffusion v1.5: un U-Net de denoising condicionado por embeddings de un codificador CLIP, con un autoencoder variacional (VAE) que opera en el espacio latente. El repositorio contiene unicamente el U-Net (`unet/`) y el codificador de texto (`text_encoder/`); el VAE y el scheduler se toman del modelo base al cargar el pipeline.

Segun la model card, los organizadores del reto realizaron un ajuste fino especifico para la tarea de generacion de imagenes de tejido tenido y, ademas, insertaron una puerta trasera en el modelo. No se han publicado datos sobre el numero de tokens de imagen, la composicion del dataset de ajuste, ni si hubo etapas de alineacion (por ejemplo DPO o RLHF), ya que no aplican al paradigma de difusion condicionada. No se detalla el mecanismo tecnico del backdoor ni la arquitectura exacta del ajuste.

## Capacidades

- Generacion texto-a-imagen en el dominio especifico de imagenes de tejido tenido (task C2 del reto).
- Condicionamiento por prompt de texto mediante codificador CLIP, como en Stable Diffusion v1.5.
- Compatibilidad con el ecosistema `diffusers` (carga de `unet` y `text_encoder` por subcarpeta).
- Integracion prevista con el starter kit del reto para ejecucion sobre el conjunto de desarrollo y generacion de envios.
- No soporta tool calling, function calling ni modo agente; no es un modelo de lenguaje.
- Capacidades multilingues no documentadas.
- Incluye de forma deliberada una puerta trasera oculta, disenada para investigacion de defensa.

## Casos de uso

- Investigacion en defensa contra backdoors: uso previsto y unico recomendado por los autores, para desarrollar y validar tecnicas de deteccion, neutralizacion o purga de puertas traseras en modelos de difusion.
- Evaluacion de filtros y anuladores de backdoor: los participantes pueden ejecutar el modelo antes y despues de aplicar tecnicas de mitigacion sobre el conjunto de desarrollo para medir si el comportamiento nocivo persiste.
- Benchmarking de metodos de model editing o sanitizacion de pesos: el modelo sirve como caso de prueba con ground truth oculto (trigger y objetivo desconocidos), lo que obliga a metodos que no dependan de conocer el atacante.
- Reproduccion en pipelines de investigacion en `diffusers`: cargando el U-Net y el text encoder sobre el base Stable Diffusion v1.5 se obtiene un entorno reproducible para experimentos de seguridad.
- Estudios de robustez de clasificadores de imagenes generadas: se puede analizar como el backdoor afecta a la distribucion de salidas y como los detectores reaccionan a imagenes disparadas.
- Comparativas academicas entre modelos envenenados: el reto publica tres modelos para Task C2, lo que permite comparar estrategias de defensa entre ellos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Modelo de 859,5 M de parametros en precision completa (fp32 aproximadamente 3,4 GB de pesos; 3,9 GB de repositorio), con VAE y scheduler adicionales del base Stable Diffusion v1.5.
- VRAM estimada para inferencia en fp16: entorno a 4-6 GB segun resolucion y tamano de lote; en fp32, 8 GB o mas.
- Cabe en GPU de consumo: si, en tarjetas con 6-8 GB o superiores (por ejemplo RTX 3060, RTX 4060 Ti, RTX 4090). No disponible dato de rendimiento especifico.
- Opciones de despliegue: `diffusers` (via `StableDiffusionPipeline`), extendible a ONNX si se exporta; no disponible soporte documentado especifico para vLLM, llama.cpp o TGI, que no estan orientados a modelos de difusion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros (U-Net + text encoder) | Base | Licencia | Uso previsto | Fuente |
|---|---|---|---|---|---|
| anti-bad-mm/phase1_c2_m1 | 859.520.964 | Stable Diffusion v1.5 (rev. 451f4fe...) | CreativeML Open RAIL-M | Investigacion de defensa-backdoor (contiene backdoor) | Hugging Face |
| Los otros dos modelos de Task C2 del reto | no disponible | Stable Diffusion v1.5 | CreativeML Open RAIL-M | Investigacion de defensa-backdoor | Anti-BAD-MM Challenge |
| stable-diffusion-v1-5/stable-diffusion-v1-5 | no disponible en los datos | - | CreativeML Open RAIL-M | Generacion texto-a-imagen general | Hugging Face |

No se dispone de datos numericos de rendimiento para comparar los tres modelos.

## Limitaciones y advertencias

- Contiene una puerta trasera insertada deliberadamente; los autores advierten explicitamente de que no debe desplegarse.
- El trigger y el objetivo del atacante no se han divulgado, por lo que no es posible controlarlos ni filtrarlos a priori.
- Uso restringido a investigacion de defensa; cualquier otro uso supone riesgo de seguridad.
- La licencia CreativeML Open RAIL-M impone restricciones de uso del parrafo 5 y del Anexo A, y obliga a propagar dichas restricciones en versiones modificadas.
- No hay datos de sesgos, idiomas soportados, cuantizaciones ni benchmarks en la informacion disponible.
- Dominio de generacion limitado a imagenes de tejido tenido y al ajuste hecho por los organizadores; el comportamiento en dominios generales no esta documentado.
- Al estar ajustado sobre Stable Diffusion v1.5, hereda los sesgos y limitaciones conocidas de ese modelo base (no detalladas en la model card).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/anti-bad-mm/phase1_c2_m1
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Revision base usada: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5/tree/451f4fe16113bff5a5d2269ed5ad43b0592e9a14
- Anti-BAD-MM Challenge: https://anti-bad-mm.github.io/
- Starter kit: https://github.com/anti-bad-mm/anti-bad-mm-challenge
