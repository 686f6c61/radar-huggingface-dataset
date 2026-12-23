# AEmotionStudio/foundation1-models

## Resumen

Foundation-1 es un modelo de generación de audio a partir de texto (text-to-audio) especializado en la síntesis de bucles musicales y one-shots listos para producción. Lo desarrolla RoyalCities y está afinado sobre Stable Audio Open 1.0 de Stability AI; este repositorio de AEmotionStudio es un espejo sin control de acceso (ungated) de los pesos originales, mantenido para su uso con MAESTRO y ComfyUI-FFMPEGA.

El modelo destaca por su control granular sobre la estructura musical: permite especificar BPM, número de compases, tonalidad y modo, familia de instrumento (más de 30), etiquetas tímbricas (más de 100) y efectos (reverb, delay, chorus, distorsión). El repositorio incluye tres checkpoints: Foundation-1 (v1) para bucles y one-shots, Foundation-1.2 Samples (mejora los one-shots manteniendo la calidad de los bucles) y Foundation-1.2 Keybeds (notas consistentes en altura para construir instrumentos de sampler reproducibles).

La relevancia actual reside en que ofrece generación de audio musical de alta fidelidad con pesos abiertos y licencia permisiva para uso comercial por debajo de un umbral de facturación, integrándose en flujos de trabajo de producción musical asistida por IA mediante ComfyUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) con condicionadores de segundos y VAE Oobleck; codificador de texto T5 heredado de Stable Audio Open |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (condicionamiento por prompt de texto; ventana temporal de generación no especificada) |
| Tipos de cuantizacion | FP16 (checkpoints en safetensors); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | Stability AI Community License |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura de Stable Audio Open 1.0: un Diffusion Transformer (DiT) que genera audio latente condicionado por el texto y por condicionadores temporales (segundos), con un VAE Oobleck para codificar y decodificar el audio. El codificador de texto T5 proviene del modelo base de Stable Audio Open. Cada checkpoint es autocontenido (DiT, condicionadores y VAE) y comparte un único `model_config.json`.

