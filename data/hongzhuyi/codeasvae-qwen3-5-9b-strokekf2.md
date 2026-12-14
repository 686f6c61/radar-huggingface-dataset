# hongzhuyi/CodeAsVAE-Qwen3.5-9B-StrokeKF2

## Resumen

CodeAsVAE-Qwen3.5-9B-StrokeKF2 es un modelo de síntesis de keyframes por pinceladas generativas desarrollado por el usuario hongzhuyi, afinado a partir de Qwen/Qwen3.5-9B mediante un proceso de fine-tuning sobre el modelo intermedio CodeAsVAE-Qwen3.5-9B-GRPO. Forma parte de la primera etapa (Stage A) del marco denominado Code-as-VAE, un enfoque que trata la generación de vídeo como un problema de síntesis de programas: en lugar de generar píxeles directamente, el modelo produce un programa autónomo en el lenguaje `stroke_kf 2` que describe cómo pintar fotogramas clave mediante operaciones de flujo óptico, lavados de color por macrobloques y micro-pinceladas orientadas.

El modelo recibe únicamente el fotograma inicial (`Frame 0`) junto con una descripción textual cronológica y espacial detallada, y devuelve un programa `stroke_kf 2` que, al renderizarse, produce los keyframes ancla. Estos keyframes se pasan posteriormente a la segunda etapa (CodeAsVAE-Qwen3.5-9B-GRPO) para reconstruir la secuencia de vídeo completa. La arquitectura subyacente es la de Qwen3.5-9B, con aproximadamente 9.400 millones de parámetros, adaptada mediante fine-tuning supervisado sobre descripciones generadas por Qwen/Qwen4-35B-A3B alineadas con programas `stroke_kf 2`.

La relevancia de este modelo radica en su enfoque poco convencional: sustituye la generación difusa de píxeles por una representación programática intermedia interpretable y compacta, lo que facilita el control, la edición y la trazabilidad del proceso de generación de vídeo. El repositorio tiene un tamaño de 18,8 GB en formato safetensors y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B), fine-tuned para síntesis de programas `stroke_kf 2` |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer de aproximadamente 9.400 millones de parámetros, y se afina sobre el checkpoint intermedio CodeAsVAE-Qwen3.5-9B-GRPO. El fine-tuning se realiza sobre descripciones espaciales cronológicas generadas por Qwen/Qwen4-35B-A3B, alineadas con programas `stroke_kf 2`. La innovación central es el uso de un lenguaje de programa específico de dominio que codifica tres tipos de operaciones de pintura: warps regionales de flujo óptico (`m=y0,x0,y1,x1,dy,dx;...`), lavados de color por macrobloques de 16×16 para iluminación y color amplio de objetos (`w=by,bx,dB,dG,dR;...`), y micro-pinceladas de 8×8 con gradiente orientado y clonación de textura del Frame 0 para detalle de alta frecuencia (`b=by,bx,B,G,R,tid,amp;...`).

El modelo no genera píxeles directamente, sino que emite un programa que un renderizador determinista ejecuta para producir los keyframes. El entrenamiento combina la etapa de fine-tuning supervisado (este checkpoint, Stage A) con una etapa posterior de optimización por RL (GRPO) que da lugar al modelo de Stage B. No se dispone de información sobre el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas como RLHF o DPO en esta etapa concreta. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de programas `stroke_kf 2` a partir de una imagen inicial (Frame 0) y una descripción textual cronológica y espacial.
- Síntesis de keyframes ancla mediante operaciones de flujo óptico regional, lavado de color por macrobloques y micro-pinceladas orientadas.
- Comprensión de descripciones espaciales cronológicas detalladas para guiar la pintura de fotogramas.
- Capacidad multimodal de entrada imagen-texto (pipeline image-text-to-text).
- Generación de vídeo en dos etapas, en combinación con CodeAsVAE-Qwen3.5-9B-GRPO (Stage B).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible (la entrada es imagen-texto, la salida es programa de texto).

