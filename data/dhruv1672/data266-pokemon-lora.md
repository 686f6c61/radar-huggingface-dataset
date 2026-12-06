# dhruv1672/data266-pokemon-lora

## Resumen

data266-pokemon-lora es un adaptador LoRA para Stable Diffusion 1.5 desarrollado por Dhruv Patel (Team 28) como parte del laboratorio DATA 266. Se trata de un ajuste fino ligero que modifica las capas de atencion del UNet de Stable Diffusion 1.5 para especializarlo en la generacion de ilustraciones con estilo Pokemon. No es un modelo de lenguaje ni un modelo de razonamiento: es un adaptador de difusion texto-a-imagen que se carga sobre los pesos congelados del modelo base.

El adaptador resuelve el problema de la especializacion estilistica con un coste computacional minimo: el run final (lora_r64_a64) entrena 12.754.944 parametros sobre un UNet de aproximadamente 860 millones, es decir, en torno al 1,5 % del total. El repositorio ocupa 0,4 GB e incluye varios runs de un barrido sistematico sobre rango y alpha, lo que lo convierte en un ejemplo didactico de experimentacion reproducible con LoRA.

Es relevante ahora por dos motivos. Primero, documenta de forma transparente un proceso completo de seleccion de hiperparametros con metricas objetivas (KID, CLIP score, LPIPS) y evaluacion humana a ciegas. Segundo, expone con honestidad las limitaciones tipicas de los adaptadores entrenados con captions automaticas cortas: buena captura de estilo, control de prompt moderado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre UNet de Stable Diffusion 1.5 (difusion latente, transformer convolucional) |
| Parametros totales | 12.754.944 parametros entrenables en el run final (lora_r64_a64); el modelo base SD 1.5 tiene aproximadamente 860 M en el UNet |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo texto-a-imagen); el encoder de texto CLIP admite hasta 77 tokens |
| Tipos de cuantizacion | no disponible en la model card; el ejemplo usa float16 |
| Idiomas soportados | no disponible; las captions de entrenamiento estan en ingles |
| Licencia | CreativeML OpenRAIL-M (heredada del modelo base) |
| Formato de pesos | safetensors de diffusers (adaptadores LoRA), cargables con `load_lora_weights` |
| Modelo base | stable-diffusion-v1-5/stable-diffusion-v1-5 (revision 451f4fe16113) |
| Resolucion de entrenamiento | 512 px |
| Tamano del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

El adaptador aplica descomposicion de bajo rango (LoRA) sobre las capas de atencion del UNet de Stable Diffusion 1.5, manteniendo congelados los pesos originales. El run publicado en la etiqueta v2.1 corresponde a lora_r64_a64: rango 64, alpha 64, con 12.754.944 parametros entrenables. El barrido completo explora rangos [4, 8, 16, 32, 64, 128] y distintas combinaciones de alpha, con ocho runs registrados en la model card.

Todos los runs comparten configuracion: 4000 pasos, batch efectivo 4x1, optimizador AdamW, learning rate 0,0001 con decaimiento coseno tras 200 pasos de calentamiento, EMA con decaimiento 0,999, min-SNR gamma 5.0, caption dropout 0.1, volteo horizontal y precision mixta. Los pesos publicados son los del EMA. El dataset es `reach-vb/pokemon-blip-captions` en la revision 3790f29981f7: 833 imagenes tras limpieza, divididas en 685 de entrenamiento, 64 de validacion y 84 de prueba con semilla 266; las copias recoloreadas de una misma ilustracion se mantienen en el mismo lado de la particion para evitar fuga de datos.

La innovacion metodologica destacable no esta en la arquitectura sino en el protocolo: barrido sistematico con seleccion por KID en validacion, verificacion en test con 20 prompts fijos y dos semillas, y evaluacion humana a ciegas con 25 pares contra el modelo base y tres evaluadores. La version v2.0 se descarto porque las imagenes bloqueadas por el safety checker se puntuaban como si fueran muestras validas, sesgando el ranking hacia rangos altos.

## Capacidades

