# moyumo/FlashVSR-v1.1

## Resumen

FlashVSR v1.1 es un modelo de superresolución de vídeo (VSR) basado en difusión, desarrollado por Junhao Zhuang, Shi Guo, Xin Cai, Xiaohui Li, Yihao Liu, Chun Yuan y Tianfan Xue, y publicado originalmente bajo el espacio `JunhaoZhuang/FlashVSR` en Hugging Face (el repositorio analizado es un espejo bajo `moyumo/FlashVSR-v1.1`). Su objetivo es hacer práctico el VSR con modelos de difusión en entornos reales, donde la latencia, el coste computacional y la generalización a resoluciones ultraaltas son cuellos de botella. Según la model card, alcanza aproximadamente 17 FPS en vídeo de 768 × 1408 sobre una única GPU A100.

La propuesta técnica combina tres innovaciones: un pipeline de destilación en tres etapas pensado para entrenamiento y que habilita la superresolución en streaming, una atención dispersa con restricciones de localidad (Locality-Constrained Sparse Attention, LCSA) que reduce la computación redundante y salva la brecha de resolución entre entrenamiento y prueba, y un decodificador condicional diminuto que acelera la reconstrucción sin penalizar la calidad. Frente a modelos VSR de difusión de un paso anteriores, la model card reporta hasta aproximadamente 12× de aceleración.

Es relevante ahora porque la versión v1.1 (noviembre de 2025), fijada veinte minutos antes en este repositorio espejo, añade mejoras de estabilidad y fidelidad sobre la v1 inicial de octubre de 2025, y porque el proyecto está licenciado bajo Apache 2.0, lo que facilita su adopción comercial y su integración en pipelines reales de vídeo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de difusión de un paso para superresolución de vídeo en streaming, con atención dispersa restringida por localidad (LCSA) y decodificador condicional ligero |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible (no aplica como ventana de tokens; el modelo procesa vídeo en modo streaming) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje; las etiquetas de idioma del repositorio figuran como no disponibles) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (el repositorio tiene un tamaño de 6.9 GB; la model card no detalla safetensors, GGUF ni otros formatos) |

Otros datos del repositorio: pipeline declarado `video-to-video`, etiquetas `flashvsr`, `video-to-video`, `arxiv:2510.12747`, `license:apache-2.0` y `region:us`. Descargas y likes registrados: 0 en el momento de la consulta.

## Arquitectura y entrenamiento

FlashVSR es un framework de difusión de un solo paso orientado a streaming, no un transformer autoregresivo de texto. La model card describe tres componentes complementarios. Primero, un pipeline de destilación en tres etapas que, según los autores, hace viable el entrenamiento y permite la superresolución en streaming. Segundo, la atención dispersa con restricciones de localidad (LCSA), que elimina cálculo redundante y acerca la resolución de entrenamiento a la de inferencia, lo que permite escalar a resoluciones ultraaltas. Tercero, un decodificador condicional muy pequeño que acelera la etapa de reconstrucción.

En cuanto a datos, la model card indica la construcción de VSR-120K, un conjunto con 120 000 vídeos y 180 000 imágenes pensado para entrenamiento a gran escala; el dataset se publica bajo el identificador `ruchangyao/FlashVSR_Plus_Dataset` y figuraba como pendiente de liberación en la lista de tareas del proyecto. No se detallan en la información disponible la composición exacta del dataset, el número de tokens de vídeo procesados, ni si se emplearon técnicas de RLHF o DPO (no aplicables de forma estándar a un modelo de restauración de vídeo). Tampoco se especifica el número de parámetros del modelo.

La model card advierte de un punto crítico de implementación: las implementaciones de terceros que omiten el módulo LCSA y recurren a atención densa (por ejemplo, versiones tempranas de ComfyUI) pueden degradar notablemente la calidad, sobre todo a resoluciones altas. El pipeline oficial preserva mejor las estructuras finas y evita el aliasing de texturas y artefactos visuales. Los autores indican además que trabajan en una versión que no dependa de la librería Block-Sparse Attention, a costa de una ejecución más lenta.

