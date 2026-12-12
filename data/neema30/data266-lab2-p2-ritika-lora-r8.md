# neema30/data266-lab2-p2-ritika-lora-r8

## Resumen

`neema30/data266-lab2-p2-ritika-lora-r8` es un adaptador LoRA de rango 8 entrenado sobre el modelo de difusion texto-a-imagen Stable Diffusion 1.5. Lo publica Ritika Neema en el contexto del laboratorio DATA 266 (Lab 2, equipo 05) y su unico proposito es especializar el UNet del modelo base en el estilo grafico de Pokemon, a partir del dataset `reach-vb/pokemon-blip-captions`. No es un modelo de lenguaje ni un transformer autoregresivo: es un conjunto de pesos de bajo rango que se inyecta en las proyecciones de atencion del UNet.

El adaptador es deliberadamente minimo: 1.594.368 parametros entrenables, 1.200 pasos con batch efectivo de 4 y 13,78 minutos de entrenamiento en una A100 SXM4 de 40 GB. Se trata, por tanto, de un artefacto academico reproducible orientado a demostrar el flujo completo de entrenamiento y evaluacion de LoRA (KID, CLIP score, LPIPS), no de un modelo pensado para produccion.

Su relevancia practica es limitada pero clara como referencia: documenta con cifras concretas el coste computacional de un fine-tuning LoRA en difusion y ofrece una receta de carga explicita con PEFT (`LoraConfig(r=8, lora_alpha=8, target_modules=['to_q','to_k','to_v','to_out.0'])`). La licencia del dataset subyacente (CC BY-NC-SA 4.0) restringe el uso a fines no comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre UNet de Stable Diffusion 1.5 (difusion latente, text-to-image) |
| Parametros totales | 1.594.368 parametros entrenables en el adaptador; modelo base no disponible en el repo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; limitado por el tokenizador CLIP del modelo base, 77 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponibles; el prompt se procesa con el text encoder CLIP de SD 1.5 (predominantemente ingles) |
| Licencia | creativeml-openrail-m (adaptador); dataset de entrenamiento CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors`) |
| Rango LoRA / alpha | 8 / 8 |
| Modulos objetivo | `to_q`, `to_k`, `to_v`, `to_out.0` del UNet |
| DoRA | no (use_dora=False) |
| Resolucion de entrenamiento | 512 px |
| Optimizador / learning rate | AdamW / 0.0001 |
| Pasos / batch efectivo | 1200 / 4 (batch 2 x acumulacion 2) |
| Semillas de entrenamiento y split | 266 / 266 |
| Pico de memoria GPU | 2,55 GB en NVIDIA A100-SXM4-40GB |
| Tiempo de entrenamiento | 13,78 min (0,2297 GPU-horas) |

## Arquitectura y entrenamiento

El adaptador sigue el esquema clasico de LoRA para modelos de difusion: se congelan todos los pesos de Stable Diffusion 1.5 y se insertan matrices de descomposicion de bajo rango (r=8, alpha=8) en las proyecciones lineales de query, key, value y salida de las capas de atencion del UNet. No se entrena el text encoder ni el VAE. La carga se realiza con `peft.LoraConfig`, `pipe.unet.add_adapter(config)` y `set_peft_model_state_dict` sobre `adapter_model.safetensors`.

El entrenamiento usa el dataset `reach-vb/pokemon-blip-captions` (pares imagen-texto de Pokemon con leyendas generadas por BLIP), a resolucion 512, durante 1.200 pasos con batch efectivo de 4 y AdamW con learning rate 1e-4. No se documenta el numero total de tokens ni la composicion exacta del split, solo las semillas (266) para entrenamiento y particion. Tampoco se menciona RLHF, DPO ni ninguna innovacion de decodificacion; el interes tecnico esta en las metricas de evaluacion reportadas: KID frente al split de test con prompts in-domain (0,05443 +/- 0,00629), CLIP score medio de 0,3138 sobre 20 prompts x 2 semillas y LPIPS entre semillas de 0,7441.

## Capacidades

- Generacion de imagenes texto-a-imagen en el estilo grafico de Pokemon, condicionada por prompts en lenguaje natural.
- Especializacion estilistica: el adaptador modula la atencion del UNet para reproducir la estetica del dataset de entrenamiento.
- Composicion con el modelo base: puede cargarse y descargarse dinamicamente sobre SD 1.5 sin duplicar los pesos completos.
- Compatibilidad con el ecosistema Diffusers y PEFT para integrarse en pipelines existentes.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta razonamiento multi-paso ni agentes.
- Capacidades multilingues: no disponibles; hereda el comportamiento del text encoder CLIP de SD 1.5, con mejor rendimiento en ingles.
- No dispone de modo thinking, vision de entrada ni audio.

## Casos de uso

- Prototipado academico de fine-tuning LoRA: sirve como ejemplo reproducible de un pipeline completo (entrenamiento, KID, CLIP score, LPIPS) para cursos y laboratorios, dado su coste de 0,23 GPU-horas.
- Generacion de ilustraciones de estilo Pokemon para proyectos personales o de investigacion no comercial: el adaptador desplaza la distribucion de salida hacia la estetica del dataset.
- Banco de pruebas de carga de adaptadores con PEFT: permite validar la integracion `LoraConfig` + `add_adapter` + `set_peft_model_state_dict` en pipelines Diffusers.
- Experimentos de composicion de LoRAs: al ser un adaptador pequeno y de rango bajo, se puede combinar con otros adaptadores estilisticos para estudiar interferencias.
- Evaluacion de metricas de fidelidad en difusion: util para comparar KID y CLIP score entre distintos rangos o learning rates en un entorno controlado.
- Docencia sobre licencias de datos: ilustra el impacto de la licencia CC BY-NC-SA 4.0 del dataset en las restricciones de uso del modelo resultante.
- Generacion de assets para maquetas y demos internas sin animo comercial, siempre que se respete la clausula no comercial.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| KID vs split de test (prompts in-domain) | 0,05443 +/- 0,00629 | Menor es mejor |
| CLIP score | 0,3138 | 20 prompts x 2 semillas |
| LPIPS entre semillas | 0,7441 | Diversidad entre semillas |
| Pico de memoria GPU en entrenamiento | 2,55 GB | NVIDIA A100-SXM4-40GB |
| Tiempo de entrenamiento | 13,78 min (0,2297 GPU-horas) | 1200 pasos, batch efectivo 4 |

No se han publicado resultados comparativos frente a otros adaptadores o modelos en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: el adaptador anade unos pocos megabytes; el grueso corresponde a Stable Diffusion 1.5 completo (aproximadamente 4 GB en fp16 para UNet + VAE + text encoder).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM en fp16; una RTX 3060 de 12 GB o superior es suficiente. Para entrenamiento, el autor reporta 2,55 GB de pico en una A100 SXM4 de 40 GB, por lo que el entrenamiento cabe en GPUs consumer de gama media.
- Cabe en GPU consumer: si, incluidas RTX 3060, RTX 4060 Ti, RTX 4070 y superiores.
- Opciones de despliegue: Diffusers + PEFT (ruta oficial documentada), Automatic1111 WebUI, ComfyUI y otros frontends que acepten LoRAs en formato safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `neema30/data266-lab2-p2-ritika-lora-r8` | LoRA r8 sobre SD 1.5 | 1.594.368 entrenables | 512 px | creativeml-openrail-m (adaptador) + CC BY-NC-SA 4.0 (datos) | Hugging Face, 0 descargas |
| Stable Diffusion 1.5 (base) | Difusion latente completa | no disponible en la informacion | 512 px | creativeml-openrail-m | Ampliamente disponible |
| LoRA de estilo generico sobre SD 1.5 | Adaptador de bajo rango | Variable segun rango y modulos | 512 px | Depende del autor | Multiples en Hugging Face |

No se dispone de datos de benchmarks de los modelos alternativos en la informacion proporcionada, por lo que no es posible una comparacion cuantitativa de rendimiento.

## Limitaciones y advertencias

- Sesgo estilistico fuerte hacia el arte Pokemon; el rendimiento en prompts fuera de dominio es debil segun el propio autor.
- Riesgo de alucinacion visual: el adaptador puede forzar la estetica del dataset incluso cuando el prompt no la solicita.
- Restriccion de licencia: el dataset de entrenamiento es CC BY-NC-SA 4.0, por lo que el uso comercial del adaptador no esta permitido.
- La licencia del adaptador es creativeml-openrail-m, con las restricciones adicionales que esta impone sobre contenido y uso.
- Idioma: el text encoder CLIP de SD 1.5 esta optimizado para ingles; los prompts en castellano pueden degradar la fidelidad.
- Resolucion limitada a 512 px por el entrenamiento; no se documenta soporte para resoluciones superiores.
- Las salidas se filtraron con el safety checker de Stable Diffusion, pero no se garantiza ausencia de contenido inapropiado.
- Modelo de caracter academico con 0 descargas y 0 likes; no hay evidencia de validacion externa ni mantenimiento.
- No apto para tareas de lenguaje, codigo, matematicas ni agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/neema30/data266-lab2-p2-ritika-lora-r8
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Dataset de entrenamiento: https://huggingface.co/datasets/reach-vb/pokemon-blip-captions
- Repositorio de PEFT: https://github.com/huggingface/peft
- Repositorio de Diffusers: https://github.com/huggingface/diffusers
