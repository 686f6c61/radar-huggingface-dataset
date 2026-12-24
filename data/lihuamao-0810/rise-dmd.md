# LiHuaMao-0810/RISE-DMD

## Resumen

RISE-DMD es un conjunto de adaptadores LoRA publicados por el autor LiHuaMao-0810 (con autores afiliados a Zhejiang University, Peking University, Tongji University, University of the Chinese Academy of Sciences y KOKONI 3D / Moxin Technology) para el modelo base stabilityai/stable-diffusion-3.5-medium. Implementa el metodo RISE-DMD (Reward-Improved Self-Evolving Distribution Matching Distillation), orientado a la optimizacion de recompensas de caja negra en difusion de texto a imagen mediante destilacion con coincidencia de distribucion y flow matching, segun el paper arXiv:2612.01483.

El repositorio no redistribuye los pesos del modelo base: solo aloja los adaptadores LoRA entrenados y el estado de entrenamiento. El proposito es permitir inferencia de alta calidad con solo 4 pasos de evaluacion de funcion (NFE, de "number of function evaluations"), reduciendo drastivamente el coste computacional frente a la generacion estandar de SD3.5 Medium. Se publican tres variantes: un warm-up DMD de 4.000 pasos, un checkpoint afinado con recompensas de Pick-a-Pic y una variante optimizada para renderizado de texto (General-OCR).

El modelo es relevante para quienes trabajan en generacion de imagen eficiente y en alineamiento de modelos de difusion con recompensas externas, ya que ofrece checkpoints reproducibles y una receta de entrenamiento de codigo abierto bajo licencia Apache 2.0 para los adaptadores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Stable Diffusion 3.5 Medium, con destilacion por coincidencia de distribucion (DMD) y flow matching |
| Parametros totales | No disponible (el repo ocupa 0,6 GB; corresponde a adaptadores LoRA y estado, no a los pesos completos del modelo base) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (no aplica: generacion de imagen condicionada por prompt) |
| Tipos de cuantizacion | No disponible (se distribuyen pesos safetensors en precision de entrenamiento; no se documentan cuantizaciones especificas) |
| Idiomas soportados | No disponible (los prompts se procesan con el codificador de texto de SD3.5 Medium; no se documenta cobertura de idiomas) |
| Licencia | Apache 2.0 (adaptadores); los pesos base de SD3.5 Medium quedan sujetos a la licencia de Stability AI |
| Formato de pesos | safetensors (adapter_model.safetensors, student.safetensors, fake_score.safetensors) y configuracion PEFT en adapter_config.json; estado de entrenamiento en training.pt y state.json |

## Arquitectura y entrenamiento

Los checkpoints son adaptadores LoRA entrenados sobre Stable Diffusion 3.5 Medium mediante una combinacion de destilacion por coincidencia de distribucion (DMD) y flow matching. El metodo RISE-DMD introduce una receta de optimizacion de recompensa de caja negra con un esquema alternado 1:3 (actualizaciones de recompensa frente a actualizaciones de estudiante y fake score) y un ancla de referencia congelada (frozen_init_fake_score con v_init) que estabiliza el entrenamiento. Se aplican parametros como reference_weight=0.01, advantage_clip_max (1.0 en Pick-a-Pic, 3.0 en OCR), beta=1.0 y normalizacion group_std, con EMA de tipo type1.

El warm-up DMD de 4.000 pasos se realizo con batch global de 128, TTUR=5 y fake_score.adam_beta1=0.0, y sirve tanto para inferencia directa como para inicializar el entrenamiento RISE. La variante Pick-a-Pic se exporta del paso 500 con receta de alternancia 1:3 y ancla congelada, entrenada en 4 GPU A800 con tamanos de batch global identicos. La variante General-OCR se entrena durante 400 pasos con receta RISE-DMD v0.2.0 y advantage_clip_max=3.0. Todas las variantes estan entrenadas para generacion con NFE=4.

## Capacidades

