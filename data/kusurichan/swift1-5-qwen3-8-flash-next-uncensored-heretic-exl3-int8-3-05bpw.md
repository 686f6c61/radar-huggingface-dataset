# kusurichan/Swift1.5-Qwen3.8-Flash-Next-Uncensored-Heretic-EXL3-INT8-3.05bpw

## Resumen

Swift1.5-Qwen3.8-Flash-Next-Uncensored-Heretic-EXL3-INT8-3.05bpw es una cuantificación EXL3-INT8 a 3,05 bits por peso del modelo base Swift 1.5 Qwen3.8-Flash-Next (variante «heretic v2», con las capas de rechazo eliminadas mediante abliteration). Lo publica el usuario kusurichan y deriva del finetune ukisai/Swift1.5-Qwen3.8-Flash-Next, que a su vez se apoya en la familia Qwen3.8. Se trata de un modelo multimodal de tipo image-text-to-text, con arquitectura MoE y capacidad de visión, orientado a inferencia en el motor `shelf` (con soporte ROCm) y no a un uso genérico con transformers.

El problema que resuelve es doble: por un lado, comprimir los pesos BF16 del modelo base a ~3,05 bpw (unos 74 GiB en total, repartidos en 7 shards de pesos más 16 shards de tablas de recuperación n-gram/PLE) para reducir los requisitos de memoria; por otro, ofrecer una variante sin mecanismos de rechazo (abliterated/heretic) manteniendo el rendimiento de razonamiento del modelo original. Es relevante ahora porque demuestra una receta de cuantización agresiva con preservación de la torre de visión a precisión completa (987 tensores de visión sin cuantizar) y con tablas de decodificación especulativa n-gram emparejadas, además de publicar métricas verificables de fidelidad frente al modelo upstream (KL de logits de primer token de 0,0269 de media) y de rendimiento en GPQA-Diamond.

Su difusión es muy limitada (50 descargas, 1 like al momento de la ficha) y el repositorio tiene acceso restringido (gated), por lo que debe considerarse un artefacto experimental de un tercero, no una release oficial del laboratorio Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con torre de visión; cuantización EXL3 más tablas de recuperación n-gram/PLE y capas de «hyperconnection» |
| Parametros totales | no disponible (el recuento del repositorio no está verificado; el autor no lo declara) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3-INT8 a 3,05 bpw (cuerpo), int8_w32 para embeddings, floor de 5 bits en atención y expertos compartidos, bf16 en capas de hyperconnection (20+), visión mantenida en precisión original |
| Idiomas soportados | en, zh (se incluye plantilla de chat adicional para chino tradicional, `zh_tw.jinja`) |
| Licencia | swift-open-license-1.0 (hereda además Qwen Community License) |
| Formato de pesos | safetensors (7 shards de modelo + 16 shards `table_*.safetensors` + `model.safetensors.index.json`) |
| Repositorio | 78,7 GB; ~74 GiB según el autor |
| Acceso | gated (acceso restringido mediante solicitud) |
| Pipeline | image-text-to-text |
| Motor previsto | `shelf` (kusuriya-labs), con soporte ROCm |

## Arquitectura y entrenamiento

El modelo es una cuantización de pesos de un finetune multimodal con arquitectura MoE de la familia Qwen3.8 («qwen4exp» en la nomenclatura de familias de cuantización del autor). El autor no detalla el número total de capas, expertos ni dimensión oculta; sí especifica que existen capas de «hyperconnection» a partir de la capa 20 (incluido el mixer) que se mantienen en BF16, y que el resto del backbone se cuantiza en EXL3 con un suelo de 5 bits para atención y expertos compartidos. Los embeddings se cuantizan en int8_w32. La torre de visión conserva sus 987 tensores en precisión original, por lo que la entrada de imagen no pasa por la compresión EXL3.

La receta de cuantización se ejecutó con `tools/quantize/shelf_quantize.py convert` del repositorio `shelf`, usando un corpus de calibración de 250 filas por 2048 columnas con semilla 0. Se añaden 16 shards de tablas de recuperación n-gram (perfil ngram4) que actúan como tablas PLE para decodificación especulativa o asistida dentro del motor `shelf`. Sobre el entrenamiento del modelo base no hay información detallada en la ficha: no se indican tokens de entrenamiento, composición del dataset ni si se aplicó RLHF o DPO. La variante «heretic v2» incluye adaptadores fusionados (documentados en `BAKE_PROVENANCE.txt`) cuyo propósito es eliminar la tendencia a rechazar peticiones (abliteration). Sí se aportan métricas de fidelidad frente al upstream: KL media de 0,0269 y mediana de 0,0042 sobre los logits del primer token.

