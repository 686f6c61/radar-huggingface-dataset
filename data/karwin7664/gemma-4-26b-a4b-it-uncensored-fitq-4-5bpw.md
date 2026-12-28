# karwin7664/gemma-4-26B-A4B-it-uncensored-FITQ-4.5bpw

## Resumen

`gemma-4-26B-A4B-it-uncensored-FITQ-4.5bpw` es un checkpoint cuantizado en formato FITQ 1.0 (Fewest-Instruction Trellis Quantization, extensión `.fitq`) del modelo `TrevorJS/gemma-4-26B-A4B-it-uncensored`, a su vez un ajuste "uncensored" del `google/gemma-4-26B-A4B-it`. Lo publica el usuario karwin7664 y se distribuye con licencia Apache 2.0. La nomenclatura indica una arquitectura Mixture-of-Experts de 26.000 millones de parámetros totales con unos 4.000 millones activos por token, y capacidades multimodales de visión (pipeline `image-text-to-text`).

El modelo base pertenece a la familia Gemma 4 de Google, orientada a instrucciones y conversación, con soporte de imagen y texto. La variante "uncensored" elimina o relaja los filtros de rechazo del modelo original, mientras que la cuantización FITQ reduce el peso a un promedio de 4,5 bits por peso (bpw) manteniendo el planificador de expertos y el encoder de visión en int8.

Su relevancia ahora es doble: por un lado, ofrece una ventana práctica para ejecutar un MoE de 26B en GPU de consumo o de gama profesional con VRAM limitada (15,9 GB de payload); por otro, FITQ 1.0 promete portabilidad binaria entre generaciones CUDA (`sm_70` a `sm_120`) y Apple Metal sin reconvertir el checkpoint, algo poco habitual en cuantizaciones específicas de arquitectura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal imagen-texto, según etiquetas del repo; detalles internos no disponibles |
| Parametros totales | 26B (según nombre del modelo) |
| Parametros activos | A4B (aproximadamente 4B activos por token, según nombre) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FITQ 1.0 trellis quantization, 4,5 bpw promedio en el tronco; encoder de visión en int8 |
| Idiomas soportados | Inglés (en), coreano (ko), chino (zh), japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | FITQ 1.0 (`.fitq`), binario único `model.fitq` de 15.911.903.360 bytes; además `config.json`, `chat_template.jinja`, `fitq_stats.json` y `SHA256SUMS.txt` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Gemma 4 26B-A4B-it de Google: un transformer con mezcla de expertos (MoE) en el que 26.000 millones de parámetros totales residen en memoria pero solo alrededor de 4.000 millones se activan por token, lo que reduce el coste de cómputo por inferencia a costa de mantener el estado completo en VRAM. El pipeline declarado (`image-text-to-text`) confirma la presencia de un encoder de visión, aquí cuantizado a int8 por separado del tronco.

El checkpoint no se ha entrenado desde cero: es una cuantización del ajuste `TrevorJS/gemma-4-26B-A4B-it-uncensored` realizada con FITQ v1.0.2 usando el comando `fitq quantize --model TrevorJS/gemma-4-26B-A4B-it-uncensored --bpw 4.5 --quality max --vision int8`. La innovación técnica principal es el formato FITQ 1.0: un esquema de compresión trellis con un número reducido de instrucciones de decodificación, determinista y portable entre runtimes CUDA (Volta `sm_70`, Ampere `sm_80/86`, Ada `sm_89`, Hopper `sm_90`, Blackwell `sm_100/120`) y Apple Metal, ejecutado a través del ecosistema CUDAXceed. La integridad del payload está verificada con SHA-256 y `python -m fitq.verify` reporta estado PASS. No hay información sobre el dataset de entrenamiento, número de tokens, composición ni etapas de RLHF/DPO del modelo base.

## Capacidades

- Generación de texto conversacional e instruccional a partir del modelo base instruct (`-it`).
- Procesamiento multimodal imagen-texto: entrada de imágenes junto con texto y salida de texto descriptivo o razonado sobre ellas.
- Razonamiento multilingüe limitado a inglés, coreano, chino simplificado y japonés.
- Modo "uncensored": el ajuste del autor base está diseñado para no aplicar negativas automáticas, lo que amplía el rango de respuestas pero traslada la responsabilidad de moderación al operador.
- Soporte de tool calling / function calling y de razonamiento multi-paso: no disponible explícitamente en la información proporcionada; al heredar del modelo instruct es probable, pero no consta documentado.
- Capacidades de agente, thinking mode, audio o salida estructurada: no disponible.

## Casos de uso

