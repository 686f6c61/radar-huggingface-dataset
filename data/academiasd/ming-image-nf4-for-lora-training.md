# AcademiaSD/Ming-Image-NF4-for-LoRA-Training

## Resumen

Ming-Image-NF4-for-LoRA-Training es una conversion cuantizada en NF4 del modelo de generacion de imagenes inclusionAI/Ming-Image-0.1-Design, publicada por AcademiaSD. No se trata de un modelo nuevo ni de un lanzamiento oficial de inclusionAI: es un paquete de pesos reempaquetados para que el entrenador AcademiaSD LoRAlab Trainer Studio pueda descargarlos y entrenar adaptadores LoRA sobre GPUs NVIDIA de consumo. El modelo original es un text-to-image especializado en diseno visual con texto denso (carteles, interfaces, infografias) y salida RGBA con fondos transparentes.

El paquete reduce el tamano de 52,9 GB a 16,2 GB combinando cuantizacion NF4 de bitsandbytes con doble cuantizacion sobre el transformer de difusion de 6B parametros y sobre el codificador de prompts BailingMM2 MoE. El transformer mantiene en BF16 los embedders, la modulacion adaLN, el cap embedder, la capa final y las normas, mientras que 238 capas lineales de atencion y MLP quedan en NF4. El VAE, el scheduler, el tokenizer y los modulos de proyeccion permanecen sin cambios.

