# arnabsanyal/Chameleon-sdxl-turbo

## Resumen

Chameleon-sdxl-turbo es una versión cuantizada de stabilityai/sdxl-turbo, un modelo de difusión texto-a-imagen de tipo few-step (genera imágenes en un único paso de muestreo). Lo desarrolla Arnab Sanyal (con Sandeep Chinchali como coautor del artículo), y aplica la técnica Chameleon, un adaptador dinámico de formato para difusión eficiente presentada en ICLR 2027. El objetivo es reducir el coste de memoria e inferencia del modelo base mediante cuantización post-entrenamiento de pesos y activaciones (W8A8 y W4A8) sin degradar la calidad de las imágenes generadas.

En lugar de un único formato de cuantización fijo, Chameleon selecciona de forma determinista en tiempo de carga el formato óptimo por capa o por canal de salida a partir de los pesos públicos: en 8 bits elige entre INT8-sim, INT8-asim y MXINT8; en 4 bits elige tamaño de grupo (32 a 288) y formato (INT4-asim, NF4, FP4 E2M1, MXINT4 o MXFP4). Las activaciones utilizan las escalas estáticas calibradas de MixDQ. El repositorio de Hugging Face no redistribuye pesos cuantizados, sino los registros JSON con los formatos elegidos para las 777 capas cuantizadas, lo que permite inspeccionar la decisión sin ejecutar el modelo.

Es relevante porque demuestra que la cuantización a 4 bits de pesos con 8 bits de activaciones puede igualar o superar ligeramente al modelo FP16 en FID (21,29 frente a 21,63) en un pipeline de un solo paso, un régimen donde las técnicas de cuantización tradicionales suelen degradar mucho la calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión (SDXL-Turbo, UNet latente) con adaptador dinámico de formato Chameleon |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen; no aplica ventana de contexto) |
| Tipos de cuantizacion | W8A8 (INT8-sim, INT8-asim, MXINT8) y W4A8 (INT4-asim, NF4, FP4 E2M1, MXINT4, MXFP4); activaciones con escalas estáticas de MixDQ |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | no disponible (el repositorio contiene registros JSON de formatos, no pesos cuantizados; los pesos base se descargan de stabilityai/sdxl-turbo) |

## Arquitectura y entrenamiento

El modelo base es SDXL-Turbo, un modelo de difusión latente que genera imágenes de 512×512 en un único paso de muestreo sin classifier-free guidance (guidance scale 0.0). Sobre él, Chameleon aplica cuantización post-entrenamiento con un adaptador dinámico de formato. Como en el camino few-step no existe un eje temporal de timesteps sobre el que enrutar activaciones, Chameleon adapta únicamente los pesos: en tiempo de carga elige, de forma determinista a partir de los pesos públicos, el formato por canal de salida (a 8 bits) o por capa con tamaño de grupo (a 4 bits) que mejor reconstruye cada tensor.

Las activaciones emplean las escalas estáticas calibradas y configuraciones de precisión mixta de MixDQ (Zhao et al., ECCV 2024), que el repositorio de código descarga de su propio repositorio. No se ha realizado reentrenamiento ni fine-tuning: es cuantización post-entrenamiento. Sobre las 777 capas cuantizadas, en W8A8 el reparto de canales de salida es 68,8% INT8-asim, 26,5% MXINT8 y 4,8% INT8-sim; en W4A8 se usan INT4-asim en 769 capas y NF4 en 8, todas con grupo de tamaño 32.

## Capacidades

- Generación de imágenes texto-a-imagen en un único paso de muestreo (few-step, sin CFG).
- Salida de 512×512 píxeles con prompts en inglés.
- Dos configuraciones de cuantización seleccionables: W8A8 y W4A8.
- Inspección de los formatos elegidos por capa mediante los ficheros JSON incluidos en el repositorio.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales de entrada (solo texto como entrada, imagen como salida).
- Capacidad multilingüe limitada al inglés según la model card.

## Casos de uso

- Generación rápida de imágenes en producción: con un solo paso de muestreo y cuantización W4A8, el modelo reduce el coste de memoria y cómputo frente a FP16, adecuado para servicios de generación de miniaturas o ilustraciones a 512×512 con latencia baja.
- Despliegue en GPUs de consumo: la versión W4A8 reduce la huella de memoria del UNet, permitiendo ejecutar SDXL-Turbo en tarjetas con menos VRAM que la versión FP16.
- Prototipado de pipelines de difusión cuantizada: los JSON de formatos por capa permiten estudiar qué formatos elige Chameleon en cada tensor sin necesidad de ejecutar el modelo, útil para investigación en cuantización.
- Evaluación reproducible de cuantización: el repositorio incluye `results.json` con FID y CLIP de todas las filas de la Tabla 1 del artículo, lo que facilita comparar configuraciones W8A8 y W4A8 frente a FP16 y MixDQ.
- Generación masiva de datasets sintéticos: el pipeline de ejemplo genera 24.576 imágenes sobre COCO-2014 val en un solo paso, un régimen adecuado para aumentar datasets de entrenamiento o validación.
- Integración en aplicaciones de bajo presupuesto de memoria: al no requerir calibración propia para los pesos (la selección de formatos es determinista en carga), simplifica el flujo de despliegue respecto a métodos que exigen un paso de calibración adicional.

