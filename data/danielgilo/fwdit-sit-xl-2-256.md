# danielgilo/fwdit-sit-xl-2-256

## Resumen

fwDiT es un método de muestreo para diffusion transformers que reutiliza las características internas del modelo entre pasos de muestreo consecutivos. Este repositorio contiene el checkpoint resultante de aplicar fwDiT sobre SiT-XL/2 (Scalable Interpolant Transformer) entrenado de forma class-conditional sobre ImageNet 1k a resolución 256x256. Lo desarrolla Daniel Gilo junto a Noam Rotstein y Or Litany, y se publica bajo licencia MIT.

El modelo resuelve un problema concreto: mejorar la calidad de generación de un diffusion transformer sin recurrir a classifier-free guidance (CFG). Según la model card, el checkpoint alcanza un FID-50k de 1,74 con 250 evaluaciones de red, frente al 8,67 del modelo original sin guiado y al 2,29 del original con CFG. Con la variante fwDiT+F-CFG baja hasta 1,59.

Se trata de un modelo de generación de imágenes, no de un modelo de lenguaje: no procesa ni genera texto. Su relevancia es metodológica, ya que demuestra que el reenvío de características entre pasos permite superar al guiado clásico con un coste computacional menor que duplicar las evaluaciones por CFG.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (SiT-XL/2) con muestreo fwDiT |
| Parámetros totales | 836.402.720 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (generación de imágenes) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no aplica (modelo de imagen, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La base es SiT-XL/2, un transformer de difusión con interpolantes escalables que opera sobre parches de imagen. El checkpoint parte de un SiT-XL/2 preentrenado en ImageNet 1k a 256x256 y se afina con el procedimiento fwDiT: en cada paso de muestreo, las características internas calculadas en el paso anterior se reenvían al siguiente, de modo que el modelo aprovecha información ya computada en lugar de recalcularla desde cero.

El entrenamiento es class-conditional sobre ImageNet 1k, con condicionamiento por etiqueta de clase. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset más allá de ImageNet 1k, ni sobre el uso de RLHF o DPO (no aplicables en este contexto). La innovación destacable es precisamente el reenvío de características entre pasos, que según la model card permite batir al modelo original guiado sin aplicar guiado.

## Capacidades

- Generación de imágenes class-conditional a 256x256 píxeles sobre las 1000 clases de ImageNet.
- Muestreo sin guiado (preset fwdit por defecto) con calidad superior al CFG clásico según el FID reportado.
- Variante con guiado (preset fwdit+F-CFG) para quien quiera exprimir algo más de calidad.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso en el sentido de los LLM.
- Sin capacidades multilingües: no procesa texto.
- Sin modo thinking, visión general, audio ni otras modalidades.

## Casos de uso

- Investigación en métodos de muestreo para diffusion models: sirve como referencia reproducible para comparar fwDiT frente a CFG en el mismo checkpoint base y el mismo presupuesto de evaluaciones.
- Generación de imágenes sintéticas de ImageNet para aumento de datos: permite producir muestras por clase con un FID bajo para experimentos de clasificación y robustez.
- Evaluación de técnicas de aceleración de muestreo: al reducir la necesidad de guiado, se puede medir el ahorro en evaluaciones de red manteniendo calidad.
- Baseline en estudios de destilación o consistencia: el checkpoint afina un SiT-XL/2 y sirve de punto de partida para comparar con métodos de pocos pasos.
- Reproducción de resultados académicos: el paper y el código permiten replicar la tabla de FID con el preset por defecto.
- Demostraciones y visualizaciones de generación class-conditional: útil para mostrar el efecto del reenvío de características en charlas o material docente.

## Benchmarks y rendimiento

Resultados reportados en la model card, class-conditional ImageNet 256x256, FID-50k (menor es mejor), 250 evaluaciones de red:

| Configuración | FID-50k |
|---|---|
| Original (sin guiado) | 8,67 |
| Original + CFG | 2,29 |
| fwDiT (preset por defecto) | 1,74 |
| fwDiT + F-CFG | 1,59 |

No se han publicado otros resultados de benchmarks (por ejemplo, precisión, recall o IS) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 836 M de parámetros en safetensors (3,3 GB de repo) la inferencia en fp32 requiere del orden de 3,5 GB solo para pesos, más activaciones y buffers de muestreo.
- GPU recomendadas: no especificadas por el autor; por tamaño, cabe en GPUs consumer con suficiente VRAM (por ejemplo, RTX 3090 o RTX 4090), aunque no hay cifras oficiales.
- Cabe en GPU consumer: probablemente sí, dado el tamaño del checkpoint, pero no confirmado en la información disponible.
- Opciones de despliegue: el repositorio oficial usa la librería `fwdit` y el script `sample.py`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de imagen de este tipo).
- Latencia y throughput: no disponibles; dependen del número de pasos de muestreo y del hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/resolución | FID-50k (ImageNet 256) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fwDiT (SiT-XL/2) | 836 M | 256x256 | 1,74 (1,59 con F-CFG) | MIT | Hugging Face |
| SiT-XL/2 original + CFG | ~675 M (SiT-XL/2) | 256x256 | 2,29 | MIT (según repo SiT) | GitHub |
| SiT-XL/2 original sin guiado | ~675 M | 256x256 | 8,67 | MIT | GitHub |

No se dispone de datos comparativos con otros modelos de difusión (DiT, LDM) en la información proporcionada más allá de las cifras de la propia model card.

## Limitaciones y advertencias

- Modelo exclusivamente de imagen: no genera ni comprende texto; no debe usarse como LLM.
- Entrenado solo en ImageNet 1k a 256x256: las clases y la resolución están acotadas; no generaliza a dominios fuera de ImageNet.
- Riesgo de sesgos heredados del dataset ImageNet, tanto en la representación de clases como en posibles estereotipos visuales.
- No hay información sobre cuantizaciones ni sobre calidad en precisión reducida.
- El rendimiento reportado (FID) proviene de la model card del autor; no se ha verificado de forma independiente en la información disponible.
- Licencia MIT permite uso comercial, pero conviene revisar las condiciones del dataset ImageNet y del checkpoint base SiT-XL/2.
- Sin garantías de soporte ni mantenimiento: 84 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/danielgilo/fwdit-sit-xl-2-256
- Página del proyecto: https://danielgilo.github.io/fwdit/
- Código: https://github.com/DanielGilo/fwdit
- Paper: https://arxiv.org/abs/2612.02632
- Repositorio base SiT: https://github.com/willisma/SiT
