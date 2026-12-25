# abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-2.5bpw-BASALT

## Resumen

Qwen3.8-27B-Heretic-FITQ2-2.5bpw-BASALT es un paquete cuantizado del modelo Qwen3.8-27B-Heretic-FITQ2-2.5bpw, publicado por abliter8-ai el 24 de diciembre de 2026. Se distribuye en formato BASALT, una librería y contenedor de pesos propio del mismo autor, y deriva de un checkpoint ya bóveda con sufijo «Heretic», que en la nomenclatura del autor indica un ajuste de tipo abliteración (eliminación de la dirección de rechazo) y cuantización FITQ2 a 2,5 bits por peso (bpw).

El modelo base es de la familia Qwen3 de 27.000 millones de parámetros, aunque la ficha no incluye datos de arquitectura, longitud de contexto ni idiomas. Este paquete concreto ocupa 21,039 GiB en pesos nativos y contiene una mezcla de 97 tensores BF16, 553 F32, 1 F8_E4M3, 192 NVFP4_PLANES y 216 Q8_0, lo que indica una cuantización híbrida orientada a GPU Blackwell (FP4 nativo) con algunas capas sin cuantizar.

Su relevancia es limitada y muy experimental: el repositorio tiene 0 descargas y 0 «likes», no declara licencia ni idiomas, y el propio autor advierte de que la velocidad y la calidad de generación en GPU objetivo no se han medido. Debe tratarse como un artefacto de investigación, no como un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (deriva de la familia Qwen3; arquitectura del base no detallada) |
| Parámetros totales | no disponible (el identificador indica 27B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | híbrida: BF16 (97 tensores), F32 (553), F8_E4M3 (1), NVFP4_PLANES (192), Q8_0 (216); 2,5 bpw en el padre |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | BASALT (librería `basalt`), 21,039 GiB en pesos nativos; tamaño del repo 22,6 GB |
| Modelo base | abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-2.5bpw |
| Verificación de integridad | checksums de metadatos y secciones verificados; `SHA256SUMS` incluido |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo ni su proceso de entrenamiento. Por el identificador se deduce que el checkpoint original pertenece a la familia Qwen3 de 27.000 millones de parámetros, mientras que el sufijo «Heretic» apunta a una modificación de tipo abliteración (ajuste para eliminar la dirección latente asociada a rechazos) y «FITQ2-2.5bpw» a una cuantización fina a 2,5 bits por peso.

Tampoco se especifican datos de entrenamiento, número de tokens, composición del dataset, uso de RLHF o DPO, ni innovaciones técnicas como decodificación especulativa o atención lineal. Lo único verificable es la composición del paquete: una mezcla de tensores en BF16, F32, FP8 (F8_E4M3), NVFP4 y Q8_0, lo que sugiere cuantización selectiva por capa: las capas más sensibles se mantienen en BF16/F32 y las restantes se comprimen a FP4 o Q8_0. El uso de NVFP4 indica compatibilidad prevista con GPUs Blackwell que tienen unidades de tensor FP4 nativas.

## Capacidades

- No hay información en la ficha sobre capacidades concretas (generación de texto, razonamiento, código, matemáticas).
- No se especifica soporte de tool calling ni de function calling.
- No se especifica soporte de agentes o razonamiento multi-paso.
- Capacidades multilingües: no disponibles.
- No se describe ningún modo especial (etiquetas think, visión, audio).
- Lo único documentado es que el lector nativo de BASALT verificó los metadatos y los checksums de cada sección embebida del contenedor.

## Casos de uso

- Evaluación de cuantizaciones de bajo bit ancho: el paquete permite medir el impacto en perplejidad y KL de pasar un Qwen3-27B a 2,5 bpw con mezcla NVFP4/Q8_0 frente al checkpoint padre.
- Investigación de abliteración: sirve para probar si el ajuste «Heretic» del artículo original se degrada o se conserva tras una compresión agresiva a 2,5 bpw.
- Validación de la propia librería BASALT: con checksums embebidos y `SHA256SUMS`, es útil para probar el lector nativo y comprobar la integridad del contenedor en flujos de descarga.
- Servir de base para re-cuantizar: al tener algunos tensores en F32/BF16, permite extraer esos pesos sin pérdida y reconstruir versiones en GGUF u otros formatos.
- Benchmark de memoria y velocidad en GPU Blackwell: el uso de NVFP4 lo hace candidato para medir qué rendimiento obtiene a 2,5 bpw en tarjetas con unidades FP4, aunque el autor aún no ha publicado esas cifras.
- Pruebas de seguridad y red-teaming interno: derivar de un modelo abliterado puede ser útil para estudiar cómo responde una versión sin filtros bajo cuantización extrema, siempre con fines de evaluación controlada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card advierte además de que las puntuaciones de perplejidad y KL del checkpoint padre solo aplican a ese checkpoint y no a este paquete BASALT.

## Requisitos de hardware

- VRAM estimada: al menos 21,039 GiB de pesos nativos, más memoria para buffers de ejecución y KV cache. Con contexto largo, el requisito puede subir varios GiB adicionales.
- No cabe en GPUs de consumo de 16 GB ni en 24 GB con margen escaso; encaja en tarjetas de 32 GB o más (por ejemplo, RTX 5090 de 32 GB o A100/H100 de 40-80 GB).
- El uso de NVFP4 sugiere que el objetivo principal sea Blackwell (B100, B200 o serie RTX 50), donde la cuantización FP4 puede acelerarse en hardware.
- Opciones de despliegue: la librería `basalt` del autor es la única documentada; no hay información sobre vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles; el autor indica explícitamente que la velocidad en GPU objetivo no se ha medido.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Estado |
|---|---|---|---|---|---|
| Qwen3.8-27B-Heretic-FITQ2-2.5bpw-BASALT | no disponible (≈27B) | no disponible | no disponible | BASALT | 0 descargas |
| abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-2.5bpw (padre) | no disponible (≈27B) | no disponible | no disponible | no disponible | checkpoint de origen |
| Qwen3-27B oficial (familia Qwen3) | ≈27B | no disponible en esta ficha | no disponible en esta ficha | safetensors/GGUF (no detallado) | referencia de la familia |

Los datos de los modelos comparables no están disponibles en la información proporcionada, por lo que no puede realizarse una comparativa de rendimiento.

## Limitaciones y advertencias

- Licencia no declarada: no hay autorización explícita de uso comercial; debe asumirse que no está permitido hasta que el autor publique una.
- El modelo deriva de un ajuste «Heretic» (abliteración), por lo que se han eliminado o reducido los mecanismos de rechazo: alto riesgo de generar contenido dañino o inadecuado, incluso en uso interno.
- Riesgo de alucinación incrementado por la cuantización a 2,5 bpw y por la mezcla de tipos numéricos (NVFP4, Q8_0, F32).
- Sin métricas de calidad: el autor advierte de que las puntuaciones de perplejidad y KL del padre no se trasladan a este paquete.
- Sin idiomas declarados ni longitud de contexto, por lo que no se puede garantizar el comportamiento multilingüe ni manejar contextos largos con seguridad.
- El formato BASALT es específico del autor y de su librería; puede requerir dependencias propias y no funciona en ecosistemas estándar sin conversión.
- Repositorio sin descargas ni validación por la comunidad: no hay evidencia externa de que el paquete funcione en GPU real.
- Los checksums verificados cubren solo el contenedor, no la calidad de la generación ni el rendimiento.
- Verificar los archivos con `sha256sum -c SHA256SUMS` antes de usar, especialmente si se va a desplegar en infraestructura compartida.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-2.5bpw-BASALT
- Checkpoint base: https://huggingface.co/abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-2.5bpw
