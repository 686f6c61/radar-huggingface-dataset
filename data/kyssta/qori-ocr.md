# kyssta/Qori-OCR

## Resumen

Qori-OCR es un reconocedor de texto de escena (scene-text line recogniser) compacto y orientado a líneas completas, desarrollado por el autor kyssta bajo el sello Hadal. Se trata de un checkpoint de investigación publicado en formato ONNX con 4.492.032 parámetros, diseñado para transcribir recortes de una sola línea de texto en inglés mediante decodificación CTC greedy, sin léxico ni modelo de lenguaje auxiliar.

El modelo emplea una arquitectura MetaFormer con mezcladores de tokens reparameterizados (depthwise), cuello BiGRU y cabeza CTC de 96 clases que cubren el ASCII imprimible de 0x20 a 0x7E preservando mayúsculas y minúsculas, más el token blank en el índice 0. La entrada es una imagen única de 3×48×W píxeles, con 8 píxeles por paso CTC, lo que limita la salida a unas 40 posiciones (aproximadamente 40 caracteres por línea cuando W=320).

Su relevancia actual es doble: por un lado, ofrece un reconocedor ONNX sin dependencias pesadas y con tres variantes de cuantización (fp32, int8 dinámica y QDQ int8 estática) que caben en 18,02, 11,66 y 5,82 MB respectivamente; por otro, el autor publica deliberadamente un resultado negativo: en su benchmark propio de 5.722 recortes queda 3,0 puntos por detrás de PP-OCRv6 tiny, un modelo cuatro veces más pequeño. Es, por tanto, una pieza útil como socio de destilación o ensemble y como referencia documentada de modos de fallo, no como sustituto de producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MetaFormer con mezcladores de tokens depthwise reparameterizados, cuello BiGRU y cabeza CTC |
| Parámetros totales | 4.492.032 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada 3×48×W con W hasta 320 px, equivalente a 40 pasos CTC (~40 caracteres por línea) |
| Tipos de cuantización | fp32, int8 dinámica (solo pesos), int8 estática QDQ con calibración por percentiles |
| Idiomas soportados | inglés (en) |
| Licencia | research-use |
| Formato de pesos | ONNX (fp32, dynint8, qdqint8) |
| Tamaño de los grafos | 18,02 MB (fp32), 11,66 MB (dynint8), 5,82 MB (qdqint8) |
| Clases de salida | 96: blank CTC en índice 0 + ASCII imprimible 0x20-0x7E (index = ord(ch) - 31) |
| Runtime | onnxruntime |
| Tamaño del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

La red es un reconocedor de líneas puramente convolucional y recurrente: un backbone MetaFormer con mezcladores de tokens depthwise que se pliegan (reparameterización) en el grafo fp32 final, seguido de un cuello BiGRU que modela la secuencia horizontal y una cabeza lineal CTC de 96 clases. La imagen se normaliza con media 0,5 y desviación 0,5, se redimensiona a altura 48 y anchura variable (mínimo 16, máximo 320 px), y produce log-probabilidades por paso temporal que se decodifican con argmax greedy, sin beam search ni corrección léxica.

El entrenamiento usó 8.137.431 recortes únicos (6,93 M de MJSynth, 1,20 M de SynthText y 6.106 recortes reales), durante 140.000 pasos con batch 128, lo que suma 17,92 M de muestras vistas. Optimizador AdamW con tasa 1,1e-3 y schedule coseno, EMA 0,999 y aumentación de escena (perspectiva 0,10, desenfoque, compresión JPEG entre 60 y 95). El cómputo se repartió entre una Tesla T4 y una A100-40GB, con un coste aproximado de 10,7 dólares. La CER de validación sobre 615 recortes reales retenidos fue 0,2179.

## Capacidades

- Reconocimiento de texto de escena en inglés sobre recortes de una sola línea, preservando el rango ASCII imprimible completo (símbolos, dígitos y letras).
- Salida de caracteres con distinción de mayúsculas en el charset, aunque la precisión de caja es limitada (ver limitaciones).
- Inferencia ONNX pura con onnxruntime, sin dependencias de frameworks de deep learning.
- Tres niveles de cuantización para ajustar tamaño y precisión, incluida int8 dinámica descrita como sin pérdida dentro del ruido.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión general, audio ni modo thinking: es exclusivamente un reconocedor OCR de líneas.
- No incluye léxico, beam search, modelo de lenguaje ni rectificación de perspectiva; la salida es CTC argmax crudo.

## Casos de uso

- Digitalización de etiquetas y rótulos en imágenes controladas: al aceptar recortes de línea ya segmentados, encaja en pipelines donde un detector previo aísla la caja de texto y Qori-OCR transcribe cada línea con un grafo de 11,66 MB en CPU.
- Socio de destilación o ensemble: el autor lo propone explícitamente como compañero de destilación o de ensemble junto a reconocedores más fuertes como PP-OCRv6 tiny, aprovechando que sus modos de fallo están documentados en el informe V3.
- Procesamiento embebido o de borde: la variante QDQ int8 de 5,82 MB permite ejecutar OCR en dispositivos con memoria muy limitada usando onnxruntime con CPUExecutionProvider.
- Verificación de OCR en investigación: útil como baseline reproducible en experimentos académicos, ya que el protocolo de 5.722 recortes, los tests de McNemar y el análisis de errores están publicados.
- Extracción de texto en documentos escaneados con tipografía limpia: aunque está entrenado para escena, el rendimiento en IIIT-5K (84,67 % de precisión por palabra) sugiere utilidad en texto impreso bien recortado.
- Preprocesado de datasets de OCR: para etiquetar o filtrar grandes volúmenes de recortes con un modelo ligero antes de una revisión humana o de un modelo mayor.
- Prototipado rápido de aplicaciones OCR: el snippet de uso con onnxruntime y PIL permite integrar el modelo en un script de pocas líneas sin instalar PyTorch ni PaddlePaddle.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre un benchmark propio de 5.722 recortes no rectificados, con un único protocolo:

| Métrica | Qori-OCR v3 | PP-OCRv6 tiny | Diferencia |
|---|---|---|---|
| Precisión por palabra (global) | 75,18 % | 78,19 % | −3,0 pts |
| IIIT-5K | 84,67 % | 88,47 % (implícito) | −3,8 pts |
| SVT | 82,53 % | 81,14 % | +1,4 pts |
| ICDAR-2015 | 59,18 % | 62,38 % (implícito) | −3,2 pts |
| CER insensible a mayúsculas | 10,59 % | no disponible | — |
| Exact match sensible a mayúsculas | 45,72 % | no disponible | — |
| CER en ICDAR-2015 | 19,87 % | no disponible | — |
| CER en IIIT-5K | 4,94 % | no disponible | — |

La versión anterior (v2, podada a 3,13 M de parámetros y 4,05 MB) obtiene IIIT-5K 79,70, SVT 77,28 e IC15 53,30, con un 69,87 % global. El modelo PP-OCRv6 tiny tiene 1,11 M de parámetros, pesa 4,46 MB y tarda 5,1 ms por recorte según la comparación del autor.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; los grafos son de 18,02 MB (fp32), 11,66 MB (dynint8) y 5,82 MB (qdqint8), por lo que la inferencia en CPU es el escenario natural.
- GPU recomendadas: cualquiera con soporte de onnxruntime (CUDA o TensorRT); el autor no publica latencias por GPU.
- Cabe holgadamente en cualquier GPU de consumo e incluso en dispositivos de borde; no se necesita una RTX 4090 ni aceleradores de datacenter.
- Despliegue: onnxruntime con CPUExecutionProvider (recomendado en la model card), o proveedores CUDA/TensorRT de onnxruntime. No hay soporte nativo documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponible para este modelo; el autor solo cita 5,1 ms para PP-OCRv6 tiny en su comparación, no para Qori-OCR.

## Comparativa con modelos similares

| Modelo | Parámetros | Tamaño | Precisión global (protocolo del autor) | Licencia | Formato |
|---|---|---|---|---|---|
| Qori-OCR v3 | 4,49 M | 11,66 MB (dynint8) | 75,18 % | research-use | ONNX |
| Qori-OCR v2 | 3,13 M | 4,05 MB | 69,87 % | research-use | ONNX |
| PP-OCRv6 tiny | 1,11 M | 4,46 MB | 78,19 % | no disponible en la información | no disponible |

La comparación se limita a estas tres entradas porque la información proporcionada solo documenta esos modelos bajo el mismo protocolo. Cualquier otro reconocedor OCR comparable (por ejemplo, variantes de PaddleOCR o TrOCR) no cuenta con resultados medidos en este benchmark en la documentación disponible.

## Limitaciones y advertencias

- La caja de las letras es poco fiable: el charset preserva mayúsculas, pero el modelo emite Title Case ante referencias en mayúsculas, de modo que el exact match sensible a caja cae al 45,72 % frente al 75,18 % insensible. Conviene comparar en minúsculas.
- El texto de escena es su punto débil: CER insensible a mayúsculas del 19,87 % en ICDAR-2015 frente al 4,94 % en IIIT-5K.
- No incorpora rectificación de perspectiva, léxico, beam search ni modelo de lenguaje; la salida es CTC argmax puro y cualquier corrección debe añadirse fuera del modelo.
- Licencia research-use: restringe el uso comercial; es imprescindible revisar los términos antes de integrarlo en un producto.
- Entrenado con corpus de uso investigador (MJSynth, SynthText, ICDAR-2015, SVT, IIIT-5K) y el autor advierte que las etiquetas espejo no fueron auditadas manualmente, por lo que puede arrastrar sesgos y errores de anotación de esos datasets.
- Solo inglés y solo ASCII imprimible: no cubre acentos, cirílico, CJK ni otros alfabetos.
- Longitud máxima de línea de unos 40 caracteres con W=320; textos más largos requieren segmentación previa.
- El propio autor desaconseja su uso para OCR de producción de texto de escena incidental, dado que un modelo cuatro veces menor (PP-OCRv6 tiny) lo supera en precisión global.
- Riesgo de alucinación inherente a CTC sin léxico: puede producir cadenas plausibles pero incorrectas en recortes de baja calidad o con desenfoque.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kyssta/Qori-OCR
- Página del autor: https://hadal.run/models/qori-ocr
- Informe técnico V3 (V3_REPORT.pdf): incluido en el repositorio de Hugging Face del modelo
