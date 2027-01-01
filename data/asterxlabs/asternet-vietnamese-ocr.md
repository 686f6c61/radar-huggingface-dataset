# asterxlabs/asternet-vietnamese-ocr

## Resumen
AsterNet Vietnamese OCR es un modelo de reconocimiento óptico de caracteres (OCR) especializado en texto vietnamita, desarrollado por AsterXLabs. Se trata de un modelo de visión por computador para conversión de imagen a texto (image-to-text), diseñado para reconocer líneas de texto ya recortadas con altura fija de 64 píxeles y anchura variable. Su arquitectura es no autorregresiva y combina un backbone convolutional SE-ResNet con LSTM bidireccional, atención multi-cabeza y una cabeza de decodificación CTC.

La relevancia del modelo radica en su orientación a dispositivos de borde (edge AI) y su bajo coste computacional: el checkpoint ocupa aproximadamente 40,78 MB con 10,65 millones de parámetros en la versión V1, lo que permite inferencia en CPU con latencias del orden de 60 ms. El modelo se distribuye en formato ONNX para inferencia y PyTorch para fine-tuning, con licencia MIT.

La versión pública actual es AsterNet V2, nombre de publicación del checkpoint V7 seleccionado en la época 10, que acepta cultivos de líneas de texto de altura 64 y anchura dinámica. Los usuarios deben tener en cuenta que el modelo no incluye un detector de líneas: en la demo se utiliza un detector separado para documentos completos.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Backbone CNN (SE-ResNet, MobileNetV3 invertido) + BiLSTM de 2 capas + atención multi-cabeza de 4 cabezas + cabeza CTC no autorregresiva |
| Parametros totales | 10.649.106 (V1); no disponible para V2 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada: tira de imagen de 32×W×3 en V1; altura 64 y anchura dinámica en V2) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Vietnamita (vi), inglés (en) |
| Licencia | MIT (advertencia: la licencia MIT del badge no documenta los términos de los datos de entrenamiento de V2) |
| Formato de pesos | ONNX (inferencia), PyTorch .pth (fine-tuning) |

## Arquitectura y entrenamiento
AsterNet sigue un flujo no autorregresivo de extremo a extremo. La entrada pasa por un stem de alta frecuencia espacial (HP-Stem) con filtro Laplaciano para preservar los diacríticos vietnamitas de 1-2 píxeles (ă, â, ơ, ư). A continuación, el backbone de residuos invertidos con Squeeze-and-Excitation (2.525.249 parámetros) extrae características espaciales y suprime ruido de fondo; un módulo map-to-sequence convierte el mapa de características en cortes temporales 1D. Encima se apilan un LSTM bidireccional de 2 capas y dimensión 256 (3.153.920 parámetros) y una atención multi-cabeza de 4 cabezas (4.206.592 parámetros), que alimentan una cabeza CTC de 227 clases (116.451 parámetros). Existen además cabezas auxiliares de tono y diacrítico (646.894 parámetros) usadas en el entrenamiento multitarea. El repositorio incluye también un rehecho neuro-simbólico con fonología y n-gramas.

En la versión V1 el entrenamiento usó como referencia los datos de Appen Vietnamese Documents (CC BY-SA 4.0) y otros conjuntos de terceros con términos variables. El modelo V2 corresponde al checkpoint V7 seleccionado en la época 10. No se dispone de datos sobre el número total de tokens, la composición exacta del dataset ni sobre el uso de RLHF o DPO. Los resultados de evaluación de V2 se midieron sobre un split retenido de V7: coincidencias exactas de línea de 761/1.975 en recibos, 191/353 en recortes Appen y 139/530 en líneas manuscritas reales.

## Capacidades
- Reconocimiento de texto vietnamita en líneas recortadas, preservando diacríticos y tonos.
- Reconocimiento de inglés en la misma tarea OCR.
- Procesamiento de texto con normalización Unicode NFC.
- Decodificación CTC no autorregresiva (una sola pasada, sin generación token a token).
- Cabezas auxiliares de tono y diacrítico entrenadas de forma multitarea.
- Rehecho lingüístico neuro-simbólico (fonología y n-gramas) para corregir la salida.
- Módulo de polaridad automática por contraste para manejar texto invertido (blanco sobre oscuro).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües adicionales: no disponibles más allá de vi y en.

