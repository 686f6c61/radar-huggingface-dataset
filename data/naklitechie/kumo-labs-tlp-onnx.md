# naklitechie/Kumo-Labs-TLP-ONNX

## Resumen

Kumo-Labs-TLP-ONNX es una conversión a formato ONNX del checkpoint Kumo-Labs Tabular Language Predictor de NVIDIA, realizada por el usuario naklitechie. El modelo original es un predictor de lenguaje tabular orientado a clasificación numérica: recibe filas de una tabla con etiquetas y una fila de consulta, y devuelve una predicción de clase. Esta versión ONNX descompone el modelo en tres grafos de propósito fijo (encoder, embedding y decoder) para facilitar su despliegue en entornos de inferencia ligeros, incluido WebGPU.

La conversión mantiene el encoder en FP16 para los tensores grandes y cuantiza el decoder de lenguaje a matrices de 4 bits con escalas FP16, lo que reduce el tamaño del repositorio a 3,0 GB. El modelo deriva de NVIDIA Nemotron 3 Nano 4B (para el decoder, el embedding y el tokenizador) y de Kumo Tabular (para el encoder, el proyector y los pesos de prompt). La licencia es "other", con OpenMDW 1.1 para los componentes derivados de Kumo y la NVIDIA Nemotron Open Model License para los componentes derivados de Nemotron.

Es relevante porque muestra un patrón de despliegue de modelos tabulares basados en lenguaje en formato ONNX con cuantización agresiva, aunque el propio autor advierte de que la calidad predictiva sobre datos reales no se ha medido y que la conversión omite el preprocesamiento completo y los contextos variables del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con encoder tabular y decoder de lenguaje (derivado de NVIDIA Nemotron 3 Nano 4B) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la conversión omite contextos variables del modelo original) |
| Tipos de cuantizacion | Encoder en FP16; decoder en matrices de 4 bits con escalas FP16 (q4f16) |
| Idiomas soportados | no disponible |
| Licencia | other (OpenMDW 1.1 para componentes Kumo; NVIDIA Nemotron Open Model License para componentes Nemotron) |
| Formato de pesos | ONNX (tres grafos: encoder, embedding y decoder, con ficheros .onnx_data asociados) |

## Arquitectura y entrenamiento

El modelo original combina un encoder tabular con un decoder de lenguaje. El encoder procesa filas numéricas etiquetadas y produce tokens de tabla, columna y veredicto; estos tokens se insertan en la secuencia de entrada del decoder de lenguaje, que genera logits para las clases posibles. En esta conversión ONNX, el encoder almacena los tensores grandes en FP16 y el decoder utiliza matrices cuantizadas a 4 bits con escalas FP16. La entrada esperada son 8 permutaciones de 32 filas numéricas etiquetadas más una fila de consulta: `x` float32 de forma [8,33,4] e `y` int64 de forma [8,32] con clases indexadas desde cero.

El encoder devuelve 4 tokens de tabla, 4 de columna y 8 de veredicto. Los ids del tokenizador se embeben con `embed_tokens`, se insertan los tokens de tabla una vez, los de columna tras cada columna y los de veredicto antes de las instrucciones de respuesta. La matriz resultante de forma [tokens, 3136] en float32 se pasa a `decoder_model_q4f16`, que devuelve una matriz [1,8] de logits para las letras A a H. La matriz final conserva la dimensión de fila singleton para compatibilidad con WebGPU.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El autor indica que la comparación de grafos solo verifica el error de conversión sobre entradas sintéticas y que la calidad predictiva sobre datos reales permanece sin medir.

## Capacidades

- Clasificación numérica tabular: predice una clase entre hasta 8 posibles (letras A a H) a partir de filas numéricas etiquetadas y una fila de consulta.
- Procesamiento de permutaciones: admite 8 permutaciones de 32 filas etiquetadas como contexto de entrada.
- Inferencia en formato ONNX: tres grafos de propósito fijo (encoder, embedding y decoder) con ficheros de datos externos.
- Compatibilidad con WebGPU: la matriz de logits conserva la dimensión singleton para este entorno.
- Cuantización integrada: decoder en 4 bits con escalas FP16 para reducir huella de memoria.
- No se documentan capacidades de generación de texto libre, razonamiento general, código, matemáticas, visión, tool calling ni agentes; el modelo está especializado en la tarea tabular descrita.

## Casos de uso

