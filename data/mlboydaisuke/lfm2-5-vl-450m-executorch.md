# mlboydaisuke/LFM2.5-VL-450M-ExecuTorch

## Resumen

LFM2.5-VL-450M-ExecuTorch es una exportación en formato ExecuTorch (`.pte`) del modelo visión-lenguaje LiquidAI/LFM2.5-VL-450M, publicada por el usuario mlboydaisuke. El paquete contiene un único archivo (`lfm2_5_vl_450m_xnnpack_8da4w.pte`, 369 MB) con tres puntos de entrada (`vision_encoder`, `token_embeddings` y `text_model`) que exponen el modelo multimodal completo al runtime `MultimodalPrefiller` de ExecuTorch, pensado para inferencia en dispositivo con el backend XNNPACK.

El modelo base combina una torre de visión SigLIP 2 (768 de ancho, 12 capas) con un decodificador LFM2 (1024 de ancho, 16 capas) y un vocabulario de 64.400 tokens. La conversión aplica cuantización no uniforme: int4 por grupos de 32 en el decodificador, int8 por canal de salida en la torre de visión y int8 por grupos de 64 en la tabla de embeddings, lo que reduce el artefacto de 566 MB a 369 MB.

Su relevancia radica en que resuelve un problema concreto de despliegue: los runners multimodales de ExecuTorch exigen un módulo que exponga `token_embeddings` y `text_model` en el mismo grafo, algo que no cumplen los paquetes que separan visión y texto en dos `.pte` distintos. Además, documenta cifras medidas en hardware real (iPhone 17 Pro: apertura en 0,3 s y 37 tok/s).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje: torre SigLIP 2 (768 de ancho, 12 capas) + decodificador LFM2 (1024 de ancho, 16 capas) |
| Parámetros totales | 450M (según denominación del modelo base; no se detalla el desglose) |
| Parámetros activos | no disponible |
| Longitud de contexto | `CONTEXT` configurable; el autor recomienda 512 para móvil (arena de 164 MB); a 4096 la arena sube a 3,7 GB y el proceso muere en iOS |
| Tipos de cuantización | Decodificador int4 por grupos de 32; torre de visión int8 por canal de salida; embeddings int8 por grupos de 64 (formato 8da4w + XNNPACK) |
| Idiomas soportados | no disponible |
| Licencia | other (LFM Open License v1.0 según la model card) |
| Formato de pesos | ExecuTorch `.pte` (XNNPACK) |

## Arquitectura y entrenamiento

El modelo sigue un esquema estándar de visión-lenguaje con proyector: la torre SigLIP 2 procesa la imagen como patches de 32×32 (una tesela de 512×512 produce 1024 patches con máscara de atención `[1, 1024]`), y el proyector aplica un pixel-unshuffle que reduce 1024 patches a 256 filas en el espacio de embeddings del decodificador. El decodificador LFM2 emplea convolución corta en ventana además de atención; la exportación unifica las dos rutas de código que usa `transformers` (convolución en ventana para el prompt y actualización fusionada de un paso para cada token) en un único camino sin ramas que arrastra las últimas `kernel - 1` columnas.

La conversión requirió cuatro reescrituras: fijar la rejilla de posición de SigLIP 2 (que `torch.export` no puede seguir cuando se lee de un tensor), devolver la rejilla al proyector, aplicar cuantización heterogénea (con int4 uniforme el modelo lee el cartel "Pizza Express" como "Pocket Express") y mantener la caché dentro de `text_model`, ya que ExecuTorch copia los buffers mutables en cada método que los referencia y separar prefill y decode impediría compartir estado.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto condicionada por imagen (image-text-to-text), con descripción de escenas, objetos, personas y lectura de texto en carteles.
- Respuesta a preguntas abiertas sobre el contenido de una fotografía, en modo greedy verificado por el autor.
- Reconocimiento de texto en imagen (OCR básico): el autor valida que lee correctamente el rótulo "Pizza Express".
- Inferencia en dispositivo (on-device) sobre CPU mediante XNNPACK, sin dependencia de servidor.
- Soporte multimodal con caché de secuencia gestionada dentro del grafo de texto.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, audio u otras modalidades: no disponible.

## Casos de uso

