# chengli-thu/laya-multilingual-zh-ai-detector-int8

## Resumen

Laya multilingual Chinese AI detector es un modelo de clasificación de texto desarrollado por el usuario chengli-thu (identificado en el repositorio como chengli-thu, sin más información sobre la organización). Su función es detectar si un texto en chino (y potencialmente multilingüe, según el nombre) ha sido generado por una IA, devolviendo puntuaciones a nivel de fragmento y máscaras a nivel de token. Este repositorio concreto contiene únicamente un paquete experimental de pesos cuantizados a INT8, no el modelo original.

El paquete está pensado para un futuro cargador de extensión de navegador (ZhiHuman) que aún no consume estos archivos. El modelo subyacente es una red de tres cabezas (clasificación, proporción de IA y máscara de tokens) que en su versión FP16 se ejecuta en el navegador vía ONNX Runtime Web. La relevancia de este repositorio es acotada: documenta un intento de reducir el tamaño de los pesos un 46,8% mediante cuantización INT8 simétrica, con evidencia de calidad preliminar pero sin validación en navegador ni aprobación para producción.

El estado declarado por el autor es explícito: candidato experimental, no aprobado para uso en producción, y ninguna versión de la extensión ha sido validada con este paquete. La licencia figura como "not" (no disponible), lo que impide determinar condiciones de uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de tres cabezas (clasificación, proporción de IA, máscara de tokens); detalles de capas no disponibles |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | INT8 simétrico por fila (embeddings) y por canal de salida (lineales); resto en FP16/FP32 |
| Idiomas soportados | chino (según nombre y datos de validación); multilingüe no confirmado |
| Licencia | no disponible (figura como "not") |
| Formato de pesos | binario empaquetado (`weights_packed.bin`), escalas FP32 (`scales_f32.bin`), embeddings INT8 (`token_embeddings_int8.bin`), manifiesto JSON; no es safetensors ni GGUF |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna más allá de que el modelo tiene tres cabezas de salida: una clasificación binaria (texto IA o humano), una estimación de proporción de IA y una máscara a nivel de token para texto mixto. El paquete INT8 cuantiza simétricamente la tabla de embeddings de tokens por fila y las capas lineales por canal de salida, manteniendo en FP16/FP32 las convoluciones, tensores pequeños designados por el grafo y otros tensores no cuantizados. Los dos archivos de tokenizador no se modifican.

No se especifican datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO. La evidencia de calidad procede de una criba emparejada sobre un subconjunto muestreado de los datos de validación/test históricamente expuestos (011), ejecutada en NVIDIA H20; el propio autor advierte que no es un holdout ciego independiente y no satisface la puerta de release 017-05. La cuantización es reproducible desde el checkpoint FP32 con `scale = float32(max|row| / 127)` y redondeo half-even con recorte a ±127.

## Capacidades

- Clasificación de texto como generado por IA o escrito por humano, con AUROC de 0,997 en la criba reportada.
- Estimación de proporción de IA en textos mixtos (MAE de 0,137 en la criba).
- Máscara a nivel de token para señalar fragmentos generados por IA dentro de un texto mixto (F1 de caracteres mixtos de 0,964).
- Ejecución prevista en navegador mediante ONNX Runtime Web (WebGPU y WASM con 8 hilos), aunque el paquete requiere un cargador que descomprima los pesos al layout FP16 existente.
- Los archivos de embeddings INT8 pueden leerse directamente en tiempo de lookup (`int8 * scale` de la fila) sin expansión.
- Soporte de tool calling, agentes, razonamiento multi-paso, visión o audio: no disponible (no es un modelo generativo).

## Casos de uso

- Moderación de contenido en plataformas chinas: el detector puede marcar respuestas generadas por IA en foros como Zhihu, usando la máscara de tokens para señalar solo los fragmentos sospechosos en lugar del texto completo. La criba incluyó respuestas de Zhihu de 2011 a 2020.
- Verificación editorial en Wikipedia y Wikisource en chino: el modelo se probó con 9 artículos de Wikipedia china y un ensayo de Wikisource, lo que lo hace adecuado para auditar contribuciones sospechosas en proyectos colaborativos.
- Extensión de navegador para usuarios finales: el paquete está diseñado para el cargador de la extensión ZhiHuman, que podría puntuar texto en la página con WebGPU o WASM sin enviar datos a un servidor.
- Detección de ensayos generados por IA en entornos educativos: la estimación de proporción de IA permite graduar la sospecha en lugar de dar un veredicto binario, útil para revisión humana posterior.
- Auditoría de datasets: la máscara de tokens permite filtrar fragmentos sintéticos dentro de corpus mixtos antes de reutilizarlos en entrenamiento.
- Investigación sobre detección de texto generado: el paquete incluye manifiesto con hashes SHA-256, offsets y escalas, lo que facilita reproducir experimentos de cuantización y comparar FP16 frente a INT8 en condiciones controladas.

## Benchmarks y rendimiento

Criba emparejada sobre subconjunto muestreado de validación/test 011 en NVIDIA H20 (no es holdout ciego independiente):

