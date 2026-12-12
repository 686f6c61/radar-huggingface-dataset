# Kus669/ViSceT5

## Resumen

ViSceT5 es un modelo multimodal encoder-decoder especializado en respuesta visual a preguntas sobre texto en escena (scene-text VQA) en vietnamita. Lo desarrolla el autor independiente Kus669 y se construye sobre el encoder de texto `VietAI/vit5-base` y un encoder visual congelado `openai/clip-vit-base-patch16`. El modelo aborda un problema concreto: las preguntas sobre texto presente en imagenes (carteles, portadas de libros, senaletica) en vietnamita, un idioma con densidad alta de diacriticos que se degradan con facilidad ante baja resolucion, desenfoque o ruido de OCR.

La propuesta tecnica combina cuatro componentes: un encoder visual sensible a la pregunta (QA-ViT), un encoder de constituyentes con alineamiento OCR a nivel de subpalabra en cuatro flujos, una vista dual de OCR para entrenamiento robusto y un entrenamiento contrastivo adversarial centrado en OCR. Todo ello mantiene una inferencia multimodal de una sola pasada, sin coste adicional en tiempo de prueba.

El modelo tiene aproximadamente 345 millones de parametros totales (unos 259 millones entrenables y unos 344 millones en inferencia) y se distribuye con licencia Apache-2.0. Es relevante para quienes trabajan en VQA en idiomas de bajos recursos y en pipelines de OCR combinados con comprension del lenguaje, ya que ofrece checkpoints afinados para tres benchmarks vietnamitas bajo un protocolo unificado de cinco metricas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder multimodal (ViT5 + CLIP ViT-B/16 congelado, con QA-ViT, CAE y alineamiento OCR) |
| Parametros totales | ~345 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | vietnamita (vi) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ViSceT5 es un framework multimodal encoder-decoder compacto. El encoder de texto parte de `VietAI/vit5-base` y el encoder visual es un `openai/clip-vit-base-patch16` congelado. Sobre esa base se anaden cuatro piezas integradas. La primera, QA-ViT, inyecta representaciones contextualizadas de la pregunta ViT5 en las capas superiores del backbone CLIP mediante una residual de atencion conjunta con puerta inicializada a cero, junto con supervisicion de grounding de la region de respuesta por multiple-instance. La segunda, el encoder de constituyentes (CAE), alinea cuatro flujos OCR de SwinTextSpotter a nivel de subpalabra ViT5: embeddings de texto por subpalabra, embeddings de diacriticos a nivel de caracter, embeddings de layout de cajas 2D y features visuales de deteccion/reconocimiento, con sesgo geometrico relativo de cajas y enlaces monotonos entre constituyentes.

El entrenamiento incorpora una vista dual de OCR (DOV): dos flujos con pesos compartidos, uno con la secuencia OCR cruda y otro con una vista reconstruida en diacriticos o perturbada estocasticamente (p = 0,35). Sobre ambos se aplica un entrenamiento contrastivo adversarial centrado en OCR (OCR ACT) con perturbaciones de gradiente con signo (epsilon = 0,05) y aprendizaje contrastivo supervisado multipositivo (tau = 0,1), alineando las cuatro lecturas limpias y perturbadas. La rama aumentada se descarta en inferencia, de modo que la latencia no se incrementa. El modelo se entrena sin etapa adicional de preentrenamiento y se evalua con decodificacion beam search de 4 haces en una sola pasada.

## Capacidades

