# bsq532087/LWD

## Resumen

LWD (Learning When to Denoise) es un modelo de difusion latente para generacion de imagenes condicionada por clase, desarrollado por Bingshuo Qian y Xiang Cheng y presentado en NeurIPS 2026. Se trata de los pesos EMA del denoiser LightningDiT-XL/1, con 675 millones de parametros, entrenado sobre ImageNet 256×256 con un esquema de planificacion asincrona aprendida entre representaciones semanticas y de textura. El modelo no es un generador de imagenes de uso general, sino un checkpoint de investigacion orientado a demostrar una tecnica de entrenamiento mas eficiente.

La contribucion principal es el aprendizaje de cuando aplicar ruido y cuando denoisar sobre dos representaciones latentes distintas (una semantica, tipo SemVAE, y otra de textura), en lugar de usar una unica planificacion sincrona. Esto permite reducir el coste de entrenamiento manteniendo calidad de muestreo competitiva en FID sobre ImageNet. El checkpoint publicado se libera bajo licencia MIT y esta pensado para reproducir los resultados del paper, no como modelo de produccion.

El repositorio ocupa 8,2 GB e incluye tres checkpoints con distintos presupuestos de entrenamiento (400K, 1M y 3M iteraciones), junto con las estadisticas de normalizacion de latentes necesarias para decodificar muestras. La relevancia actual radica en su enfoque de flow matching con planificacion asincrona, una linea de investigacion activa para abaratar el entrenamiento de modelos de difusion a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (LightningDiT-XL/1) con flow matching y planificacion asincrona semantica-textura |
| Parametros totales | 675M (denoiser) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; modelo de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt) con diccionario `{'ema': state_dict, 'fixed_convex_raw_a': [...]}` |

## Arquitectura y entrenamiento

El denoiser es un transformer de difusion basado en LightningDiT-XL/1, con 675M de parametros, que opera sobre latentes de dos representaciones: una semantica generada por un encoder SemVAE (heredado de SFD) y una de textura derivada de un VAE tipo SD-VAE f16-d32. La innovacion es una planificacion asincrona aprendida que decide en cada paso que representacion se ruidifica y se denoisifica, en lugar de aplicar una planificacion unica y sincrona. La planificacion aprendida se almacena junto a los pesos en el campo `fixed_convex_raw_a` y se aplica automaticamente desde `inference.py`.

El entrenamiento se realizo sobre ImageNet 256×256 en configuracion condicional por clase, con tres presupuestos: 400K iteraciones (aprox. 80 epocas) en GPU B200, 1M iteraciones (aprox. 200 epocas) en B200 y 3M iteraciones (aprox. 600 epocas) en GPU H200. No se especifica en la informacion disponible el numero total de tokens de entrenamiento ni si se aplico RLHF o DPO (no aplica a un modelo de difusion). Se publican pesos EMA, y la evaluacion usa FID-50K con muestras balanceadas por clase y la suite ADM.

## Capacidades

