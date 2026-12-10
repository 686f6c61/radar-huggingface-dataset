# arthuryeti/advnt-vision-9b

## Resumen

advnt-vision-9b es un modelo de visión-lenguaje de 9B parámetros desarrollado por arthuryeti, afinado a partir de Qwen/Qwen3.5-9B. Su propósito es el "GUI grounding" en dispositivos móviles: dado un objetivo en lenguaje natural y una captura de pantalla cruda de iOS o Android, el modelo decide la siguiente acción del agente (tap, double_tap, long_press, type, clear_field, swipe, home, wait, done) y predice las coordenadas exactas [x, y] del punto de interacción. La innovación central es que funciona sin pipeline de OCR, sin superposiciones de cajas delimitadoras y sin árboles de accesibilidad en tiempo de inferencia.

El modelo se distribuye en formato GGUF cuantizado (Q4_K_M) junto con un proyector de visión BF16 separado, lo que permite ejecutarlo en una única GPU de consumo. Según el autor, alcanza un 94,21 % de precisión global en ScreenSpot-v2 Mobile con capturas crudas y sin OCR, con una latencia mediana de 702 ms y 6,6 GiB de VRAM en una RTX 4080. Está publicado bajo licencia Apache 2.0, lo que facilita su uso comercial.

Es relevante ahora porque aborda la dependencia del OCR y de los árboles de accesibilidad, dos fuentes habituales de fragilidad en agentes móviles: cuando el OCR falla o no detecta un icono, los modelos entrenados con cajas de OCR degradan notablemente. Al entrenar directamente sobre capturas crudas, este modelo recupera iconos sin etiqueta y reduce la latencia del pipeline. El repositorio acumula 338 descargas y 3 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (base Qwen3.5-9B con proyector de vision afinado) |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa --ctx-size 16384 |
| Tipos de cuantizacion | Q4_K_M (GGUF); proyector de vision en BF16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer de visión-lenguaje, y se afina mediante fine-tuning supervisado sobre capturas de pantalla móviles crudas. La distribución separa el modelo de lenguaje cuantizado (advnt-vision-9b-Q4_K_M.gguf, 5,3 GB, que incluye pesos fusionados de LoRA) del codificador y proyector de visión (mmproj-advnt-vision-9b-BF16.gguf, 880 MB, en BF16), necesario para la entrada multimodal.

El entrenamiento se realizó sin pipeline de OCR ni árboles de accesibilidad: el modelo aprende a localizar controles directamente sobre los píxeles de la captura. El conjunto de evaluación declarado es lmms-lab/ScreenSpot-v2 (split de entrenamiento según la model card). No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO. La salida está estructurada como JSON con los campos thought, action, point y field, con coordenadas normalizadas de 0 a 1000 enteros y origen en la esquina superior izquierda. El autor declara 0 errores de parseo JSON en las 566 peticiones de benchmark.

## Capacidades

- Grounding de elementos de interfaz en capturas crudas de iOS y Android, sin OCR ni árboles de accesibilidad.
- Predicción de acciones de agente móvil: tap, double_tap, long_press, type, clear_field, swipe_up, swipe_down, swipe_left, swipe_right, home, wait, handoff, done y give_up.
- Predicción de coordenadas [x, y] normalizadas (0 a 1000) del centro del control objetivo.
- Relleno de campos de formulario mediante la clave de campo (field) cuando se listan campos con nombre.
- Gestión de capas de UI: el prompt del sistema indica comprobar primero la capa superior e ignorar controles atenuados tras modales o bottom sheets.
- Salida JSON estructurada con un campo thought de hasta 25 palabras que describe la capa activa, el patrón iOS/Android y el objetivo exacto.
- Razonamiento en modo thinking desactivable (enable_thinking=False en los ejemplos de evaluación).
- Capacidades multilingües limitadas al inglés.
- Capacidades generales de generación de texto y razonamiento heredadas del modelo base, no documentadas específicamente en la model card.

## Casos de uso

- Automatización de pruebas de aplicaciones móviles: el modelo puede recibir una captura de pantalla y un objetivo de prueba ("pulsa el botón de login") y devolver la acción y las coordenadas exactas, integrándose en frameworks de test E2E para iOS y Android sin depender de selectores de accesibilidad.
- Agentes móviles autónomos: con una ventana de contexto de 16K tokens en el ejemplo de despliegue y salida JSON estructurada, puede encadenar pasos multi-acción (tap, type, swipe) para completar tareas como rellenar un formulario o navegar por menús.
- Relleno automatizado de formularios: la acción type con clave de campo permite mapear valores a campos nombrados sin calcular coordenadas, útil en flujos de registro o checkout.
- Atención al cliente asistida por capturas: un usuario comparte una captura de su app y el modelo identifica el control relevante para guiarle paso a paso, con latencias de 702 ms p50 que permiten respuestas casi interactivas.
- Automatización de tareas en dispositivos de consumo: con 6,6 GiB de VRAM en Q4_K_M, puede desplegarse en una estación de trabajo con RTX 4080 para orquestar granjas de dispositivos o emuladores.
- Extracción de intención de UI para analítica: el campo thought y la acción predicha permiten registrar qué control se activa en cada pantalla, útil para análisis de flujos de usuario.
- Sustitución de pipelines OCR frágiles: en aplicaciones donde el OCR falla con iconos sin etiqueta, el modelo mantiene un 87,43 % de acierto en iconos no etiquetados, evitando la degradación típica de los modelos entrenados con cajas de OCR.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados), evaluados con el mismo harness local llama-server (max_side=1152, max_pixels=1048576, image-min-tokens=1024, temperature=0.0, enable_thinking=False) en una NVIDIA RTX 4080, sin OCR ni árboles de accesibilidad:

| Modelo | ScreenSpot-v2 Mobile (449) | Texto (258) | Iconos (191) | Latencia p50 | VRAM | UX real iOS interna | Errores de parseo |
|---|---|---|---|---|---|---|---|
| advnt-vision-9b (Q4_K_M) | 94,21 % (423/449) | 99,22 % | 87,43 % | 702 ms | 6,6 GiB | 94,02 % (110/117) | 0 |
| qwen3.5-9b-ocrfree-v1 (Q4_K_M) | 93,54 % (420/449) | 98,84 % | 86,39 % | 635 ms | 6,7 GiB | 92,31 % (108/117) | 0 |
| qwen3.5-4b-ocrfree-v1 (Q4_K_M) | 91,98 % (413/449) | 97,67 % | 84,29 % | 426 ms | 4,2 GiB | 94,59 % (105/111) | 0 |
| qwen3.5-9b-ocr-v4 (entrenado con OCR, ejecutado en crudo) | 89,09 % (400/449) | 96,90 % | 78,53 % | 726 ms | 6,7 GiB | 67,57 % (75/111) | 8 |
| Qwen3.5-4B (zero-shot de serie) | 82,63 % (371/449) | 89,92 % | 72,77 % | — | — | — | — |

Desglose por plataforma declarado para texto: 100 % en Android y 98,5 % en iOS.

## Requisitos de hardware

- VRAM estimada: 6,6 GiB con Q4_K_M y proyector BF16, según medición del autor en RTX 4080.
- GPU recomendadas: NVIDIA RTX 4080 (referencia medida); cualquier GPU con al menos 8 GB de VRAM debería poder alojar la configuración Q4_K_M.
- Cabe en GPU de consumo: sí, con la cuantización Q4_K_M; el modelo de lenguaje ocupa 5,3 GB y el proyector 880 MB.
- Opciones de despliegue: llama.cpp mediante llama-server, con soporte de descarga directa desde Hugging Face (-hf arthuryeti/advnt-vision-9b:Q4_K_M) y --mmproj-url para el proyector. El ejemplo usa --n-gpu-layers 999, --flash-attn on, caché K/V en q8_0, batch 1024 y ubatch 512.
- Latencia y throughput: 702 ms de mediana (p50) por petición en RTX 4080 con la configuración de benchmark; no se publican cifras de throughput agregado.
- Preprocesado recomendado: redimensionar a max_side=1152, JPEG calidad 90, image-min-tokens 1024.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ScreenSpot-v2 Mobile | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| advnt-vision-9b | 8,95B | no disponible (ejemplo con 16K) | 94,21 % | Apache 2.0 | GGUF en Hugging Face |
| qwen3.5-9b-ocrfree-v1 | ~9B | no disponible | 93,54 % | no disponible | citado en la model card |
| qwen3.5-4b-ocrfree-v1 | ~4B | no disponible | 91,98 % | no disponible | citado en la model card |
| Qwen3.5-4B (stock) | ~4B | no disponible | 82,63 % | no disponible | modelo base de referencia |

La comparativa se limita a los modelos incluidos por el autor en su tabla de evaluación; no se dispone de datos de otros modelos de grounding móvil en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y figuran como no verificados (verified: false); no han sido reproducidos de forma independiente.
- El modelo está orientado únicamente al inglés; no se documenta soporte de otros idiomas.
- El entrenamiento y la evaluación se centran en capturas móviles de iOS y Android; el rendimiento en escritorio u otras plataformas no está documentado.
- La precisión en iconos sin etiqueta (87,43 %) es notablemente inferior a la de texto (99,22 %), por lo que los flujos basados en iconos son más propensos a errores.
- El modelo requiere el proyector de visión BF16 además del GGUF del lenguaje; usar solo el archivo Q4_K_M sin mmproj impide la entrada multimodal.
- Riesgo de alucinación en la localización de controles no presentes o en pantallas con capas superpuestas; el prompt de sistema recomienda comprobar primero la capa superior.
- Las coordenadas son normalizadas (0 a 1000) y dependen del preprocesado de la imagen; cambios en la resolución o el recorte pueden alterar la precisión.
- No se documentan sesgos específicos, composición del dataset de entrenamiento ni procesos de alineación (RLHF/DPO).
- Aunque la licencia es Apache 2.0 y permite uso comercial, conviene verificar las condiciones del modelo base Qwen3.5-9B antes de desplegar en producción.
- El contexto máximo no está especificado en la model card; el valor de 16384 del ejemplo es una configuración de despliegue, no una garantía del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arthuryeti/advnt-vision-9b
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio GitHub con cliente de inferencia y código de evaluación: https://github.com/arthuryeti/advnt-vision-9b
- Dataset de evaluación ScreenSpot-v2: https://huggingface.co/datasets/lmms-lab/ScreenSpot-v2
- Proyector de visión BF16: https://huggingface.co/arthuryeti/advnt-vision-9b/resolve/main/mmproj-advnt-vision-9b-BF16.gguf
