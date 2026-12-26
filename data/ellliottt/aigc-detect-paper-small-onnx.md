# Ellliottt/aigc-detect-paper-small-onnx

## Resumen
El modelo `aigc-detect-paper-small-onnx`, desarrollado por el usuario Ellliottt, es un detector de texto generado por IA (AIGC) de doble cabeza (*dual-head*) afinado a partir del backbone `jhu-clsp/mmBERT-base`, un codificador bidireccional de tipo ModernBERT con 22 capas, tamaño oculto de 768 y un vocabulario multilingüe de 256.000 tokens con RoPE. El modelo se ha publicado ya exportado a ONNX con cuantización dinámica INT8 para inferencia local tanto en navegador (WebGPU/WASM mediante Transformers.js) como en CPU/GPU con `onnxruntime`.

La relevancia práctica radica en su diseño orientado al despliegue ligerísimo (294 MiB, un solo artefacto ONNX) y en su doble salida: un logit a nivel de documento (`doc_logit`) para clasificar el texto completo y logits por token (`token_logits`) para localizar fragmentos sospechosos, procesados con ventana deslizante de 2048 tokens y paso (*stride*) de 512. Está especializado en artículos académicos en chino e inglés, con especial foco en producción científica.

Es un artefacto muy reciente (creado el 26 de diciembre de 2026), con 0 descargas y 0 "likes" al momento de redactar esta ficha, por lo que su madurez en producción es todavía limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional ModernBERT (`jhu-clsp/mmBERT-base`, 22 capas, hidden 768, RoPE) con dos cabezas de salida |
| Parametros totales | no disponible (repo de 0,3 GB; artefacto ONNX de 308.711.155 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventana deslizante de 2048 tokens con stride 512 (`prompt_mode="off"`) |
| Tipos de cuantizacion | Cuantizacion dinamica INT8 (solo artefacto `onnx/model.int8.onnx`); se planea FP16 |
| Idiomas soportados | Chino (`zh`) e ingles (`en`); vocabulario de 256.000 tokens |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (INT8 dinamico); tokenizer de `mmBERT-base` incluido |

## Arquitectura y entrenamiento
La arquitectura parte de `jhu-clsp/mmBERT-base`, un codificador ModernBERT bidireccional de 22 capas, dimensión oculta 768, vocabulario de 256.000 tokens y embeddings posicionales rotatorios (RoPE). Sobre ese backbone se ha aplicado un ajuste fino con LoRA (fusionado en los pesos finales) y se han añadido dos cabezas de predicción: `doc_logit`, que produce un único logit por documento (aplicando `sigmoid` se obtiene la probabilidad de IA), y `token_logits`, que produce logits alineados con cada token de la secuencia. El modelo opera con ventanas deslizantes de 2048 tokens y stride de 512, y admite una máscara de contenido (`content_mask`) para excluir prefijos o relleno del cálculo.

El dataset de entrenamiento, el número exacto de tokens y si se empleó RLHF o DPO no se detallan en la información disponible. Sí se indica que el entrenamiento se ha centrado en artículos académicos chinos, con evaluación adicional sobre textos generales chinos y artículos académicos en inglés de 2026. El artefacto distribuido se ha exportado a ONNX con cuantización dinámica INT8 (294 MiB, SHA-256 `0d5de85d...`).

## Capacidades
- Clasificación a nivel de documento: calcula una probabilidad de IA mediante `sigmoid(doc_logit)`.
- Detección a nivel de token: devuelve `token_logits` alineados con la secuencia de entrada, útil para señalar fragmentos concretos.
- Procesado de textos largos mediante ventana deslizante de 2048 tokens con stride 512.
- Soporte de máscara de contenido (`content_mask`) para tratar prefijos y relleno de forma independiente.
- Idiomas chino e inglés.
- Ejecución local en navegador vía WebGPU/WASM con `@huggingface/transformers` (Transformers.js).
- Ejecución en CPU/GPU mediante `onnxruntime` (Python).
- No es un modelo generativo: es un clasificador/etiquetador; no hace tool calling, ni agentes, ni razonamiento multi-paso, ni visión.

## Casos de uso
- Revisión editorial de artículos académicos: el modelo puntúa tanto el documento completo como los tokens individuales, lo que permite a un comité editorial marcar textos sospechosos y localizar secciones específicas, dentro de su dominio principal (artículos académicos en chino e inglés).
- Detección in-browser de contenido generado por IA: gracias a su artefacto ONNX INT8 y soporte WebGPU/WASM, un editor web o plataforma educativa puede ejecutar la detección íntegramente en el cliente, sin enviar textos a servidores externos.
- Moderación en plataformas de contenido: clasificación rápida a documentos completos para priorizar manualmente los que superen un umbral de probabilidad de IA, con la ventaja del bajo tamaño del artefacto (294 MiB).
- Integración en pipelines de verificación documental: en `onnxruntime` (CPU/GPU) dentro de procesos automáticos que procesen lotes de manuscritos, aplicando la ventana deslizante de 2048 tokens con stride 512 para textos largos.
- Auditoría forense textual a nivel de token: investigadores pueden inspeccionar los `token_logits` para identificar en qué segmentos se concentra la evidencia estadística de generación.
- Análisis de textos en inglés de producción académica: el modelo reporta AUROC 0,9828 en su evaluación de artículos académicos en inglés de 2026, lo que lo hace útil en ese subconjunto, con la cautela de su menor tamaño de muestra de evaluación (58 ejemplos).
- Filtrado previo en repositorios o plataformas educativas chinas: el modelo reporta detección `15/15` de textos IA y `0/100` falsos positivos a umbrales `p50`/`p65`/`p85` en su conjunto de artículos académicos chinos no vistos (115 ejemplos), lo que lo hace adecuado como filtro inicial en ese dominio.

## Benchmarks y rendimiento

| Conjunto de evaluacion | Artefacto | Muestra | AUROC | Metricas clave |
|---|---|---|---|---|
| Articulos academicos chinos no vistos | `model.int8.onnx` | 115 (100 humanos, 15 IA) | 1,0000 | 0/100 FPs y 15/15 TPs en p50/p65/p85; AUROC 1,0000 en longitudes 256/512/1024/2048 |
| Chino general corto, sin solapamiento | Checkpoint FP32/BF16 | 360 (180 humanos, 180 IA) | 0,8779 | TPR@5%FPR 69,4%; TPR@1%FPR 60,0%; FPR@0,5 1,1%; `ai_full` AUROC 0,985; `ai_polished` AUROC 0,665 |
| Articulos academicos en ingles 2026, sin solapamiento | Checkpoint FP32/BF16 | 58 (29 humanos, 29 IA) | 0,9828 | TPR@5%FPR 100,0%; TPR@1%FPR 82,8% |
| Prueba de estres de parafraseo (estandar + agresivo) | Checkpoint FP32/BF16 | 8 pares | no disponible | Tasa de escape 0% en p50/p80 (mediana Δlogit +0,33) |

Nota: las evaluaciones se hicieron con `max_length=2048`, `stride=512`, `prompt_mode="off"` y sin solapamiento. Solo el primer conjunto se evaluó directamente con el artefacto INT8; el resto usó el checkpoint FP32/BF16.

## Requisitos de hardware
- VRAM: con un artefacto ONNX INT8 de 294 MiB, el modelo cabe holgadamente en memoria; en GPU el consumo real es del orden de cientos de MB más el tráfico de activaciones de la ventana de 2048 tokens (cifra exacta no publicada).
- GPU recomendadas: cualquier GPU con soporte WebGPU para navegador; para `onnxruntime` en servidor sería suficiente una GPU de consumo (RTX 3070/4070 o superior son sobradamente válidas por tamaño, aunque no se han publicado mediciones).
- Cabe en GPU de gama de entrada y en CPU: el tamaño del artefacto lo permite en portátiles; también funciona vía WASM sin GPU.
- Opciones de despliegue: `onnxruntime` (CPU/GPU, `CPUExecutionProvider` en el ejemplo oficial); `@huggingface/transformers` (Transformers.js) con dispositivo `webgpu` o `wasm`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se dispone de información sobre modelos comparables publicados en la información proporcionada. Como referencia interna del propio autor, el checkpoint FP32/BF16 frente a la versión INT8 muestra para el primero un AUROC de 0,8779 en chino general corto y no se reporta el del INT8 en ese conjunto. En chino académico el INT8 consigue AUROC 1,0000 en 115 muestras, aunque esa evaluación no se replicó con el checkpoint original en los datos disponibles.

## Limitaciones y advertencias
- La cuantización dinámica INT8 degrada la fidelidad de los logits por token frente al checkpoint de PyTorch: `tok_r = 0,7678`, `max|Δtok| = 3,8926`, `|Δdoc| = 1,0093` en una comprobación de paridad con `seq_len=380`. La documentación indica que se planea publicar un artefacto FP16 para restablecer la fidelidad.
- Dominio limitado: principalmente artículos académicos chinos; en textos generales cortos en chino y en borradores humanos pulidos por IA el recall baja notablemente (`ai_polished` AUROC 0,665).
- Las probabilidades de detección son estimaciones estadísticas; la model card advierte sobre el uso responsable (texto truncado en la información disponible).
- La muestra de evaluación en inglés es muy pequeña (58 ejemplos) y la de parafraseo, de 8 pares, por lo que la generalización fuera de esos conjuntos no está demostrada.
- Riesgo de sesgo por idioma y estilo: el vocabulario y el entrenamiento están orientados al chino académico; su comportamiento en otros géneros o registros es incierto.
- Licencia Apache 2.0: permite uso comercial y redistribución; debe conservarse el aviso de licencia correspondiente.
- Repo reciente con 0 descargas: conviene validar el artefacto en el propio entorno antes de desplegarlo en producción.

## Enlaces
- Hugging Face: https://huggingface.co/Ellliottt/aigc-detect-paper-small-onnx
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Librería de ejecución en navegador: https://www.npmjs.com/package/@huggingface/transformers
- ONNX Runtime: https://onnxruntime.ai/
