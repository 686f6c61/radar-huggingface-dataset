# experimentalmachines/LFM2.5-2.6B-heretic-ExecuTorch

## Resumen

LFM2.5-2.6B-heretic-ExecuTorch es un export en formato ExecuTorch (`.pte`) del modelo de lenguaje LFM2.5-2.6B-heretic de Liquid AI, realizado por experimentalmachines y destinado a inferencia en dispositivo (on-device) en Android. El modelo base pertenece a la familia LFM2.5 de 2,6B parámetros, y la variante "heretic" procede de alpharomercoma, autor también de la aplicación Android openweights que acompaña estos ficheros. El objetivo es permitir ejecutar un modelo de texto de calidad en teléfonos y dispositivos arm64 sin depender de servicios en la nube.

La relevancia de este repositorio no está en la arquitectura del modelo, sino en el empaquetado multi-backend: incluye ejecutables para CPU arm64 mediante XNNPACK, para GPU mediante Vulkan (si bien la tabla del autor cita los ficheros XNNPACK y también menciona los de Vulkan) y para las NPU de MediaTek NeuroPilot de los SoC MT6989 (Dimensity 9300) y MT6991 (Dimensity 9400). Las ventanas de contexto están fijadas dentro de cada fichero entre 512 y 32.768 tokens, con una estimación de encaje de 5 GB de presupuesto (`fits_phone_budget`).

El repositorio ocupa 28,1 GB y suma 714 descargas en el momento de redactar la ficha. La licencia declarada es `lfm1.0` con etiqueta `other`, lo que exige revisar las condiciones de la licencia LFM antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la ficha (modelo base LFM2.5 de Liquid AI; export ExecedTorch/ExecuTorch) |
| Parametros totales | 2,6B (según nombre del modelo base, no confirmados en la ficha) |
| Parametros activos | no disponible |
| Longitud de contexto | Ventana fija por fichero: 512, 2.048, 4.096, 8.192, 16.384 o 32.768 tokens según variante |
| Tipos de cuantizacion | XNNPACK: 8da4w-gptq (pesos 8 bits, activaciones 4 bits, GPTQ); MediaTek MT6989: a16w4kv8-gptq (activaciones 16 bits, pesos 4 bits, KV cache 8 bits); MediaTek MT6991: a16w8 (activaciones 16 bits, pesos 8 bits) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (etiqueta `other`, enlace a la licencia en LiquidAI/LFM2.5-2.6B) |
| Formato de pesos | `.pte` (ExecuTorch 1.4.0+); el modelo base está en formato no especificado en la ficha |

## Arquitectura y entrenamiento

La ficha de este repositorio no documenta la arquitectura interna del modelo base LFM2.5-2.6B-heretic ni los datos de entrenamiento, número de tokens, composición del dataset o procesos de alineación (RLHF/DPO). Lo que sí se detalla es el pipeline de exportación a ExecuTorch para los backends XNNPACK (CPU), Vulkan (GPU) y MediaTek NeuroPilot (NPU), con cuantización específica por hardware: 8da4w-gptq para CPU, a16w4kv8-gptq para la Dimensity 9300 y a16w8 para la Dimensity 9400. La ventana de contexto se resuelve en tiempo de ejecución: el runtime reserva la KV cache completa al cargar el fichero, de modo que es necesario elegir la ventana máxima que el dispositivo pueda sostener.

Los ficheros para MediaTek están divididos en tres partes (chunk1of3, chunk2of3, chunk3of3), con tamaños individuales entre 0,41 GB y 1,10 GB. Los ficheros XNNPACK ocupan entre 1,78 GB (ventana de 2.048) y 1,81 GB (ventana de 32.768). Las pruebas de humo indicadas por el autor para XNNPACK consisten simplemente en generar "Paris"; las variantes de MediaTek solo han pasado una comprobación estructural porque no había runtime NPU en el host de pruebas.

## Capacidades

