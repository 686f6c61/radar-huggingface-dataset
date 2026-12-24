# arnabsanyal/chameleon

## Resumen

Chameleon es un cuantizador post-entrenamiento (PTQ) para modelos de difusion, desarrollado por Arnab Sanyal y Sandeep Chinchali y publicado en ICLR 2027 (arXiv 2609.33496). A diferencia de los metodos clasicos que fijan un formato numerico uniforme para todos los pesos y activaciones, Chameleon mantiene el ancho de bits fijo y elige el formato numerico (por ejemplo, punto fijo o coma flotante de baja precision) de forma dinamica por canal de pesos, y por capa de activacion y cubeta de timestep.

El repositorio `arnabsanyal/chameleon` no contiene pesos nuevos: es un indice de la coleccion de lanzamientos en Hugging Face, con los ficheros de calibracion y los registros de formatos elegidos para tres backbones publicos de generacion texto-a-imagen: Stable Diffusion XL base 1.0, SDXL-Turbo y PixArt-α XL-2 1024-MS. El modelo base indicado en la ficha de Hugging Face lista esos tres checkpoints, y la pipeline declarada es `text-to-image`.

Es relevante ahora porque propone una alternativa practica a la cuantizacion uniforme W8A8/W4A8 en modelos de difusion: en la Tabla 1 de la model card, Chameleon obtiene el mejor FID cuantizado en los tres backbones y en ambos anchos de bits, con mejoras notables en W4A8 (por ejemplo, FID 13.98 frente a 21.41 de Q-Diffusion en SDXL). La licencia es MIT y el repo principal pesa 0.0 GB, ya que los artefactos se han repartido en repositorios hijo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de formato dinamico sobre modelos de difusion (SDXL, SDXL-Turbo, PixArt-α); cuantizacion post-entrenamiento mixta por canal y por capa |
| Parametros totales | No disponible (no se publican pesos nuevos; depende del backbone) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W8A8 y W4A8, con formatos numericos elegidos dinamicamente por canal de pesos y por capa de activacion y cubeta de timestep |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Ficheros de calibracion (formatos de pesos y tabla de busqueda de activaciones) y registros de formatos; no se distribuyen pesos |
| Modelos base | stabilityai/stable-diffusion-xl-base-1.0, stabilityai/sdxl-turbo, PixArt-alpha/PixArt-XL-2-1024-MS |
| Tamano del repo | 0.0 GB |

## Arquitectura y entrenamiento

Chameleon es un metodo de cuantizacion post-entrenamiento pensado para modelos de difusion. Su innovacion es un adaptador de formato dinamico que, con el ancho de bits fijado (8 o 4 bits para pesos, 8 bits para activaciones), decide que formato numerico usar en cada canal de pesos y en cada capa de activacion, diferenciando ademas por cubeta de timestep. Esta granularidad permite asignar representaciones mas adecuadas a las regiones mas sensibles del modelo sin cambiar el coste en bits.

No se publican datos de entrenamiento adicionales ni proceso de ajuste fino: el metodo actua sobre checkpoints ya entrenados. Para dos de los backbones (SDXL y PixArt-α) se distribuyen ficheros de calibracion con los formatos de pesos y una tabla de busqueda de activaciones; para SDXL-Turbo el repositorio hijo registra los formatos elegidos en tiempo de carga y no requiere fichero de calibracion. El repositorio principal conserva `results/table1.json` con los resultados agregados.

## Capacidades