El entrenamiento de Foundation-1 parte de Stable Audio Open 1.0 y se afina específicamente para la generación de bucles musicales y one-shots con control de estructura musical (BPM, compases, tonalidad), identidad instrumental y timbre. La variante Keybeds se entrena sobre secuencias de múltiples notas para mantener el timbre constante a lo largo de las alturas: un front end fija el descriptor del usuario e inyecta la gramática de notas, con hasta seis notas por fragmento, 3,0 s por nota y 0,25 s de separación (19,25 s por fragmento), reutilizando una semilla por fragmento y recortando los fragmentos en zonas de sampler. No se documentan el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de audio musical a partir de texto (text-to-audio) con control de estructura: BPM, número de compases, compás y tonalidad/modo.
- Control de identidad instrumental con más de 30 familias de instrumentos (sintetizador, cuerdas, metales, guitarra, etc.).
- Control tímbrico con más de 100 etiquetas de timbre (cálido, brillante, áspero, cristalino, etc.).
- Control de efectos: reverb, delay, chorus, distorsión y otros, mediante prompting de FX.
- Generación de bucles sin cortes y sincronizados al tempo, diseñados para superposición.
- Checkpoint Foundation-1.2 Samples orientado a mejorar one-shots manteniendo la calidad de los bucles.
- Checkpoint Foundation-1.2 Keybeds para generar notas consistentes en altura y construir instrumentos de sampler reproducibles.
- Sistema de prompting por capas: `[Instrument Family], [Sub-Family], [Timbre Tags], [FX Tags], [BPM], [Bars], [Key]`.
- Integración con ComfyUI mediante el nodo FFMPEGA Agent (modo `no_llm_mode` = `generate_sample`).
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Producción musical asistida: generar bucles de sintetizador, cuerdas o batería con BPM y tonalidad exactos para encajarlos directamente en una sesión de DAW, gracias al control de estructura musical del modelo.
- Construcción de instrumentos de sampler: usar el checkpoint Keybeds para generar notas consistentes en altura a lo largo de rangos cromáticos y recortarlas en zonas de sampler reproducibles.
- Diseño de sonido y one-shots: generar samples individuales con control de timbre y efectos (reverb, delay, distorsión) para librerías de sonido.
- Composición de bucles para música de fondo o bandas sonoras: crear bucles sin cortes y sincronizados al tempo para pistas que deban superponerse.
- Prototipado rápido en ComfyUI: integrar el nodo FFMPEGA Agent en flujos de generación de audio para iterar sobre ideas musicales con prompts estructurados.
- Exploración tímbrica y de efectos: combinar etiquetas de timbre y FX para experimentar con paletas sonoras antes de llevar la idea a un instrumento real.
- Generación de variaciones de un mismo motivo: reutilizar una semilla por fragmento para mantener coherencia tímbrica entre notas o secciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 7 GB durante la generación (según la model card).
- GPU recomendadas: RTX 3090 (referencia de la model card); no se documentan otras GPU específicas como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, con unos 7 GB de VRAM, lo que lo hace compatible con tarjetas de gama alta de consumo como la RTX 3090.
- Velocidad de generación estimada: aproximadamente 7-8 segundos por sample en una RTX 3090.
- Opciones de despliegue: ComfyUI mediante el nodo FFMPEGA Agent (descarga automática de los pesos a `ComfyUI/models/foundation1/`); también es utilizable con stable-audio-tools, dado que los checkpoints son autocontenidos y comparten `model_config.json`.
- Tamaño de cada checkpoint: 2,43 GB (FP16); el repositorio completo ocupa 7,3 GB.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / duración | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Foundation-1 (este) | Text-to-audio musical (DiT + VAE Oobleck) | no disponible | no disponible | Stability AI Community License | Pesos abiertos (espejo ungated) |
| Stable Audio Open 1.0 | Text-to-audio (modelo base) | no disponible | no disponible | Stability AI Community License | Pesos abiertos |
| RoyalCities/Foundation-1 | Text-to-audio musical (original) | no disponible | no disponible | Stability AI Community License | Pesos abiertos (upstream) |

No se dispone de datos de benchmarks ni de especificaciones de parámetros para comparar el rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Licencia restrictiva para grandes empresas: el uso comercial es gratuito solo para entidades con facturación anual inferior a 1 millón de dólares; por encima de ese umbral se requiere una licencia Enterprise de Stability AI.
- Es un espejo no oficial: los créditos y la responsabilidad del modelo corresponden a RoyalCities y Stability AI; el mantenimiento del repositorio depende de AEmotionStudio.
- Riesgo de alucinación auditiva: como modelo generativo de audio, puede producir artefactos, incoherencias tímbricas o resultados que no coincidan con el prompt.
- Control limitado fuera del dominio musical: el modelo está afinado para bucles y one-shots; no se documenta su comportamiento en otros tipos de audio (voz, efectos de sonido no musicales).
- Idiomas no documentados: no se especifica el soporte multilingüe en los prompts de texto.
- Sin datos de benchmarks: no hay métricas públicas de calidad objetiva que permitan comparar su rendimiento con alternativas.
- Dependencia de la arquitectura de Stable Audio Open: los checkpoints requieren stable-audio-tools y el codificador T5 del modelo base para funcionar.
- Requisitos de VRAM moderados pero no triviales: unos 7 GB, lo que excluye GPU de gama baja.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AEmotionStudio/foundation1-models
- Modelo original (RoyalCities/Foundation-1): https://huggingface.co/RoyalCities/Foundation-1
- Stable Audio Open 1.0 (modelo base): https://huggingface.co/stabilityai/stable-audio-open-1.0
- Estrategia de entrenamiento de Keybeds: https://huggingface.co/RoyalCities/Foundation-1/blob/7b10fbbbc1be2f54cbc5540aab89ee383bc94e4a/keybed_training_strategy.md
- Repositorio MAESTRO: https://github.com/AEmotionStudio
- Repositorio ComfyUI-FFMPEGA: https://github.com/AEmotionStudio/ComfyUI-FFMPEGA