La relevancia actual es practica: permite entrenar LoRAs de Ming-Image en hardware de consumo con un consumo medido de unos 3,4 GB de VRAM para el DiT NF4 y unos 3,5 segundos por paso a rango 8 y 768x768 en una RTX 5080. Para inferencia, el autor recomienda usar los pesos originales de inclusionAI, ya que este repositorio no esta pensado para cargarse directamente en diffusers ni en ComfyUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DiT) de 30 bloques con atencion y MLP, mas codificador de prompts BailingMM2 MoE con torre de vision, connector de 6 capas, VAE de 16 canales RGBA y scheduler FlowMatchEuler |
| Parametros totales | 6B en el transformer de difusion; parametros del MLLM no disponibles |
| Parametros activos | no disponible (el MLLM es MoE, pero no se especifica el numero de parametros activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NF4 con doble cuantizacion (bitsandbytes) en el transformer y en el MLLM; BF16 en connector, embedders, adaLN, cap embedder, capa final y normas; FP32 en modulos de proyeccion y query tokens |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors; el transformer no es un checkpoint diffusers estandar sino una cache pre-cuantizada con un archivo por capa, index.json y metadata.json |

## Arquitectura y entrenamiento

El modelo base Ming-Image-0.1-Design combina un codificador de prompts multimodal BailingMM2 MoE (denominado "thinker" en la model card) con una torre de vision y un connector de 6 capas que refina 256 query tokens aprendidos. La salida del codificador alimenta un transformer de difusion de 6B parametros con 30 bloques, que genera latentes decodificados por un autoencoder de 16 canales con soporte RGBA. El scheduler es FlowMatchEuler. La generacion se realiza a 1024x1024 o 2048x2048, resoluciones para las que fue entrenado; 512 y 768 quedan fuera de distribucion.

En esta conversion, el MLLM se guarda como checkpoint de transformers con su quantization_config en NF4 y produce embeddings de prompt identicos bit a bit a los del original en BF16 cuando se carga en GPU. El transformer se almacena como cache pre-cuantizada: 238 capas en NF4 y 38 tensores en BF16. El connector se convierte de FP32 a BF16 y el resto de modulos queda intacto. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo original.

## Capacidades

- Generacion de imagenes text-to-image orientada a diseno visual con texto denso: carteles, interfaces de usuario, infografias y composiciones graficas.
- Salida RGBA con soporte de fondos transparentes mediante el autoencoder de 16 canales.
- Entrenamiento de adaptadores LoRA sobre el transformer de difusion, con exportacion en formato PEFT/diffusers (prefijo transformer., pesos lora_A y lora_B y alpha por capa).
- Soporte de LoKr ademas de LoRA en el entrenador asociado.
- Pre-cacheado de condiciones mediante el MLLM congelado, que incluye torre de vision y tokenizer.
- Soporte bilingue limitado a ingles y chino.
- No soporta descomposicion por capas ni LoRAs de edicion en esta version; solo diseno text-to-image.
- No dispone de adaptador turbo ni de destilacion para Ming-Image.

## Casos de uso

- Entrenamiento de LoRAs de estilo grafico en GPU de consumo: el paquete permite ajustar el DiT con unos 3,4 GB de VRAM en NF4, lo que hace viable iterar estilos de carteleria o plantillas de UI en tarjetas como la RTX 5080.
- Creacion de plantillas de diseno corporativo: entrenar un LoRA con captions en formato JSON estilo Figma (canvas_settings y layers) para generar variaciones coherentes de posters e infografias con la marca.
- Generacion de recursos de interfaz con fondo transparente: la salida RGBA permite producir elementos de UI aislados listos para componer en herramientas de diseno.
- Prototipado rapido de carteles con texto integrado: el modelo base esta especializado en texto denso, por lo que un LoRA puede fijar tipografias y jerarquias visuales concretas.
- Investigacion en cuantizacion para difusion: el paquete documenta la similitud coseno de la velocidad predicha (0,974 frente a BF16), lo que sirve para estudiar el impacto de NF4 en el entrenamiento de adaptadores.
- Automatizacion de pipelines de generacion de material grafico en produccion: una vez entrenado el LoRA, se exporta en PEFT/diffusers y se carga en el entrenador o en loaders compatibles con el DiT de Ming-Image.
- Docencia y experimentacion con bajo presupuesto: el pre-cacheado del MLLM pico en unos 11,6 GB, lo que permite separar la fase costosa de preparacion de condiciones del entrenamiento ligero del DiT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos medidos que aporta la model card son de eficiencia y fidelidad de la cuantizacion:

| Metrica | Valor |
|---|---|
| Similitud coseno de la velocidad predicha (NF4 vs BF16) | 0,974 |
| VRAM del DiT NF4 en carga | ~3,4 GB |
| Pico de VRAM del MLLM durante pre-cacheado | ~11,6 GB |
| Tiempo por paso (RTX 5080, rango 8, 768x768) | ~3,5 s |
| Tamano del repositorio | 16,2 GB (original: 52,9 GB) |

## Requisitos de hardware

- VRAM para entrenamiento del DiT: aproximadamente 3,4 GB en NF4, segun medicion del autor.
- VRAM para pre-cacheado de condiciones: pico de unos 11,6 GB con el MLLM en NF4.
- GPU recomendadas: RTX 5080 verificada por el autor; tarjetas consumer NVIDIA con al menos 12 GB para el pre-cacheado y 4-6 GB para el entrenamiento del DiT.
- Cabe en GPU de consumo: si, al menos en la RTX 5080 documentada.
- Opciones de despliegue: AcademiaSD LoRAlab Trainer Studio (entrenamiento); para inferencia se recomienda usar los pesos originales de inclusionAI. diffusers y ComfyUI no cargan directamente este paquete.
- Latencia y throughput: unos 3,5 segundos por paso a rango 8 y 768x768 en RTX 5080; no se documenta throughput de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ming-Image-NF4-for-LoRA-Training | 6B (DiT) | no disponible | Entrenamiento LoRA cuantizado de text-to-image con texto denso y RGBA | MIT | Hugging Face (AcademiaSD) |
| inclusionAI/Ming-Image-0.1-Design | 6B (DiT) | no disponible | Text-to-image original en BF16/FP32 | MIT | Hugging Face (inclusionAI) |
| Alternativas de text-to-image con texto denso | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que la comparativa se limita al modelo original y a esta conversion.

## Limitaciones y advertencias

- No es un lanzamiento oficial de inclusionAI; el credito del modelo corresponde al equipo original y este repositorio solo cambia el formato de almacenamiento.
- No esta pensado para inferencia: diffusers y ComfyUI no cargan directamente el transformer pre-cuantizado; para generar imagenes hay que usar los pesos originales.
- Solo soporta entrenamiento de LoRA (y LoKr) sobre el DiT; el MLLM, el connector y los modulos de proyeccion estan congelados.
- Solo cubre diseno text-to-image; no hay soporte de descomposicion por capas ni de LoRAs de edicion.
- No existe adaptador turbo ni destilado para Ming-Image, por lo que no se puede acelerar la generacion por esa via.
- Resoluciones de 512 y 768 estan fuera de distribucion; el modelo se entrena a 1024x1024 o 2048x2048.
- La cuantizacion NF4 introduce una desviacion medible (similitud coseno 0,974 en la velocidad predicha), lo que puede afectar a la fidelidad del ajuste fino.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion y sesgos del modelo base no documentados en la informacion disponible.
- La licencia MIT se hereda del modelo original, pero el autor no ofrece garantias de ningun tipo ("as is").

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AcademiaSD/Ming-Image-NF4-for-LoRA-Training
- Modelo original: https://huggingface.co/inclusionAI/Ming-Image-0.1-Design
- Repositorio GitHub del modelo original: https://github.com/inclusionAI/Ming-Image
- Entrenador AcademiaSD LoRAlab Trainer Studio: https://github.com/AcademiaSD/AcademiaSD_LoRAlab-TrainerStudio
- Script de conversion: scripts/convert_nf4_mingimage.py en el repositorio del entrenador
- YouTube: https://www.youtube.com/@Academia_SD
- Discord: https://discord.gg/Syuaduy678
- Ko-Fi: https://ko-fi.com/academiasd