- Descripción automática de imágenes en aplicaciones móviles: el modelo procesa una tesela de 512×512 y genera un pie de foto en menos de 3 segundos (96 tokens a 37 tok/s en iPhone 17 Pro), lo que permite integrarlo en flujos de accesibilidad o etiquetado rápido sin conexión.
- Asistencia a personas con discapacidad visual: la ventana de contexto de 512 tokens recomendada para móvil deja margen para una pregunta larga y una respuesta extensa, suficiente para consultas de tipo "¿qué hay delante de mí?".
- Verificación de inventario o estanterías en retail: el modelo lee rótulos y describe escenas, y su ejecución local evita enviar fotografías de tienda a servicios externos.
- Prototipado de pipelines multimodales en iOS: el paquete expone los tres métodos que espera `MultimodalPrefiller::load`, por lo que sirve como referencia para validar integraciones de visión-lenguaje en ExecuTorch.
- Clasificación y filtrado de imágenes en el borde: con cuantización int4/int8 y 369 MB de artefacto, cabe en dispositivos con memoria limitada para prefiltrar contenido antes de enviarlo a un modelo mayor.
- Educación y demostraciones de IA en dispositivo: permite mostrar un VLM funcionando en CPU de teléfono con latencias medibles y sin infraestructura de servidor.
- Análisis de documentos fotografiados con texto visible: la lectura de rótulos verificada sugiere utilidad para extraer texto de carteles, etiquetas o pizarras en condiciones controladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de rendimiento son mediciones del autor:

| Métrica | Valor | Condiciones |
|---|---|---|
| Tiempo de apertura | 0,3 s | iPhone 17 Pro, XNNPACK CPU, build Release, archivo de 566 MB |
| Velocidad de generación | 37 tok/s (96 tokens en 2,6 s) | iPhone 17 Pro, XNNPACK CPU, build Release, archivo de 566 MB |
| Correlación de la torre de visión | 0,98678 (peor caso) | 24 fotografías frente al modelo sin tocar |
| Correlación de logits del primer paso | 0,98109 (top-1 idéntico) | Tabla de embeddings en int8 |
| Correlación de logits del primer paso | 0,98147 | Tabla de embeddings en fp32 |
| Arena de memoria a `CONTEXT=4096` | 3,7 GB | iOS mata el proceso con señal 9 |
| Arena de memoria a `CONTEXT=512` | 164 MB | Recomendado para móvil |

El autor advierte que las cifras de apertura y velocidad se midieron antes de cuantizar la tabla de embeddings (566 MB → 369 MB) y no se han vuelto a medir.

## Requisitos de hardware

- VRAM/RAM para inferencia: el artefacto pesa 369 MB; la arena de memoria del planificador depende de `CONTEXT` (164 MB con 512, 3,7 GB con 4096).
- GPU recomendadas: no aplica; la exportación es para CPU con XNNPACK.
- Cabe en GPU de consumo: no aplica en esta exportación; el objetivo es móvil y CPU.
- Hardware verificado: iPhone 17 Pro (mediciones) y Mac arm64 (verificación de corrección, 2026-08-21).
- Opciones de despliegue: runtime ExecuTorch con backend XNNPACK; scripts de conversión en `executorch-models` y muestra iOS en `executorch-samples`.
- Latencia y throughput: 0,3 s de apertura y 37 tok/s en iPhone 17 Pro con el build de 566 MB.
- Requisito de entrada: imágenes recortadas en cuadrado (center-crop) antes del procesador, porque el grafo acepta exactamente una tesela de 32×32 patches.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| LFM2.5-VL-450M-ExecuTorch | 450M | 512 recomendado (hasta 4096 con penalización de memoria) | ExecuTorch `.pte` | LFM Open License v1.0 | Cuantización int4/int8, orientado a móvil |
| LiquidAI/LFM2.5-VL-450M | 450M | no disponible | safetensors (modelo base) | LFM Open License v1.0 | Modelo original sin cuantizar ni exportar |
| SmolVLM2 | no disponible | no disponible | safetensors | no disponible | Mencionado por el autor como referencia de embeddings no atados |

No se dispone de comparativas de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La entrada debe ser una imagen recortada en cuadrado: el grafo acepta una única tesela de 32×32 patches; alimentar una imagen estirada produce descripciones erróneas (el propio modelo calificó una escena como "distorted and warped").
- `CONTEXT` es un límite superior que dimensiona la arena de memoria: con 4096 el proceso muere en iOS; hay que fijarlo a 512 o menos en móvil.
- La cuantización int4 en la torre de visión degrada la lectura de texto: con int4 uniforme el modelo confunde "Pizza Express" con "Pocket Express"; por eso se usa int8 en esa parte.
- El rendimiento medido (37 tok/s, 0,3 s de apertura) corresponde al archivo de 566 MB y no se ha vuelto a medir tras reducir a 369 MB.
- Licencia "other" con LFM Open License v1.0: es necesario revisar sus términos antes de uso comercial.
- Idiomas soportados no disponibles; no hay garantía de comportamiento multilingüe.
- Riesgo de alucinación no cuantificado: no se han publicado evaluaciones de fidelidad más allá de tres fotografías de verificación.
- Solo se ha verificado en Mac arm64 y iPhone 17 Pro; no hay datos de otros dispositivos.
- No hay soporte documentado de tool calling, agentes ni modo thinking.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/LFM2.5-VL-450M-ExecuTorch
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-VL-450M
- Scripts de conversión: https://github.com/john-rocky/executorch-models
- Muestra iOS: https://github.com/john-rocky/executorch-samples