- Cuantizacion post-entrenamiento de modelos de difusion a W8A8 y W4A8.
- Seleccion dinamica de formato numerico por canal de pesos y por capa de activacion y cubeta de timestep.
- Aplicable a tres backbones de texto a imagen: SDXL (1024×1024, 50 pasos, CFG 7.5), SDXL-Turbo (512×512, 1 paso, sin CFG) y PixArt-α (1024×1024, 20 pasos, CFG 4.5).
- Generacion de imagenes a partir de texto heredada del backbone, no una capacidad propia de Chameleon.
- No soporta de forma documentada tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Reduccion de huella de memoria de SDXL en produccion: aplicar W8A8 o W4A8 con Chameleon para desplegar SDXL a 1024×1024 en GPUs con menos VRAM que los 16 bits, manteniendo el FID en 14.23 o 13.98 frente al 16.16 de FP16.
- Generacion interactiva con SDXL-Turbo: cuantizar a W4A8 un modelo de 1 paso para reducir el coste por imagen en servicios de baja latencia, con FID 21.29 frente al 21.63 de FP16.
- Pipeline de PixArt-α a 1024×1024: usar los ficheros de calibracion W4A8 para modelos de 20 pasos con CFG 4.5, donde Chameleon obtiene FID 22.24 frente al 23.53 de Q-DiT y 27.63 de FP16.
- Evaluacion de cuantizacion con protocolo reproducible: comparar FID y CLIP sobre las 24,576 imagenes de COCO-2014 del dataset `chameleon-coco-samples` frente a las filas FP16 y a metodos como Q-Diffusion, PTQ4DM, MixDQ o Q-DiT.
- Integracion en entornos de investigacion con calibracion personal: reutilizar el adaptador para importar los formatos elegidos por canal y capa en un fork del pipeline original, ya que los ficheros de calibracion son independientes del framework.
- Despliegue en entornos con restricciones de memoria en edge o servidores compartidos: el uso de 4 bits en pesos y 8 en activaciones permite servir varios modelos Diffusion cuantizados por GPU sin reentrenar, dado que la licencia MIT no impone restricciones comerciales.
- Reproduccion de los resultados de la Tabla 1: servir como base para replicar los experimentos de FID y CLIP con los checksums originales de los ficheros de calibracion.

## Benchmarks y rendimiento

Resultados de la Tabla 1 de la model card: clean-FID sobre COCO-2014 val y CLIP score frente a las captions generadoras, 24,576 imagenes por fila. Menor FID cuantizado por backbone y ancho de bits en negrita.

| Backbone | Metodo | Bits | FID | CLIP |
|---|---|---:|---:|---:|
| SDXL | FP16 | W16A16 | 16.16 | 26.88 |
| SDXL | Q-Diffusion | W8A8 | 14.70 | 26.77 |
| SDXL | PTQ4DM | W8A8 | 14.65 | 26.68 |
| SDXL | Chameleon | W8A8 | **14.23** | 26.70 |
| SDXL | Q-Diffusion | W4A8 | 21.41 | 26.27 |
| SDXL | PTQ4DM | W4A8 | 21.82 | 26.21 |
| SDXL | Chameleon | W4A8 | **13.98** | 26.66 |
| SDXL-Turbo | FP16 | W16A16 | 21.63 | 26.63 |
| SDXL-Turbo | MixDQ | W8A8 | 21.43 | 26.64 |
| SDXL-Turbo | Chameleon | W8A8 | **20.93** | 26.62 |
| SDXL-Turbo | MixDQ | W4A8 | 24.50 | 25.88 |
| SDXL-Turbo | Chameleon | W4A8 | **21.29** | 26.85 |
| PixArt-α | FP16 | W16A16 | 27.63 | 25.99 |
| PixArt-α | Q-DiT | W8A8 | 27.69 | 25.99 |
| PixArt-α | Chameleon | W8A8 | **24.33** | 25.81 |
| PixArt-α | Q-DiT | W4A8 | 23.53 | 25.73 |
| PixArt-α | Chameleon | W4A8 | **22.24** | 26.09 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Depende del backbone y de la cuantizacion aplicada (W8A8 o W4A8 sobre SDXL, SDXL-Turbo o PixArt-α).
- GPU recomendadas: no disponible; el repositorio no publica perfiles de latencia ni recomendaciones de hardware.
- Encaje en GPU de consumo: no disponible de forma documentada, aunque la cuantizacion a 4/8 bits reduce la huella respecto a los checkpoints de 16 bits.
- Opciones de despliegue: no disponible; los repositorios solo contienen ficheros de calibracion y registros de formatos, sin configuracion de vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones en la model card.