## Capacidades

- Superresolución de vídeo a 4×: la model card indica que el proyecto está diseñado y optimizado principalmente para VSR 4× y recomienda encarecidamente ese ajuste por calidad y estabilidad.
- Procesamiento en streaming: el pipeline de destilación permite tratar vídeo en flujo continuo, no solo clips cerrados.
- Escalado a resoluciones ultraaltas: el diseño con LCSA está orientado a cerrar la brecha entre la resolución de entrenamiento y la de inferencia.
- Restauración de vídeo real: el enfoque apunta a VSR en condiciones del mundo real, no solo a degradaciones sintéticas.
- Atención dispersa eficiente: el módulo LCSA reduce el coste de atención respecto a atención densa.
- Reconstrucción acelerada mediante decodificador condicional ligero.
- No es un modelo de lenguaje: no se documentan generación de texto, razonamiento, código, matemáticas, tool calling, agentes, capacidades multilingües, visión, audio ni modo de pensamiento.

## Casos de uso

- Restauración y reescalado de archivo audiovisual: aplicar VSR 4× a material histórico o de baja resolución (por ejemplo, vídeo 480p o 720p) para obtener versiones de mayor definición antes de su publicación o conservación. El modelo es adecuado porque está optimizado para el ajuste 4× y para degradaciones del mundo real.
- Mejora de vídeo en directo o casi en tiempo real: la model card reporta unos 17 FPS en 768 × 1408 sobre una A100, lo que permite escenarios de streaming donde la latencia importa, como retransmisiones o monitorización.
- Postproducción y pipelines de VFX: integrar el modelo en un flujo de trabajo que reciba clips de baja resolución y entregue masters 4×, usando el modo streaming para secuencias largas en lugar de procesar fotograma a fotograma de forma independiente.
- Superresolución de vídeo generado por otros modelos: los vídeos producidos por modelos de difusión de vídeo suelen salir a resoluciones modestas; FlashVSR puede usarse como etapa final de reescalado 4×.
- Digitalización de contenido para plataformas: preparar catálogos de vídeo de baja calidad para su distribución en pantallas de alta resolución, aprovechando la licencia Apache 2.0 para uso comercial.
- Investigación en restauración de vídeo: servir como línea base reproducible (código y pesos públicos, dataset VSR-120K) para comparar métodos de VSR con difusión en términos de eficiencia y escalabilidad.
- Integración en herramientas de creación de contenido: la model card menciona implementaciones comunitarias como ComfyUI; siempre que se incluya el módulo LCSA, el modelo puede formar parte de nodos de superresolución en flujos de trabajo de creadores.

## Benchmarks y rendimiento

La model card no incluye tablas con métricas cuantitativas (PSNR, SSIM, LPIPS u otras) ni comparativas numéricas con modelos concretos. Solo se reportan dos cifras de rendimiento computacional y una afirmación cualitativa:

| Métrica | Valor |
|---|---|
| Velocidad de inferencia | ~17 FPS en vídeo 768 × 1408 sobre una única GPU A100 |
| Aceleración frente a modelos VSR de difusión de un paso previos | Hasta ~12× |
| Calidad | State-of-the-art según los autores; sin cifras publicadas en la información disponible |

No se han publicado resultados de benchmarks detallados en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio pesa 6.9 GB, lo que da una cota inferior aproximada del espacio en disco para los pesos, pero no de la VRAM en ejecución.
- GPU de referencia: la model card cita una única GPU A100 como plataforma donde se alcanzan los ~17 FPS a 768 × 1408.
- Otras GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; no se indica si cabe en tarjetas como la RTX 4090.
- Opciones de despliegue: el flujo oficial se basa en el repositorio de GitHub `OpenImagingLab/FlashVSR` con Python 3.11.13, `pip install -e .` y `requirements.txt`. Requiere la librería Block-Sparse Attention, cuyo proceso de compilación puede consumir mucha memoria, especialmente con múltiples trabajos de `ninja` en paralelo. No se documentan soporte de vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de difusión de vídeo). Existen implementaciones comunitarias en ComfyUI, con la advertencia de calidad mencionada.
- Latencia y throughput: ~17 FPS a 768 × 1408 en A100; el resto de configuraciones no están documentadas.

