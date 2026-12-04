# moonbox-dev/DeepSeek-OCR-2-TensorRT

## Resumen

DeepSeek-OCR-2 TensorRT es una compilación de motores TensorRT del modelo DeepSeek-OCR-2, publicada por moonbox-dev (Moonbox) para GPUs NVIDIA de la familia RTX. No se trata de un modelo nuevo entrenado desde cero, sino de una conversión del modelo base `deepseek-ai/DeepSeek-OCR-2` a motores TensorRT optimizados, con el objetivo de eliminar la dependencia de PyTorch en inferencia y reducir la latencia en hardware de consumo. El modelo resuelve el problema de ejecutar un sistema OCR y de parsing de documentos basado en vision-language de forma eficiente en tarjetas gráficas RTX 30, 40 y 50.

El modelo base es un sistema de visión-lenguaje con arquitectura MoE (mixture of experts) orientado a OCR y parsing de documentos, según las etiquetas del repositorio. La conversión incluye motores separados para el codificador visual tipo SAM (a resoluciones 768 y 1024), el módulo de embedding, un componente denominado flow, y el decodificador dividido en 12 motores independientes (`decoder_0` a `decoder_11`), lo que sugiere una partición del decodificador MoE en bloques ejecutables por separado.

La relevancia de esta ficha radica en que ofrece una vía de despliegue sin PyTorch para OCR de documentos en GPUs de consumo, con compatibilidad declarada tanto a nivel de hardware (Ampere y posteriores) como de versión de TensorRT (10.x desde 10.13). El repositorio ocupa 8,1 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language con decodificador MoE (segun etiquetas del repo); codificador visual tipo SAM; motores TensorRT separados por componente |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el modelo base es MoE; el numero de expertos activos no se detalla) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 (unica precision publicada en el repositorio) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Motores TensorRT (`.engine`) mas ficheros auxiliares JSON (`decoder_split.json`, `processor_config.json`, `tokenizer.json`, `special_tokens_map.json`, `tokenizer_config.json`) y scripts Python |

## Arquitectura y entrenamiento

El modelo base DeepSeek-OCR-2 emplea una arquitectura de visión-lenguaje con un decodificador de tipo mixture of experts. La model card de esta conversión no detalla el número de parámetros totales ni activos, la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo etapas de RLHF o DPO. Lo que sí se deduce de los ficheros publicados es la estructura de la pipeline: un codificador visual basado en SAM con dos resoluciones de entrada (768 y 1024 píxeles), un módulo de embedding, un componente "flow" y un decodificador fragmentado en 12 motores TensorRT independientes.

La innovación técnica principal de esta publicación no está en el entrenamiento, sino en el empaquetado para inferencia: los motores se construyen con compatibilidad de hardware (Ampere y posteriores, cubriendo RTX 30, 40 y 50) y compatibilidad de versión (cualquier TensorRT 10.x desde la 10.13 mediante el runtime ligero). Según la model card, esto supone una ligera pérdida de velocidad frente a un motor compilado para una GPU concreta, pero evita recompilar. El runner `trt_runner.py` usa exclusivamente TensorRT, Polygraphy y numpy, sin PyTorch. La model card señala además que el MoE es denso en la práctica: "the dense MoE reads all its experts every token", lo que explica que la latencia no se beneficie de un enrutamiento disperso de expertos.

## Capacidades

- OCR y parsing de documentos: extracción de texto a partir de imágenes de páginas, con salida de texto estructurado.
- Procesamiento de imagen a texto (pipeline `image-text-to-text`).
- Codificación visual a dos resoluciones (768 y 1024) mediante motores SAM dedicados.
- Inferencia sin PyTorch: ejecución completa con TensorRT, Polygraphy y numpy.
- Compatibilidad multiplataforma de hardware dentro de NVIDIA: motores válidos en RTX 30, 40 y 50 series y en GPUs Ampere o posteriores.
- Compatibilidad de versión con TensorRT 10.x desde 10.13.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión general más allá de OCR, audio ni modo de razonamiento explícito.

## Casos de uso

- Digitalización masiva de archivos en estación de trabajo: desplegar los motores fp16 en una RTX 4090 o 5090 para procesar lotes de páginas escaneadas, con una latencia medida de referencia de aproximadamente 2,17 s por página en la build fp16.
- Extracción de texto en pipelines sin PyTorch: entornos donde instalar PyTorch es problemático (imágenes de contenedor mínimas, restricciones de dependencias) pueden usar el runner basado en TensorRT, Polygraphy y numpy.
- Procesamiento de documentos con estructura visual: el codificador SAM a 768 y 1024 píxeles permite trabajar con páginas de distinta resolución, útil para facturas, formularios y documentos maquetados.
- Servicio de OCR en GPUs de consumo: al estar compilado para RTX 30/40/50, permite montar un servicio de parsing documental en hardware asequible frente a soluciones que requieren A100 o H100.
- Integración en aplicaciones de escritorio o edge con GPU NVIDIA: al no requerir PyTorch y ser compatible a nivel de versión de TensorRT, simplifica el empaquetado y la distribución del runtime.
- Evaluación comparativa de precisión OCR: la model card reporta CER 0,0 % en las 12 páginas de su benchmark y texto idéntico al de la build ONNX fp16, lo que permite usar esta conversión como referencia de fidelidad en pruebas de regresión.
- Validación de conversiones TensorRT: útil para equipos que quieran comparar el rendimiento de una build TensorRT frente a ONNX fp16 en la misma tarea de OCR.

