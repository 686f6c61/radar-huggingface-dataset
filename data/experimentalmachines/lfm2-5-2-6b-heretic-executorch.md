# experimentalmachines/LFM2.5-2.6B-heretic-ExecuTorch

## Resumen

LFM2.5-2.6B-heretic-ExecuTorch es una exportación en formato ExecuTorch del modelo experimentalmachines/LFM2.5-2.6B-heretic, una variante "heretic" (sin las restricciones de alineación típicas) del modelo LFM2.5-2.6B de Liquid AI. El autor de la exportación es experimentalmachines, y su propósito es permitir la inferencia en dispositivo (on-device) en teléfonos Android, tanto en CPU (XNNPACK) como en GPU (Vulkan) y en NPU de MediaTek (NeuroPilot). El modelo base tiene 2.600 millones de parámetros y está pensado para ejecutarse en hardware móvil con presupuestos de memoria ajustados (5 GB).

La relevancia de esta ficha radica en que no se trata de un modelo nuevo entrenado desde cero, sino de un artefacto de despliegue: pesos cuantizados (GPTQ 8da4w para CPU, a16w4kv8 y a16w8 para NPU) empaquetados como archivos .pte con ventanas de contexto fijas que van desde 512 hasta 32.768 tokens. Esto lo convierte en un caso práctico de cómo llevar un modelo de 2,6B a un móvil con cuantización agresiva y aceleración por hardware.

La licencia es lfm1.0 (Liquid Foundation Model License), que impone restricciones para uso comercial en función del volumen de ingresos, por lo que es imprescindible revisarla antes de integrarlo en producción. El repositorio ocupa 28,1 GB e incluye múltiples variantes por backend y ventana de contexto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM2.5-2.6B de Liquid AI; exportación ExecuTorch) |
| Parámetros totales | 2,6 mil millones (según nombre del modelo) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 512, 2.048, 4.096, 8.192, 16.384 y 32.768 tokens según variante (ventana fija por archivo) |
| Tipos de cuantización | GPTQ 8da4w (CPU), a16w4kv8 (NPU MT6989), a16w8 (NPU MT6991) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (license: other) |
| Formato de pesos | .pte (ExecuTorch) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base en la documentación proporcionada. Se trata de una exportación ExecuTorch de un modelo transformer (pipeline text-generation) de 2,6B parámetros, cuantizado con GPTQ para CPU y con esquemas a16w4kv8/a16w8 para NPU. No se detallan datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF/DPO.

La innovación técnica destacable es el propio pipeline de exportación: cada archivo .pte fija una ventana de contexto concreta porque el runtime asigna la totalidad de la caché KV en el momento de la carga. El repositorio incluye una estimación `fits_phone_budget` en el `config.json` de cada carpeta, calculada contra un presupuesto de 5 GB, para elegir la ventana más grande que el dispositivo puede alojar. Además, las variantes NPU están divididas en tres fragmentos (chunk1of3, chunk2of3, chunk3of3) para adaptarse a los límites de memoria del acelerador.

## Capacidades