- Clasificación de riesgo crediticio: el modelo recibe un conjunto de filas históricas etiquetadas (por ejemplo, impagos) y una fila de solicitud nueva, y devuelve la clase predicha entre las disponibles. Es adecuado porque el encoder tabular está diseñado para este tipo de tareas con variables numéricas.
- Scoring de clientes en entornos web: al estar en ONNX con soporte WebGPU, puede ejecutarse en el navegador o en un runtime ligero para predecir categorías de cliente sin enviar datos a un servidor.
- Detección de fraude en transacciones: se alimentan transacciones etiquetadas como contexto y una transacción nueva como consulta; el modelo devuelve una clase de riesgo. La cuantización a 4 bits reduce el coste de despliegue en producción.
- Clasificación de tickets o incidencias numéricas: en pipelines internos donde las entradas son métricas numéricas (tiempos, importes, contadores), el modelo puede asignar una categoría predefinida entre hasta 8 clases.
- Evaluación de modelos tabulares en investigación: al ser una conversión ONNX verificada con entradas sintéticas, sirve como banco de pruebas para estudiar el impacto de la cuantización q4f16 en modelos tabulares basados en lenguaje.
- Despliegue en dispositivos con recursos limitados: la combinación de encoder FP16 y decoder 4 bits permite ejecutar inferencia en GPUs de consumo o entornos edge, siempre que se acepte la falta de medición de calidad predictiva real.
- Integración en servicios de inferencia ONNX Runtime: los tres grafos pueden cargarse en un servidor ONNX Runtime para servir predicciones tabulares con baja latencia y sin dependencias de frameworks de deep learning completos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que la comparación de grafos solo verifica el error de conversión sobre entradas sintéticas y que la calidad predictiva sobre datos reales permanece sin medir.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta. El repositorio ocupa 3,0 GB, por lo que la huella en memoria es del orden de varios GB; el encoder en FP16 y el decoder en 4 bits reducen el requisito frente al checkpoint original.
- GPU recomendadas: no disponible. Al ser un modelo ONNX con soporte WebGPU, puede ejecutarse en GPUs de consumo compatibles con WebGPU y en GPUs de datacenter con ONNX Runtime.
- Cabe en GPU de consumo: previsiblemente sí en GPUs con al menos 4-8 GB de VRAM, aunque no se han publicado mediciones concretas.
- Opciones de despliegue: ONNX Runtime (incluido WebGPU), y cualquier runtime compatible con ONNX. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kumo-Labs-TLP-ONNX (este) | no disponible | no disponible | Clasificación tabular numérica | other (OpenMDW 1.1 + NVIDIA Nemotron Open Model License) | ONNX, 3,0 GB |
| nvidia/Kumo-Labs-Tabular-Language-Predictor | no disponible | no disponible | Clasificación tabular numérica | other (OpenMDW 1.1 + NVIDIA Nemotron Open Model License) | Checkpoint original en Hugging Face |
| nvidia/Kumo-Tabular | no disponible | no disponible | Modelo tabular base | OpenMDW 1.1 | Hugging Face |
| NVIDIA Nemotron 3 Nano 4B | 4B (según nombre) | no disponible | Lenguaje general | NVIDIA Nemotron Open Model License | Hugging Face |

La comparativa se limita a los modelos citados en la información disponible; no se dispone de datos de rendimiento para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Calidad predictiva no medida: el autor advierte de que la calidad sobre datos reales permanece sin evaluar; solo se verificó el error de conversión con entradas sintéticas.
- Preprocesamiento omitido: la conversión no incluye el preprocesamiento completo ni los contextos variables del modelo original, por lo que no es un reemplazo directo del checkpoint de NVIDIA.
- Entrada restringida: requiere exactamente 8 permutaciones de 32 filas etiquetadas más una consulta, con formas y tipos concretos ([8,33,4] float32 y [8,32] int64); no admite variaciones arbitrarias.
- Clases limitadas: el decoder devuelve logits para 8 letras (A a H); solo deben compararse las letras asignadas a clases.
- Dependencia de ficheros externos: los ficheros `.onnx_data` deben mantenerse junto a sus grafos; su ausencia rompe la carga.
- Licencia compleja: la licencia "other" combina OpenMDW 1.1 y la NVIDIA Nemotron Open Model License; es necesario revisar ambas antes de uso comercial.
- Idiomas no disponibles: no se documenta soporte multilingüe ni capacidades de generación de texto libre.
- Sesgos y alucinación: no se documentan sesgos conocidos ni comportamiento de alucinación, pero al ser un modelo de clasificación tabular, la principal advertencia es la ausencia de validación sobre datos reales.
- Uso en producción: no se recomienda desplegar en producción sin una evaluación previa con datos representativos del dominio objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/naklitechie/Kumo-Labs-TLP-ONNX
- Modelo base: https://huggingface.co/nvidia/Kumo-Labs-Tabular-Language-Predictor
- Checkpoint concreto del modelo base: https://huggingface.co/nvidia/Kumo-Labs-Tabular-Language-Predictor/tree/7845444f9c737d1110c06168ed271625f50e6290
- Kumo Tabular: https://huggingface.co/nvidia/Kumo-Tabular
- NVIDIA Nemotron 3 Nano 4B: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Licencia NVIDIA Nemotron Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
