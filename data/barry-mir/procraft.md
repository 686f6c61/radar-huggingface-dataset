# barry-mir/procraft

## Resumen

ProCraft es un modelo de lenguaje autoregresivo sobre códecs de audio de 0,5B parámetros (872.613.016 parámetros totales según los metadatos del Hub) que edita fragmentos musicales de 30 segundos a partir de instrucciones en texto libre. Lo desarrollan Yuan-Chiao Cheng, Yi-Hsuan Yang y Vincent K.M. Cheung, y se presenta en ICLR 2027 (arXiv:2611.07423). Resuelve un problema concreto de edición musical: aplicar operaciones de producción sobre audio existente sin necesidad de un DAW ni de cadenas de procesado manuales.

El modelo cubre siete operaciones (eliminación de pistas, extracción, acompañamiento, cover, transferencia de instrumento, denoising y efectos de audio) sobre ocho familias de instrumentos, y admite peticiones compuestas como "quitar la batería y añadir reverb a la guitarra". Se construye sobre el tronco InspireMusic-Base con fine-tuning completo y opera sobre códigos congelados de WavTokenizer a 24 kHz y 75 Hz. Es relevante porque demuestra que un modelo de 0,5B puede abordar edición musical condicionada por lenguaje natural con una receta de datos totalmente sintética.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo sobre códecs de audio (trunk InspireMusic-Base, fine-tuning completo) |
| Parametros totales | 872.613.016 (aproximadamente 0,5B según la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (edita fragmentos de 30 s) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible (instrucciones en texto libre; idioma no especificado) |
| Licencia | MIT |
| Formato de pesos | safetensors (bf16, 491 tensores) |

## Arquitectura y entrenamiento

ProCraft es un modelo de lenguaje autoregresivo que modela secuencias de tokens de audio producidos por WavTokenizer (24 kHz, 75 Hz). El tronco es InspireMusic-Base, sometido a fine-tuning completo; el modelo lee y escribe códigos de WavTokenizer congelados. La decodificación por defecto pasa por el módulo de super-resolución flow-matching y el vocoder HifiCodec a 48 kHz de InspireMusic-1.5B (unos 0,85 GB, sin necesidad del LLM de 1.5B); las métricas del paper se calcularon con decodificación directa de WavTokenizer y remuestreo a 48 kHz (`--no-superres`).

El entrenamiento se realizó únicamente con pares sintetizados al vuelo a partir de Slakh2100 (CC BY 4.0), con eventos de FSD50K e instrucciones generadas por Qwen3-30B-A3B-Instruct-2507. La receta está en `recipes/train_procraft.sh` del repositorio de código. No se reportan en la información disponible datos sobre número total de tokens de entrenamiento ni sobre fases de RLHF o DPO.

## Capacidades

- Edición musical de fragmentos de 30 s condicionada por instrucciones en texto libre.
- Siete operaciones: eliminación de pistas, extracción, acompañamiento, cover, transferencia de instrumento, denoising y efectos de audio.
- Cobertura de ocho familias de instrumentos.
- Peticiones compuestas en una sola instrucción (por ejemplo, eliminar batería y aplicar reverb a la guitarra).
- Pipeline audio-to-audio: entrada de audio y salida de audio editado.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio de entrada distinto del propio audio musical.

## Casos de uso

- Extracción de pistas para remezclas: el modelo permite aislar un instrumento concreto (por ejemplo, "extract the bass") a partir de una mezcla de 30 s, lo que resulta útil en flujos de producción donde no se dispone de las pistas originales.
- Creación de versiones cover: aplicar la operación de cover sobre un fragmento para obtener una versión reinterpretada sin reconstruir manualmente la instrumentación.
- Limpieza de grabaciones: la operación de denoising permite recuperar tomas con ruido de fondo antes de integrarlas en una mezcla.
- Aplicación de efectos por instrucción: añadir reverb, delay u otros efectos a instrumentos concretos mediante texto, evitando configurar cadenas de plugins.
- Generación de acompañamiento: la operación de acompañamiento permite añadir una base instrumental a una pista existente, útil en prototipado rápido de canciones.
- Transferencia de instrumento en maquetas: sustituir el timbre de una pista (por ejemplo, cambiar un piano por una guitarra) para evaluar arreglos alternativos antes de grabar.
- Automatización de tareas de postproducción en lotes: al ser un modelo de 0,5B con pesos en bf16 y licencia MIT, puede desplegarse en pipelines que procesen muchos fragmentos de 30 s con instrucciones predefinidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 872.613.016 parámetros en bf16, los pesos ocupan aproximadamente 1,7 GB, a lo que hay que sumar el tronco InspireMusic-Base, los ficheros de WavTokenizer y, opcionalmente, el módulo de super-resolución y el vocoder de InspireMusic-1.5B (unos 0,85 GB).
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño de los pesos, aunque no se documenta una GPU concreta verificada.
- Opciones de despliegue: scripts de Python del repositorio (`scripts/edit.py`) y API `procraft_model.load_pretrained`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de modelos comparables de edición musical condicionada por texto (parámetros, contexto, rendimiento o licencia) que permitan una comparativa rigurosa. No disponible.

## Limitaciones y advertencias

- El modelo edita fragmentos de 30 segundos; no se documenta soporte para piezas más largas.
- Requiere descargar por separado InspireMusic-Base desde ModelScope (`iic/InspireMusic`) y, para la decodificación por defecto, los ficheros de super-resolución y vocoder de InspireMusic-1.5B (`iic/InspireMusic-1.5B`).
- El entrenamiento se basa en datos sintéticos generados al vuelo desde Slakh2100 y FSD50K, con instrucciones generadas por Qwen3-30B-A3B-Instruct-2507; el comportamiento fuera de esa distribución no está documentado.
- No se especifican sesgos conocidos ni tasas de alucinación en la información disponible.
- No se especifican los idiomas soportados para las instrucciones.
- La licencia es MIT, sin restricciones documentadas para uso comercial, pero el modelo depende de componentes de terceros (InspireMusic, WavTokenizer) cuyas licencias deben verificarse por separado.
- Las métricas del paper se obtuvieron con un modo de decodificación distinto (`--no-superres`) al usado por defecto en los scripts, lo que puede afectar a la reproducibilidad de los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/barry-mir/procraft
- Paper: https://arxiv.org/abs/2611.07423
- Código: https://github.com/barry-mir/procraft
- Demo: https://barry-mir.github.io/procraft-demo/
- InspireMusic-Base (ModelScope): `iic/InspireMusic`
- InspireMusic-1.5B (ModelScope): `iic/InspireMusic-1.5B`