| Métrica (criba de test) | FP16 | INT8 candidato | Diferencia |
|---|---:|---:|---:|
| AUROC de clasificación | 0,997314 | 0,997375 | +0,000061 |
| Average precision de clasificación | 0,996850 | 0,996938 | +0,000088 |
| Recall con umbral 0,05 | 100,00% | 100,00% | +0,00 pp |
| FPR humano con umbral 0,05 | 5,47% | 5,47% | +0,00 pp |
| F1 de caracteres mixtos | 0,963884 | 0,963919 | +0,000034 |
| MAE de proporción de IA | 0,137631 | 0,137385 | -0,000247 |

El candidato INT8 se descomprimió a FP16 antes de la inferencia en PyTorch. La criba emparejada en H20 tardó 57,35 s frente a 60,04 s en FP16 en la misma ejecución muestreada; el autor aclara que no es un benchmark de navegador ni demuestra aceleración por INT8. Latencia WebGPU/WASM, p95 de preparación en navegador y uso de memoria en navegador no se han medido.

Comprobación de compatibilidad en Chrome for Testing 157 sobre Apple M4 Pro (WebGPU sobre Metal y WASM con 8 hilos), ONNX Runtime Web 1.31.1, con 77 fragmentos de unos 800 caracteres:

| Embeddings INT8 + lineales FP16 en Chrome | Resultado |
|---|---:|
| Almacenamiento en navegador | 457 MB (FP16: 653 MB) |
| Descarga al cambiar desde copia FP16 instalada | 198 MB |
| Autochequeo frente a referencia PyTorch, logits binarios / por token | 0,019 / 0,096 (límite de la extensión: 0,1) |
| Mayor cambio en puntuación de fragmento frente a tabla FP16, 77 fragmentos | 0,016, sin cambios de veredicto a 0,5 |
| Frases que cruzan el umbral de señal (0,45), de 1.497 | 2 |
| Memoria JS tras puntuar, WebGPU | 832 MB (tabla FP16: 1.027 MB) |
| Velocidad | sin cambios |

Paquete completo expandido al layout FP16, solo en ONNX Runtime CPU desde Python (no en navegador): autochequeo frente a referencia PyTorch de 0,099 / 0,158; mayor cambio en probabilidad de fragmento frente a FP16 de 0,045 en 45 fragmentos; 0 fragmentos cambian de veredicto a 0,5; 0,52% de tokens cambian de máscara a 0,45. La extensión rechaza backends con desviación de autochequeo superior a 0,1, por lo que rechazaría este paquete tal cual.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el paquete completo ocupa 347,40 MB en disco (46,8% menos que los 652,75 MB FP16).
- GPU recomendadas: la criba se ejecutó en NVIDIA H20; la comprobación en navegador usó Apple M4 Pro con WebGPU sobre Metal. No hay datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: previsiblemente sí por tamaño, pero no hay medición publicada.
- Opciones de despliegue: ONNX Runtime Web (WebGPU y WASM) para navegador; ONNX Runtime CPU desde Python para la versión expandida. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 57,35 s frente a 60,04 s en la criba H20 (no es benchmark de navegador); velocidad en Chrome sin cambios según la comprobación de compatibilidad. Sin cifras de throughput.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. La única comparación documentada es interna, entre la versión FP16 del mismo modelo y este candidato INT8, con las métricas de la tabla anterior.

## Limitaciones y advertencias

- Estado experimental: el autor declara que no está aprobado para producción y que ninguna versión de la extensión ha sido validada con este paquete.
- La extensión ZhiHuman rechazaría el paquete completo tal cual porque su autochequeo (0,099 / 0,158) supera el límite de 0,1; requiere logits de referencia para el modelo INT8 o un límite más amplio.
- La evidencia de calidad proviene de una criba sobre datos históricamente expuestos, no de un holdout ciego independiente; las etiquetas de spans mixtos incluyen candidatos de alineación no revisados.
- No se han medido latencia, p95 de preparación ni memoria en navegador; no hay evidencia de aceleración por INT8.
- Licencia no disponible ("not"), lo que impide confirmar condiciones de uso comercial.
- Idiomas soportados no confirmados más allá del chino; el nombre sugiere multilingüe pero no hay validación publicada.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí hay riesgo de falsos positivos: 5,47% de FPR humano con umbral 0,05 y 2 de 1.497 frases cruzando el umbral de señal en la comprobación en navegador.
- El formato de pesos es propietario (binario empaquetado con manifiesto JSON), no estándar, lo que limita su uso fuera del cargador previsto.
- El layout del manifiesto tiene trampas documentadas por el propio autor: `scale_offset` está en bytes, no en escalas; los tensores con `transpose_for_runtime: true` se almacenan en orientación `[in, out]` con una escala por columna; `binary_head.weight` es el único tensor INT8 en `[out, in]` con una escala por fila.

## Enlaces

- Hugging Face: https://huggingface.co/chengli-thu/laya-multilingual-zh-ai-detector-int8
- Pull request de la extensión ZhiHuman: https://github.com/Sibozhu/ZhiHuman/pull/20
