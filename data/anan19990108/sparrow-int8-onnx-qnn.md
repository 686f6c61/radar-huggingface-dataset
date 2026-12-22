# anan19990108/sparrow-int8-onnx-qnn

## Resumen

Sparrow INT8 — ONNX / QNN es una exportación cuantizada en INT8 del detector y segmentador de instancias Sparrow, orientada a inferencia sobre aceleradores Qualcomm Hexagon (HTP) mediante QNN. El modelo procesa imágenes RGB redimensionadas con letterbox a 640 × 640 y devuelve cajas, etiquetas COCO, puntuaciones y máscaras de instancia en formato COCO RLE. Lo publica el usuario anan19990108 como derivado del proyecto upstream Solenvo/sparrow v1.1.0.

Se trata de una vista previa experimental: el grafo bajado a HTP contiene 234 operaciones W8A8 ponderadas sin aritmética flotante interna, pero la precisión cae de forma apreciable respecto a la referencia FP32 (Box AP de 0,47091 a 0,33573 en un subconjunto diagnóstico de 50 imágenes de COCO). El paquete incluye un modelo ONNX ejecutable en CPU con ONNX Runtime y un contexto QNN compilado específico para QCS8550 con HTP v73 y QAIRT 2.47.0.

Su relevancia es acotada pero concreta: demuestra el flujo de cuantización y despliegue de un detector-segmentador en hardware Qualcomm de borde, con artefactos reproducibles y métricas publicadas, aunque no cumple el umbral de calidad de pérdida absoluta ≤0,01 que se había fijado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (detector y segmentador de instancias; grafo ONNX/QNN con 234 operaciones W8A8 ponderadas) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, entrada 640 × 640 RGB con letterbox) |
| Tipos de cuantizacion | INT8 W8A8 con E/S en float32; sesgos, índices y acumuladores en INT32; predicados BOOL |
| Idiomas soportados | No disponible (modelo de imagen, sin componente de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`onnx/model.onnx`) y contexto QNN (`qnn/linux-aarch64-htpv73-qairt2.47/context_qnn.bin`) |

## Arquitectura y entrenamiento

No se proporciona detalle de la arquitectura interna del backbone ni de la cabeza de detección/segmentación más allá de que se trata de un detector y segmentador de instancias para imágenes RGB a 640 × 640. El artefacto derivado es un grafo cuantizado a INT8 (W8A8) con entradas y salidas en float32; en la versión bajada a HTP no queda aritmética flotante interna, y se conservan sesgos, índices y acumuladores en INT32 junto con predicados BOOL. La exportación modifica la cuantización, el ordenado/indexado, la selección y la reducción de stride respecto al original, por lo que no es una release oficial upstream.

El modelo base procede de Sparrow v1.1.0 (repositorio Solenvo/sparrow, checkpoint `sparrow.pt` con SHA-256 `81e9e1a48e9da1e424fcd0b65857b7b5094c8460493db6066847e5922081c777`), cuyo autor licencia código y checkpoints bajo Apache-2.0. El conjunto de datos declarado es COCO. La selección del checkpoint upstream usó COCO val2017, de modo que las métricas presentadas son resultados diagnósticos de cuantización y no validación sobre fuentes no vistas. No se documenta el número de tokens ni el proceso de entrenamiento (no aplica RLHF/DPO en un modelo de visión).

## Capacidades

- Detección de objetos con salida de cajas en coordenadas XYXY sobre la imagen original.
- Segmentación de instancias con máscaras devueltas en formato COCO RLE.
- Clasificación con etiquetas del conjunto COCO y puntuaciones de confianza por instancia.
- Preprocesado y decodificación en host: el ejemplo de CPU genera cajas, etiquetas, scores y máscaras a partir de una imagen de entrada.
- Ejecución en CPU mediante ONNX Runtime y ejecución nativa en HTP de Qualcomm (QCS8550, HTP v73, Linux aarch64, QAIRT 2.47.0).
- Sin capacidades de texto, tool calling, agentes, razonamiento multi-paso ni multilingüismo: es un modelo puramente visual.
- No incluye variante TFLite (el autor indica que sigue en reparación y no se incluye).

## Casos de uso

- Segmentación de instancias en dispositivos de borde con SoC Qualcomm: el contexto QNN compilado permite ejecutar el grafo íntegramente en HTP v73 sin caídas a CPU en el camino medido, lo que encaja en cámaras o equipos industriales con QCS8550.
- Prototipado de pipelines de visión en Python: el ejemplo `examples/infer.py` acepta una imagen y produce un JSON con cajas XYXY, etiquetas COCO, scores y máscaras RLE, útil para validar el flujo antes de portar a dispositivo.
- Evaluación de impacto de cuantización INT8: al publicarse métricas frente a la referencia FP32 sobre el mismo subconjunto de 50 imágenes, sirve como caso de estudio para medir la pérdida de AP introducida por W8A8 en un detector-segmentador.
- Análisis de imágenes en entornos con requisitos de privacidad: al poder ejecutarse en hardware local sin depender de servicios en la nube, es adecuado para procesar fotografías que no deben salir del dispositivo.
- Integración en aplicaciones de conteo y localización de objetos: las salidas por instancia (caja, etiqueta, score, máscara) permiten contar y medir objetos en escenas COCO sin reentrenamiento.
- Base para experimentos de despliegue con QAIRT: el repositorio incluye `run_native.sh`, `config.json` con ajustes de E/S y decodificador, y sumas de verificación, lo que facilita reproducir el flujo de preparación de entrada, ejecución nativa y postprocesado en host.

