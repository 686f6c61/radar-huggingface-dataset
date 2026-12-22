# eousphoros/inkling-lambda-sft

## Resumen

Inkling Lambda SFT es un ajuste fino supervisado (SFT) del modelo base multimodal Inkling 2 Mini Base, desarrollado por Thinking Machines Lab y publicado por el usuario eousphoros en Hugging Face. El modelo resuelve el problema de disponer de un punto de partida ya alineado con un formato de chat y con capacidad de uso de herramientas, listo para entrenamiento con RL, sin necesidad de partir del checkpoint base crudo.

Arquitectura transformer autoregresiva con capas MoE dispersas y mecanismo de "looping" en las capas intermedias: 24 capas de pesos que se aplican 48 veces por token (las 12 capas centrales se ejecutan tres veces con pesos compartidos). El modelo tiene 26.4B parámetros totales y 5.4B activos por token, con una ventana de contexto de hasta 512K tokens y soporte nativo de entrada de imagen y texto.

El ajuste se realizó durante una época sobre 14.014 conversaciones (11.630 de persona Lambda y 2.384 episodios agénticos con uso de herramientas), en 438 actualizaciones con Adam y una tasa de aprendizaje de 3e-5 para los expertos y 1e-5 para el resto. No incluye entrenamiento de preferencias ni RL, por lo que no debe desplegarse directamente a usuarios finales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con MoE disperso y looping de capas (24 capas de pesos, 48 aplicaciones por token) |
| Parametros totales | 26.4B |
| Parametros activos | 5.4B (incluye el efecto del looping; 3.4B con una sola pasada) |
| Longitud de contexto | Hasta 512K tokens |
| Tipos de cuantizacion | NVFP4 y MXFP8 (formato mixto del checkpoint base) |
| Idiomas soportados | Ingles y soporte multilingue general |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (checkpoint de ~20 GB en precision mixta NVFP4/MXFP8) |

## Arquitectura y entrenamiento

Inkling 2 Mini Base es un transformer autoregresivo multimodal con capas de alimentación directa MoE dispersas. En cada capa, cada token se enruta a 8 de 128 expertos. La atención combina capas locales y globales. Las 12 capas centrales se ejecutan tres veces con pesos compartidos, lo que da 48 aplicaciones de capa por token a partir de 24 capas de pesos; el recuento de parámetros activos de 5.4B refleja ese efecto (3.4B en una pasada, más ~1.0B por cada pasada adicional). El modelo es nativamente multimodal: las imágenes se codifican mediante un vision transformer y se proyectan junto con el texto en un espacio oculto compartido que procesa el decoder.

El ajuste SFT de Inkling Lambda SFT utilizó entropía cruzada estándar con todos los pesos del modelo de lenguaje entrenables, sobre 14.014 conversaciones (11.630 de persona Lambda y 2.384 episodios de uso de herramientas agéntico registrados en Turnstone), en 438 actualizaciones de 32 conversaciones con Adam, tasa de aprendizaje de 3e-5 para los expertos y 1e-5 para el resto, con warm-up y decaimiento coseno. El encoder de visión, la plantilla de chat, el tokenizador y la cabeza de borrador MTP (multi-token prediction) son los del modelo base, sin cambios. Los datos de entrenamiento del base incluyen texto, imágenes y vídeo de fuentes públicas, de terceros, internas y sintéticas, con procesos de deduplicación y filtrado.

## Capacidades

- Generación de texto y razonamiento en formato conversacional, siguiendo la plantilla de chat de Inkling 2 Mini.
- Comprensión de imágenes: entrada multimodal de texto e imagen con salida de texto; dimensiones de imagen óptimas entre 40 px y 4096 px.
- Uso de herramientas (tool calling) y episodios agénticos de múltiples pasos, adquiridos mediante los 2.384 episodios de entrenamiento.
- Capacidad de razonamiento con etiquetas think heredada del modelo base.
- Soporte multilingüe general, con inglés como idioma principal.
- Contexto largo de hasta 512K tokens para conversaciones y documentos extensos.
- Cabeza de borrador MTP (multi-token prediction) para decodificación especulativa, heredada del base.

## Casos de uso