## Comparativa con modelos similares

La model card menciona de forma genérica "modelos VSR de difusión de un paso previos" como referencia del factor de aceleración (~12×), pero no identifica nombres ni ofrece cifras comparativas. En la información disponible no hay datos suficientes para construir una comparativa con alternativas concretas.

| Modelo | Parámetros | Contexto / resolución | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FlashVSR v1.1 | No disponible | Streaming; ~17 FPS a 768 × 1408 en A100 | Hasta ~12× frente a VSR de difusión de un paso previos (según autores) | Apache 2.0 | Pesos y código públicos; espejo en `moyumo/FlashVSR-v1.1` |
| Alternativas de difusión VSR de un paso | No disponible | No disponible | Referencia de comparación sin cifras | No disponible | No disponible |

No disponible información sobre modelos comparables concretos en la documentación analizada.

## Limitaciones y advertencias

- Calidad dependiente de la implementación: las implementaciones de terceros que sustituyen LCSA por atención densa (por ejemplo, versiones tempranas de ComfyUI) pueden producir degradación notable de calidad, sobre todo a resoluciones altas. Hay un hilo comunitario abierto al respecto en `ComfyUI-WanVideoWrapper` (issue 1441).
- Ajuste recomendado: el proyecto está optimizado para VSR 4×; otros factores de escala pueden dar resultados menos estables.
- Dependencia de Block-Sparse Attention: el pipeline oficial requiere esta librería, cuya compilación es intensiva en memoria. Una versión alternativa sin esta dependencia está en desarrollo y sería más lenta.
- Estabilidad en cambios de relación de aspecto: la model card registra un arreglo (21 de octubre de 2025) de la lógica de actualización de la máscara de atención local para evitar artefactos al cambiar de relación de aspecto durante inferencia continua. Las versiones anteriores al arreglo pueden presentar ese problema.
- Ausencia de benchmarks públicos: no hay métricas objetivas publicadas en la información disponible, por lo que las afirmaciones de "state-of-the-art" no son verificables con los datos proporcionados.
- Datos no disponibles: número de parámetros, cuantizaciones, idiomas, formato de pesos y requisitos de VRAM no están documentados.
- Licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; no se han detectado restricciones adicionales en la información disponible.
- Sesgos y alucinaciones: no se documentan sesgos específicos; al ser un modelo de restauración de vídeo, el riesgo de "alucinación" se traduce en posibles artefactos o texturas inventadas, especialmente con atención densa o entradas muy degradadas.
- El repositorio analizado (`moyumo/FlashVSR-v1.1`) es un espejo con 0 descargas y 0 likes; para producción conviene referirse al repositorio oficial `JunhaoZhuang/FlashVSR-v1.1`.

## Enlaces

- Repositorio analizado: https://huggingface.co/moyumo/FlashVSR-v1.1
- Repositorio oficial v1.1: https://huggingface.co/JunhaoZhuang/FlashVSR-v1.1
- Repositorio oficial v1: https://huggingface.co/JunhaoZhuang/FlashVSR
- Página del proyecto: http://zhuang2002.github.io/FlashVSR
- Repositorio de código: https://github.com/OpenImagingLab/FlashVSR
- Paper (arXiv): https://arxiv.org/abs/2510.12747
- Dataset: https://huggingface.co/datasets/ruchangyao/FlashVSR_Plus_Dataset
- Hilo comunitario sobre implementaciones sin LCSA: https://github.com/kijai/ComfyUI-WanVideoWrapper/issues/1441
