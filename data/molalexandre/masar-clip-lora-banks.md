# MolAlexandre/masar-clip-lora-banks

## Resumen

MASAR CLIP LoRA banks es una colección de doce bancos de adaptadores LoRA (PEFT) entrenados sobre el codificador de imagen de CLIP, publicada por MolAlexandre como material complementario del artículo *Let Expert Confidence Guide LoRA Merging: Margin-Aware Spectral Adaptation* (MASAR), con código en el repositorio Harvard-AI-and-Robotics-Lab/masar-merging. No es un modelo generativo de texto, sino un conjunto de expertos LoRA de visión que sirven como banco de pruebas para investigar el fusionado (merging) de adaptadores guiado por la confianza del experto.

Cada banco contiene ocho expertos, uno por tarea de clasificación de imágenes (Cars, DTD, EuroSAT, GTSRB, MNIST, RESISC45, SUN397 y SVHN), almacenados como adaptadores PEFT independientes con LoRA de rango 16 y alpha 16 aplicados a las proyecciones query, key, value y output de todos los bloques del codificador de imagen. Los bancos se diferencian por el backbone (ViT-B/32 o ViT-L/14), la función de pérdida (cross-entropy o CosFace) y la escala de logit o el margen CosFace, lo que permite estudiar cómo varía el margen de confianza de cada experto y cómo afecta al proceso de fusión.

Su relevancia es metodológica: proporciona pesos reproducibles para comparar técnicas de model merging (como KnOTS) en un escenario controlado de clasificación de imágenes con CLIP, con adaptadores de bajo coste computacional y licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (PEFT) sobre el codificador de imagen de CLIP ViT-B/32 y ViT-L/14; LoRA rank 16, alpha 16 en proyecciones query, key, value y output de todos los bloques |
| Parametros totales | No disponible (adaptadores LoRA de rango 16 sobre CLIP; el repositorio ocupa 0,7 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión; entrada de imagen a resolución nativa de CLIP) |
| Tipos de cuantizacion | No disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | No disponibles (modelo de imagen; cabeceras zero-shot con plantillas de prompt de KnOTS) |
| Licencia | MIT |
| Formato de pesos | safetensors (adapter_model.safetensors + adapter_config.json + training.json por experto) |

## Arquitectura y entrenamiento

El modelo base es CLIP de OpenAI en dos variantes: ViT-B/32 (patch 32) y ViT-L/14 (patch 14). Sobre el codificador de imagen se insertan adaptadores LoRA de rango 16 y alpha 16 en las proyecciones query, key, value y output de cada bloque del transformer de visión. Las cabeceras de clasificación son las cabeceras zero-shot congeladas de CLIP con las plantillas de prompt de KnOTS, construidas por `masar/clip.py` del repositorio de código.

Los expertos se entrenaron con la receta descrita en la sección B.1 del apéndice del artículo; entre bancos solo cambia la función de pérdida. Los doce bancos se organizan en dos backbones y varias configuraciones: para ViT-B/32, cinco bancos con cross-entropy (escalas de logit 10.000, 3.000, 1.000, 300 y 100) y tres con CosFace (escala 10.000 y márgenes 0,05, 0,10 y 0,20, estos dos últimos con tope de 0,8·gamma(y)); para ViT-L/14, dos bancos con cross-entropy (escalas 10.000 y 100) y dos con CosFace (escala 10.000 y márgenes 0,05 y 0,20 con tope 0,8·gamma(y)). Cada banco se nombra por el margen mediano m de sus expertos sobre una imagen sin etiquetar de su tarea.

La innovación técnica del trabajo es el uso del margen de confianza de cada experto para guiar la fusión espectral de los adaptadores LoRA (Margin-Aware Spectral Adaptation), en lugar de fusionar con pesos uniformes. El paquete incluye también los dos bancos públicos de KnOTS del artículo (`hoffman-lab/KnOTS-ViT-B-32_lora_R16_*` y `hoffman-lab/KnOTS-ViT-L-14_lora_R16_*`) como referencia.

## Capacidades

- Clasificación de imágenes zero-shot mediante CLIP con cabeceras congeladas y plantillas de prompt de KnOTS.
- Ocho tareas de clasificación cubiertas por los expertos: Cars, DTD (texturas), EuroSAT (imágenes satelitales), GTSRB (señales de tráfico), MNIST (dígitos), RESISC45 (escenas aéreas), SUN397 (escenas) y SVHN (números de calle).
- Adaptación específica por tarea mediante LoRA de bajo rango sobre el codificador de imagen.
- Fusión de adaptadores (model merging) guiada por el margen de confianza de cada experto, con doce configuraciones de pérdida y escala para estudiar el efecto del margen.
- No dispone de generación de texto, tool calling, razonamiento multi-paso ni capacidades de audio; es un conjunto de adaptadores de visión para investigación.

