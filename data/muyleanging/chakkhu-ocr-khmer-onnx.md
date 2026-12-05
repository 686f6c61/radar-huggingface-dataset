# muyleanging/Chakkhu-OCR-Khmer-ONNX

## Resumen

Chakkhu-OCR-Khmer-ONNX es la exportación a formato ONNX del modelo Chakkhu-OCR-Khmer, un sistema de reconocimiento óptico de caracteres (OCR) especializado en líneas de texto en jemer (khmer) e inglés. Lo desarrolla Ing Muyleang y está pensado para ejecutarse exclusivamente con ONNX Runtime, sin dependencia de PyTorch, lo que permite desplegarlo en CPU, aplicaciones de escritorio, dispositivos móviles y navegador mediante onnxruntime-web.

El modelo resuelve la transcripción de una imagen de línea de texto a una secuencia de caracteres, con un vocabulario de 3.402 tokens que cubre clústeres jemer, caracteres latinos, dígitos y puntuación. Internamente combina un encoder CNN + Transformer de 6 capas con una cabeza CTC y un decoder de 3 capas basado en clústeres, sumando 18,6 millones de parámetros. Es relevante porque ofrece una alternativa ligera (26 MB en int8 para el encoder, 13 MB para el decoder) que replica prácticamente el rendimiento del modelo PyTorch original en un entorno de inferencia mínimo.

La versión ONNX mantiene ejes dinámicos en batch, anchura de línea (16 a 4.096 px con altura fija de 64 px) y longitud de texto, lo que la hace adecuada para pipelines de digitalización de documentos jemer donde el coste computacional y la portabilidad son factores críticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN + Transformer encoder (6 capas) + cabeza CTC + decoder de clústeres (3 capas) |
| Parametros totales | 18,6 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (OCR de línea; anchura de imagen 16–4.096 px, altura 64 px, longitud de texto dinámica) |
| Tipos de cuantizacion | int8 (pesos dinámicos de 8 bits en productos matriciales; CNN pequeña en fp32) y fp32 |
| Idiomas soportados | jemer (km), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 18); encoder.int8.onnx, decoder.int8.onnx, encoder.onnx, decoder.onnx |
| Vocabulario | 3.402 tokens (clústeres jemer, latino, dígitos, puntuación) |
| Tamano del repositorio | 0,6 GB |

## Arquitectura y entrenamiento

El modelo reutiliza exactamente los mismos pesos que Chakkhu-OCR-Khmer. La arquitectura consta de un encoder convolucional seguido de un Transformer de 6 capas que produce una secuencia de memoria de dimensión 320, una cabeza CTC que emite log-probabilidades por columna y un decoder autorregresivo de 3 capas que genera un clúster jemer por paso. La decodificación puede hacerse en modo CTC codicioso (beam=0) o mediante búsqueda por haz (beam=4) combinada con un borrador CTC, puntuando cada hipótesis como 0,5·log P_CTC + 0,5·log P_decoder.

La exportación se realizó con torch.onnx en opset 18. La cuantización int8 aplica pesos dinámicos de 8 bits a todos los productos matriciales, dejando la CNN pequeña en fp32. Los datos de entrenamiento provienen del dataset Chakkhu-OCR-Khmer-Data; la model card no detalla el número de tokens ni la composición exacta del corpus en esta ficha, remitiendo a la model card del modelo base. No se menciona RLHF ni DPO; el entrenamiento es supervisado con CTC y decoder.

## Capacidades

- Reconocimiento de líneas de texto en jemer e inglés a partir de imágenes en escala de grises.
- Salida con puntuación de confianza por línea (parámetro `confidence=True`).
- Decodificación CTC rápida (beam=0) para aplicaciones de baja latencia.
- Decodificación con búsqueda por haz (beam=4) más borrador CTC para máxima calidad.
- Ejes dinámicos: procesa lotes de tamaño variable y anchuras de línea de 16 a 4.096 px.
- Ejecución sin PyTorch, solo con ONNX Runtime y numpy.
- Compatible con onnxruntime-web para despliegue en navegador.
- Normalización de texto jemer incluida mediante `khnormal.py`.
- No soporta tool calling, agentes, visión general ni audio; es un modelo específico de OCR de línea.

## Casos de uso