- Respuesta visual a preguntas (VQA) sobre texto en escena en vietnamita: lectura de carteles, senaletica, portadas de libros y tipografia densa.
- Comprension de OCR ruidoso: reconstruccion de diacriticos y robustez ante corrupcion ortografica gracias a DOV y OCR ACT.
- Grounding de regiones de respuesta: atencion a zonas de la imagen relevantes para la pregunta mediante QA-ViT.
- Alineamiento multimodal texto-imagen a nivel de subpalabra, caracter y layout 2D.
- Generacion de respuestas cortas y abiertas en vietnamita (encoder-decoder T5).
- Inferencia multimodal de una sola pasada, sin rama aumentada en test.
- No se documentan capacidades de tool calling, agentes, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Digitalizacion de senaletica urbana: dado un cartel fotografado en la calle, el modelo responde preguntas sobre su contenido textual en vietnamita, aprovechando la robustez ante desenfoque y baja resolucion del encoder visual sensible a la pregunta.
- Accesibilidad para personas con discapacidad visual: lectura y respuesta a preguntas sobre texto en imagenes capturadas con movil, con el modelo como backend de un asistente que interpreta carteles y etiquetas.
- Catalogacion de portadas de libros: extraccion de informacion textual de cubiertas densas en tipografia, apoyandose en el checkpoint `viocrvqa/` afinado para ese dominio.
- Verificacion documental y de producto: responder preguntas sobre etiquetas, tickets o embalajes en vietnamita para tareas de control de calidad o extraccion de datos.
- Investigacion en VQA de bajos recursos: el modelo sirve como linea base reproducible bajo el protocolo ViST-Bench de cinco metricas para comparar metodos de robustez OCR.
- Integracion en pipelines de OCR mas razonamiento: combinacion de un motor OCR externo con ViSceT5 para responder preguntas que requieren interpretar el texto detectado, no solo transcribirlo.
- Turismo y orientacion: responder preguntas sobre carteles y avisos en vietnamita a partir de una foto, con latencia contenida al no ejecutar la rama aumentada en inferencia.

## Benchmarks y rendimiento

Resultados declarados por el autor bajo el protocolo ViST-Bench, con decodificacion beam search de 4 haces. No verificados de forma independiente.

| Dataset | Checkpoint | EM (%) | F1 (%) | BLEU | CIDEr | BERTScore (%) |
|---|---|---:|---:|---:|---:|---:|
| ViTextVQA | `vitextvqa/` | 36,01 | 58,93 | 0,5165 | 3,3181 | 87,25 |
| ViOCRVQA | `viocrvqa/` | 61,68 | 79,50 | 0,7716 | 6,1498 | 93,31 |
| OpenViVQA | `openvivqa/` | 13,77 | 58,74 | 0,4824 | 3,7366 | 85,94 |

## Requisitos de hardware

- VRAM estimada para inferencia: con ~344 M parametros en inferencia, en FP16 se situa en torno a 1 GB de pesos; el consumo real depende del procesamiento de imagen y del tamaño de lote. No disponible una cifra oficial.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para lotes pequenos; A100 o H100 solo necesarias para alto throughput o lotes grandes.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares con VRAM suficiente.
- Opciones de despliegue: `transformers` (libreria declarada); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor indica que la rama aumentada se descarta en inferencia para no incrementar la latencia.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. Como referencias de categoria pueden citarse arquitecturas base, pero sin cifras comparables verificadas:

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| ViSceT5 | ~345 M | no disponible | Apache-2.0 | VQA de texto en escena en vietnamita |
| VietAI/vit5-base | no disponible | no disponible | no disponible | Modelo base de texto en vietnamita |
| openai/clip-vit-base-patch16 | no disponible | no disponible | no disponible | Encoder visual congelado usado por ViSceT5 |

## Limitaciones y advertencias

- Solo soporta vietnamita; no hay capacidades multilingues documentadas.
- Los benchmarks son declarados por el autor y no estan verificados de forma independiente (`verified: false`).
- Riesgo de alucinacion en respuestas abiertas, especialmente en OpenViVQA, donde el EM es bajo (13,77 %).
- Dependencia de un motor OCR externo (SwinTextSpotter) para los flujos de texto; errores de deteccion o reconocimiento afectan al rendimiento.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar las licencias de los modelos base (`VietAI/vit5-base` y `openai/clip-vit-base-patch16`) antes de desplegar en produccion.
- Modelo con pocas descargas y sin likes en el momento de la consulta; madurez y soporte comunitario limitados.
- No se documentan longitudes de contexto, cuantizaciones soportadas ni opciones de despliegue optimizadas.

## Enlaces

- Hugging Face: https://huggingface.co/Kus669/ViSceT5
- Repositorio de codigo: https://github.com/Kussssssss/ViSceT5
- Coleccion oficial: https://huggingface.co/collections/Kus669/viscet5-6afdce6f9b5b7cae69d454a9
- Checkpoints de ablacion y experimentos: https://huggingface.co/collections/Kus669/viscet5-ablations-and-experiments-6afdce70ce9b6c3cabb7e53c
- Modelo base de texto: https://huggingface.co/VietAI/vit5-base
- Encoder visual base: https://huggingface.co/openai/clip-vit-base-patch16