## Casos de uso

- Investigación en model merging: usar los doce bancos como banco de pruebas reproducible para comparar algoritmos de fusión de LoRA (media aritmética, TIES, KnOTS, MASAR) midiendo la precisión por tarea tras fusionar los ocho expertos.
- Estudio del efecto del margen de confianza: comparar bancos con cross-entropy frente a CosFace y distintas escalas de logit para analizar cómo el margen mediano de los expertos correlaciona con la calidad de la fusión.
- Clasificación de imágenes por dominio con un único backbone: desplegar el experto correspondiente (por ejemplo, EuroSAT para imágenes satelitales o GTSRB para señales de tráfico) sobre CLIP ViT-B/32 o ViT-L/14 sin reentrenar el backbone.
- Evaluación de técnicas de adaptación paramétrica eficiente (PEFT): medir el coste y la ganancia de LoRA de rango 16 sobre CLIP en ocho tareas diversas con un protocolo común.
- Reproducción de resultados académicos: validar los experimentos del artículo MASAR con los pesos publicados y las cabeceras zero-shot de KnOTS.
- Prototipado de sistemas de visión multi-tarea: cargar varios adaptadores sobre el mismo CLIP y seleccionar o fusionar expertos según la tarea, aprovechando que el backbone es compartido y los adaptadores son pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe la configuración de entrenamiento y la nomenclatura de los bancos (margen mediano m por banco), pero no incluye tablas de precisión ni comparativas numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio completo ocupa 0,7 GB, por lo que cada adaptador individual es de pocos megabytes y el backbone CLIP ViT-B/32 o ViT-L/14 domina el consumo (del orden de cientos de megabytes a unos pocos gigabytes según precisión).
- GPU recomendadas: cualquier GPU con soporte para CLIP y PEFT; ViT-B/32 cabe con holgura en GPUs consumer (por ejemplo, RTX 3060 o superiores) y ViT-L/14 requiere más memoria pero sigue siendo viable en GPUs consumer de gama alta.
- Cabe en GPU consumer: sí, especialmente la variante ViT-B/32.
- Opciones de despliegue: librería PEFT sobre PyTorch con CLIP de OpenAI; el repositorio de código (masar-merging) incluye `masar/clip.py` para construir las cabeceras zero-shot. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de adaptadores de visión.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Backbone | Adaptadores | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MASAR CLIP LoRA banks | CLIP ViT-B/32 y ViT-L/14 | 12 bancos × 8 expertos LoRA (r=16) | 8 tareas de clasificación de imagen | MIT | Hugging Face (MolAlexandre/masar-clip-lora-banks) |
| KnOTS ViT-B-32 LoRA R16 | CLIP ViT-B/32 | Banco LoRA de referencia del artículo KnOTS | 8 tareas | No disponible en la información | Hugging Face (hoffman-lab/KnOTS-ViT-B-32_lora_R16_*) |
| KnOTS ViT-L-14 LoRA R16 | CLIP ViT-L/14 | Banco LoRA de referencia del artículo KnOTS | 8 tareas | No disponible en la información | Hugging Face (hoffman-lab/KnOTS-ViT-L-14_lora_R16_*) |

## Limitaciones y advertencias

- No es un modelo de propósito general: solo cubre clasificación de imágenes en ocho tareas concretas y no ofrece generación de texto ni otras modalidades.
- Los bancos están pensados para investigación en merging; su uso en producción requeriría validar la precisión real por tarea, dato no publicado en la model card.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí existe riesgo de clasificación errónea fuera de la distribución de las ocho tareas de entrenamiento.
- Las cabeceras zero-shot dependen de las plantillas de prompt de KnOTS; cambios en las plantillas pueden alterar los resultados.
- La licencia MIT permite uso comercial, pero el modelo base CLIP de OpenAI tiene sus propias condiciones que deben respetarse.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso ni soporte.
- No se dispone de información sobre sesgos, idiomas ni cuantizaciones soportadas.

## Enlaces

- Hugging Face: https://huggingface.co/MolAlexandre/masar-clip-lora-banks
- Código del artículo MASAR: https://github.com/Harvard-AI-and-Robotics-Lab/masar-merging
- Bancos KnOTS ViT-B-32: https://huggingface.co/hoffman-lab/KnOTS-ViT-B-32_lora_R16_*
- Bancos KnOTS ViT-L-14: https://huggingface.co/hoffman-lab/KnOTS-ViT-L-14_lora_R16_*
- Modelo base CLIP ViT-B/32: https://huggingface.co/openai/clip-vit-base-patch32
- Modelo base CLIP ViT-L/14: https://huggingface.co/openai/clip-vit-large-patch14