- Generacion de imagenes texto-a-imagen con estilo de ilustracion Pokemon sobre Stable Diffusion 1.5.
- Transferencia de estilo: reproduce paletas, contornos y acabado propios del arte Pokemon.
- Composicion de criaturas nuevas a partir de descripciones textuales breves en ingles.
- Compatibilidad con el ecosistema diffusers: carga mediante `load_lora_weights`, con soporte de revisiones y subcarpetas por run.
- Posibilidad de combinar con otros LoRA o con el modelo base para modular la intensidad del estilo.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo de lenguaje.
- No tiene capacidades multilingues verificadas; las captions de entrenamiento estan en ingles.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Prototipado de arte conceptual para videojuegos: generar bocetos de criaturas con estetica Pokemon para iterar rapidamente sobre direccion artistica antes de encargar ilustracion final.
- Docencia y experimentacion con LoRA: el repositorio incluye configuracion exacta, barrido de hiperparametros y metricas, lo que lo convierte en material de referencia para ensenar ajuste fino eficiente en difusion.
- Generacion de assets para proyectos personales no comerciales: avatares, ilustraciones para mods o fan art, dado que la licencia y los derechos de los personajes restringen el uso comercial.
- Investigacion en evaluacion de modelos generativos: los resultados de KID, CLIP score y LPIPS con protocolo fijo permiten reproducir comparaciones metodologicas.
- Pruebas de pipelines de inferencia con adaptadores: util para validar integraciones de diffusers, gestion de revisiones y carga selectiva de subcarpetas en entornos de CI.
- Generacion de variaciones estilisticas controladas: combinando el adaptador con prompts y semillas fijas se pueden producir conjuntos coherentes de imagenes para estudios de percepcion visual.

## Benchmarks y rendimiento

Resultados de validacion del barrido (solo imagenes de validacion):

| Run | Rango | Alpha | Parametros entrenables | GPU-horas | Pico GPU (GiB) | val_kid | val_clip | val_flagged | Finalista |
|---|---|---|---|---|---|---|---|---|---|
| lora_r128_a128 | 128 | 128 | 25.509.888 | 0,2221 | 7,443 | 0,01655 | 31,856 | 19 | Si |
| lora_r64_a64 | 64 | 64 | 12.754.944 | 0,2223 | 7,150 | 0,01805 | 31,733 | 13 | Si |
| lora_r4_a4 | 4 | 4 | 797.184 | 0,2262 | 6,874 | 0,02197 | 32,841 | 9 | No |
| lora_r128_a64 | 128 | 64 | 25.509.888 | 0,2333 | 7,443 | 0,02242 | 27,641 | 42 | No |
| lora_r8_a8 | 8 | 8 | 1.594.368 | 0,2717 | 6,892 | 0,02490 | 32,810 | 11 | No |
| lora_r32_a32 | 32 | 32 | 6.377.472 | 0,2201 | 7,001 | 0,02517 | 32,349 | 13 | No |
| lora_r16_a16 | 16 | 16 | 3.188.736 | 0,2305 | 6,928 | 0,02523 | 32,484 | 11 | No |
| lora_r128_a256 | 128 | 256 | 25.509.888 | 0,2340 | 7,443 | 0,03134 | 32,999 | 6 | No |

Resultados en test (20 prompts fijos, semillas 0 y 1, DDIM 30 pasos, guidance 7,5):

| Modelo | kid | kid_std | clip_score | lpips_diversity | nsfw_flags | Imagenes puntuadas |
|---|---|---|---|---|---|---|
| base | 0,06483 | 0,00832 | 33,22 | 0,8412 | 0 | 40 |
| lora_r128_a128 | 0,02356 | 0,00590 | 32,024 | 0,7496 | 5 | 35 |
| lora_r64_a64 | 0,02031 | 0,00574 | 31,686 | 0,7487 | 6 | 34 |

Evaluacion humana a ciegas (25 pares, modelo final frente a base, mismo prompt y semilla, orden aleatorizado):

| Evaluador | Prefiere el modelo final: estilo | Prefiere el modelo final: ajuste al prompt |
|---|---|---|
| Dhruv | 22 / 25 | 14 / 25 |
| Rishitha | 18 / 25 | 18 / 25 |
| Evaluador 3 (externo) | 19 / 25 | 14 / 25 |
| Todos | 59 / 75 (78,7 %) | 46 / 75 (61,3 %) |

El KID se calcula con un maximo de 20 imagenes generadas por modelo, por lo que es ruidoso. Las imagenes bloqueadas por el safety checker se contabilizan en `nsfw_flags` y se excluyen de todas las metricas.