## Benchmarks y rendimiento

La model card incluye un benchmark propio de la build fp16, comparado con una build ONNX fp16:

| Metrica | TensorRT fp16 | ONNX fp16 |
|---|---|---|
| CER (paginas evaluadas) | 0,0 % / 0,0 % | 0,0 % / 0,0 % |
| Paginas con texto identico | 12 / 12 | 12 / 12 (referencia) |
| Tiempo por pagina | 2,17 s | 2,11 s |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) para este modelo ni para el modelo base en esta ficha. La model card atribuye el tiempo por página al comportamiento denso del MoE, que lee todos sus expertos en cada token tanto en TensorRT como en ONNX.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repositorio completo ocupa 8,1 GB, pero los motores se cargan por componente; el decodificador se reparte en 12 motores de aproximadamente 375-584 MB cada uno, el codificador SAM en dos motores de unos 430-435 MB, el embedding en 375 MB y el flow en 792 MB. La suma de motores ronda los 7 GB en fp16.
- GPU recomendadas: cualquier GPU NVIDIA Ampere o posterior. La model card declara compatibilidad con RTX 30, 40 y 50 series; también debería funcionar en A100, H100 y otras Ampere+ por la compatibilidad de hardware declarada.
- GPU de consumo: sí, el objetivo declarado de la publicación son las RTX de consumo. La viabilidad concreta depende de la VRAM disponible frente a la suma de motores cargados.
- Opciones de despliegue: TensorRT 10.x (desde 10.13) con el runtime ligero, Polygraphy y numpy. Instalación indicada: `pip install "tensorrt-cu12>=10.13,<11" "tensorrt-lean-cu12>=10.13,<11" polygraphy numpy`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 2,17 s por página en la build fp16 según el benchmark del autor; no se reporta throughput agregado ni latencia con batching.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Despliegue |
|---|---|---|---|---|---|
| DeepSeek-OCR-2 TensorRT (esta ficha) | no disponible | no disponible | fp16 | Apache 2.0 | TensorRT 10.x, sin PyTorch |
| DeepSeek-OCR-2 (base) | no disponible | no disponible | no disponible | Apache 2.0 (segun repo base) | PyTorch / ecosistema HF |
| Build ONNX fp16 (referencia del autor) | no disponible | no disponible | fp16 | no disponible | ONNX Runtime |

No se dispone en la informacion proporcionada de datos suficientes para comparar con otros sistemas OCR de visión-lenguaje (por ejemplo, variantes de PaddleOCR o Donut) en parametros, contexto o rendimiento. Cualquier comparación de ese tipo requeriría datos que no están en la model card.

## Limitaciones y advertencias

- La información disponible no detalla sesgos conocidos del modelo base ni del proceso de conversión.
- Riesgo de alucinación: no evaluado en la model card; el benchmark solo mide CER y coincidencia de texto en 12 páginas, una muestra muy pequeña.
- El benchmark de fidelidad se limita a 12 páginas y a una única build fp16; no hay evidencia publicada sobre otros dominios documentales.
- Solo se publica precisión fp16; no hay versiones int8 ni otras cuantizaciones en el repositorio.
- La compatibilidad de hardware se limita a NVIDIA Ampere y posteriores; no funciona en GPUs anteriores ni en hardware no NVIDIA.
- Requiere TensorRT 10.x desde 10.13; versiones anteriores no son compatibles.
- Los motores son compatibles a nivel de hardware y versión, lo que implica una ligera pérdida de velocidad frente a motores compilados para una GPU concreta, según reconoce el autor.
- El MoE se comporta de forma densa (lee todos los expertos en cada token), por lo que no se obtienen las ventajas de eficiencia típicas del enrutamiento disperso.
- No se documentan idiomas soportados; la cobertura multilingüe del modelo base no está confirmada en esta ficha.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base `deepseek-ai/DeepSeek-OCR-2` antes de producción.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte de la comunidad no verificables.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/moonbox-dev/DeepSeek-OCR-2-TensorRT
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-OCR-2
- Referencia arXiv citada en las etiquetas: arxiv:2601.20552
- Referencia arXiv citada en las etiquetas: arxiv:2510.18234
- No se han encontrado en la informacion disponible enlaces a papers, blogs, repos de codigo o demos adicionales del autor de la conversion.
