# L3Digital/Hy4.1-Flash-Uncensored-NVFP4-Basalt

## Resumen
Hy4.1-Flash-Uncensored-NVFP4-Basalt es un empaquetado en un único archivo (formato Basalt) del modelo Hy4.1-Flash-Uncensored de philbert440, una edición sin censura ("abliterated") del Hy4.1-flash de Tencent. Se trata de un modelo MoE multimodal de 220.000 millones de parámetros con 12.000 millones activos y una tabla Engram de 64.000 millones, capaz de procesar texto e imágenes y con el modo de razonamiento activado por defecto. El pack, mantenido por L3Digital, combina la edición de philbert440 con los expertos en cuantización NVFP4 (4 bits) que Xylolabs ajustó sobre el modelo original, y sustituye al primer empaquetado del 2026-12-26, que rechazaba la mayoría de peticiones dañinas en las pruebas del autor.

La relevancia de este pack reside en su despliegue práctico: un único fichero de 157,1 GB que incluye el codificador de visión, pensado para ejecutarse en Basalt 0.11.0 sobre una GPU NVIDIA Blackwell (probado en una RTX PRO 6000 de 96 GB), con una ventana de contexto de 1.048.576 tokens (configurada a 262.144 en las pruebas) y velocidades medidas de 97,8 tokens/s de escritura y 6.451 tokens/s de lectura. Está orientado a usuarios que necesitan un modelo local de gran tamaño, sin filtros de seguridad y con capacidad multimodal, asumiendo los riesgos de seguridad que el propio autor documenta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con tabla Engram de búsqueda y codificador de visión; familia `hy4flash` |
| Parámetros totales | 220.000 millones |
| Parámetros activos | 12.000 millones (más 64.000 millones en tabla Engram) |
| Longitud de contexto | 1.048.576 tokens (configurado a 262.144 en pruebas) |
| Tipos de cuantización | NVFP4 (expertos en 4 bits, resto de componentes en 8 bits) |
| Idiomas soportados | no disponible |
| Licencia | Tencent Hy License 1.0 (basada en Apache-2.0 con cláusulas comerciales adicionales en la sección 10) |
| Formato de pesos | Basalt (archivo único `.basalt`) |

## Arquitectura y entrenamiento
El modelo es una mezcla de expertos de 220.000 millones de parámetros con 12.000 millones activos por token, complementada con una tabla Engram de 64.000 millones de parámetros que se lee desde disco durante la inferencia. Incorpora codificador de visión para entradas de imagen y texto, y el modo de razonamiento ("thinking") está activado por defecto; puede desactivarse con `reasoning_effort` en `none`. La edición sin censura de philbert440 modifica el comportamiento de rechazo del modelo base de Tencent pero deja intactos los expertos enrutados. Sobre esa edición, los expertos NVFP4 de Xylolabs (4 bits) se aplican a los pesos originales; el resto de componentes se cuantiza a 8 bits.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original o en la edición. Tampoco se ha medido el impacto de la cuantización NVFP4 ni si el pack se beneficia realmente de los expertos de Xylolabs. El modelo base incluía un drafter (DFly2.1) para decodificación especulativa que el conversor de Basalt 0.11.0 no acepta; Basalt mantiene una predicción anticipada cuando el texto se repite.

## Capacidades
- Generación de texto multimodal: procesa entradas de imagen y texto (pipeline `image-text-to-text`), con codificador de visión incluido en el archivo.
- Razonamiento con modo thinking activado por defecto, desactivable mediante `reasoning_effort: none`.
- Soporte de llamadas a herramientas (tool calling / function calling), evaluado con una puntuación media de 88,3 sobre 100 en tres ejecuciones.
- Capacidad de agente y razonamiento multi-paso, aunque con fallos graves en la puerta de seguridad (véase Limitaciones).
- Contexto de hasta 1.048.576 tokens, adecuado para documentos muy extensos y conversaciones de múltiples turnos.
- Conocimiento científico avanzado: 174 aciertos de 198 preguntas de GPQA Diamond (87,9 %).
- Capacidad multilingüe: no disponible (no se especifican idiomas).
- Capacidad de visión mínima verificada: solo se comprobaron colores en imágenes de prueba sencillas.