## Benchmarks y rendimiento

Subconjunto diagnóstico fijo de 50 imágenes de COCO; AP en escala 0–1.

| Artefacto / runtime | Box AP | Box AP75 | Mask AP | Mask AP75 |
|---|---:|---:|---:|---:|
| Referencia FP32 refinada original | 0,47091 | 0,50168 | 0,43556 | 0,46803 |
| Este INT8 ONNX / Linux QNN EP | 0,33573 | 0,35309 | 0,29477 | 0,30182 |

El umbral de calidad de pérdida absoluta ≤0,01 fijado por el autor no se cumple. La ejecución nativa y la paridad de cinco salidas se probaron en una única imagen de entrenamiento; la calidad etiquetada en nativo y las latencias p50/p95 emparejadas no se han medido. El holdout de 450 imágenes permanece sin tocar. No hay más resultados de benchmarks publicados en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El paquete ocupa 0,0 GB en el repositorio y el modelo está cuantizado a INT8, pero no se publica el tamaño exacto de pesos ni el consumo de memoria en ejecución.
- GPU recomendadas: no aplica para el camino QNN; el artefacto ONNX está probado en ONNX Runtime CPU y en ONNX Runtime QNN EP 1.24.4 sobre Linux.
- Dispositivo de borde objetivo: QCS8550 con HTP v73, Linux aarch64 y QAIRT 2.47.0 exclusivamente; el contexto compilado es específico de ese target.
- Cabe en GPU de consumo: no disponible; no se documenta ejecución en GPU de escritorio.
- Opciones de despliegue: ONNX Runtime (CPU y QNN EP), `qnn-net-run` para ejecución nativa en dispositivo, y scripts de ejemplo incluidos (`examples/infer.py`, `examples/run_native.sh`). TFLite no está incluido.
- Latencia y throughput: no disponibles; las latencias p50/p95 emparejadas están sin medir según la model card.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la información disponible. Como referencia interna del propio artefacto, la única comparación documentada es frente a la referencia FP32 refinada del mismo Sparrow (ver tabla de benchmarks). No hay datos de parámetros, contexto ni licencia de alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- Pérdida de precisión significativa: Box AP baja de 0,47091 a 0,33573 y Mask AP de 0,43556 a 0,29477; el umbral de calidad ≤0,01 de pérdida absoluta no se cumple.
- Estado experimental: el propio autor lo etiqueta como vista previa experimental con precisión por debajo de la referencia flotante.
- Validación insuficiente: las métricas provienen de un subconjunto diagnóstico de 50 imágenes de COCO val2017, el mismo usado para seleccionar el checkpoint upstream; no son validación sobre fuentes no vistas. El holdout de 450 imágenes no se ha evaluado.
- Ejecución nativa poco verificada: la paridad de salidas y la ejecución nativa se probaron en una sola imagen de entrenamiento; no hay mediciones de latencia ni de calidad etiquetada en dispositivo.
- Dependencia de target: el contexto QNN solo funciona en QCS8550 con HTP v73, Linux aarch64 y QAIRT 2.47.0; no es portable a otros SoC ni versiones de runtime.
- Binarios no incluidos: los binarios del SDK/runtime de Qualcomm no se distribuyen con el repositorio y deben aportarse por separado.
- Sin soporte TFLite: la variante TFLite está en reparación y no se incluye.
- Licencia: Apache-2.0 permite uso comercial, pero el artefacto es un derivado no oficial de Sparrow v1.1.0 y modifica cuantización, ordenado/indexado, selección y reducción de stride; conviene revisar LICENSE y NOTICE antes de integrarlo.
- Sin datos de sesgo ni de robustez fuera de COCO; el dominio de etiquetas queda limitado a las clases COCO.

## Enlaces

- Hugging Face: https://huggingface.co/anan19990108/sparrow-int8-onnx-qnn
- Repositorio upstream Sparrow (commit referenciado): https://github.com/Solenvo/sparrow/tree/b7c2fbdc4733505218a3fa4b405a76e66a117bad
- Checkpoint upstream `sparrow.pt` (release v1.1.0): https://github.com/Solenvo/sparrow/releases/download/v1.1.0/sparrow.pt
- Modelo ONNX: https://huggingface.co/anan19990108/sparrow-int8-onnx-qnn/blob/main/onnx/model.onnx
- Contexto QNN: https://huggingface.co/anan19990108/sparrow-int8-onnx-qnn/blob/main/qnn/linux-aarch64-htpv73-qairt2.47/context_qnn.bin
- Configuración de E/S y decodificador: https://huggingface.co/anan19990108/sparrow-int8-onnx-qnn/blob/main/config.json
- Resultados de evaluación: https://huggingface.co/anan19990108/sparrow-int8-onnx-qnn/blob/main/evaluation/results.json
- Sumas de verificación: https://huggingface.co/anan19990108/sparrow-int8-onnx-qnn/blob/main/SHA256SUMS
- Licencia: https://huggingface.co/anan19990108/sparrow-int8-onnx-qnn/blob/main/LICENSE
- Aviso legal: https://huggingface.co/anan19990108/sparrow-int8-onnx-qnn/blob/main/NOTICE
