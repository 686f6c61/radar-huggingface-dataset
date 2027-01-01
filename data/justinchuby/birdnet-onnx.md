# justinchuby/BirdNET-onnx

## Resumen

BirdNET-onnx es la conversión a formato ONNX del modelo BirdNET GLOBAL 6K V2.4, un clasificador acústico de vocalizaciones de aves desarrollado originalmente por el equipo de BirdNET (Cornell Lab of Ornithology y Chemnitz University of Technology) y convertido y optimizado por justinchuby. El modelo toma segmentos de audio y devuelve la probabilidad de hasta 6.000 especies de aves, y se distribuye como un grafo ONNX estático y simplificado, listo para inferencia con ONNX Runtime en lugar de TensorFlow Lite.

La relevancia de esta versión radica en que elimina la dependencia de TFLite y de operadores `DFT` problemáticos en tiempo de ejecución: la variante `birdnet.onnx` sustituye la parte real de la DFT unilateral por una multiplicación con una matriz coseno precalculada (`MatMul`), lo que facilita la portabilidad a distintos backends (CPU, GPU, móvil, edge). El repositorio ocupa 0,4 GB e incluye además el modelo de filtro de rango (`birdnet_data_model.onnx`), convertido desde el TFLite FP16 original.

La licencia CC BY-NC-SA 4.0 restringe el uso comercial, por lo que es una herramienta orientada a investigación, ciencia ciudadana y proyectos de bioacústica no comerciales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional de audio (clasificador BirdNET GLOBAL 6K V2.4), exportada como grafo ONNX |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de audio por ventanas; longitud de ventana no disponible) |
| Tipos de cuantización | FP32 (modelo principal convertido desde `BirdNET_GLOBAL_6K_V2.4_Model_FP32.tflite`); FP16 en el modelo original del filtro de rango (`..._MData_Model_FP16.tflite`) |
| Idiomas soportados | no aplica (clasificación de audio, no texto) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | ONNX (`.onnx`); también se conserva una revisión con el TFLite de origen referenciado |

## Arquitectura y entrenamiento

El modelo es un clasificador de audio BirdNET en su variante GLOBAL 6K V2.4, que cubre aproximadamente 6.000 especies. La conversión a ONNX se realizó inicialmente con tf2onnx y edición posterior con NVIDIA Nsight DL Designer, y después se refinó con `onnx-shape-inference` y OnnxSlim para eliminar formas dinámicas en los `Reshape` y acotar el símbolo de batch dinámico `unk__1797` a `[0, 2147483647]`.

Existen dos variantes del clasificador principal: `model.onnx`, que conserva los dos operadores `DFT` nativos de ONNX (300 operadores, 2 DFT, 3 MatMul, 19 Reshape), y `birdnet.onnx`, recomendada, que aplica la regla `ReplaceDftWithMatMulRule` de `scripts/optimize.py` y sustituye la parte real de la DFT unilateral por una `MatMul` con matriz coseno constante (300 operadores, 0 DFT, 5 MatMul, 30 Reshape). La verificación bit a bit se realizó frente al `model.onnx` original con entradas aleatorias en batch 1, 2 y 4 y entrada nula en batch 1, con las optimizaciones de grafo de ONNX Runtime desactivadas. No se documentan en la información disponible los detalles del dataset de entrenamiento del modelo original (número de tokens de audio, composición, ni si hubo ajuste fino supervisado adicional).

## Capacidades

- Clasificación de vocalizaciones de aves sobre audio, con hasta 6.000 especies en la variante GLOBAL 6K V2.4.
- Inferencia por lotes con batch dinámico (verificado en batch 1, 2 y 4).
- Modelo auxiliar de filtro de rango (`birdnet_data_model.onnx`) para restringir las especies candidatas según la región geográfica.
- Ejecución portable mediante ONNX Runtime en CPU, GPU y dispositivos edge.
- Sin capacidad de generación de texto, razonamiento, código ni tool calling (no es un modelo de lenguaje).
- Sin soporte multilingüe ni visión; la única modalidad de entrada es audio.

## Casos de uso