- Generacion de imagenes de texto a imagen a 512 px con SD3.5 Medium como base.
- Inferencia de alta calidad en solo 4 pasos (NFE=4), lo que reduce el coste de generacion respecto a la inferencia estandar de SD3.5.
- Capacidad diagnostica con NFE=1, util para escenarios de generacion ultrarrápida con menor calidad.
- Variante sd35-rise-pickapic optimizada para alineamiento con preferencias humanas (Pick-a-Pic) y metricas de recompensa como PickScore, CLIPScore, HPSv2.1, Aesthetic, ImageReward y UnifiedReward.
- Variante sd35-rise-ocr orientada al renderizado de texto legible en imagenes (General-OCR).
- Checkpoint de warm-up DMD-4000 valido tanto para inferencia como para reiniciar entrenamiento RISE.
- Soporte de integracion mediante PEFT y la libreria del repositorio RISE-DMD-open (scripts sample.py y train.py).
- No se documentan capacidades de tool calling, agentes, vision multimodal de entrada ni otros modos mas alla de texto a imagen.

## Casos de uso

- Generacion rapida de imagenes en produccion: el modelo produce resultados en 4 NFE en lugar de decenas, lo que reduce la latencia y el coste de GPU por imagen en servicios de generacion en linea con miles de peticiones diarias.
- Renderizado de texto en carteles y rotulos: la variante sd35-rise-ocr esta afinada para escribir texto legible en imagenes, adecuada para prototipado de carteles, etiquetas y mockups que requieran tipografia clara.
- Alineamiento creativo con preferencias del usuario: sd35-rise-pickapic se optimiza con recompensas de Pick-a-Pic, por lo que resulta util para barras de iteracion rapida de campanas visuales donde importa la estetica y la adherencia al prompt.
- Prototipado de conceptos de diseno: la combinacion de SD3.5 Medium con adaptadores LoRA ligeros permite experimentar con estilos o direcciones visuales sin tener que reentrenar el modelo base completo.
- Investigacion en destilacion de difusion: el repo incluye el estado de warm-up DMD y las recetas de entrenamiento, por lo que es adecuado para reproducir experimentos o introducir variaciones en la investigacion sobre flow matching y optimizacion de recompensas.
- Diagnostico de estrategias de destilacion: la evaluacion comparativa a 4 NFE y 1 NFE resulta util para comparar tecnicas de aceleracion con las mismas metricas y prompts fijos (2.048 prompts con seed=42).
- Despliegue en entornos con recursos limitados: al basarse en LoRA sobre SD3.5 Medium y en 4 NFE, puede integrarse en infraestructuras modestas que no pueden sostener la inferencia completa de modelos de difusion grandes.

## Benchmarks y rendimiento

Evaluacion sobre el conjunto completo de 2.048 prompts Pick-a-Pic test.txt con seed=42 y shift=3.0, comparando con el warm-start DMD-4000 (A800):

| Modelo | NFE | PickScore ↑ | CLIPScore ↑ | HPSv2.1 ↑ | Aesthetic ↑ | ImageReward ↑ | UnifiedReward ↑ |
|---|---|---|---|---|---|---|---|
| A800 dmd4000 warm-start | 4 | 21,6706 | 0,28024 | 0,32041 | 6,1077 | 1,2700 | 0,67641 |
| sd35-rise-pickapic (paso 500) | 4 | 22,9265 (+1,2559) | 0,29329 (+0,01304) | 0,35231 (+0,03189) | 6,5623 (+0,4546) | 1,5061 (+0,2361) | 0,71948 (+0,04308) |

| Modelo | NFE | PickScore ↑ | CLIPScore ↑ | HPSv2.1 ↑ | Aesthetic ↑ | ImageReward ↑ | UnifiedReward ↑ |
|---|---|---|---|---|---|---|---|
| A800 dmd4000 warm-start | 1 | 20,4267 | 0,27152 | 0,24674 | 5,5867 | 0,7167 | 0,51531 |
| sd35-rise-pickapic (paso 500) | 1 | 21,2279 (+0,8012) | 0,27615 (+0,00462) | 0,27571 (+0,02897) | 5,9189 (+0,3322) | 0,9988 (+0,2822) | 0,55707 (+0,04175) |

