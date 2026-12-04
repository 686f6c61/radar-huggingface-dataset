# HanzoHuang/Qwen3.5-0.8B-RKLLM

## Resumen

Qwen3.5-0.8B-RKLLM es una conversión del modelo multimodal Qwen/Qwen3.5-0.8B (image-text-to-text) al formato propietario RKLLM de Rockchip, pensada para ejecutarse en las NPU de las placas RK3588 y RK3576. El autor de la conversión es HanzoHuang, y el trabajo se ha realizado con RKLLM Toolkit 1.3.1 y RKNN Toolkit2 2.3.2. No se trata de un modelo nuevo ni de un fine-tune, sino de un artefacto de despliegue: los pesos originales de Qwen se cuantizan y empaquetan para que la NPU del SoC pueda ejecutarlos.

El modelo base es un transformer de 0,8 mil millones de parámetros con capacidad de visión (entrada image-text-to-text), lo que lo sitúa en la gama ultraligera de la familia Qwen3.5. La conversión mantiene una longitud de contexto de 8192 tokens y ofrece dos esquemas de cuantización: W8A8 (8 bits en pesos y activaciones) para RK3588 y RK3576, y W4A16 con granularidad de grupo 128 (GRQ) adicionalmente para RK3576.

Su relevancia es fundamentalmente práctica: permite ejecutar un modelo multimodal pequeño íntegramente en local sobre hardware Rockchip de bajo consumo, sin GPU dedicada ni conexión a la nube. El paquete incluye tanto el modelo de lenguaje (.rkllm) como el codificador de visión (.rknn, 448×448), con verificaciones funcionales de texto e imagen superadas en placa a contexto 8192.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); modelo base Qwen3.5-0.8B |
| Parámetros totales | 0,8 mil millones (modelo base) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantización | W8A8 (3 núcleos NPU en RK3588, 2 en RK3576); W4A16-g128 con GRQ (solo RK3576) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | .rkllm (lenguaje) y .rknn (visión, encoder 448×448) |
| Tamaño del repo | 4,6 GB |
| Runtime requerido | RKLLM Runtime 1.3.1; RKNN Runtime 2.5.0 |
| Toolkit de conversión | RKLLM Toolkit 1.3.1; RKNN Toolkit2 2.3.2 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Qwen3.5-0.8B más allá de su naturaleza multimodal image-text-to-text y su tamaño de 0,8 mil millones de parámetros. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. Esta ficha documenta la conversión a RKLLM, no el entrenamiento original.

La innovación técnica de este artefacto reside en el proceso de conversión y despliegue: el modelo de lenguaje se cuantiza a W8A8 (o W4A16-g128 con GRQ en RK3576) y se distribuye entre los núcleos NPU del SoC (tres en RK3588, dos en RK3576), mientras que el codificador de visión se exporta por separado a RKNN con resolución de 448×448. La conversión a RKNN Toolkit2 2.3.2 emitió avisos de ancho de registro, y la prueba de imagen en placa se superó con RKNN Runtime 2.5.0. En RK3576, la similitud de coseno mínima en la salida de visión fue de 0,99638, lo que indica una degradación muy baja respecto al modelo original.

## Capacidades

- Generación de texto y respuesta a preguntas en formato conversacional, con contexto de hasta 8192 tokens.
- Comprensión de imágenes (image-text-to-text) mediante el encoder de visión 448×448 empaquetado como .rknn.
- Respuesta a preguntas sobre imágenes (image question), verificada en placa a contexto 8192.
- Ejecución local en NPU de Rockchip, sin dependencia de GPU ni de servicios en la nube.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Asistencia visual en dispositivos edge: el modelo puede recibir una imagen de 448×448 y responder preguntas sobre ella directamente en la NPU de una placa RK3588, útil en inspección visual sencilla, lectura de etiquetas o descripción de escenas sin conexión.
- Kioscos y terminales interactivos offline: con 8192 tokens de contexto y ejecución local, permite mantener conversaciones multi-turno en entornos sin red, como tótems informativos o paneles industriales.
- Clasificación y descripción de imágenes en cámaras inteligentes: integrado en un pipeline con RKNN Runtime, puede etiquetar o describir capturas en el propio dispositivo, reduciendo el ancho de banda frente a soluciones en la nube.
- Prototipado rápido en hardware Rockchip: gracias al bundle listo para RK3588 y RK3576 y a la guía de despliegue con Docker (reComputer AI Lab), sirve para validar ideas de producto multimodal en placas de bajo coste.
- Asistencia documental ligera en campo: lectura de formularios, tickets o pantallas mediante la entrada de imagen y generación de respuestas de texto breves en dispositivos portátiles alimentados por RK3576.
- Educación y demos de IA en el borde: al ser un modelo de 0,8B con licencia Apache 2.0 y consumos de RAM en torno a 2 GB, es adecuado para talleres, demostraciones y entornos de aprendizaje donde se quiere mostrar inferencia multimodal local.