## Casos de uso
- Digitalización de recibos y facturas: el modelo reconoce líneas recortadas de texto impreso; en la evaluación V2 obtuvo 761 coincidencias exactas sobre 1.975 recibos retenidos. Es adecuado para pipelines de contabilidad que segmentan cada línea y llaman al modelo.
- Reconocimiento de documentos administrativos vietnamitas (CCCD, pasaportes, licencias): los diacríticos vietnamitas son críticos para la identidad de nombres y direcciones, y el stem de alta frecuencia está diseñado específicamente para preservarlos.
- Lector de matrículas y carteles en capturas móviles: el módulo de polaridad automática y la inferencia rápida en CPU permiten su uso en aplicaciones móviles o de borde.
- OCR integrado en dispositivos de borde: con 10,65M parámetros y 40,78 MB de checkpoint, cabe en GPUs de consumo y puede ejecutarse en CPU con latencias del orden de 60 ms, lo que lo hace viable sin GPU dedicada.
- Digitalización de líneas manuscritas: la evaluación V2 reporta 139 coincidencias exactas sobre 530 líneas manuscritas reales, adecuado para formularios y notas con segmentación previa.
- Procesamiento de documentos en servidor con ONNX Runtime: el formato ONNX permite desplegar servicios de OCR sin dependencias de PyTorch y con menor huella de memoria.
- Fine-tuning sobre corpus propios: el checkpoint .pth permite adaptar el reconocimiento a tipografías o dominios concretos (por ejemplo, tickets de un comercio específico) partiendo de un modelo pequeño y rápido.

## Benchmarks y rendimiento
| Metrica | Valor | Conjunto |
|---|---|---|
| Exact line matches | 761/1.975 | Recibos (split retenido V7) |
| Exact line matches | 191/353 | Recortes Appen |
| Exact line matches | 139/530 | Líneas manuscritas reales |
| Exact Match (V1) | 86,0 % | Benchmark histórico distinto al de V2 |
| CER (V1) | 3,45 % | Benchmark histórico distinto al de V2 |
| Latencia CPU (V1) | 60,2 ms | Inferencia |

Los resultados de V1 proceden de un benchmark distinto al de V2 y no son directamente comparables. No se han publicado resultados de MMLU, HumanEval ni GSM8K por tratarse de un modelo de OCR.

## Requisitos de hardware
- VRAM estimada: inferior a 1 GB para inferencia en las cuantizaciones por defecto (checkpoint de 40,78 MB en V1); no disponible para V2.
- GPU recomendadas: dado su tamaño (10,65M parámetros), se ejecuta en cualquier GPU de consumo, incluidas RTX 3060, RTX 4090 o GPUs integradas; también es viable en A100/H100 para despliegue a gran volumen.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer y también en CPU.
- Opciones de despliegue: ONNX Runtime (formato principal de inferencia), PyTorch, integración en pipelines de segmentación con un detector de líneas separado; vLLM, llama.cpp, Ollama y TGI no aplican por no ser un modelo de lenguaje autorregresivo (no disponible en esos formatos).
- Latencia y throughput: alrededor de 60 ms por línea en CPU según la ficha de V1; el throughput por lotes no está disponible.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| AsterNet V2 | no disponible (V1: 10,65M) | Entrada de línea, altura 64, anchura dinámica | ONNX, PyTorch | MIT | Especializado en vietnamita, no autorregresivo, orientado a borde |
| VietOCR | ~145 MB de checkpoint (según ficha del autor) | Entrada de línea | PyTorch (no disponible) | no disponible en la información | Referencia de la que AsterNet se declara un 70 % más pequeño |
| Modelos OCR generales de Hugging Face | no disponible | no disponible | no disponible | variable | No hay datos comparativos en la información proporcionada |

## Limitaciones y advertencias
- El modelo solo acepta líneas de texto recortadas; no detecta líneas por sí mismo y requiere un detector previo.
- La cobertura de idiomas se limita a vietnamita e inglés.
- Los términos de los datos de entrenamiento de V2 no están documentados por la licencia MIT; la ficha advierte explícitamente de este riesgo para uso comercial.
- Los resultados de V2 y V1 usan benchmarks distintos y no son comparables entre sí.
- Riesgo de alucinación inherente a OCR en entradas de baja calidad o tipografías no vistas; las métricas de coincidencia exacta muestran que 1.214 de 1.975 recibos no coincidieron exactamente en V2.
- No hay información sobre sesgos, cuantizaciones disponibles ni throughput por lotes.
- El rendimiento en texto invertido depende del módulo de polaridad automática, que no está documentado con resultados independientes.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/asterxlabs/asternet-vietnamese-ocr
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/asterxlabs/asternet-vietnamese-ocr
- ONNX de inferencia: asternet_v2.onnx (en el repositorio)
- PyTorch para fine-tuning: asternet_v2.pth (en el repositorio)
- Configuración y SHA-256: config_v2.json (en el repositorio)
- Benchmarks retenidos: metrics_v2.json (en el repositorio)
- Página oficial del producto: https://asterxlabs.com/products/4-asternet-mo-hinh-ai-nhan-dang-van-ban-tieng-viet
- Web de AsterXLabs: https://asterxlabs.com
