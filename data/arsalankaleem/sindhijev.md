# ArsalanKaleem/sindhijev

## Resumen

Sindhi-Jev v2 es un modelo de detección de errores de OCR para sindhi, una lengua de bajo recursos escrita en alfabeto árabe. Lo desarrolla Arsalan Kaleem, de la Shaikh Ayaz University (Shikarpur, Pakistán), y resuelve un problema muy específico: los motores de OCR suelen acertar la forma de la letra pero fallar en los puntos diacríticos que distinguen letras como ب/ٻ/ڀ/پ o ن/ڻ. Muchos de esos errores producen palabras reales, por lo que un corrector ortográfico convencional no los detecta.

El modelo recibe conjuntamente la imagen del recorte de la palabra y el texto que ha producido el OCR, estima la probabilidad de que el texto sea incorrecto y señala las letras sospechosas. Con 7 millones de parámetros, se ejecuta en CPU en unos 20 ms por recorte de palabra, sin necesidad de GPU ni de PyTorch.

Es relevante porque, según su autor, es el primer modelo de detección de errores de OCR para sindhi y el primero evaluado sobre un conjunto de prueba real etiquetado letra a letra. Se distribuye en formato ONNX bajo licencia Apache 2.0, con una biblioteca en PyPI y una demo en Hugging Face Spaces.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Dos CNN pequeñas (codificadores de imagen del escaneo y del renderizado) + decoder transformer de 4 capas con una query por letra y una para el texto completo |
| Parámetros totales | 7 millones |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (opera sobre recortes de palabra, no sobre secuencias largas) |
| Tipos de cuantización | No disponible (se distribuye un único ONNX de ~30 MB) |
| Idiomas soportados | Sindhi (sd) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`sindhijev_v2.onnx`, ~30 MB; SHA-256 `8ca2bf173a5c9b36c634dbbc7f7e5d53dd1db468c54f6c5f88f516fa839cfa0d`) + configuración JSON (`sindhijev_v2.json`) |

## Arquitectura y entrenamiento

El texto del OCR se renderiza con HarfBuzz en la fuente Noto Naskh Arabic. Dos CNN pequeñas convierten el escaneo y el renderizado en secuencias de tokens, y un decoder transformer de 4 capas las lee con una query por letra más una query para el texto completo. La salida son dos probabilidades: P(texto incorrecto) y P(letra incorrecta) para cada letra.

El entrenamiento es completamente sintético: se parte de texto de Wikipedia en sindhi, se dibuja en 9 fuentes de licencia abierta, se degrada simulando un escaneo y se introducen sustituciones de puntos a partir de un conjunto de confusiones revisado por un hablante nativo. El modelo incluye calibración (temperatura y umbral) registrada en el JSON de configuración, y una función `repair` cuya evaluación solo se ha realizado sobre datos sintéticos.

## Capacidades

- Detección de errores de OCR en sindhi combinando imagen del escaneo y texto reconocido.
- Estimación de probabilidad de error a nivel de palabra (P(texto incorrecto)).
- Localización de letras sospechosas (P(letra incorrecta) por posición).
- Detección específica de errores de puntos diacríticos, el caso que los correctores ortográficos no cubren.
- Función `repair` de corrección (medida únicamente en datos sintéticos).
- Ejecución en CPU sin GPU ni PyTorch, con latencia de ~20 ms por recorte de palabra.
- Interfaz de línea de comandos (`sindhijev check`) y API Python (`sindhijev.tool.Checker`).
- No soporta tool calling, agentes, visión general, audio ni modo de razonamiento.

## Casos de uso

- Digitalización de prensa y libros en sindhi: pasar cada recorte de palabra reconocido por el OCR junto con su imagen para marcar candidatos a error antes de la revisión humana, reduciendo el coste de corrección manual.
- Control de calidad en pipelines de OCR: integrar el checker tras Tesseract u otro motor para obtener una puntuación de fiabilidad por palabra y decidir qué segmentos requieren reprocesado o revisión.
- Archivística y preservación digital: priorizar la revisión de las palabras con mayor P(incorrecto) en corpus históricos escaneados, donde los errores de puntos alteran el significado léxico.
- Investigación lingüística sobre sindhi: usar las marcas de letras sospechosas para estudiar patrones de confusión diacrítica entre motores de OCR y fuentes tipográficas.
- Validación de motores de OCR: comparar salidas de distintos motores (el artículo evalúa cinco modelos Tesseract) usando el checker como árbitro independiente de corrección.
- Aplicaciones educativas o de edición: señalar al corrector humano las letras concretas a revisar en lugar de exigir una relectura completa del texto.
- Procesamiento por lotes en servidores sin GPU: al ejecutarse en CPU a ~20 ms por palabra, permite procesar corpus completos en infraestructura convencional.