## Capacidades

- Generación de texto conversacional y razonamiento en modo «thinking» con niveles de esfuerzo controlables (low, medium, xhigh), según las mediciones del autor.
- Comprensión de imágenes (pipeline image-text-to-text) con la torre de visión sin cuantizar.
- Razonamiento matemático, científico y de lógica de tipo benchmark (GPQA-Diamond evaluado).
- Capacidad multimodal conjunta: texto e imagen como entrada, texto como salida.
- Multilingüe limitado a inglés y chino; plantilla adicional para chino tradicional.
- Respuesta sin rechazos a promptings considerados dañinos (0 rechazos en 136 pruebas según el autor) y sin falsos positivos de sobre-rechazo en 24 pruebas benignas.
- Soporte de tool calling / function calling: no disponible de forma explícita en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita; el nivel de esfuerzo de razonamiento sugiere capacidad de cadena de pensamiento, no de orquestación de agentes.
- Modo de «decodificación asistida» mediante las tablas n-gram incluidas, pero dependiente del motor `shelf`.

## Casos de uso

- Razonamiento científico y técnico en local: el modelo reporta 87,07 % en GPQA-Diamond con esfuerzo xhigh, lo que lo hace apto para asistencia en preguntas de física, química o biología a nivel de posgrado en un entorno sin censura y con control de coste por inferencia.
- Asistentes conversacionales de dominio abierto sin filtros: el modelo tiene 0 rechazos en las pruebas declaradas, útil en tareas de red teaming, evaluación de seguridad de LLM o investigación de jailbreaks donde se necesita un modelo que no bloquee el prompt.
- Análisis de imagen y texto combinados: la torre de visión intacta permite extraer información de capturas de pantalla, diagramas o documentos escaneados. Se integraría en un pipeline de OCR-reasoning sobre el motor `shelf`.
- Generación de respuestas en chino e inglés en entornos con presupuesto de VRAM reducido: cuantizado a 3,05 bpw frente al BF16 del upstream, se puede servir en una sola GPU con menos memoria que el original, siempre que se acepte la precisión reducida.
- Evaluación de eficiencia en razonamiento: la variación controlada del «reasoning effort» permite trazar la curva precisión/tokens de pensamiento (8 817 frente a 2 770 o 3 041 como referencia), útil para diseñar políticas de presupuesto de cómputo en producción.
- Investigación de cuantización multimodal: como artefacto reproducible (reporte JSON de cuantización, semilla de calibración, receta) sirve para investigar pérdida de calidad al cuantizar MoE preservando visión y embeddings.
- Uso en entornos ROCm: el motor `shelf` y los tags indican probado en ROCm, lo que lo hace candidato para despliegue en GPUs AMD de servidor donde no se dispone de kernels CUDA optimizados.
- Redacción y resumen de texto largo en inglés y chino: útil en asistentes internos siempre que el contexto requerido esté cubierto —dato no disponible, así que se asume ventana moderada— y no se necesiten garantías de contenido.

## Benchmarks y rendimiento

Datos publicados por el autor, GPQA-Diamond con thinking activado, cinco semillas agrupadas (990 ejecuciones por nivel de esfuerzo):

| Reasoning effort | GPQA-Diamond | Tokens de thinking (media) |
|---|---|---|
| xhigh | 87,07 % | 8 817 |
| medium | 81,31 % | 2 770 |
| low | 83,43 % | 3 041 |

Métricas de fidelidad frente al modelo upstream:

| Métrica | Valor |
|---|---|
| KL logits primer token (media) | 0,0269 |
| KL logits primer token (mediana) | 0,0042 |
| Rechazos en 136 prompts dañinos | 0 |
| Sobre-rechazos en 24 prompts benignos | 0 |