## Casos de uso

- Síntesis de keyframes para generación de vídeo: el modelo recibe el primer fotograma y una descripción cronológica, y emite un programa que pinta los keyframes ancla; estos se pasan a Stage B para reconstruir la secuencia completa, lo que permite un pipeline de vídeo en dos etapas con representación intermedia interpretable.
- Edición controlada de secuencias: al representar los keyframes como programas `stroke_kf 2`, es posible inspeccionar y modificar operaciones concretas (warps, lavados de color, micro-pinceladas) antes del renderizado, facilitando ajustes finos sin regenerar todo el vídeo.
- Prototipado rápido de animaciones a partir de un fotograma y un guion textual: útil para estudios que necesitan previsualizar movimientos de cámara y cambios de iluminación descritos en texto.
- Investigación en representaciones programáticas de vídeo: el modelo sirve como banco de pruebas para estudiar el paradigma Code-as-VAE, comparando la calidad de la reconstrucción frente a enfoques de difusión píxel a píxel.
- Generación de datos sintéticos para entrenamiento: los programas `stroke_kf 2` generados pueden renderizarse para producir pares imagen-keyframe etiquetados, útiles para entrenar otros modelos de visión.
- Reproducción de estilos de pincelada: las micro-pinceladas con clonación de textura del Frame 0 permiten transferir detalle de alta frecuencia del fotograma inicial a los keyframes siguientes, útil en aplicaciones de estilo pictórico.
- Integración en pipelines de postproducción: al ser determinista el renderizado del programa, se pueden generar keyframes reproducibles y versionables en sistemas de control de cambios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa por tamaño (9.400 millones de parámetros), en FP16 requeriría aproximadamente 18-19 GB de VRAM; en cuantizaciones de 8 bits, alrededor de 10 GB; en 4 bits, alrededor de 5-6 GB. Estas cifras son estimaciones por tamaño y no datos publicados por el autor.
- GPU recomendadas: no disponible. Por tamaño, cabría esperar A100, H100 o RTX 4090 para FP16; GPUs consumer con 8-12 GB para cuantizaciones bajas.
- ¿Cabe en GPU consumer? No confirmado por el autor; probablemente en RTX 4090 (24 GB) en FP16 y en GPUs de 8-12 GB con cuantización, pero no hay datos oficiales.
- Opciones de despliegue: transformers (librería indicada en el Hub); vLLM, llama.cpp, Ollama o TGI no confirmados.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (síntesis de keyframes mediante programas de pinceladas) ni datos de rendimiento que permitan una comparación rigurosa con alternativas.

## Limitaciones y advertencias

- El modelo es un componente de una pipeline de dos etapas: por sí solo genera keyframes, no vídeo completo; requiere CodeAsVAE-Qwen3.5-9B-GRPO (Stage B) para la reconstrucción final.
- Depende de descripciones textuales cronológicas y espaciales de alta calidad; descripciones ambiguas o pobres pueden degradar la calidad de los keyframes.
- El lenguaje `stroke_kf 2` es específico del proyecto; su sintaxis y semántica no están estandarizadas ni documentadas en detalle en la model card.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones de idioma en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones de los modelos base (Qwen3.5-9B) y del modelo intermedio del que deriva.
- Sin descargas ni likes en el Hub en el momento de la consulta, lo que sugiere escasa validación comunitaria.
- No hay información sobre cuantizaciones oficiales, contexto máximo ni idiomas soportados, lo que dificulta planificar su despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/hongzhuyi/CodeAsVAE-Qwen3.5-9B-StrokeKF2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo intermedio (Stage B): https://huggingface.co/hongzhuyi/CodeAsVAE-Qwen3.5-9B-GRPO (referenciado en la model card, disponibilidad no verificada)
- Generador de descripciones: https://huggingface.co/Qwen/Qwen4-35B-A3B (referenciado en la model card, disponibilidad no verificada)