## Benchmarks y rendimiento

Evaluación sobre un conjunto congelado y etiquetado a mano: 336 recortes de palabra de 14 fuentes impresas en sindhi, cada uno leído por 5 modelos Tesseract (1.680 salidas de OCR). AUROC mide la capacidad de ordenar salidas incorrectas por encima de las correctas (1,0 perfecto, 0,5 azar). Los corchetes indican el intervalo de confianza bootstrap del 95 % pareado y agrupado por recorte para v2 menos el método comparado.

| Método | Todos los errores | v2 − método | Solo errores de puntos |
|---|---|---|---|
| Sindhi-Jev v2 (7M) | 0,884 | — | 0,935 |
| Verificador MiniCPM-OCR (2B, zero-shot) | 0,885 | −0,001 [−0,038, +0,037] | 0,879 |
| Confianza del motor de OCR | 0,835 | +0,049 [+0,014, +0,083] | 0,817 |
| Acuerdo entre motores | 0,819 | +0,065 [+0,030, +0,100] | 0,813 |
| Corrector solo de texto (LM de 5-gramas de caracteres + diccionario) | 0,714 | +0,170 [+0,130, +0,212] | 0,705 |

El modelo iguala a un verificador general de 2B parámetros en el global y es el mejor método medido en errores de puntos. Sobre líneas completas falla (AUROC 0,458). La letra marcada como principal acierta el 84 % de las veces en salidas incorrectas, con F1 de letra de 0,47.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo pesa ~30 MB en ONNX y se ejecuta en CPU.
- CPU: cualquier procesador convencional; latencia de ~20 ms por recorte de palabra.
- GPU recomendadas: no aplica. No necesita A100, H100 ni RTX 4090.
- Cabe en cualquier equipo consumer, incluidos portátiles y dispositivos de gama baja, al no depender de GPU ni de PyTorch.
- Despliegue: ONNX Runtime a través del paquete `sindhijev` (PyPI), línea de comandos `sindhijev check` o API Python `Checker`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Throughput estimado: no disponible más allá de la latencia por palabra indicada.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Contexto | AUROC (todos) | AUROC (puntos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Sindhi-Jev v2 | 7M | Detección de errores OCR en sindhi | No aplica (recortes de palabra) | 0,884 | 0,935 | Apache 2.0 | ONNX en HF, PyPI, demo |
| MiniCPM-OCR verifier | 2B | Verificación OCR general zero-shot | No disponible | 0,885 | 0,879 | No disponible | No disponible en la información |
| Confianza del motor de OCR | No aplica | Heurística del propio motor | No aplica | 0,835 | 0,817 | Depende del motor | Tesseract y otros |
| Corrector de texto (5-gramas + diccionario) | No disponible | Corrección ortográfica | No aplica | 0,714 | 0,705 | No disponible | Implementación propia |

No se dispone de otros modelos especializados en detección de errores de OCR para sindhi con los que comparar directamente.

## Limitaciones y advertencias

- Funciona sobre recortes de palabra; sobre líneas completas falla (AUROC 0,458).
- Las marcas de letras son una pista, no un veredicto: la principal acierta el 84 % en salidas incorrectas y la F1 de letra es 0,47.
- La función `repair` solo se ha medido sobre datos sintéticos, no sobre escaneos reales.
- Solo cubre tipografía impresa estilo Naskh; la escritura manual y la Nastaliq no están probadas.
- El conjunto de confusiones y las etiquetas reales fueron revisados por un único hablante nativo (el propio autor), lo que limita la validación lingüística.
- El entrenamiento es totalmente sintético, con posible brecha respecto a escaneos reales de baja calidad.
- Idioma único (sindhi); no hay soporte multilingüe.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de falsos positivos y negativos en la detección.
- Licencia Apache 2.0: permite uso comercial, pero no se documentan garantías de rendimiento en producción.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; ecosistema muy incipiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ArsalanKaleem/sindhijev
- Demo: https://huggingface.co/spaces/ArsalanKaleem/sindhijev
- Paquete PyPI: https://pypi.org/project/sindhijev/
- Código: https://github.com/ArsalanKaleem/sindhi-JEV
- Documentación: https://arsalankaleem.me/sindhi-JEV/
- DOI Zenodo: https://doi.org/10.5281/zenodo.24544095
- ORCID del autor: https://orcid.org/0009-0002-9054-6965
