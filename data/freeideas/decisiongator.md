# freeideas/DecisionGator

## Resumen

DecisionGator 0.5.0 es un modelo de clasificación zero-shot afinado por freeideas (Carl Free) a partir de `MoritzLaurer/deberta-v3-large-zeroshot-v2.0`. Responde preguntas de sí/no en inglés sobre un texto y devuelve una probabilidad, o elige una opción entre varias, sin necesidad de entrenamiento adicional. Está pensado como el motor de una biblioteca de decisión offline (Python, Java, JavaScript, C#, C, Rust, Go y WebAssembly) que funciona en CPU sin red.

La arquitectura es DeBERTa-v3-large (435M parámetros) con la cabeza de entailment del modelo base, publicada en formato ONNX cuantizado a 8 y 4 bits (578 MB en disco, unos 1,5 GB en memoria). La versión 0.5.0 dobla la ventana de entrada hasta 512 tokens y mejora la precisión en varios conjuntos etiquetados por personas (contratos 75% → 91,2%, spam SMS 95,8% → 98,6%, tuits ofensivos 79,4% → 83,8%), a cambio de un aumento notable de falsos positivos cuando el modelo está muy seguro de un "sí".

Es relevante porque ofrece una alternativa determinista y local a los LLM para tareas de filtrado binario y enrutamiento de texto, con licencia MIT en los pesos y un recetario abierto para corregir errores añadiendo ejemplos y reentrenando.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-large) con cabeza de entailment |
| Parametros totales | 435 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (unos 380 palabras) |
| Tipos de cuantizacion | 8 bits y 4 bits (ONNX); también float32 en `full/` |
| Idiomas soportados | Inglés únicamente |
| Licencia | MIT |
| Formato de pesos | ONNX cuantizado y `model.safetensors` (float32) en `full/` |

## Arquitectura y entrenamiento

El modelo parte de DeBERTa-v3-large (435M parámetros) afinado para zero-shot por MoritzLaurer y conserva su cabeza de entailment: recibe texto, pregunta y criterios opcionales en un único prompt y produce una puntuación de implicación que se convierte en probabilidad de "sí". La entrada se trunca a 512 tokens. Se distribuye como grafo ONNX cuantizado a 8 y 4 bits (578 MB, unos 1,5 GB en memoria) y, en la carpeta `full/`, con los pesos completos en float32 para entrenamiento posterior o evaluación.

El entrenamiento se realizó sobre datos propios publicados (freeideas/DecisionGator-yes-no, con ejemplos CC0) y sobre conjuntos públicos etiquetados por personas: Civil Comments (CC0-1.0), PAWS-Wiki, WANLI (CC BY 4.0), CLINC150 (CC BY 3.0), Banking77 (CC BY 4.0), MASSIVE (CC BY 4.0) y ContractNLI (CC BY 4.0). El recetario de reentrenamiento está abierto en el repositorio del proyecto, de modo que se puede añadir una línea (texto, pregunta, respuesta correcta) y regenerar el modelo.

## Capacidades

- Clasificación zero-shot de sí/no en inglés con probabilidad asociada (`is_yes`, `is_yes_p`).
- Selección de una opción entre varias (`choose(text, question, options)`), con opciones múltiples (cuatro o seis en los benchmarks del autor).
- Funcionamiento completamente offline en CPU, sin llamadas de red.
- Distribución multiplataforma mediante biblioteca nativa y WebAssembly, con API para Python, Java, JavaScript, C#, C, Rust y Go.
- Reentrenamiento abierto y corregible: añadir un ejemplo etiquetado a los datos y reentrenar con la receta del repositorio.
- No incluye tool calling, agentes, razonamiento multi-paso, visión, audio ni generación de texto libre.
- Sin modo de razonamiento ni etiquetas think.

## Casos de uso

- Filtrado de spam y mensajes no deseados: el modelo consigue un 98,6% en el conjunto de spam SMS (500 casos) y permite umbralizar probabilidades en un preprocesador de correo o mensajería sin dependencias externas.
- Moderación de contenido en pipelines de publicación: detecta tuits ofensivos con un 83,8% en texto etiquetado por personas, útil como primera barrera antes de una revisión humana más costosa.
- Extracción de intenciones en atención al cliente: responde preguntas como "¿está pidiendo una cita?" o "¿quiere cancelar?" sobre cada mensaje, con opciones cerradas tipo `choose` sobre la categoría de la petición.
- Revisión de contratos y cláusulas: responde preguntas concretas sobre pasajes cortos (91,2%) y largos (90,6%), adecuado para verificar condiciones antes de pasos de revisión legal.
- Enrutamiento de tickets: elige una de cuatro o seis categorías por mensaje (71,7%–91,3% según el conjunto) para dirigir incidencias al equipo adecuado.
- Análisis de opiniones y reseñas: clasifica reseñas de películas (91,2% en 1.066 casos) según preguntas de sí/no específicas.
- Ejecución en navegador o dispositivos sin GPU: mediante la compilación a WebAssembly, permite clasificar texto en el propio cliente sin enviar datos a un servidor.
- Clasificación en sistemas embebidos o entornos sin conexión: el modelo cabe en unos 1,5 GB de RAM y no requiere red, por lo que puede fijarse dentro de aplicaciones de escritorio o servidores aislados.

## Benchmarks y rendimiento

Los resultados que publica el autor no son benchmarks estándar (MMLU, HumanEval, GSM8K) sino conjuntos propios y públicos etiquetados por personas. Datos declarados para la versión 0.5.0 frente a 0.4.1:

| Conjunto de prueba | 0.4.1 | 0.5.0 | "Sí" con confianza ≥ 0,9 incorrectos (0.4.1 / 0.5.0) |
|---|---:|---:|---|
| Casos fake yes/no internos (480) | no disponible | 91,2% (438/480) | — |
| Casos frescos yes/no (80) | no disponible | 93,8% (75/80) | — |
| Casos de opción múltiple (20) | no disponible | 100% (20/20) | — |
| Spam SMS (500) | 95,8% | 98,6% | 5 de 77 / 1 de 71 |
| Tuits ofensivos (500) | 79,4% | 83,8% | 9 de 44 / 25 de 105 |
| Reseñas de películas (1.066) | 91,4% | 91,2% | 17 de 430 / 16 de 429 |
| Preguntas sobre contratos, pasajes cortos (160) | 75,0% | 91,2% | 3 de 28 / 2 de 68 |
| Preguntas sobre contratos, pasajes largos (160) | 69,4% | 90,6% | 2 de 11 / 5 de 68 |
| Temas de noticias, elegir una de cuatro (300) | 92,0% | 91,3% | — |
| Tipos de pregunta, elegir uno de seis (300) | 68,3% | 71,7% | — |

Latencia declarada: mediana en caliente sobre M1 Pro con 8 hilos, 115 ms para entrada corta y unos 300 ms a 256 tokens (medida con 0.4.1, modelo del mismo tamaño).

## Requisitos de hardware

- Memoria en inferencia: unos 1,5 GB con los pesos cuantizados a 8/4 bits; el repositorio completo ocupa 2,9 GB por incluir también `full/` en float32.
- GPU: no es necesaria; el diseño apunta a ejecución en CPU.
- Caben en equipos de consumo: funciona en un Mac M1 Pro con 8 hilos (115–300 ms por consulta) y, por tamaño, en cualquier portátil con 2 GB de RAM libre.
- Despliegue: ONNX Runtime para ejecutar el modelo directamente, o la biblioteca del proyecto (Python, Java, JavaScript, C#, C, Rust, Go y WebAssembly). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia: 115 ms para entrada corta y 300 ms a 256 tokens (M1 Pro, 8 hilos).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| DecisionGator 0.5.0 | 435 M | 512 tokens | sí/no y opción múltiple zero-shot | MIT | Hugging Face (freeideas/DecisionGator) |
| MoritzLaurer/deberta-v3-large-zeroshot-v2.0 (modelo base) | 435 M | 512 tokens | entailment zero-shot | MIT | Hugging Face |
| DeBERTa-v3-large original (microsoft/deberta-v3-large) | 435 M | 512 tokens | encoder general | MIT | Hugging Face |

No se dispone de datos comparativos frente a otros clasificadores zero-shot (por ejemplo, modelos basados en NLI de menor tamaño) en la información proporcionada. El modelo base es el mismo esqueleto sin el ajuste sobre los conjuntos propios del proyecto; el original de Microsoft no está afinado para clasificación zero-shot.

## Limitaciones y advertencias

- Solo inglés: no está entrenado ni evaluado para castellano ni otros idiomas.
- Ventana máxima de 512 tokens (unos 380 palabras): los textos más largos se truncan.
- Riesgo de alucinación moderado pero relevante en clasificación: el autor advierte que, cuando el modelo está muy seguro de un "sí" (umbral 0,9), la tasa de error empeora respecto a 0.4.1; por ejemplo, 25 de 105 "sí" confiados erróneos en tuits ofensivos, frente a 9 de 44.
- Las pruebas sintéticas internas son "machine-written" y no sustituyen a evaluaciones humanas, donde los porcentajes caen (por ejemplo, 83,8% en tuits ofensivos).
- Puntos débiles documentados en 0.4.1: aritmética y límites numéricos exactos (alrededor del 70%).
- Resultados dependen del umbral: el autor recomienda calibrar el cutoff sobre los datos propios antes de usarlo para decisiones productivas.
- Diferencias entre plataformas: la cuantización redondea de distinto modo en Apple Silicon, Intel y WebAssembly, por lo que casos borderline pueden variar entre máquinas.
- Licencia: los pesos son MIT, pero el modelo base admite en su carta que su entrenamiento incluyó datos con licencias no comerciales; la interpretación legal es discutida. El código del proyecto es Apache-2.0.
- El propio umbral de aceptación del lanzamiento ("no peor") no se cumple en la categoría de "sí" con confianza ≥ 0,9, por lo que conviene revisar los umbrales heredados de 0.4.1.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/freeideas/DecisionGator
- Repositorio del proyecto: https://github.com/CarlFreeAiEngineer/DecisionGator
- Demo en navegador: https://DecisionGator.com/try.html?s=hf
- Notas sobre cuantización y modelo reducido: https://DecisionGator.com/smaller.html
- Guía de selección de umbral: https://DecisionGator.com/threshold.html?s=hf
- Informe de reentrenamiento 0.5.0: https://github.com/CarlFreeAiEngineer/DecisionGator/blob/main/reports/retrain-human-v5.md
- Receta para corregir errores: https://github.com/CarlFreeAiEngineer/DecisionGator/blob/main/WRONG-ANSWER.md
- Datos de entrenamiento (proyecto): https://github.com/CarlFreeAiEngineer/DecisionGator/tree/main/data
- Dataset en Hugging Face: https://huggingface.co/datasets/freeideas/DecisionGator-yes-no
- Modelo base: https://huggingface.co/MoritzLaurer/deberta-v3-large-zeroshot-v2.0
