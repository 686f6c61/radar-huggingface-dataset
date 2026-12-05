# htdong/Loopy

## Resumen

Loopy es un conjunto de pesos LoRA para generación de vídeo texto-a-vídeo especializado en producir bucles perfectos (seamless loops), es decir, vídeos cuyo primer y último fotograma coinciden sin costuras visibles. Lo desarrolla el autor htdong y se publica bajo licencia Apache 2.0, con pesos distribuidos en formato safetensors y librería diffusers. Se apoya en el modelo base Wan-AI/Wan2.2-T2V-A14B, un modelo MoE de dos expertos de 14.000 millones de parámetros activos por rama, y añade un mecanismo denominado "anchored looping shift of positional embedding" descrito en el informe técnico arXiv:2608.23090.

La relevancia de Loopy está en que resuelve un problema clásico de los modelos de vídeo generativo: la discontinuidad en el punto de unión al reproducir un clip en bucle. En lugar de recurrir a post-procesado o a interpolación de fotogramas, el modelo modifica el desplazamiento de los embeddings posicionales para que la generación converja de forma natural al estado inicial. Además, soporta salida RGBA con transparencia semi-transparente, lo que lo hace útil para assets de videojuegos, stickers animados y elementos superpuestos en composición.

El repositorio ocupa 0,1 GB (solo los LoRA, no el modelo base), acumula 112 descargas y 7 likes desde su creación en agosto de 2026, y la inferencia requiere descargar por separado Wan2.2-T2V-A14B y los LoRA de destilación LightX2V de 4 pasos para ambas ramas de ruido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre Wan2.2-T2V-A14B (DiT/MoE de dos expertos, rama de alto ruido y rama de bajo ruido) |
| Parametros totales | no disponible (los LoRA publicados ocupan 0,1 GB; el modelo base Wan2.2-T2V-A14B tiene 14B activos por experto) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (generación de 53 fotogramas por defecto en la configuración de ejemplo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (los prompts admiten chino e inglés según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (high_noise.safetensors y low_noise.safetensors) |

## Arquitectura y entrenamiento

Loopy no es un modelo completo, sino un par de adaptadores LoRA (uno para la rama de alto ruido y otro para la de bajo ruido) que se aplican sobre Wan2.2-T2V-A14B, un transformer de difusión con arquitectura MoE de dos expertos. La innovación central es el "anchored looping shift of positional embedding": se desplazan los embeddings posicionales de forma anclada para que la trayectoria de generación cierre el bucle sobre el fotograma inicial, en lugar de depender de técnicas de post-procesado o de condicionamiento explícito del último fotograma. El resultado son transiciones sin costura en el límite del bucle y movimiento diverso dentro del clip.

El pipeline de inferencia combina tres piezas: el modelo base Wan2.2-T2V-A14B, los LoRA de destilación LightX2V de 4 pasos (rank 64, uno por rama de ruido) y los LoRA de Loopy. La generación se ejecuta con 4 pasos de muestreo, tamaño 832x480 y 53 fotogramas por defecto, mediante `torchrun` con FSDP sobre el DiT y el codificador T5, y paralelismo Ulysses de 8. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO; el informe técnico está referenciado en arXiv pero su contenido no se ha proporcionado.

## Capacidades

- Generación de vídeo texto-a-vídeo con bucles perfectos: el primer y el último fotograma coinciden sin discontinuidad visible.
- Salida RGB y RGBA con efectos semi-transparentes, útil para assets con canal alfa.
- Movimiento diverso dentro del clip, no limitado a movimientos triviales o estáticos.
- Prompts en chino e inglés.
- Control de estilo y tipo de plano mediante prompt (primer plano, plano medio, plano general).
- Inferencia por lotes a partir de un fichero de prompts en UTF-8, con un subdirectorio de salida por prompt.
- Compatible con el ecosistema diffusers y con el pipeline de Wan2.2.
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso, audio ni visión.

## Casos de uso

- Assets para videojuegos: generar fondos animados en bucle (nieve cayendo, nubes desplazándose, agua fluyendo) que se reproduzcan indefinidamente sin salto visible en el punto de unión, con la ventaja de que el bucle es nativo y no requiere recorte ni mezcla posterior.
- Stickers animados y emoticonos: la salida RGBA con transparencia semi-transparente permite generar personajes animados en bucle listos para superponer en aplicaciones de mensajería o redes sociales, como los stickers de Loopy que aparecen en la propia model card.
- Elementos de interfaz y decoración web: vídeos de fondo en bucle para páginas de producto, cabeceras o pantallas de carga, donde la continuidad perfecta evita el parpadeo al reiniciar el clip.
- Contenido para pantallas de señalización digital (digital signage): clips cortos en bucle para pantallas en tiendas, aeropuertos o museos, donde el vídeo se reproduce de forma continua durante horas y cualquier costura resulta perceptible.
- Prototipado rápido de animaciones para previsualización: generar variaciones en bucle de una escena a partir de un prompt y evaluar el movimiento antes de invertir en animación tradicional o 3D.
- Efectos ambientales para producción audiovisual: capas de nieve, lluvia, humo o partículas en bucle que se componen sobre metraje real, aprovechando el canal alfa para la mezcla.
- Demos y material promocional: clips cortos en bucle para presentaciones de producto o redes sociales, generados por lotes desde un fichero de prompts con la configuración de 4 pasos, que reduce el coste de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El modelo base Wan2.2-T2V-A14B es un MoE de 14B activos por experto, por lo que la inferencia completa requiere GPUs de datacenter; la configuración de ejemplo usa `torchrun --nproc_per_node=8` con FSDP y Ulysses de 8, lo que implica un nodo de 8 GPU.
- GPU recomendadas: no se especifican en la información disponible; por el tamaño del modelo base y el uso de FSDP con 8 procesos, se orienta a A100, H100 o GPUs de 80 GB en clúster.
- ¿Cabe en GPU de consumo? No hay datos que lo confirmen; con el modelo base de 14B activos y la necesidad de cargar dos ramas de ruido más tres pares de LoRA, es poco probable que quepa en una RTX 4090 de 24 GB sin cuantización agresiva, y no se documenta ninguna.
- Opciones de despliegue: el repositorio oficial de GitHub (WeChatCV/Loopy) con el script `generate_2.2_new.py` y el script `test.sh`; compatible con diffusers. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no aplican a modelos de difusión de vídeo.
- Latencia y throughput: no disponibles. La configuración de ejemplo usa 4 pasos de muestreo gracias a los LoRA de destilación LightX2V, lo que reduce el coste frente a los 50 pasos habituales, pero no se publican tiempos medidos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / duración | Bucle nativo | RGBA | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Loopy (htdong) | LoRA sobre Wan2.2-T2V-A14B (14B activos) | 53 fotogramas por defecto | Sí | Sí | Apache 2.0 | Hugging Face + GitHub |
| Wan2.2-T2V-A14B (Wan-AI) | 14B activos (MoE de dos expertos) | no disponible | No documentado | No documentado | no disponible en la información | Hugging Face |
| Alternativas de texto-a-vídeo con bucle | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada, por lo que la comparación se limita a la relación con el modelo base.

## Limitaciones y advertencias

- Los pesos publicados son únicamente LoRA: para usarlos hay que descargar por separado Wan2.2-T2V-A14B y los LoRA de destilación LightX2V, lo que añade dependencias y complejidad de despliegue.
- El modelo base es un MoE de dos expertos, por lo que se necesitan dos pares de LoRA (alto y bajo ruido) y una configuración de inferencia con FSDP y paralelismo Ulysses; no es un modelo de ejecución trivial en una sola GPU.
- Los prompts funcionan mejor con movimientos naturalmente periódicos o continuos (nieve, nubes, agua, animales caminando, objetos girando); escenas con movimiento no periódico pueden no cerrar bien el bucle.
- No se documentan sesgos conocidos, pero al ser un modelo de difusión de vídeo entrenado sobre datos no especificados, es probable que herede sesgos de representación del dataset del modelo base; no hay información para cuantificarlos.
- Riesgo de alucinación visual: como todo modelo generativo, puede producir artefactos, anatomías incorrectas o incoherencias temporales, especialmente en escenas complejas o con múltiples sujetos.
- No hay información sobre el número de tokens de entrenamiento, la composición del dataset ni el proceso de alineación, lo que dificulta evaluar su robustez en dominios específicos.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Wan2.2-T2V-A14B y de los LoRA de destilación LightX2V, que se distribuyen por separado y pueden tener términos propios.
- El repositorio tiene un volumen de descargas bajo (112) y pocos likes (7), por lo que la comunidad y el soporte son limitados.
- La model card referencia el informe técnico en arXiv, pero el enlace del badge apunta a un identificador genérico; conviene verificar la versión publicada antes de citarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/htdong/Loopy
- Modelo base Wan2.2-T2V-A14B: https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B
- Repositorio GitHub: https://github.com/WeChatCV/Loopy
- Página del proyecto: https://donghaotian123.github.io/Loopy/
- Informe técnico en arXiv: http://arxiv.org/abs/2608.23090
- LoRA de destilación LightX2V (alto ruido): https://huggingface.co/lightx2v/Wan2.2-Distill-Loras/blob/main/wan2.2_t2v_A14b_high_noise_lora_rank64_lightx2v_4step_1217.safetensors
- LoRA de destilación LightX2V (bajo ruido): https://huggingface.co/lightx2v/Wan2.2-Distill-Loras/blob/main/wan2.2_t2v_A14b_low_noise_lora_rank64_lightx2v_4step_1217.safetensors
- Repositorio Wan2.2: https://github.com/Wan-Video
