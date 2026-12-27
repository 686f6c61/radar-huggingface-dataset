# Izayoi-clows/PetMorph-weights

## Resumen

PetMorph-weights es el repositorio de pesos autoentrenados del proyecto PetMorph, un trabajo de curso de Deep Learning desarrollado por el usuario Izayoi-clows. Contiene dos artefactos complementarios para edicion de imagenes de mascotas y animales salvajes sobre Stable Diffusion 1.5: un ControlNet de borde Canny centrado en primer plano (`PetControlNet-FG`, 361,28 M de parametros) y un LoRA acoplado con conciencia de ControlNet de rango 16 (`Control-Aware Joint Pet-LoRA`, 3,189 M de parametros).

El problema que aborda es el conflicto de distribucion de caracteristicas que aparece al apilar de forma ingenua un LoRA con un ControlNet independiente. El LoRA se entrena de forma conjunta con dos flujos residuales de ControlNet congelados para evitar esa interferencia. El ControlNet se entrena desde cero sobre 9.527 pares imagen-texto de mascotas y fauna salvaje (37 razas de Oxford-IIIT Pet y 9 especies de AFHQ Wild).

Es relevante como ejemplo reproducible de entrenamiento de adaptadores ligeros de difusion en hardware de consumo: el ControlNet completo se entreno en 6.000 pasos (55,5 minutos) en una unica RTX 5070 de 12 GB, y el LoRA en 1.600 pasos (23,25 minutos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ControlNet (adaptador sobre Stable Diffusion 1.5) y LoRA rango 16 acoplado a ControlNet |
| Parametros totales | 361,28 M (PetControlNet-FG) + 3,189 M (LoRA r16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion, no de lenguaje; resolucion de entrenamiento no especificada) |
| Tipos de cuantizacion | no disponible (pesos en precision de entrenamiento, sin variantes GGUF/INT8 documentadas) |
| Idiomas soportados | no disponibles (prompts en texto, idioma de entrenamiento no documentado) |
| Licencia | MIT |
| Formato de pesos | safetensors (compatible con diffusers y peft) |

## Arquitectura y entrenamiento

`PetControlNet-FG` es un ControlNet de 361,28 M de parametros (aproximadamente 1,38 GB) condicionado por bordes Canny y orientado a primer plano. Se entreno desde cero sobre 9.527 pares imagen-texto combinando Oxford-IIIT Pet (37 razas) y AFHQ Wild (9 especies), durante 6.000 pasos en una RTX 5070 de 12 GB (55,5 minutos). El autor verifica la convergencia mediante el criterio de Sudden Convergence: la norma de Frobenius de `cond_out` paso de 0,000 a 8,408 y el Val FG-MSE bajo de 0,17332 a 0,15209.

`Control-Aware Joint Pet-LoRA` es un LoRA de rango 16 con 3,189 M de parametros (unos 12,2 MB). Se entreno de forma conjunta bajo dos flujos residuales de ControlNet congelados, en 1.600 pasos y 23,25 minutos. El objetivo explicito es resolver los conflictos de distribucion de caracteristicas que provoca el apilado independiente de LoRA y ControlNet. El modelo base de ambos artefactos es `stable-diffusion-v1-5/stable-diffusion-v1-5`.

## Capacidades

- Edicion y generacion de imagenes de mascotas y fauna salvaje condicionada por mapa de bordes Canny.
- Aplicacion de ControlNet con foco en el primer plano del sujeto animal.
- Aplicacion conjunta del LoRA y del ControlNet sin conflictos de distribucion de caracteristicas (formulacion control-aware).
- Carga mediante la libreria `diffusers` y `peft`.
- Descarga automatica integrada en el codigo del proyecto `core/engine.py` de `Izayoi-clows/PetMorph`.
- Soporte de prompts de texto mediante la tuberia de Stable Diffusion 1.5 (idiomas no documentados).
- No documentado: tool calling, agentes, generacion de codigo, vision en sentido inverso (comprension de imagen) o audio.

## Casos de uso

- Prototipado academico de adaptadores de difusion: reproducir el entrenamiento de un ControlNet de 361 M de parametros en una GPU de consumo de 12 GB y validar la convergencia con metricas como `cond_out` y FG-MSE.
- Investigacion sobre conflicto de adaptadores: usar el LoRA control-aware como referencia para estudiar como se comporta un LoRA entrenado bajo flujos de ControlNet congelados frente a un apilado ingenuo.
- Generacion controlada de retratos de mascotas: aplicar el ControlNet Canny sobre una foto de entrada para conservar la silueta del animal y reestilizar la imagen con un prompt de texto.
- Edicion de especies o razas: combinar el LoRA de dominio Pet (Oxford-IIIT Pet) con el ControlNet para modificar atributos manteniendo la estructura de bordes del sujeto.
- Generacion sintetica de fauna salvaje con control estructural: emplear AFHQ Wild como dominio cubierto para producir imagenes con contorno guiado y reducir necesidad de anotaciones manuales.
- Base para pipelines de aumento de datos: generar variaciones de imagenes de animales preservando el contorno para entrenar clasificadores de razas o especies.
- Docencia de difusion condicionada: demostrar el flujo completo ControlNet + LoRA con `diffusers` y `peft` y tiempos de entrenamiento medidos en hardware de consumo.

## Benchmarks y rendimiento

| Metrica | Valor inicial | Valor final | Contexto |
|---|---|---|---|
| Sudden Convergence (`cond_out` norma de Frobenius) | 0,000 | 8,408 | Entrenamiento de PetControlNet-FG, 6.000 pasos |
| Val FG-MSE | 0,17332 | 0,15209 | Validacion del ControlNet de primer plano |

No se han publicado resultados de benchmarks estandar (FID, CLIP score, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Los pesos suman unos 1,39 GB en precision de entrenamiento (1,38 GB ControlNet + 12,2 MB LoRA); al cargar sobre Stable Diffusion 1.5 completo en fp16 se requiere habitualmente un rango de 8-12 GB, pero el repositorio no documenta una cifra de inferencia.
- GPU recomendadas: no documentadas. El entrenamiento se realizo en una unica RTX 5070 de 12 GB.
- Cabe en GPU de consumo: el entrenamiento del ControlNet se completo en una RTX 5070 de 12 GB en 55,5 minutos; no se especifica una GPU minima para inferencia.
- Opciones de despliegue: `diffusers` y `peft` (librerias declaradas por el autor), con descarga automatica mediante `core/engine.py` del proyecto PetMorph. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros adaptador | Base | Licencia | Estado |
|---|---|---|---|---|
| PetMorph-weights (PetControlNet-FG + LoRA r16) | 361,28 M + 3,189 M | Stable Diffusion 1.5 | MIT | Pesos publicados, 0 descargas |
| ControlNet Canny estandar (lllyasviel) | no disponible en esta informacion | Stable Diffusion 1.5 | no disponible en esta informacion | no disponible |
| LoRA de dominio generico para animales | no disponible | Stable Diffusion 1.5 | no disponible | no disponible |

No hay datos de benchmarks comparativos en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- El autor lo declara explicitamente como proyecto de curso de Deep Learning (`Izayoi-clows/PetMorph`), no como modelo listo para produccion.
- El repositorio aparece con 0 descargas, 0 likes y tamano de 0,0 GB reportado por Hugging Face, lo que puede indicar que los ficheros no esten subidos o consolidados en el momento de la consulta.
- No hay benchmark de calidad generativa (FID, CLIP score, evaluacion cualitativa) publicado; el unico respaldo cuantitativo son las metricas de convergencia del entrenamiento.
- El dominio esta restringido a 37 razas de perro y gato (Oxford-IIIT Pet) y 9 especies de fauna salvaje (AFHQ Wild); el rendimiento fuera de ese dominio no esta documentado.
- El soporte de idiomas para los prompts no se especifica; el dataset de texto asociado no esta documentado en composicion ni idioma.
- Riesgo de artefactos y alucinacion visual propio de Stable Diffusion 1.5, no cuantificado en esta informacion.
- Sin datos sobre sesgos: no se documenta una evaluacion de sesgo de generacion ni de representacion de razas.
- La licencia MIT permite uso comercial de los pesos, pero la licencia y las restricciones del modelo base (`stable-diffusion-v1-5/stable-diffusion-v1-5`) deben respetarse por separado.
- La resolucion de entrenamiento y los hiperparametros completos no estan publicados en la model card.

## Enlaces

- Repositorio de pesos en Hugging Face: https://huggingface.co/Izayoi-clows/PetMorph-weights
- Proyecto PetMorph citado por el autor: `Izayoi-clows/PetMorph` (ruta de repositorio mencionada en la model card; no se proporciona URL directa)
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- No se han proporcionado enlaces adicionales a papers, blogs o demos en la informacion disponible.