## Benchmarks y rendimiento

La model card incluye un benchmark de placa medido con contexto 2048 (la exportación y las comprobaciones funcionales usaron 8192). La velocidad de decodificación es la mediana de tres ejecuciones nativas de 128 tokens, y la RAM se expresa en GB decimales por encima de la línea base en reposo.

| Variante | tok/s | RAM arranque (GB) | RAM estable (GB) |
|---|---:|---:|---:|
| RK3576 w4a16-g128 | 12,31 | 2,08 | 1,93 |
| RK3576 w8a8 | 9,72 | 2,36 | 2,12 |
| RK3588 w8a8 | 15,85 | 2,08 | 1,90 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- SoC compatible: Rockchip RK3588 (W8A8, tres núcleos NPU) y RK3576 (W8A8 o W4A16-g128, dos núcleos NPU).
- Tamaño de los artefactos: modelo de lenguaje RK3588 W8A8 de 1,22 GiB y encoder de visión de 0,20 GiB; el repo completo ocupa 4,6 GB.
- RAM estimada: entre 1,90 y 2,12 GB estables según variante, más la línea base del sistema.
- No requiere GPU dedicada (A100, H100, RTX 4090); la inferencia se ejecuta en la NPU integrada del SoC Rockchip.
- Runtime: RKLLM Runtime 1.3.1 y RKNN Runtime 2.5.0; contexto de ejecución de 8192 tokens.
- Despliegue: guía de Docker del autor (rkllm-docker) y catálogo reComputer AI Lab de Seeed Studio para RK3588.
- Rendimiento: 15,85 tok/s en RK3588 W8A8 y 9,72–12,31 tok/s en RK3576 según cuantización.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-RKLLM (este) | 0,8B | 8192 | .rkllm / .rknn para NPU Rockchip | Apache 2.0 | Hugging Face (HanzoHuang) |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | no disponible | safetensors (GPU/CPU) | Apache 2.0 | Hugging Face (Qwen) |
| Otras conversiones RKLLM de la familia Qwen | no disponible | no disponible | .rkllm para NPU Rockchip | según modelo base | Hugging Face |

La comparación directa con alternativas de la misma categoría (modelos multimodales ultraligeros para edge) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es un artefacto de despliegue, no un modelo entrenado: su calidad depende enteramente de Qwen3.5-0.8B, del que no se documentan datos de entrenamiento ni evaluación de sesgos.
- Riesgo de alucinación inherente a un modelo de 0,8B; no se han publicado métricas de fidelidad en la información disponible.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingüe más allá de lo que ofrezca el modelo base.
- La cuantización W8A8 y W4A16-g128 introduce pérdida de precisión; en visión, la similitud de coseno mínima reportada es 0,99638 en RK3576.
- La conversión a RKNN Toolkit2 2.3.2 emitió avisos de ancho de registro; conviene validar el comportamiento en la placa objetivo antes de producción.
- Las comprobaciones en placa descritas son "short functional checks" (texto e imagen), no una evaluación exhaustiva.
- Dependencia de hardware específico: no ejecutable en GPU convencional sin reconvertir; requiere RKLLM Runtime 1.3.1 y RKNN Runtime 2.5.0.
- Licencia Apache 2.0 permite uso comercial, pero debe respetarse la licencia y condiciones del modelo base Qwen3.5-0.8B.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validación muy limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HanzoHuang/Qwen3.5-0.8B-RKLLM
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Guía de runtime Docker RKLLM del autor: https://github.com/Hanzo-Huang/rkllm-docker
- Catálogo y guías de despliegue reComputer AI Lab (RK3588): https://sensecraft.seeed.cc/ai-lab/en/models?device=rk3588