- Digitalización de documentos administrativos jemer: el modelo transcribe líneas de formularios y registros escaneados, integrándose en pipelines de OCR con un detector de líneas previo (el demo oficial incluye uno).
- Lectura de carteles y señalética en la vía pública: su tolerancia a líneas "de calle" (el conjunto de evaluación incluye líneas más difíciles que la media de KHOB) lo hace útil para aplicaciones de traducción o accesibilidad en movilidad.
- Aplicaciones móviles offline: al pesar 26 MB + 13 MB en int8 y ejecutarse solo con ONNX Runtime, cabe en apps Android/iOS sin backend y sin conexión.
- Procesamiento en navegador: mediante onnxruntime-web se puede ofrecer OCR de jemer en una web sin enviar imágenes a un servidor, útil por privacidad.
- Extracción de texto en archivos históricos o prensa: con contexto de línea amplio (hasta 4.096 px de anchura) procesa líneas largas y densas.
- Automatización de entrada de datos en entornos con CPU: el modo CTC (beam=0) a ~23 ms por línea permite procesar grandes volúmenes en servidores sin GPU.
- Preprocesado para motores de búsqueda o indexación: transcripción masiva de corpus jemer para alimentar índices full-text.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 300 líneas de KHOB (50 por tarea, no vistas en entrenamiento), en CPU de portátil, con beam 4 + comprobación CTC (versión full6, 2026-11-19):

| Lector | CER ↓ | Mismo texto que PyTorch | ms / línea |
|---|---|---|---|
| PyTorch (Chakkhu-OCR-Khmer, full6, solo lector) | 4,25% | 100% | 185 |
| ONNX fp32 | 4,25% | 100% | ~200 |
| ONNX int8 | 4,18% | 97,3% | ~200 |
| ONNX int8, solo CTC (beam=0) | 4,40% | 79% | ~23 |

Sobre las 4.018 líneas completas, el lector PyTorch comete 3,89% de errores; la versión ONNX anterior igualaba a PyTorch en las 4.018 líneas (fp32 3,90%, int8 3,91%). El comprobador de palabras jemer (3,60% con PyTorch) reside en el modelo base y requiere por ahora el lector PyTorch.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo está diseñado para CPU. En GPU la huella es mínima (menos de 1 GB en fp32).
- GPU recomendadas: cualquiera con soporte ONNX Runtime (no es requisito); no se especifican modelos concretos.
- Cabe en cualquier CPU consumer y en GPU consumer (RTX 4090, etc.) sin problema por tamaño.
- Despliegue: ONNX Runtime (Python), onnxruntime-web (navegador), integrable en apps móviles; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia: ~200 ms por línea con beam 4 + CTC en CPU de portátil; ~23 ms por línea en modo CTC (beam=0).
- Throughput: no se publica una cifra agregada; se puede estimar a partir de la latencia por línea.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Chakkhu-OCR-Khmer-ONNX | 18,6 M | km, en | ONNX (int8/fp32) | Apache-2.0 | Solo ONNX Runtime, CPU, navegador |
| Chakkhu-OCR-Khmer (base) | 18,6 M | km, en | PyTorch | Apache-2.0 | Incluye comprobador de palabras jemer |
| Tesseract (jemer) | no disponible | multilingüe | motor propio | Apache-2.0 | OCR generalista; no comparable en precisión específica sin datos |
| Otros OCR especializados en jemer | no disponible | km | variable | variable | No se dispone de datos comparativos en la información proporcionada |

No se han publicado comparativas directas con otros modelos de OCR jemer en la información disponible.

## Limitaciones y advertencias

- Solo procesa líneas de texto; para páginas completas requiere un detector de líneas previo (el demo oficial incluye uno).
- Idiomas limitados a jemer e inglés; no cubre otras escrituras.
- El comprobador de palabras jemer no está incluido en esta versión ONNX y necesita el lector PyTorch.
- La cuantización int8 altera algunas líneas (97,3% de coincidencia con PyTorch), aunque el CER global no empeora.
- Riesgo de alucinación en líneas de baja calidad o con ruido; se recomienda usar la puntuación de confianza.
- No se documentan sesgos específicos; al ser un OCR, los sesgos provienen de la distribución del corpus de entrenamiento (no detallada aquí).
- Licencia Apache-2.0 permite uso comercial, pero se solicita atribución "Chakkhu by Ing Muyleang".
- No apto para tool calling, agentes ni tareas generativas generales.

## Enlaces

- Hugging Face: https://huggingface.co/muyleanging/Chakkhu-OCR-Khmer-ONNX
- Modelo base: https://huggingface.co/muyleanging/Chakkhu-OCR-Khmer
- Dataset de entrenamiento: https://huggingface.co/datasets/muyleanging/Chakkhu-OCR-Khmer-Data
- Demo (con detector de líneas y API gratuita): https://huggingface.co/spaces/muyleanging/Chakkhu-OCR-Demo