- Monitorización de biodiversidad en campo: desplegar `birdnet.onnx` con ONNX Runtime en un dispositivo edge (Raspberry Pi, mini PC) que graba audio ambiental y clasifica especies por ventanas, usando el modelo de filtro de rango para limitar las candidatas a la zona geográfica.
- Ciencia ciudadana y apps móviles: integrar el grafo ONNX en una aplicación que graba cantos de aves y devuelve las especies más probables sin depender de TFLite.
- Análisis retrospectivo de archivos de audio largos: procesar grabaciones de estaciones de escucha con inferencia por lotes (batch 2 o 4 verificados) para generar inventarios de especies por franja horaria.
- Investigación en bioacústica: pipelines en Python con ONNX Runtime para comparar detecciones entre localizaciones o evaluar cambios fenológicos en series temporales de audio.
- Validación de modelos en entornos sin TensorFlow: al eliminar los operadores `DFT` en `birdnet.onnx`, se puede ejecutar en backends ONNX que no soportan DFT, lo que simplifica la portabilidad entre proveedores de ejecución.
- Educación y divulgación: herramientas de demostración que clasifican grabaciones de aves en tiempo casi real en un portátil sin GPU, aprovechando el tamaño reducido del grafo y la ausencia de dependencias pesadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo documenta verificaciones de equivalencia numérica bit a bit entre `model.onnx` y su versión original en batch 1, 2 y 4, sin métricas de precisión, latencia ni throughput.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,4 GB, pero no se indica el tamaño exacto del grafo en memoria ni el pico de VRAM.
- GPU recomendadas: no disponible; al ser un clasificador de audio convolucional de tamaño moderado, es apto para CPU y GPUs consumer, aunque no se documentan modelos concretos.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con unos pocos GB de VRAM (no se especifica cifra).
- Opciones de despliegue: ONNX Runtime (CPU/GPU), con optimizaciones de grafo; también es posible usar otros backends compatibles con ONNX. No se mencionan vLLM, llama.cpp ni Ollama (no aplican a un clasificador de audio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Modalidad | Especies | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| BirdNET-onnx (este) | Audio | ~6.000 (GLOBAL 6K V2.4) | ONNX | CC BY-NC-SA 4.0 | Conversión optimizada sin operadores DFT en `birdnet.onnx` |
| BirdNET-Analyzer original | Audio | ~6.000 | TFLite | CC BY-NC-SA 4.0 | Implementación de referencia del equipo BirdNET |
| BirdNET_GLOBAL_6K_V2.4 TFLite | Audio | ~6.000 | TFLite | CC BY-NC-SA 4.0 | Modelo de origen del que deriva esta conversión |
| Otros clasificadores de audio | Audio | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y exige compartir igual; cualquier producto o servicio comercial que use el modelo requiere autorización adicional del titular.
- Riesgo de falsos positivos y negativos en especies poco representadas o con cantos similares; no se publican métricas de precisión en esta ficha.
- Dependencia de la calidad del audio: ruido de fondo, solapamiento de cantos y grabaciones de baja frecuencia de muestreo pueden degradar la clasificación (no se documentan los requisitos exactos de muestreo en la información disponible).
- El modelo de filtro de rango debe aplicarse correctamente; sin él, el espacio de 6.000 clases aumenta la probabilidad de confusión entre especies.
- No es un modelo de lenguaje: no genera texto, no razona ni soporta tool calling; cualquier salida textual debe construirse en la capa de aplicación.
- La variante `birdnet.onnx` no se ha comparado bit a bit con el modelo original en la información disponible; solo `model.onnx` cuenta con esa verificación.
- El símbolo de batch dinámico está acotado a `[0, 2147483647]` como precondición de entrada, no como validación en tiempo de ejecución; entradas fuera de rango pueden provocar errores.

## Enlaces

- Hugging Face: https://huggingface.co/justinchuby/BirdNET-onnx
- Revisión original con el modelo tf2onnx editado en Nsight DL Designer: https://huggingface.co/justinchuby/BirdNET-onnx/blob/650fcdf750f271205fd12758fcc66953cb223a6f/model.onnx
- Documentación de reproducción e implementación (onnx-shape-inference): https://github.com/onnx/onnx-shape-inference/blob/cf403d32162ac919cd609ff4a611f7ed571a9bee/docs/birdnet.md
- Repositorio de origen BirdNET-Analyzer: https://github.com/birdnet-team/BirdNET-Analyzer
