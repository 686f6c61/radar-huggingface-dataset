# 3dlg-hcvc/MDiRT-3D-FRONT

## Resumen

MDiRT-3D-FRONT es un modelo generativo de síntesis de escenas interiores desarrollado por 3dlg-hcvc (Universidad Simon Fraser). Concretamente, genera disposiciones de mobiliario (layouts) a partir de un tipo de habitación y de tokens arquitectónicos fijos, produciendo un SceneState en JSON con la geometría y la posición de los objetos.

El modelo forma parte del proyecto RoomTokens y se entrenó sobre el conjunto de datos 3D-FRONT (Alibaba), preprocesado como RoomToken-3D-FRONT. No es un modelo de lenguaje: es un modelo de difusión de pesos pytorch orientado a la generación de layouts de interiores en 3D. El checkpoint incluye pesos con media móvil exponencial (EMA) para inferencia sobre ocho particiones de altura.

Su relevancia radica en la disponibilidad pública de los pesos dentro de un ecosistema de investigación reproductible (paper, repositorio de código y dataset), aunque con restricciones de licencia estrictas para uso comercial y externo. Los parámetros totales, la longitud de contexto (en términos de tokens de habitación) y los datos de entrenamiento detallados no están documentados en la model card.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de difusión para generación de layouts de escenas interiores (MDiRT); detalles internos no disponibles |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (opera sobre tokens arquitectónicos y de habitación) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo no lingüístico) |
| Licencia | 3d-front (license: other) |
| Formato de pesos | Checkpoint PyTorch (.ckpt), con pesos EMA |
| Tamaño del repositorio | 0.4 GB |
| Framework | PyTorch |
| Dataset de entrenamiento | 3dlg-hcvc/RoomToken-3D-FRONT (derivado de 3D-FRONT) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo; solo indica que es un modelo de difusión MDiRT (Multi-Diffusion Room Token) entrenado para generar disposiciones de mobiliario prediciendo tokens de habitación sobre ocho particiones de altura. La inferencia se ejecuta con el repositorio RoomToken mediante `scripts/inference.py`, con parámetros como `num_samples=8`, `num_steps=256` y `temperature=1.2`, lo que sugiere un proceso de difusión por pasos con muestreo estocástico controlado por temperatura.

El entrenamiento se realizó sobre 3D-FRONT (Fu et al.), procesado como el dataset RoomToken-3D-FRONT. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, la presencia de RLHF o DPO, ni innovaciones técnicas específicas más allá del uso de tokens arquitectónicos fijos y tokens de habitación. El checkpoint publicado contiene los pesos EMA utilizados para inferencia.

## Capacidades

- Generación de disposiciones de mobiliario a partir de un tipo de habitación.
- Condicionamiento sobre tokens arquitectónicos fijos (estructura de la habitación).
- Predicción sobre ocho particiones de altura (slices) de la sala.
- Exportación de cada habitación a un SceneState en JSON con geometría procedente de los slices.
- Generación estocástica controlada mediante parámetros de muestreo (`num_samples`, `num_steps`, `temperature`).
- Sin soporte de tool calling, agentes, razonamiento multilingüe ni modalidades de texto, audio o visión.
- Sin capacidad de diálogo ni de generación de texto libre.

## Casos de uso

- Generación automática de layouts para visualización arquitectónica: dado un plano con tokens arquitectónicos fijos y un tipo de habitación, el modelo produce una disposición de muebles exportable a SceneState JSON para alimentar herramientas de renderizado 3D.
- Investigación en síntesis de escenas interiores: el checkpoint permite reproducir los resultados del paper RoomToken sobre el split de test del dataset RoomToken-3D-FRONT, facilitando experimentos comparativos con otros modelos generativos de layouts.
- Creación de datos sintéticos para entrenar otros modelos: los SceneState generados pueden utilizarse como datos de aumento en pipelines de aprendizaje supervisado de diseño de interiores, siempre que se respete la restricción de uso solo en investigación científica.
- Prototipado académico de herramientas de decoración asistida: integrando el modelo en un entorno de investigación, es posible explorar variantes de distribución de mobiliario para una misma sala muestreando con distintas temperaturas.
- Benchmarking de modelos de generación de layouts: el checkpoint y el dataset asociado sirven como línea base reproductible para comparar arquitecturas de difusión sobre tokens de habitación.
- Validación de procesos de exportación de escenas: `export_scenestate.py` permite verificar la conversión de tokens generados a geometría y SceneState, útil en el desarrollo de herramientas de serialización de escenas 3D.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del checkpoint: aproximadamente 0.4 GB en disco, lo que indica un modelo compacto; el peso en VRAM para inferencia será de ese orden más el estado de activaciones, no cuantificado en la model card.
- VRAM estimada para inferencia: no disponible de forma explícita; por tamaño del checkpoint, es probable que quepa en GPUs de consumo actuales (por ejemplo, RTX 3060 o superiores), pero el dato no está confirmado.
- GPUs recomendadas: no disponible.
- Opciones de despliegue: inferencia vía el repositorio RoomToken (`scripts/inference.py` y `scripts/export_scenestate.py`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. La configuración de inferencia de ejemplo usa `num_samples=8` y `num_steps=256`, lo que sugiere un coste moderado por muestra.

## Comparativa con modelos similares

No se han identificado en la información proporcionada modelos comparables de la misma categoría (generación de layouts de interiores 3D a partir de tokens de habitación). Por tanto, la comparativa no está disponible.

## Limitaciones y advertencias

- Los layouts generados pueden contener objetos solapados o huecos y aperturas bloqueadas, según advierte la propia model card.
- No se documentan sesgos específicos, pero el modelo hereda las distribuciones y sesgos del dataset 3D-FRONT.
- Riesgo de alucinación no aplica en el sentido lingüístico; en su lugar existe el riesgo de generar geometrías físicamente inconsistentes (solapamientos, colisiones con aperturas).
- Limitaciones de contexto o idioma: no aplica; el modelo no es lingüístico y sus entradas son tokens arquitectónicos y tipo de habitación.
- Restricción de licencia: uso únicamente para investigación científica. Queda prohibido el uso comercial y el servicio externo. Al compartir derivados debe mantenerse el acuerdo 3D-FRONT y acreditar 3D-FRONT y RoomTokens.
- Caveat para producción: la licencia impide el despliegue en productos comerciales o servicios gestionados por terceros, lo que limita su uso a entornos de investigación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/3dlg-hcvc/MDiRT-3D-FRONT
- Checkpoint directo: https://huggingface.co/3dlg-hcvc/MDiRT-3D-FRONT/resolve/main/mdirt-3dfront.ckpt?download=true
- Dataset: https://huggingface.co/datasets/3dlg-hcvc/RoomToken-3D-FRONT
- Paper: https://arxiv.org/abs/2611.30219
- Proyecto: https://3dlg-hcvc.github.io/RoomToken/
- Código: https://github.com/3dlg-hcvc/RoomToken
- Dataset original 3D-FRONT: https://tianchi.aliyun.com/specials/promotion/alibaba-3d-scene-dataset
- Licencia 3D-FRONT: https://gw.alicdn.com/bao/uploaded/TB1ZJUfK.z1gK0jSZLeXXb9kVXa.pdf