## Benchmarks y rendimiento

Resultados de la Tabla 1 del artículo: 1 paso, sin CFG, 512×512, clean-FID frente a COCO-2014 val y CLIP score frente a las captions generadoras, sobre 24.576 imágenes por fila.

| Método | Bits | FID ↓ | CLIP ↑ |
|---|---|---:|---:|
| FP16 | W16A16 | 21,63 | 26,63 |
| MixDQ | W8A8 | 21,43 | 26,64 |
| Chameleon | W8A8 | 20,93 | 26,62 |
| MixDQ | W4A8 | 24,50 | 25,88 |
| Chameleon | W4A8 | 21,29 | 26,85 |

Chameleon obtiene el FID más bajo en ambas anchuras de bits entre los métodos cuantizados. En W4A8 la mejora frente a MixDQ es notable (21,29 frente a 24,50), acercándose al FP16.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. Al ser SDXL-Turbo cuantizado a W8A8 o W4A8, la huella de pesos del UNet se reduce aproximadamente 2× y 4× respectivamente frente a FP16, pero no se publican cifras concretas de VRAM.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada en la información; la reducción a 4 bits de pesos sugiere viabilidad en tarjetas de consumo, pero no hay datos publicados.
- Opciones de despliegue: el flujo documentado usa el repositorio de código de Chameleon junto con el pipeline de MixDQ (parches `apply_patch.sh` y configuración `fetch_configs.sh`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión de este tipo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Bits | FID ↓ (COCO-2014, 1 paso) | CLIP ↑ | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| SDXL-Turbo FP16 | W16A16 | 21,63 | 26,63 | no disponible en la información | stabilityai/sdxl-turbo |
| MixDQ sobre SDXL-Turbo | W8A8 | 21,43 | 26,64 | no disponible en la información | Repositorio MixDQ |
| Chameleon-sdxl-turbo | W8A8 | 20,93 | 26,62 | MIT | Este repositorio |
| MixDQ sobre SDXL-Turbo | W4A8 | 24,50 | 25,88 | no disponible en la información | Repositorio MixDQ |
| Chameleon-sdxl-turbo | W4A8 | 21,29 | 26,85 | MIT | Este repositorio |

La comparativa se limita a las variantes de cuantización del mismo modelo base evaluadas en el artículo; no se dispone de datos de otros modelos de difusión few-step comparables en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos cuantizados, sino registros JSON de los formatos elegidos; para reproducir los resultados hay que configurar el repositorio de código y el pipeline de MixDQ, que descarga configuraciones y pesos de terceros bajo sus propias licencias.
- Las activaciones dependen de las escalas calibradas de MixDQ, que no se redistribuyen en este repositorio; sin ese paso de configuración no se reproduce el pipeline.
- El modelo solo admite prompts en inglés según la model card.
- La generación es a 512×512 y en un único paso sin CFG; no se documentan otras resoluciones ni configuraciones de guidance.
- Riesgo de sesgos y alucinación visual inherente al modelo base SDXL-Turbo: no se documentan análisis específicos de sesgos en la información disponible.
- La licencia MIT del repositorio cubre los artefactos publicados (JSON, resultados, checksums); el checkpoint base y el pipeline de MixDQ quedan bajo sus propias licencias, que deben revisarse para uso comercial.
- No se publican requisitos de hardware, latencia ni throughput, por lo que las estimaciones de despliegue en producción deben validarse empíricamente.
- El artículo está asociado a ICLR 2027 y arXiv 2609.33496; conviene verificar la versión final de la publicación.

## Enlaces

- Hugging Face: https://huggingface.co/arnabsanyal/Chameleon-sdxl-turbo
- Modelo base: https://huggingface.co/stabilityai/sdxl-turbo
- Paper (arXiv): https://arxiv.org/abs/2609.33496
- OpenReview (ICLR 2027): https://openreview.net/forum?id=mRLcwDPSTy
- Página del proyecto: https://arnabsanyal.com/iclr2027/chameleon.html
- Código (GitHub): https://github.com/arnabsanyal/Chameleon
- Colección en Hugging Face: https://huggingface.co/collections/arnabsanyal/chameleon-6b24f227116c0ba77d4fa619
- Dataset de muestras: https://huggingface.co/datasets/arnabsanyal/chameleon-coco-samples
- MixDQ (repositorio de referencia): https://github.com/A-suozhang/MixDQ