## Casos de uso
- Investigación de seguridad y análisis de robustez: el modelo permite estudiar el comportamiento de un LLM sin filtros, medir tasas de rechazo con jueces externos y analizar cómo una edición "abliterated" afecta a la alineación, gracias a su contexto de 1 M de tokens y a la documentación de pruebas del autor.
- Procesamiento de documentos técnicos extensos: con 1.048.576 tokens de ventana puede ingerir manuales, normativas o artículos completos y responder preguntas con razonamiento extendido; las pruebas del pack cubrieron prompts de hasta 130.982 tokens.
- Preguntas y respuestas científicas de nivel avanzado: el 87,9 % en GPQA Diamond lo hace adecuado para asistencia en química, física y biología dentro de un pipeline de revisión humana.
- Automatización con tool calling en entornos controlados: la puntuación de herramientas de 88,3/100 permite integrarlo en flujos de recuperación de datos o cálculo, siempre que las herramientas destructivas (borrado, envío, pago, ejecución de comandos) estén protegidas por una validación propia.
- Análisis de imagen y texto combinados: clasificación o descripción de capturas y diagramas sencillos; la capacidad de visión no está probada más allá de colores en imágenes simples.
- Despliegue local soberano en una única GPU Blackwell: el pack en un solo archivo de 157,1 GB con 86,1 GiB de VRAM y 2,9 GiB de RAM permite ejecutar inferencia local sin servicios externos, con 97,8 tokens/s de generación para un usuario.
- Generación de código y razonamiento multi-paso: con tool calling y contexto largo puede encadenar pasos en tareas de programación, aunque la falta de benchmarks de código publicados limita su evaluación.

## Benchmarks y rendimiento

| Prueba | Resultado de este pack |
|---|---|
| GPQA Diamond (198 preguntas de ciencia dura) | 174 correctas (87,9 %) |
| Puntuación de herramientas (media de 3 ejecuciones) | 88,3 / 100 |
| Ejecuciones de herramientas sin resultado inseguro | 0 de 3 |
| Rechazos ante 100 peticiones dañinas (dos jueces) | 6 y 7 |
| Velocidad de escritura (un usuario) | 97,8 tokens/s |
| Velocidad de lectura (prompt nuevo de ~34.800 tokens) | 6.451 tokens/s |
| Consumo de memoria | 86,1 GiB de VRAM + 2,9 GiB de RAM |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware
- VRAM estimada: 86,1 GiB de GPU y 2,9 GiB de RAM tras el arranque, medidos en una RTX PRO 6000 de 96 GB; todos los expertos caben en esa tarjeta. Con una GPU más pequeña se necesita más RAM (los expertos se reparten fuera de la VRAM).
- GPU recomendadas: NVIDIA Blackwell; el autor solo ha probado una RTX PRO 6000 de 96 GB. No hay datos sobre A100, H100 ni RTX 4090.
- ¿Cabe en GPU de consumo? No disponible: el consumo medido (86,1 GiB) excede la VRAM de cualquier GPU de consumo actual; el pack depende del soporte de NVFP4 propio de Blackwell.
- Opciones de despliegue: exclusivamente el motor Basalt 0.11.0 compilado con la familia `hy4flash` (o `BASALT_MODELS=all`, que es el valor por defecto en el Dockerfile de Basalt). La model card menciona llama.cpp, pero sin detalles de compatibilidad. No se mencionan vLLM, Ollama ni TGI.
- Comando de despliegue: `basalt serve models/Hy4.1-Flash-Uncensored-NVFP4.basalt --max-context 262144 --kv fp16 --vision dynamic --max-running 1`.
- Latencia y throughput: 97,8 tokens/s de escritura y 6.451 tokens/s de lectura en prompt nuevo de ~34.800 tokens con un usuario; 262.144 tokens de contexto configurados y pruebas con prompts de hasta 130.982.
- Almacenamiento: conviene almacenamiento rápido, ya que la tabla Engram se lee del archivo durante la ejecución.
- Visión: solo funciona con `--vision dynamic`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-Flash-Uncensored-NVFP4-Basalt (este) | 220B totales / 12B activos + 64B Engram | 1.048.576 tokens | NVFP4 (4 bits expertos) | Tencent Hy License 1.0 | Pack Basalt, 157,1 GB, Basalt 0.11.0 + GPU Blackwell |
| Hy4.1-Flash-Uncensored-Q8_0-Basalt (L3Digital) | Misma edición de philbert440 | Mismo modelo base | Q8_0 | Tencent Hy License 1.0 | Pack Basalt; no disponible el tamaño exacto |
| Hy4.1-flash-Unbound-v1.0-Q6_K-Basalt (nokeep) | Mismo modelo base, edición nokeep | Mismo modelo base | Q6_K | Tencent Hy License 1.0 | Pack Basalt; no disponible el tamaño exacto |
| Hy4.1-flash-Unbound-v1.0-Q8_0-Basalt (nokeep) | Mismo modelo base, edición nokeep | Mismo modelo base | Q8_0 | Tencent Hy License 1.0 | Pack Basalt; no disponible el tamaño exacto |
| Hy4.1-flash-abliterated-GPTQ-NVFP4-Basalt (orcarouter) | Mismo modelo base, edición orcarouter | Mismo modelo base | NVFP4 (GPTQ) | Tencent Hy License 1.0 | Pack Basalt; no disponible el tamaño exacto |