- Atención al cliente y asistentes conversacionales en inglés, coreano, chino y japonés: al ser un MoE de 26B con 4B activos, puede atender turnos multi-turno con latencia y coste cercanos a un 4B denso, siempre que la ventana de contexto (no documentada) sea suficiente para el histórico.
- Análisis de documentación técnica con capturas o diagramas: el pipeline `image-text-to-text` permite subir esquemas, capturas de errores o diagramas de arquitectura y pedir explicaciones o pasos de resolución.
- Apoyo al desarrollo de código asistido por visión: describir interfaces, errores en pantalla o diagramas UML y obtener sugerencias técnicas, útil en entornos de revisión de código donde se adjuntan capturas.
- Investigación sin restricciones temáticas: el ajuste "uncensored" está pensado para trabajos de red teaming, evaluación de seguridad y estudios lingüísticos sobre respuestas no filtradas en entornos controlados.
- Ejecución en portátiles Apple Silicon o estaciones CUDA antiguas: al ser FITQ portable a Metal y a `sm_70` (V100) o `sm_75` (T4), permite desplegar un MoE de 26B en hardware que normalmente queda fuera de las cuantizaciones orientadas a Ampere+.
- Evaluación de cuantización en pipelines de investigación: el repo incluye hashes y `fitq_stats.json`, lo que facilita reproducir comparativas entre 4,5 bpw y otros niveles de bpw en tareas concretas.
- Procesamiento por lotes de imágenes con texto asociado (catálogos, etiquetado multilingüe) en servidores con una única GPU de 24-48 GB a bordo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: el payload cuantizado ocupa 15,91 GB (14,82 GiB); con KV cache y overhead del runtime, apunta a aproximadamente 17-20 GB en contexto moderado. El encoder de visión en int8 añade algo de memoria adicional.
- Cabe en GPUs de consumo con 24 GB (RTX 3090, RTX 4090, RTX 5090) y en GPUs profesionales de 24-48 GB. En tarjetas de 16 GB (RTX 4080, RTX 5080) es ajustado y depende de la longitud de contexto y del tamaño del batch.
- GPU recomendadas: H100/H200, A100 80 GB o L40S para producción con concurrencia; RTX 4090/5090 o RTX 6000 Ada para un solo usuario.
- Compatibilidad declarada por el autor: NVIDIA `sm_61` a `sm_121a` vía CUDAXceed (Volta, Turing, Ampere, Ada, Hopper y Blackwell con binarios específicos) y Apple Metal.
- Opciones de despliegue: el runtime propio CUDAXceed y sus forks (AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed, TuringXceed, VoltaXceed). No se anuncia soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| karwin7664/gemma-4-26B-A4B-it-uncensored-FITQ-4.5bpw | 26B MoE (A4B) | No disponible | Apache 2.0 | `.fitq` (4,5 bpw) | Cuantización portable; encoder visión int8; requiere CUDAXceed |
| TrevorJS/gemma-4-26B-A4B-it-uncensored | 26B MoE (A4B) | No disponible | No disponible | Probablemente safetensors (no confirmado) | Modelo base sin cuantizar; mayor VRAM (~50-60 GB en bf16) |
| google/gemma-4-26B-A4B-it | 26B MoE (A4B) | No disponible | Términos de Gemma | No disponible | Versión oficial con filtros de seguridad de Google |

No se dispone de datos de rendimiento comparativo ni de otros modelos de 26B cuantizados en la información proporcionada.

## Limitaciones y advertencias

- La variante "uncensored" elimina o relaja los mecanismos de rechazo del modelo original; en producción sanitaria, educativa o empresarial exige filtros externos y auditoría de salida.
- Riesgo de alucinación inherente a modelos de lenguaje de 26B con 4B activos; no se han publicado evaluaciones de fidelidad.
- Cobertura lingüística restringida a inglés, coreano, chino y japonés; el castellano no aparece como idioma soportado, por lo que la calidad en español no está garantizada.
- La longitud de contexto no está documentada, lo que complica planificar casos de uso que requieran ventanas largas.
- Licencia Apache 2.0 en la tarjeta, aunque el modelo base proviene de Gemma 4: conviene verificar si los términos originales de Google imponen restricciones adicionales al uso comercial de derivados.
- El despliegue depende de un ecosistema propio (CUDAXceed y la herramienta fitq) con adopción muy baja (50 descargas, 0 likes en el momento de la consulta); no hay integración confirmada con stacks estándar como vLLM u Ollama.
- El formato `.fitq` es específico y no es leído por librerías comunes; la portabilidad declarada se limita a los runtimes del ecosistema Xceed.
- La verificación de integridad por SHA-256 cubre el payload, pero el ajuste "uncensored" no está auditado por terceros.
- El modelo tiene una vocación experimental y la fecha de creación (25 de diciembre de 2026) indica una publicación muy reciente, sin evidencia de corrida en producción.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/gemma-4-26B-A4B-it-uncensored-FITQ-4.5bpw
- Modelo base: https://huggingface.co/TrevorJS/gemma-4-26B-A4B-it-uncensored
- Modelo original: https://huggingface.co/google/gemma-4-26B-A4B-it
- CUDAXceed (hub unificado): https://github.com/wjsghk7664/CUDAXceed
- Simulador y configuración de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Forks: https://github.com/wjsghk7664/AmpereXceed, https://github.com/wjsghk7664/AdaXceed, https://github.com/wjsghk7664/HopperXceed, https://github.com/wjsghk7664/TuringXceed, https://github.com/wjsghk7664/VoltaXceed, https://github.com/wjsghk7664/BlackwellXceed
- Herramienta de cuantización FITQ: https://github.com/wjsghk7664/fitq-Volta
- X del proyecto: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
