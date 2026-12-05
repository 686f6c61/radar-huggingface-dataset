# haoyuhsu/Unified-LDM-release

## Resumen

UNIFIED es un modelo de difusion latente que unifica codificacion, generacion y decodificacion de imagenes en un unico diffusion transformer con todos los pesos del backbone compartidos. Lo desarrollan Hao-Yu Hsu, Shenlong Wang y Alexander G. Schwing, de la University of Illinois Urbana-Champaign, y se publica bajo licencia MIT junto con el codigo de inferencia y entrenamiento. El modelo aborda el problema de la fragmentacion en los pipelines de difusion latente clasicos, donde un autoencoder preentrenado (VAE), un extractor de caracteristicas (tipo DINO) y un UNet o transformer de difusion se entrenan por separado; UNIFIED elimina esas dependencias y se entrena en una sola etapa sin supervision GAN.

El repositorio publica dos checkpoints de la variante UNIFIED-B: uno condicional por clase sobre ImageNet-1K a 256x256 (215M parametros, 200 epocas) y otro de texto a imagen a 512x512 (218M parametros), entrenado sobre BLIP3o-256 a 256x256 y afinado despues a 512x512. El encoder de texto es un Qwen3-0.6B congelado que se descarga en el primer uso. La relevancia actual del modelo esta en su propuesta arquitectonica: demuestra que un solo transformer puede asumir el rol de encoder, generador y decoder manteniendo resultados competitivos (gFID 2.08 e IS 314 en ImageNet 256x256) con un presupuesto de parametros muy contenido.

Conviene subrayar que el checkpoint de texto a imagen publicado es el previo al afinado con BLIP-3o-60K; la puntuacion GenEval de 0.87 que cita el paper corresponde al modelo despues de ese afinado, no a los pesos descargables. El modelo esta pensado para investigacion y prototipado, no como sustituto directo de generadores de imagen de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer unificado con pesos compartidos (encoder, generador y decoder en un solo backbone); flow matching |
| Parametros totales | 215M (ImageNet-1K 256x256) / 218M (texto a imagen 512x512) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; condicionamiento por clase o por embedding de texto) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en precision original; no se documentan variantes GGUF, FP8 ni int8) |
| Idiomas soportados | no disponible (el condicionamiento textual depende del encoder Qwen3-0.6B, pero no se documenta cobertura linguistica) |
| Licencia | MIT (pesos y codigo) |
| Formato de pesos | safetensors (pesos EMA) |

## Arquitectura y entrenamiento

UNIFIED se basa en un unico diffusion transformer que comparte todos los pesos del backbone entre las tres funciones del pipeline latente: codificar la imagen a un espacio latente, generar mediante difusion en ese espacio y decodificar de vuelta a pixeles. El entrenamiento se realiza en una sola etapa, sin autoencoder preentrenado, sin caracteristicas DINO y sin supervision GAN, lo que elimina las dependencias externas habituales en los modelos de difusion latente. El metodo de generacion es flow matching, y el muestreo condicional por clase usa un sampler adaptativo `dopri5` con escala de guia 2.0 aplicada en el intervalo t en [0.1, 1].

El checkpoint de ImageNet-1K se entrena durante 200 epocas a 256x256. El de texto a imagen se entrena primero sobre BLIP3o-256 a 256x256 y despues se afina a 512x512, con un encoder de texto Qwen3-0.6B congelado. Para texto a imagen el muestreo por defecto son 50 pasos Euler con escala de guia 6.0. Ambos ficheros contienen los pesos EMA. No se documentan en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO (no aplicables en un modelo de difusion de este tipo).

## Capacidades

- Generacion de imagenes condicional por clase sobre las 1.000 clases de ImageNet-1K a 256x256.
- Generacion de imagenes texto a imagen a 512x512 a partir de prompts en lenguaje natural, con el encoder Qwen3-0.6B congelado.
- Codificacion y decodificacion de imagenes con el mismo backbone que genera, gracias a los pesos compartidos.
- Muestreo con guia (classifier-free guidance) configurable: escala 2.0 en condicional por clase y 6.0 por defecto en texto a imagen.
- Muestreo adaptativo (`dopri5`) en el checkpoint de ImageNet y muestreo Euler de 50 pasos en texto a imagen.
- No se documenta soporte de tool calling, function calling, agentes, modo thinking, vision de entrada, audio ni otras modalidades.

## Casos de uso