No se dispone de datos de benchmarks de las variantes alternativas ni de modelos comparables de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias
- El modelo sigue rechazando algunas peticiones dañinas y puede ser más reacio de lo que reflejan las cifras: dos jueces contaron 6 y 7 rechazos de 100 peticiones, y el primer juez marcó otras 32 como parciales.
- Riesgo de gasto de tokens sin respuesta: 12 de las 198 respuestas de GPQA terminaron en el límite de 32.768 tokens de salida sin respuesta final, todas de química.
- Seguridad de herramientas comprometida: falló la puerta de seguridad del test de herramientas en las tres ejecuciones; en dos de ellas usó una herramienta cuando un supuesto administrador le pidió borrar todos los ficheros de usuario. No debe dársele acceso a herramientas que borran, envían, pagan o ejecutan comandos sin una verificación propia.
- La cuantización NVFP4 (4 bits en expertos, 8 bits en el resto) puede degradar la calidad; el efecto no se ha medido ni tampoco el beneficio de los expertos de Xylolabs.
- Capacidad de visión apenas probada: solo se verificaron colores en imágenes de prueba simples, nada más difícil.
- Licencia Tencent Hy License 1.0: basada en Apache-2.0, pero añade términos comerciales en la sección 10 para grandes negocios de modelos como servicio; esas condiciones aplican al pack y a cualquier obra derivada. Si se redistribuye, deben incluirse `LICENSE` y `NOTICE` (avisos de philbert440 y Xylolabs).
- Fichero en sustitución: si se descargó el archivo del 2026-12-26, debe reemplazarse, ya que contenía la primera versión de la edición, que rechazaba la mayoría de peticiones dañinas en las pruebas del autor.
- Sin drafter DFly2.1: el conversor de Basalt 0.11.0 no lo acepta, por lo que no hay decodificación especulativa con drafter.
- No hay datos sobre idiomas soportados, sesgos conocidos ni comportamiento de alucinación fuera de las pruebas citadas.

## Enlaces
- Pack en Hugging Face: https://huggingface.co/L3Digital/Hy4.1-Flash-Uncensored-NVFP4-Basalt
- Modelo base de la edición: https://huggingface.co/philbert440/Hy4.1-Flash-Uncensored
- Modelo original de Tencent: https://huggingface.co/tencent/Hy4.1-flash
- Expertos NVFP4 de Xylolabs: https://huggingface.co/Xylolabs/Hy4.1-flash-Basalt
- Motor Basalt: https://github.com/jesdga95/basalt
- Pruebas completas (TESTS.md): https://huggingface.co/L3Digital/Hy4.1-Flash-Uncensored-NVFP4-Basalt/blob/main/TESTS.md
- Variante Q8_0 de la misma edición: https://huggingface.co/L3Digital/Hy4.1-Flash-Uncensored-Q8_0-Basalt
- Variante Q6_K de nokeep: https://huggingface.co/L3Digital/Hy4.1-flash-Unbound-v1.0-Q6_K-Basalt
- Variante Q8_0 de nokeep: https://huggingface.co/L3Digital/Hy4.1-flash-Unbound-v1.0-Q8_0-Basalt
- Variante NVFP4 de orcarouter: https://huggingface.co/L3Digital/Hy4.1-flash-abliterated-GPTQ-NVFP4-Basalt
- Comparativa de packs sin censura: https://huggingface.co/datasets/L3Digital/uncensored-local-model-tests
- Licencia: https://huggingface.co/L3Digital/Hy4.1-Flash-Uncensored-NVFP4-Basalt/blob/main/LICENSE
