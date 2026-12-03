# Magnefic/DriveForge

## Resumen

DriveForge es una familia de modelos del mundo (world models) generativos de vídeo para conducción autónoma, desarrollada por Magnefic. El modelo sintetiza secuencias de vídeo multicámara coherentes —hasta cinco vistas simultáneas— a partir de condiciones de escena, y además puede operar en modo autorregresivo en tiempo real, lo que lo convierte en una herramienta tanto para aumento de datos como para simulación cerrada de entornos de conducción.

Técnicamente parte de `Wan2.2-TI2V-5B` como modelo base (un transformer de difusión de 5B parámetros) y le añade condicionamiento ControlNet con conciencia del terreno, geometría de rayos calibrada (GeoRay), captions con información de movimiento y atención cruzada entre vistas adyacentes. Los checkpoints publicados tienen 7.008.909.946 parámetros en BF16 cada uno.

Su relevancia actual reside en que libera bajo licencia Apache-2.0 un generador de vídeo multicámara con capacidad de streaming a 10 FPS en cinco cámaras sobre cuatro GPU NVIDIA A800, algo poco habitual en modelos de mundo para conducción, donde la mayoría de propuestas son propietarias o requieren infraestructura muy superior. La familia incluye variantes bidireccionales de alta fidelidad (1280×704) y una variante causal autorregresiva (832×480) optimizada para simulación en tiempo real.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (basado en Wan2.2-TI2V-5B) con ControlNet de escena y atención cruzada entre vistas |
| Parametros totales | 7.008.909.946 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana temporal de vídeo, no tokens de texto) |
| Tipos de cuantizacion | no disponible (checkpoints publicados en BF16) |
| Idiomas soportados | no disponibles (modelo de generación de vídeo, no de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

DriveForge se construye sobre el modelo de difusión vídeo `Wan2.2-TI2V-5B` y le incorpora tres componentes principales: un ControlNet de escenario con conciencia del terreno para condicionar la geometría de la escena, un módulo de geometría de rayos calibrada denominado GeoRay que alinea las proyecciones de las distintas cámaras, y atención cruzada entre vistas adyacentes para mantener la coherencia multi-cámara. Los captions de entrenamiento incorporan información de movimiento, de modo que el modelo aprende a asociar descripciones dinámicas con trayectorias y flujos de escena.

La innovación clave es el pipeline de destilación en tres etapas: causalización del modelo bidireccional, destilación de consistencia causal (Causal Consistency Distillation) y destilación DMD con Self-Forcing on-policy. Este proceso convierte el generador bidireccional original (50 pasos, CFG 5.0) en un generador causal de cuatro pasos (CFG 1.0) capaz de emitir streaming de cinco cámaras a 10 FPS. Los detalles de composición del dataset de entrenamiento (número de tokens, proporción de datos reales frente a sintéticos, uso de RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de vídeo multicámara coherente de hasta cinco vistas simultáneas (rigs PAV, nuScenes y Waymo).
- Síntesis de vídeo condicionada por escena con control geométrico y de terreno mediante ControlNet.
- Generación bidireccional de alta fidelidad a 1280×704 con 50 pasos y CFG 5.0.
- Generación causal autorregresiva en tiempo real a 832×480 con 4 pasos y CFG 1.0.
- Streaming de vídeo a 10 FPS en cinco cámaras sobre cuatro GPU A800.
- Simulación de escenarios de conducción para aumento de datos y pruebas en bucle cerrado.
- No se documentan capacidades de tool calling, agentes, razonamiento textual ni procesamiento de audio.
- Capacidades multilingües: no disponibles (modelo de vídeo, no de lenguaje).

## Casos de uso

- Aumento de datos para percepción: generar secuencias multicámara sintéticas con geometría calibrada para ampliar datasets de entrenamiento de detectores y segmentadores en condiciones poco frecuentes (lluvia, noche, maniobras atípicas).
- Simulación en bucle cerrado: usar la variante PAV-AR para emitir vídeo a 10 FPS y alimentar un planificador de conducción que reaccione a la escena generada, aprovechando la latencia de cuatro pasos.
- Validación de rigs de cámara: la variante bidireccional permite renderizar escenas a 1280×704 para comprobar la cobertura y calibración de un rig de cinco cámaras antes de montarlo en un vehículo real.
- Reproducción de escenarios de nuScenes y Waymo: los checkpoints específicos permiten regenerar vistas coherentes sobre esos datasets para tareas de re-simulación y análisis de fallos.
- Prototipado de sistemas ADAS: generar tráfico sintético controlado para probar algoritmos de predicción de trayectorias sin depender de flotas reales.
- Investigación en world models: servir como base abierta para experimentar con destilación causal, atención entre vistas y condicionamiento geométrico en un entorno reproducible.
- Demos y visualización: producir vídeos multicámara de alta calidad para comunicación técnica o revisión de diseño de escenarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Cada checkpoint pesa 14.017.963.260 bytes (unos 14 GB) en BF16; se necesita VRAM adicional para el VAE (`Wan2.2_VAE.pth`), el encoder T5 (`models_t5_umt5-xxl-enc-bf16.pth`) y el tokenizador `google/umt5-xxl`.
- La configuración de referencia para streaming en tiempo real son cuatro GPU NVIDIA A800 (80 GB cada una) para la variante PAV-AR a 10 FPS y cinco cámaras.
- Las variantes bidireccionales a 1280×704 con 50 pasos requieren más cómputo por muestra; no se especifica el número exacto de GPU en la información disponible.
- No se documenta si el modelo cabe en GPU de consumo (RTX 4090, etc.); por el tamaño de los pesos y las dependencias auxiliares, es previsible que requiera al menos una GPU de 24-48 GB, pero este dato no está confirmado.
- Opciones de despliegue: el repositorio oficial `linghaiCTL/DriveForge` incluye scripts de inferencia bidireccional, autorregresiva y paralelismo de secuencia multi-GPU. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de difusión de vídeo).
- Latencia y throughput: 10 FPS en cinco cámaras con cuatro A800 para la variante AR; el resto de cifras no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / resolución | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DriveForge | 7.008.909.946 | 1280×704 (Bi) / 832×480 (AR), 5 vistas | Vídeo multicámara | Apache-2.0 | Pesos abiertos en HF |
| Wan2.2-TI2V-5B (base) | ~5B (modelo base) | Vídeo texto-a-vídeo | Vídeo | según modelo original | Pesos abiertos |
| Alternativas de world models para conducción | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada no incluye comparaciones con otros modelos de mundo para conducción autónoma; los datos de la tabla para alternativas distintas de Wan2.2 son "no disponible".

## Limitaciones y advertencias

- Modelo especializado en vídeo de conducción; no es un modelo de lenguaje y no ofrece generación de texto, código ni razonamiento simbólico.
- Los checkpoints dependen de componentes externos de `Wan-AI/Wan2.2-TI2V-5B` (VAE, encoder T5 y tokenizador) que no se redistribuyen y mantienen sus licencias originales; es necesario descargarlos por separado.
- La licencia Apache-2.0 aplica a los pesos publicados, pero el uso comercial debe verificar también las licencias de las dependencias upstream.
- Riesgo de alucinación visual: al ser un modelo generativo, puede producir geometrías o dinámicas físicamente inconsistentes, especialmente en escenarios fuera de la distribución de entrenamiento.
- La variante AR a 832×480 y cuatro pasos sacrifica fidelidad frente a la bidireccional; no es adecuada para tareas que exijan máximo detalle visual.
- El rendimiento en tiempo real está atado a una configuración de cuatro A800; no se documenta comportamiento en hardware inferior.
- No se dispone de información sobre sesgos demográficos, geográficos o de condiciones meteorológicas del dataset de entrenamiento.
- El repositorio tiene 0 descargas y 1 like en el momento de la ficha; se trata de un lanzamiento muy reciente (diciembre de 2026) sin validación comunitaria extensa.
- El informe técnico completo aún no está publicado ("Coming soon"), lo que limita la reproducibilidad de los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/Magnefic/DriveForge
- Paper (arXiv): https://arxiv.org/abs/2612.03708
- Página del proyecto: https://linghaictl.github.io/DriveForge
- Código de inferencia: https://github.com/linghaiCTL/DriveForge
- Modelo base upstream: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- VAE opcional para decodificación en streaming (TAEH): https://github.com/madebyollin/taehv