- Generación de texto en inglés y otros idiomas (no se detalla la lista de idiomas soportados).
- Inferencia local en dispositivos Android arm64 con CPU (XNNPACK), GPU (Vulkan) o NPU MediaTek segun SoC.
- Ejecución sobre cualquier runtime ExecuTorch 1.4.0 o superior para los ficheros XNNPACK y Vulkan.
- Gestión explícita de la ventana de contexto mediante selección del fichero adecuado (de 512 a 32.768 tokens).
- Razonamiento, código, matemáticas, tool calling o agentes: no disponible en la información proporcionada.
- Modo de pensamiento (thinking) o capacidades multimodales (visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Asistentes de chat en Android sin conexión: el fichero XNNPACK de 4k o 8k permite conversaciones multi-turno localizadas en el teléfono, sin enviar datos a servidores externos, gracias a la menor huella de 1,79 GB de pesos cuantizados.
- Autocompletado y asistencia de escritura on-device: las variantes de 2k y 4k encajan en un presupuesto de 5 GB de memoria y ofrecen integración con la app openweights para entradas cortas de texto.
- Procesamiento de documentos cortos en la propia aplicación: con la ventana de 8.192 tokens es posible resumir notas, correos o transcripciones de reuniones generadas localmente.
- Extracción de información estructurada en formularios: modelos de 2,6B con ventana de 2k son adecuados para convertir texto breve en campos clave-valor en aplicaciones de campo sin conectividad.
- Despliegue experimental en NPU MediaTek: los ficheros de NeuroPilot para Dimensity 9300 (2k) y 9400 (512 a 8k) permiten probar la aceleración NPU en dispositivos reales, aunque el autor advierte de que solo han pasado comprobación estructural.
- Evaluación de la cuantización 8da4w-gptq frente a alternativas GGUF en entornos arm64: el repositorio sirve de referencia para medir calidad y tamaño tras aplicar GPTQ a pesos de 8 bits y activaciones de 4 bits.
- Estudio de la variante "heretic": al derivar de alpharomercoma/LFM2.5-2.6B-heretic, permite analizar en móvil el comportamiento de un modelo con ajustes de alineación reducida, siempre respetando las condiciones de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo indica que las pruebas de humo de los ficheros XNNPACK produjeron "Paris" y que las variantes MediaTek pasaron una comprobación estructural. No hay datos de latencia ni de throughput.

## Requisitos de hardware

- Dispositivo arm64 con al menos ~1,8 GB de peso del fichero XNNPACK más la KV cache; el autor proporciona una estimación `fits_phone_budget` contra un presupuesto de 5 GB.
- Fichero XNNPACK (CPU) de 2.048 tokens: 1,78 GB; de 4.096 tokens: 1,79 GB; de 8.192 tokens: 1,79 GB; de 16.384 tokens: 1,80 GB; de 32.768 tokens: 1,81 GB. La KV cache se suma al tamaño indicado.
- NPU MediaTek MT6989 (Dimensity 9300): ficheros de 2.048 tokens repartidos en tres chunks de 0,41, 0,41 y 0,54 GB.
- NPU MediaTek MT6991 (Dimensity 9400): ventanas de 512, 2.048, 4.096 y 8.192 tokens, con chunks de 0,84 GB, 0,84 GB y 1,10 GB cada uno.
- GPU de sobremesa (A100, H100, RTX 4090) no aplica a este paquete: el runtime objetivo es Android arm64 con ExecuTorch; para GPU se dispone de los ficheros Vulkan mencionados en la ficha.
- Opciones de despliegue: runtime ExecuTorch 1.4.0 o superior para XNNPACK y Vulkan; la app openweights (github.com/alpharomercoma/openweights) para Android; el runtime propietario de MediaTek para los ficheros NeuroPilot.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-2.6B-heretic-ExecuTorch (este) | 2,6B (no confirmados) | Hasta 32.768 tokens según fichero | .pte (ExecuTorch) | lfm1.0 (other) | Hugging Face, 714 descargas |
| alpharomercoma/LFM2.5-2.6B-heretic (base) | 2,6B según nombre | No disponible | No disponible en la ficha | No disponible | Hugging Face (referenciado como modelo base) |
| LiquidAI/LFM2.5-2.6B (origen) | 2,6B según nombre | No disponible | No disponible | lfm1.0 | Hugging Face (enlace de licencia en la ficha) |
| Otros modelos de 2-3B para móvil en GGUF/Q4 | No disponible | No disponible | GGUF | Variable | No disponible |

La comparación se limita a las referencias de la propia ficha; no se aportan datos de rendimiento de terceros para contrastar.

## Limitaciones y advertencias

- Los ficheros de MediaTek NeuroPilot solo han pasado una comprobación estructural; no hay evidencia de que funcionen correctamente en dispositivo real.
- La ventana de contexto está fija en el fichero: cargar una ventana mayor de la que el dispositivo puede sostener provoca fallo de memoria al reservar la KV cache completa.
- El modelo base lleva el sufijo "heretic", asociado a ajustes de alineación reducida; su comportamiento en contenidos sensibles puede diferir del modelo original de Liquid AI.
- No se aportan listas de idiomas soportados, por lo que el uso multilingüe debe validarse empíricamente.
- Licencia lfm1.0 con enlace a condiciones específicas para uso comercial; es necesario revisar el texto de licencia de LiquidAI/LFM2.5-2.6B antes de distribuir el modelo en productos.
- No hay benchmarks ni mediciones de latencia publicados; no es posible certificar la calidad de generación frente a alternativas.
- El repositorio pesa 28,1 GB por la acumulación de variantes de ventana y de hardware; el filtrado de descarga es importante en redes móviles.
- El modelo base es una cuantización externa (alpharomercoma), por lo que errores de conversión del autor del modelo base se propagan a este export.
- Riesgo de alucinación y sesgos no evaluados en la información disponible.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/experimentalmachines/LFM2.5-2.6B-heretic-ExecuTorch
- Modelo base: https://huggingface.co/alpharomercoma/LFM2.5-2.6B-heretic
- Licencia del modelo original: https://huggingface.co/LiquidAI/LFM2.5-2.6B/blob/main/LICENSE
- Aplicación openweights para Android: https://github.com/alpharomercoma/openweights
- Ejemplo de fichero XNNPACK: https://huggingface.co/experimentalmachines/LFM2.5-2.6B-heretic-ExecuTorch/blob/main/xnnpack/LFM2.5-2.6B-heretic-8da4w-gptq-2k.pte
- Ejemplo de fichero MediaTek MT6991: https://huggingface.co/experimentalmachines/LFM2.5-2.6B-heretic-ExecuTorch/blob/main/mtk/mt6991/LFM2.5-2.6B-heretic-neuropilot-a16w8-8k-chunk1of3.pte