## Comparativa con modelos similares

| Modelo / Metodo | Backbone de referencia | Bits | FID (SDXL) | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| Chameleon | SDXL, SDXL-Turbo, PixArt-α | W8A8 / W4A8 | 14.23 / 13.98 | MIT | Repos en Hugging Face y codigo en GitHub |
| Q-Diffusion | SDXL | W8A8 / W4A8 | 14.70 / 21.41 | No disponible | Comparativa citada en la Tabla 1 |
| PTQ4DM | SDXL | W8A8 / W4A8 | 14.65 / 21.82 | No disponible | Comparativa citada en la Tabla 1 |
| MixDQ | SDXL-Turbo | W8A8 / W4A8 | 21.43 / 24.50 | No disponible | Comparativa citada en la Tabla 1 |
| Q-DiT | PixArt-α | W8A8 / W4A8 | 27.69 / 23.53 | No disponible | Comparativa citada en la Tabla 1 |

No se publican en la informacion disponible comparativas con otros checkpoints cuantizados de los mismos backbones, ni parametros, contexto o disponibilidad de los metodos rivales mas alla de su inclusión en la tabla de resultados.

## Limitaciones y advertencias

- El repositorio principal no contiene pesos: es un indice y aloja `results/table1.json`; los ficheros de calibracion estan en los repositorios hijo.
- La generacion de imagenes depende del backbone original; Chameleon no aporta capacidades nuevas de texto, vision ni razonamiento.
- No se documentan sesgos del metodo ni de los modelos de difusion subyacentes; los sesgos de SDXL o PixArt-α no se corrigen.
- Riesgo de alucinacion no medido: solo se reportan FID y CLIP, que no capturan fidelidad semantica detallada ni errores de contenido.
- Degradacion potencial con formatos muy agresivos: aunque W4A8 mejora a los competidores en la tabla, los resultados provienen de un unico conjunto de evaluacion (COCO-2014) y de un numero limitado de prompts.
- Compatibilidad: el uso de los formatos elegidos exige herramientas que interpreten el adaptador; no hay kernels, scripts ni soporte publicado en el repositorio de Hugging Face.
- Restricciones de licencia: MIT, sin restricciones comerciales declaradas; no obstante, deben respetarse las licencias de los backbones (SDXL, SDXL-Turbo y PixArt-α), no incluidas en esta ficha.
- No hay datos de idiomas, sesgo, latencia ni requisitos de hardware; no use la ficha para dimensionar infraestructura sin validar con pruebas propias.
- Las referencias a arXiv 2609.33496 e ICLR 2027 corresponden a la informacion proporcionada; verifique su disponibilidad antes de citarlas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/arnabsanyal/chameleon
- Coleccion Chameleon: https://huggingface.co/collections/arnabsanyal/chameleon-6b24f227116c0ba77d4fa619
- Repositorio Chameleon-stable-diffusion-xl-base-1.0: https://huggingface.co/arnabsanyal/Chameleon-stable-diffusion-xl-base-1.0
- Repositorio Chameleon-sdxl-turbo: https://huggingface.co/arnabsanyal/Chameleon-sdxl-turbo
- Repositorio Chameleon-PixArt-XL-2-1024-MS: https://huggingface.co/arnabsanyal/Chameleon-PixArt-XL-2-1024-MS
- Dataset chameleon-coco-samples: https://huggingface.co/datasets/arnabsanyal/chameleon-coco-samples
- Paper arXiv: https://arxiv.org/abs/2609.33496
- OpenReview (ICLR 2027): https://openreview.net/forum?id=mRLcwDPSTy
- Pagina del proyecto: https://arnabsanyal.com/iclr2027/chameleon.html
- Codigo en GitHub: https://github.com/arnabsanyal/Chameleon
- Modelo base SDXL: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
- Modelo base SDXL-Turbo: https://huggingface.co/stabilityai/sdxl-turbo
- Modelo base PixArt-α: https://huggingface.co/PixArt-alpha/PixArt-XL-2-1024-MS