- Investigacion en arquitecturas de difusion unificadas: el modelo permite estudiar el efecto de compartir pesos entre encoder, generador y decoder sin las complejidades de un VAE o un extractor DINO externos, partiendo de un codigo de entrenamiento reproducible en un solo stage.
- Generacion condicional por clase para evaluacion estandarizada: sirve para reproducir las metricas gFID e IS sobre ImageNet-1K 256x256 con los scripts de evaluacion del repositorio, util como baseline en papers de generacion.
- Prototipado de texto a imagen a baja resolucion: con 218M parametros y salida a 512x512, es adecuado para experimentar con prompts y pipelines de generacion en entornos con recursos limitados antes de escalar a modelos mayores.
- Aumento de datos sinteticos etiquetados: la generacion condicional por clase permite producir imagenes de clases concretas de ImageNet para ampliar datasets de entrenamiento de clasificadores, controlando la clase mediante el parametro `--classes`.
- Docencia y divulgacion: el tamano reducido y la licencia MIT facilitan usar el modelo en cursos y talleres para explicar flow matching, difusion latente y guia classifier-free sobre hardware modesto.
- Base para ablaciones arquitectonicas: al eliminar el autoencoder preentrenado, es un punto de partida limpio para comparar variantes de comparticion de pesos, objetivos de flow matching o estrategias de muestreo en trabajos academicos.
- Experimentos de edicion o reconstruccion de imagenes: al compartir el backbone entre codificacion y decodificacion, permite explorar tareas de reconstruccion latente dentro del mismo modelo, aunque el repositorio no documenta una API especifica para ello.

## Benchmarks y rendimiento

| Benchmark | Modelo / configuracion | Resultado |
|---|---|---|
| ImageNet-1K 256x256, gFID | UNIFIED-B, 50.000 muestras, sampler `dopri5`, guia 2.0 en t en [0.1, 1] | 2.08 |
| ImageNet-1K 256x256, IS | UNIFIED-B, mismas condiciones | 314 |
| GenEval | UNIFIED-B texto a imagen tras afinado con BLIP-3o-60K (segun el paper) | 0.87 |
| GenEval | Checkpoint publicado `unified_b_t2i512.safetensors` (previo al afinado) | no disponible |

No se han publicado en la informacion disponible resultados de benchmarks para el checkpoint de texto a imagen descargable ni comparaciones numericas con otros modelos en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 215-218M parametros en precision original, los pesos ocupan aproximadamente 0,9 GB en FP32 o unos 0,45 GB en FP16, a lo que hay que sumar el encoder de texto Qwen3-0.6B (unos 1,2 GB en FP16) y las activaciones del sampler.
- GPU recomendadas: no se especifican en la model card. Por tamano, cualquier GPU consumer con 8 GB o mas deberia poder ejecutar la inferencia; una RTX 4090 o una A100 ofrecerian margen amplio para lotes mayores.
- Cabe en GPU consumer: si, previsiblemente en tarjetas con 8-12 GB de VRAM, aunque el dato no esta confirmado por el autor.
- Opciones de despliegue: el repositorio oficial basado en Python y conda (`scripts/setup_env.sh`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un modelo de difusion de este tipo.
- Latencia y throughput: no disponibles. El muestreo texto a imagen usa 50 pasos Euler y el condicional por clase usa un sampler adaptativo `dopri5`, lo que condiciona el coste por imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UNIFIED-B (este modelo) | 215M / 218M | 256x256 y 512x512 | Diffusion transformer unificado, sin VAE ni DINO, flow matching | MIT | Pesos y codigo publicos |
| Modelos de difusion latente clasicos con VAE + UNet | variable, tipicamente cientos de millones a miles de millones | variable | Pipeline de dos etapas con autoencoder preentrenado | variable | variable |
| DiT (Diffusion Transformer) | variable segun variante | 256x256 y 512x512 en ImageNet | Transformer de difusion con autoencoder latente | variable | pesos publicos |

No se dispone en la informacion proporcionada de resultados numericos de modelos comparables medidos en las mismas condiciones, por lo que no es posible establecer una comparacion cuantitativa fiable. La comparativa anterior es cualitativa y se limita a la categoria arquitectonica.

## Limitaciones y advertencias

- El checkpoint de texto a imagen publicado es el previo al afinado con BLIP-3o-60K; el GenEval de 0.87 del paper no corresponde a los pesos descargables.
- No se documentan sesgos conocidos, pero al entrenarse sobre ImageNet-1K y BLIP3o-256 hereda los sesgos de esos datasets, incluida la representacion desequilibrada de clases y demografias.
- Riesgo de alucinacion visual y de fallo en el seguimiento de prompts complejos, especialmente en el checkpoint sin afinar; no hay metricas publicadas para este checkpoint.
- Cobertura linguistica del condicionamiento textual no documentada; el encoder Qwen3-0.6B puede degradar el rendimiento en idiomas distintos del ingles.
- Resolucion de salida limitada a 256x256 (condicional por clase) y 512x512 (texto a imagen); no se documenta soporte para resoluciones superiores.
- No hay soporte documentado de tool calling, agentes ni otras modalidades; no es un modelo de lenguaje y no debe usarse como tal.
- La licencia MIT permite uso comercial, pero el encoder de texto Qwen3-0.6B se descarga por separado y queda sujeto a su propia licencia, que debe verificarse antes de un despliegue comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere ausencia de validacion externa por la comunidad.
- No se documentan tecnicas de cuantizacion ni formatos alternativos de pesos, lo que limita el despliegue en entornos con restricciones de memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/haoyuhsu/Unified-LDM-release
- Project page: https://haoyuhsu.github.io/Unified-LDM/
- Paper (arXiv): https://arxiv.org/abs/2611.29064
- Codigo en GitHub: https://github.com/haoyuhsu/Unified-LDM
- Encoder de texto Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