## Requisitos de hardware

- VRAM para inferencia: el modelo base SD 1.5 en float16 ocupa aproximadamente 4 GB; el adaptador anade unos 25 MB en el run final (12,75 M parametros a 16 bits). Con el pipeline completo en diffusers se recomienda un minimo de 6-8 GB.
- Entrenamiento: el pico maximo registrado en el barrido fue de 7,44 GiB, medido en NVIDIA A100-SXM4-40GB con PyTorch limitado a 15 GiB. Cabe en GPUs de 16 GB.
- GPUs recomendadas: A100 o H100 para entrenamiento por lotes; RTX 4090, RTX 3090, RTX 4080 o RTX 4070 Ti para inferencia y ajuste fino ligero.
- Cabe en GPUs de consumo: si, desde una RTX 3060 de 12 GB en adelante con comodidad; en 8 GB funciona la inferencia en float16.
- Opciones de despliegue: diffusers (metodo documentado), Automatic1111, ComfyUI y cualquier frontend que cargue LoRA en formato diffusers o safetensors compatible. No se documenta soporte nativo en llama.cpp, Ollama ni vLLM, que no aplican a difusion.
- Latencia y throughput: no disponibles en la model card; el coste de GPU-horas de entrenamiento fue de aproximadamente 0,22 h por run.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Base | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| data266-pokemon-lora (este) | LoRA de estilo | 12,75 M entrenables | SD 1.5 | 512 px | CreativeML OpenRAIL-M | Hugging Face |
| data266-pokemon-lora-r4 | LoRA de estilo | 797.184 entrenables | SD 1.5 | 512 px | CreativeML OpenRAIL-M | Hugging Face (mismo autor) |
| data266-pokemon-lora-r16 | LoRA de estilo | 3.188.736 entrenables | SD 1.5 | 512 px | CreativeML OpenRAIL-M | Hugging Face (mismo autor) |
| Stable Diffusion 1.5 (base) | Difusion texto-a-imagen | aproximadamente 860 M (UNet) | — | 512 px | CreativeML OpenRAIL-M | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a otros adaptadores de estilo Pokemon de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Las captions son automaticas (BLIP) y cortas, por lo que el adaptador aprende mejor el estilo que el control preciso del prompt; la evaluacion humana lo confirma (61,3 % de preferencia en ajuste al prompt frente a 78,7 % en estilo).
- Las imagenes de entrenamiento muestran una sola criatura sobre fondo blanco; escenas, multiples personajes y prompts fuera de dominio tienden a ese aspecto.
- Riesgo de sobreajuste estilistico: el adaptador puede forzar la estetica Pokemon incluso cuando el prompt pide otro estilo.
- El KID se calcula con un maximo de 20 imagenes por modelo, lo que introduce alta varianza en las metricas.
- El safety checker de Stable Diffusion bloqueo entre 5 y 6 de las 40 imagenes de test del modelo final, lo que reduce la muestra efectiva y senala cierto riesgo de contenido marcado.
- Licencia: el adaptador hereda CreativeML OpenRAIL-M, pero el dataset declara CC-BY-NC-SA-4.0 y los personajes son propiedad de sus titulares. El uso comercial queda restringido; el autor lo limita explicitamente a trabajo de curso no comercial.
- No hay verificacion de sesgos demograficos ni de idioma; el modelo solo se ha evaluado con prompts en ingles.
- La evaluacion humana usa 25 pares juzgados por tres personas, con dos miembros del equipo entre ellos; los 75 juicios no son 75 pares independientes.
- No se documentan cuantizaciones ni formatos GGUF; el uso previsto es float16 sobre diffusers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dhruv1672/data266-pokemon-lora
- Run r4: https://huggingface.co/dhruv1672/data266-pokemon-lora-r4
- Run r16: https://huggingface.co/dhruv1672/data266-pokemon-lora-r16
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Dataset de entrenamiento: https://huggingface.co/datasets/reach-vb/pokemon-blip-captions
- Licencia CreativeML OpenRAIL-M: https://huggingface.co/spaces/CompVis/stable-diffusion-license
- Documentacion de diffusers para LoRA: https://huggingface.co/docs/diffusers/using-diffusers/loading_adapters
