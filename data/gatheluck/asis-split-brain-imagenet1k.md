# gatheluck/asis-split-brain-imagenet1k

## Resumen

Split-Brain es un codificador de visión auto-supervisado desarrollado por el equipo Vision Model Baselines de gatheluck, presentado en el trabajo "Revisiting Vision Model Baselines in the Deep Learning Era". Se trata de una arquitectura de dos ramas de estilo AlexNet que procesa por separado el canal de luminancia (L) y los canales de cromaticidad (ab) del espacio de color CIE Lab, concatenando las salidas promediadas espacialmente de ambas ramas para producir un vector de 512 características. El modelo está pensado como línea base (baseline) para investigación en aprendizaje auto-supervisado y extracción de características visuales.

El modelo se entrenó sobre ImageNet-1K y se evaluó mediante una sonda lineal (linear probe), alcanzando un 11,616 % de precisión top-1 en la figura 2 (versión v45) del trabajo asociado. Esta cifra, muy baja en términos absolutos, es coherente con su carácter de línea base experimental y no de modelo de producción. El repositorio contiene únicamente los 20 tensores del codificador, sin decodificadores ni cabezas de clasificación.

La relevancia de esta ficha es limitada: el modelo tiene 0 descargas y 0 likes, y el repositorio pesa 0,0 GB (solo pesos del codificador). Su interés es puramente académico, como referencia reproducible para comparativas de métodos auto-supervisados en visión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | AlexNet-style de dos ramas (una para L, otra para ab), codificador convolucional |
| Parametros totales | no disponible (solo se distribuyen 20 tensores del codificador) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 224 × 224 píxeles) |
| Tipos de cuantizacion | no disponible (solo safetensors en precisión original) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | safetensors (`encoder.safetensors`) |

## Arquitectura y entrenamiento

El codificador sigue un diseño de dos ramas independientes de estilo AlexNet. La primera rama recibe el canal L normalizado como (L − 50) / 50; la segunda recibe los canales ab normalizados como ab / 128. Cada rama produce una representación que se promedia espacialmente y se concatena para dar un vector de 512 dimensiones. El preprocesamiento documentado consiste en redimensionar el lado corto a 256 píxeles con interpolación bilineal y recorte central a 224 × 224, usando conversión NumPy a CIE Lab.

El entrenamiento es auto-supervisado sobre ImageNet-1K, con un objetivo que originalmente empleaba decodificadores de 625 salidas ab y 100 salidas L. La implementación fijada (pinned) usa 313 y 50 salidas respectivamente; el autor advierte que reentrenar con los valores por defecto actuales del decodificador usaría un objetivo distinto. No se distribuyen decodificadores ni cabezas de clasificación. La verificación de exportación comparó las dos ramas originales con los pesos exportados en tres imágenes de validación, con diferencia absoluta máxima de cero en las 512 características. No se documenta el número de tokens ni la composición detallada del dataset más allá de ImageNet-1K, ni si hubo RLHF/DPO (no aplica en un modelo de visión auto-supervisado).

## Capacidades

- Extracción de características visuales: produce un vector de 512 dimensiones a partir de una imagen RGB convertida a CIE Lab.
- Aprendizaje auto-supervisado: pensado como línea base para investigación en SSL visual.
- Procesamiento de color en espacio Lab: separa luminancia y cromaticidad en dos ramas.
- Entrada de imagen fija: 224 × 224 tras redimensionado y recorte central.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Sin capacidades multilingües (no procesa texto).
- Sin modo thinking, visión generativa, audio ni otras capacidades especiales.

## Casos de uso

- Investigación en aprendizaje auto-supervisado: usar el codificador como referencia reproducible para comparar métodos SSL en visión, cargando los pesos con el script documentado y el hash SHA-256 verificado.
- Extracción de características para clasificación con sonda lineal: congelar el codificador y entrenar un clasificador lineal sobre los 512 features, replicando la evaluación del trabajo original.
- Análisis de representaciones por canal de color: estudiar cómo se distribuye la información entre la rama de luminancia y la de cromaticidad en tareas de visión.
- Reproducibilidad de resultados: servir como checkpoint verificado (hash de pesos y de código) para replicar la figura 2 (v45) del paper.
- Docencia y experimentación académica: ejemplo didáctico de arquitectura de dos ramas con preprocesamiento Lab y exportación en safetensors.
- Base para ablaciones controladas: modificar el objetivo de entrenamiento o el número de salidas de los decodificadores y comparar contra esta línea base fija.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| ImageNet-1K linear probe (figura 2, v45) | Top-1 accuracy | 11,616 % |

No se han publicado otros resultados de benchmarks en la información disponible. El autor indica que no repitió la evaluación completa durante la exportación y que no se ha evaluado el rendimiento en otros datasets ni configuraciones de despliegue.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; al tratarse de un codificador de estilo AlexNet y solo 20 tensores, la huella es reducida y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte PyTorch; no se especifican modelos concretos (A100, H100, RTX 4090) en la documentación.
- Cabe en GPU consumer: sí, por el tamaño reducido del codificador.
- Opciones de despliegue: carga directa con PyTorch y safetensors mediante el script documentado; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría con datos de parámetros, contexto o rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Rendimiento muy bajo: 11,616 % top-1 en sonda lineal sobre ImageNet-1K, insuficiente para uso en producción.
- Solo se distribuye el codificador: no hay decodificadores ni cabeza de clasificación, por lo que no puede usarse directamente para clasificación sin entrenar una sonda.
- Discrepancia de objetivo: los decodificadores originales tenían 625 salidas ab y 100 L, mientras que la implementación fijada usa 313 y 50; reentrenar con los valores actuales cambiaría el objetivo.
- Verificación limitada: la comprobación de exportación se hizo sobre tres imágenes de validación, no sobre el conjunto completo.
- Sin evaluación en otros datasets ni configuraciones de despliegue.
- No hay datos sobre sesgos, alucinación (no genera texto) ni limitaciones idiomáticas.
- Licencia MIT: permite uso comercial, pero el modelo no está pensado para producción y su rendimiento lo desaconseja.
- Dependencia de un checkout local del repositorio fijado (`VISION_BASELINES_ROOT`) y de hashes concretos para cargar el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gatheluck/asis-split-brain-imagenet1k
- Página del trabajo: https://gatheluck.github.io/VisionModelBaselines/
- Implementación fijada (split_brain): https://github.com/gatheluck/VisionModelBaselines/tree/77fb5e0f8fab9f8bc3f86091bd4cc9b965f985cc/methods/split_brain
- Configuración del codificador: https://huggingface.co/gatheluck/asis-split-brain-imagenet1k/blob/main/encoder_config.json
- Licencia: https://huggingface.co/gatheluck/asis-split-brain-imagenet1k/blob/main/LICENSE
- Aviso: https://huggingface.co/gatheluck/asis-split-brain-imagenet1k/blob/main/NOTICE