No se han publicado comparativas frente a modelos similares en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 78,7 GB y el autor declara ~74 GiB de pesos totales, por lo que la inferencia requiere aproximadamente 80 GB de memoria de GPU en la configuración completa (pesos más caché KV y activaciones no cuantificadas de atención y hyperconnection).
- GPU recomendadas: GPU de datacenter con 80 GB o más (A100 80 GB, H100 80/141 GB, MI300X por soporte ROCm); con las tablas n-gram y shards repartidos puede necesitar agregación de memoria entre varios dispositivos.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) ni en ninguna GPU de consumo actual con pesos completos. No se menciona una variante más agresiva de cuantización para consumer.
- Opciones de despliegue: `shelf` (motor de kusuriya-labs, único soportado de forma declarada); no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI. La librería declarada es `transformers`, pero el formato EXL3 y las tablas PLE no son estándar.
- Latencia y throughput: no disponibles. Sí se conoce el gasto de tokens de pensamiento por nivel de esfuerzo (hasta 8 817 de media), que dominará el tiempo total de generación.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño de pesos | Cuantización | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|---|
| Este modelo (Swift1.5-Qwen3.8-Flash-Next-Heretic-EXL3) | MoE multimodal | ~74 GiB | EXL3-INT8 3,05 bpw | en, zh | swift-open-license-1.0 + Qwen Community | Sin censura, gated |
| ukisai/Swift1.5-Qwen3.8-Flash-Next (base) | MoE multimodal | BF16, no disponible en la ficha | ninguna | en, zh | swift-open-license-1.0 | Modelo del que deriva; con rechazos |
| Qwen3.8-Flash-Next (familia original citada) | MoE multimodal | no disponible | no disponible | zh, en y otros | Qwen Community License | Modelo upstream de la familia; sin abliteration |
| Otros finetunes abliterados de modelos Qwen | MoE | no disponible | variable | zh, en | variable | no disponible una referencia concreta con la que comparar cifras |

Nota: no se dispone de datos comparativos de benchmarks frente a ninguna de las alternativas en la información proporcionada.

## Limitaciones y advertencias

- El autor no declara parámetros totales ni activos; es imposible dimensionar con exactitud el modelo sin leer el `config.json` del repo, que no se incluye en la información.
- La cuantización a 3,05 bpw introduce pérdida de calidad medible: KL media de 0,0269 sobre logits del primer token respecto al upstream. La precisión en tareas distintas de GPQA-Diamond no está medida.
- La abliteration («heretic v2») elimina los frenos de seguridad del modelo. No es apto para despliegues de cara al usuario sin una capa adicional de moderación, y el uso con contenido dañino es responsabilidad del operador.
- Licencia heredada compuesta (Swift Open License v1.0 + Qwen Community License): hay que revisar ambas antes de uso comercial. El repositorio es gated, lo que implica aceptar condiciones adicionales.
- Idiomas limitados a inglés y chino; el rendimiento en español no ha sido evaluado y no está soportado por la plantilla oficial.
- Dos nivelaciones de esfuerzo son anómalas: «low» puntúa 83,43 %, por encima de «medium» con 81,31 %, lo que sugiere que el modo de bajo esfuerzo no garantiza menor calidad y complica la elección de política de inferencia.
- El soporte de tool calling y agentes no está confirmado; los tags no lo mencionan.
- La difusión es mínima (50 descargas) y el modelo es un artefacto experimental de un tercero, sin garantía de mantenimiento ni compatibilidad continua.
- El motor `shelf` es un proyecto pequeño y poco documentado: el coste de integración en producción puede ser alto frente a encuadres estándar como vLLM.
- Faltan datos de sesgos, alucinación y robustez más allá de los benchmarks de razonamiento; no hay evaluaciones de seguridad ni de coherencia multimodal.
- La longitud de contexto no está disponible, por lo que no puede planificarse el uso en tareas de documento largo con garantías.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kusurichan/Swift1.5-Qwen3.8-Flash-Next-Uncensored-Heretic-EXL3-INT8-3.05bpw
- Modelo base: https://huggingface.co/ukisai/Swift1.5-Qwen3.8-Flash-Next
- Licencia del modelo base: https://huggingface.co/ukisai/Swift1.5-Qwen3.8-Flash-Next/blob/main/LICENSE
- Motor de inferencia `shelf`: https://github.com/kusuriya-labs/shelf
- Receta de cuantización: `tools/quantize/shelf_quantize.py convert` dentro del repositorio `shelf`