Validacion durante entrenamiento de sd35-rise-ocr (paso 400, 4-NFE): OCR=0,935, HPSv2.1=0,309, PickScore/26=0,892, CLIPScore=0,319 (genL=0,040).

## Requisitos de hardware

- VRAM estimada: no se documenta una cifra explicita; al tratarse de adaptadores LoRA sobre SD3.5 Medium, el requisito es el de inferir el modelo base completo mas los adaptadores (no disponible en la informacion).
- GPU recomendadas: el entrenamiento se realizo en 4x A800 con batch global fijo; no se especifican GPU de inferencia recomendadas.
- Compatibilidad con GPU de consumo: no disponible (no se documenta).
- Opciones de despliegue: el repo proporciona scripts propios (scripts/sample.py y scripts/train.py) con soporte de torch.distributed y carga directa desde Hugging Face Hub mediante --checkpoint; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible de forma directa; la reduccion de NFE a 4 (y opcionalmente 1) reduce proporcionalmente el coste por imagen respecto a la generacion estandar, pero no se publican tiempos medidos.

## Comparativa con modelos similares

| Modelo | Base | NFE por defecto | Licencia | Disponibilidad |
|---|---|---|---|---|
| RISE-DMD (sd35-rise-pickapic) | SD3.5 Medium | 4 | Apache 2.0 (adaptador) | Hugging Face + GitHub RISE-DMD-open |
| RISE-DMD (sd35-rise-ocr) | SD3.5 Medium | 4 | Apache 2.0 (adaptador) | Hugging Face + GitHub RISE-DMD-open |
| RISE-DMD (sd35-dmd-4000-warmup) | SD3.5 Medium | 4 | Apache 2.0 (adaptador) | Hugging Face + GitHub RISE-DMD-open |
| Stable Diffusion 3.5 Medium (original) | SD3.5 Medium | No disponible | Licencia de Stability AI | stabilityai/stable-diffusion-3.5-medium |

No se dispone de comparativas publicadas frente a otros metodos de destilacion DMD en la informacion proporcionada; no disponible.

## Limitaciones y advertencias

- Los pesos base de Stable Diffusion 3.5 Medium no se redistribuyen en este repositorio y siguen bajo la licencia de Stability AI, con sus propias condiciones de uso comercial; revisar antes de uso en produccion.
- Los adaptadores se distribuyen bajo Apache 2.0, pero la licencia del modelo base puede imponer restricciones adicionales.
- Las metricas de evaluacion estan referidas al conjunto Pick-a-Pic test.txt y a los prompts de validacion OCR; el rendimiento en otros dominios (fotografia realista, ilustracion Artistica, control geometrico) no esta documentado.
- El modelo esta entrenado para 512 px y NFE=4; la generacion a otras resoluciones o regimenes de pasos puede degradar la calidad.
- Riesgo de alucinacion visual: como cualquier modelo de texto a imagen, puede producir detalles, texto o composiciones no solicitados por el prompt.
- Sesgos: no se han publicado analisis de sesgos en la informacion disponible; el modelo base de SD3.5 puede heredar sesgos de sus datos de entrenamiento.
- Cobertura de idiomas: no disponible; la calidad del renderizado de texto con prompts en castellano u otros idiomas no esta verificada.
- El checkpoint sd35-rise-pickapic se exporta del paso 500, no del estado final del entrenamiento; no se detalla por que se elige ese paso ni su estabilidad a largo plazo.
- No se han publicado benchmarks frente a metodos competidores de destilacion ni frente a la inferencia estandar de SD3.5 Medium con el mismo conjunto de metricas.
- El repo tiene 0 descargas y 0 likes en el momento del registro; existe poca validacion comunitaria externa.

## Enlaces

- Hugging Face: https://huggingface.co/LiHuaMao-0810/RISE-DMD
- Modelo base: https://huggingface.co/stabilityai/stable-diffusion-3.5-medium
- Paper: https://arxiv.org/abs/2612.01483
- GitHub: https://github.com/LiHuaMao-0810/RISE-DMD-open
- Checksums de integridad: SHA256SUMS.txt en el repositorio de Hugging Face