- Generacion de imagenes condicionada por clase sobre ImageNet 256×256 (1000 clases).
- Muestreo con guiado por AutoGuidance, con pesos de guiado reportados (w=1.5 y w=1.3).
- Muestreo sin guiado (unguided) con FID reportado.
- Planificacion de denoising asincrona aprendida, aplicada automaticamente en inferencia.
- Decodificacion de latentes de textura mediante estadisticas de normalizacion incluidas (`latents_stats.pt`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision de entrada ni audio.
- No es un modelo multilingue ni de texto: no genera lenguaje.

## Casos de uso

- Reproduccion de resultados de investigacion: cargar los checkpoints `xl_400k.pt`, `xl_1m.pt` o `xl_3m.pt` y ejecutar `inference.py` para verificar los FID reportados en el paper.
- Estudio de planificaciones de ruido asincronas: usar el campo `fixed_convex_raw_a` para analizar como se distribuye el esfuerzo de denoising entre representacion semantica y de textura.
- Base para experimentos de eficiencia de entrenamiento: comparar los tres presupuestos (400K, 1M, 3M iteraciones) para medir la relacion coste-calidad en FID.
- Generacion de imagenes de ImageNet para aumentacion de datos controlada por clase, util en entornos de investigacion donde se necesita un generador con FID conocido.
- Punto de partida para fine-tuning en dominios especificos: el backbone LightningDiT y la planificacion aprendida pueden adaptarse a otros datasets condicionales.
- Referencia comparativa en papers de difusion: usar los FID publicados (2,87 / 2,37 / 2,14 sin guiado) como linea base frente a nuevos esquemas de entrenamiento.
- Docencia y divulgacion: ilustrar flow matching con multiples representaciones latentes en cursos de generacion.

## Benchmarks y rendimiento

Resultados reportados en la model card (FID-50K, ImageNet 256×256, suite ADM):

| Checkpoint | Presupuesto | FID sin guiado | FID AutoGuidance (w) |
|---|---|---|---|
| `xl_400k.pt` | 400K iter (aprox. 80 epocas) | 2,87 | 1,14 (1,5) |
| `xl_1m.pt` | 1M iter (aprox. 200 epocas) | 2,37 | 1,05 (1,5) |
| `xl_3m.pt` | 3M iter (aprox. 600 epocas) | 2,14 | 1,02 (1,3) |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de lenguaje, ya que no aplican a este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 675M de parametros en precision completa el denoiser requiere del orden de 3 GB solo para pesos, mas el decodificador SD-VAE f16-d32 y los latentes intermedios.
- GPU recomendadas: el entrenamiento se realizo en NVIDIA B200 y H200. Para inferencia se recomienda una GPU con al menos 16-24 GB de VRAM por comodidad, aunque no se especifica el minimo.
- Cabe en GPU de consumo: previsiblemente si en RTX 3090/4090 (24 GB) y posiblemente en GPUs de 12-16 GB, aunque no hay confirmacion en la informacion disponible.
- Opciones de despliegue: el repositorio de codigo usa `inference.py` con configuraciones YAML; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a difusion).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | FID ImageNet 256 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LWD (LightningDiT-XL/1) | 675M | no aplica | 2,14 sin guiado (3M iter) | MIT | Hugging Face |
| LightningDiT-XL/1 (base) | 675M | no aplica | no disponible en esta ficha | MIT (proyecto original) | GitHub hustvl |
| SFD (SemVAE) | no disponible | no aplica | no disponible en esta ficha | ver proyecto original | GitHub yuemingPAN |

No se dispone en la informacion proporcionada de cifras comparables de otros modelos de difusion para una tabla mas amplia; se indica "no disponible" en los campos sin datos confirmados.

## Limitaciones y advertencias

- Modelo de investigacion: no esta disenado para generacion de imagenes de uso general, sino para ImageNet 256×256 condicionado por clase.
- Requiere componentes externos: el decodificador SD-VAE f16-d32 y, para AutoGuidance, un modelo debil LightningDiT-B entrenado con la misma planificacion y estadisticas de latentes.
- Sin soporte de texto ni de prompts en lenguaje natural: la condicion es una etiqueta de clase de ImageNet.
- Riesgo de sesgos: al entrenarse solo con ImageNet, hereda los sesgos de representacion de ese dataset (clases, demografia y contextos limitados).
- Riesgo de alucinacion visual: como todo modelo generativo, puede producir imagenes plausibles pero incorrectas respecto a la clase solicitada.
- Sin garantias de produccion: no hay datos de latencia, throughput ni robustez fuera del benchmark FID.
- Restricciones de licencia: el codigo y pesos se liberan bajo MIT, pero el backbone LightningDiT y el setup SemVAE/SFD tienen sus propias licencias que deben respetarse.
- Dependencia de la planificacion aprendida: los pesos no funcionan correctamente sin el campo `fixed_convex_raw_a` y las estadisticas de normalizacion incluidas.
- Fecha de creacion y actualizacion del repositorio (2026) coherente con la publicacion en NeurIPS 2026; verificar vigencia de enlaces.

## Enlaces

- Hugging Face: https://huggingface.co/bsq532087/LWD
- Paper (arXiv): https://arxiv.org/abs/2606.19662
- Codigo: https://github.com/bsq532087/LWD
- LightningDiT (backbone): https://github.com/hustvl/LightningDiT
- SFD (SemVAE): https://github.com/yuemingPAN/SFD