- Punto de partida para RL: el modelo ya sigue el formato de chat, razona y llama a herramientas, por lo que es adecuado como checkpoint inicial para entrenamiento con refuerzo sin partir del base crudo.
- Entrenamiento de personas y personajes: los 11.630 diálogos de persona Lambda lo hacen idóneo para ajustes de carácter o estilo conversacional controlado.
- Investigación en métodos de post-entrenamiento: permite experimentos comparativos de midtraining y post-training sobre un checkpoint ya parcialmente alineado.
- Agentes con uso de herramientas en entornos de desarrollo: los episodios agénticos de Turnstone permiten integrarlo en pipelines de automatización con llamadas a funciones, aunque requiere validación previa en producción.
- Análisis de documentos e imágenes con contexto largo: la ventana de 512K tokens y la entrada multimodal permiten procesar informes extensos con figuras en una sola pasada.
- Investigación de interpretabilidad: al conservar la arquitectura de looping y los pesos del base, sirve para estudiar el comportamiento de capas repetidas y el enrutamiento MoE.
- Evaluación comparativa de cuantización: el formato mixto NVFP4/MXFP8 permite medir el impacto de precisiones bajas en un modelo multimodal de 26.4B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del modelo base indica explícitamente que no publica una suite de benchmarks independiente por tratarse de un checkpoint de investigación y ajuste fino; para evaluaciones posteriores del linaje se remite a la model card de Inkling 2 Mini.

## Requisitos de hardware

- Checkpoint de ~20 GB en precision mixta NVFP4/MXFP8; se recomienda un mínimo de 32 GB de VRAM para inferencia.
- Soporte oficial para 1x NVIDIA DGX Spark; otros GPUs y plataformas son posibles con 32 GB o más de VRAM.
- No se confirma que quepa en GPUs de consumo de 24 GB en el formato distribuido; con cuantizaciones adicionales no documentadas no hay datos disponibles.
- Frameworks de despliegue soportados para NVIDIA: SGLang, vLLM y Hugging Face Transformers con sus dependencias.
- Latencia y throughput estimados: no disponibles.
- El modelo base también está disponible en la plataforma Tinker para ajuste con LoRA y muestreo de completados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Inkling Lambda SFT | 26.4B totales / 5.4B activos | 512K | Apache 2.0 | SFT sobre Inkling 2 Mini Base, sin RL ni preferencias |
| Inkling 2 Mini Base | 26.4B totales / 5.4B activos | 512K | Apache 2.0 | Checkpoint base sin post-entrenamiento |
| Inkling 2 Mini | No disponible | No disponible | Apache 2.0 | Version post-entrenada recomendada para produccion |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada para ampliar la comparativa.

## Limitaciones y advertencias

- Sin post-entrenamiento de seguridad: no hay entrenamiento de rechazo, anti-sicofancia ni seguridad conversacional; no debe desplegarse directamente a usuarios finales.
- Sin entrenamiento de preferencias ni RL: el seguimiento de instrucciones y la calidad conversacional pueden ser inferiores a los de un modelo alineado.
- Riesgo de alucinación inherente a un modelo de 26.4B con solo una época de SFT y sin datos de evaluación publicados.
- Idiomas: inglés como idioma principal; el soporte multilingüe es general y no está evaluado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor remite a la política de uso aceptable de Thinking Machines Lab.
- El checkpoint conserva el formato NVFP4/MXFP8 del base, lo que limita las opciones de cuantización adicionales y el despliegue en hardware no NVIDIA sin conversión.
- La fecha de creación del repositorio (diciembre de 2026) y el recuento de descargas (0) indican un modelo muy reciente y sin validación comunitaria.
- El recuento de parámetros no está verificado según la información de Hugging Face; no deben inferirse tamaños de pesos ni requisitos de VRAM a partir de él.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/eousphoros/inkling-lambda-sft
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base
- Modelo post-entrenado recomendado: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Model card de Inkling 2 Mini: https://thinkingmachines.ai/model-card/inkling-2-mini/
- Tinker Cookbook: https://github.com/thinking-machines-lab/tinker-cookbook
- Documentación de Tinker: https://tinker-docs.thinkingmachines.ai/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Política de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