- Generación de texto (pipeline text-generation).
- Inferencia on-device en Android sobre CPU arm64 (XNNPACK), GPU Vulkan y NPU MediaTek.
- Soporte de ventanas de contexto largas en CPU: hasta 32.768 tokens con un tamaño de archivo de solo 1,81 GB.
- Ejecución en NPU de MediaTek Dimensity 9300 (MT6989) y Dimensity 9400 (MT6991).
- Compatibilidad con el runtime ExecuTorch 1.4.0 para las variantes CPU y GPU.
- Variante "heretic": el modelo base ha sido modificado para eliminar restricciones de alineación, lo que puede afectar a su comportamiento en tareas sensibles.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Asistentes de texto offline en Android: el modelo puede ejecutarse íntegramente en el dispositivo mediante XNNPACK, sin conexión a red, usando la ventana de 2k o 4k para respuestas conversacionales y preservando la privacidad del usuario.
- Autocompletado y generación de texto en aplicaciones móviles: con archivos de 1,78-1,81 GB, cabe en el presupuesto de almacenamiento de un teléfono moderno y ofrece latencia local sin coste de API.
- Procesamiento de documentos largos en móvil: la variante de 32k tokens permite resumir o extraer información de documentos extensos directamente en el dispositivo, aunque con mayor consumo de memoria KV.
- Inferencia acelerada por NPU en dispositivos MediaTek: en Dimensity 9300 y 9400 se pueden usar los archivos NeuroPilot para descargar la CPU y reducir consumo energético en tareas de generación continua.
- Prototipado de aplicaciones on-device con ExecuTorch: los archivos .pte son compatibles con cualquier runtime ExecuTorch 1.4.0, lo que facilita integrarlos en apps Android propias mediante la librería executorch.
- Investigación sobre modelos sin alineación: la variante "heretic" permite estudiar el comportamiento de un modelo con restricciones eliminadas en entornos controlados y de investigación.
- Evaluación de cuantización en hardware móvil: el repositorio ofrece múltiples esquemas (8da4w, a16w4kv8, a16w8) para comparar calidad y rendimiento entre CPU y NPU en un mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo documenta un smoke test con la respuesta "Paris" para las variantes XNNPACK y una comprobación estructural para las variantes NPU (sin runtime NPU en host).

## Requisitos de hardware

- VRAM/RAM estimada: las variantes CPU ocupan entre 1,78 GB (2k) y 1,81 GB (32k) de almacenamiento; el runtime asigna además la caché KV completa al cargar, por lo que la memoria necesaria crece con la ventana elegida. El presupuesto de referencia de la model card es de 5 GB.
- Variantes NPU: MT6989 requiere unos 1,36 GB en tres fragmentos (0,41 + 0,41 + 0,54 GB); MT6991 requiere entre 2,78 GB (512 tokens) y 2,78 GB (8k tokens) en tres fragmentos.
- GPU recomendadas: no aplica para servidor; el objetivo es hardware móvil. La variante GPU usa Vulkan y funciona en cualquier runtime ExecuTorch 1.4.0.
- Cabe en GPU de consumo: no disponible (el modelo está orientado a dispositivos móviles, no a GPU de escritorio).
- Opciones de despliegue: ExecuTorch 1.4.0, app Android openweights, backend XNNPACK (CPU), Vulkan (GPU) y MediaTek NeuroPilot (NPU).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-2.6B-heretic-ExecuTorch | 2,6B | 512-32.768 según variante | .pte (ExecuTorch) | lfm1.0 | Hugging Face |
| LFM2.5-2.6B-heretic (base) | 2,6B | no disponible | safetensors (presumiblemente) | lfm1.0 | Hugging Face |
| LFM2.5-2.6B (original Liquid AI) | 2,6B | no disponible | no disponible | lfm1.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La licencia lfm1.0 impone restricciones de uso comercial; es obligatorio revisar sus términos antes de integrar el modelo en productos.
- La variante "heretic" ha sido modificada para eliminar restricciones de alineación, lo que aumenta el riesgo de generar contenido inapropiado, sesgado o dañino.
- Riesgo de alucinación inherente a un modelo de 2,6B parámetros; no se han publicado evaluaciones de fidelidad.
- La ventana de contexto es fija por archivo y no puede ampliarse en tiempo de ejecución; elegir una ventana mayor consume más memoria KV.
- Las variantes NPU solo han sido verificadas estructuralmente, no ejecutadas en hardware real durante la publicación, por lo que su funcionamiento en dispositivo no está garantizado por el autor.
- No se documentan idiomas soportados; el rendimiento multilingüe es desconocido.
- El repositorio ocupa 28,1 GB, lo que puede dificultar su descarga y almacenamiento.
- No hay información sobre sesgos específicos ni sobre el proceso de entrenamiento del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/experimentalmachines/LFM2.5-2.6B-heretic-ExecuTorch
- Modelo base: https://huggingface.co/experimentalmachines/LFM2.5-2.6B-heretic
- Licencia LFM1.0: https://huggingface.co/LiquidAI/LFM2.5-2.6B/blob/main/LICENSE
- App openweights: https://github.com/alpharomercoma/openweights
