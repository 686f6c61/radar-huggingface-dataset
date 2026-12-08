# amazake13/CAT-Translate-3.3b-onnx-int4

## Resumen

CAT-Translate-3.3b-onnx-int4 es una exportación no oficial a ONNX del modelo de traducción japonés-inglés cyberagent/CAT-Translate-3.3b, publicada por el usuario amazake13. El objetivo es ejecutar el modelo en CPU sin necesidad de PyTorch ni de GPU, usando la librería onnxruntime-genai. Los pesos de las capas lineales se cuantizan a 4 bits (algunas capas sensibles a 8 bits), lo que reduce el repositorio a 3,5 GB.

El modelo subyacente, desarrollado por CyberAgent AI Lab sobre la base sarashina2.2 de SB Intuitions, está especializado en traducción bidireccional japonés-inglés. Esta variante ONNX mantiene el tokenizador original y la plantilla de chat del modelo base, con decodificación greedy.

Es relevante para escenarios de despliegue en entornos sin acelerador gráfico: servidores modestos, portátiles o dispositivos de borde donde se necesita traducción ja-en con latencia aceptable. La licencia MIT facilita su integración comercial, aunque al tratarse de una exportación no oficial no cuenta con el respaldo del autor original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de sarashina2.2); exportada a ONNX |
| Parametros totales | 3,3 mil millones (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | INT4 k-quant mixto (block size 32), capas sensibles y LM head en INT8, embeddings en float32, activaciones float32 |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | MIT (Copyright (c) 2026 CyberAgent AI Lab) |
| Formato de pesos | ONNX (model.onnx + model.onnx.data), 3,47 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer decoder-only de 3,3 mil millones de parámetros, construido por CyberAgent sobre sarashina2.2 de SB Intuitions y especializado mediante entrenamiento en traducción japonés-inglés. La model card de esta exportación no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; esa información corresponde al modelo base original.

La innovación de esta ficha es el proceso de exportación y cuantización. Se generó con `onnxruntime_genai.models.builder` (versión 0.20.0) sobre el commit 47e3823 del modelo base, usando el algoritmo `k_quant_mixed`: pesos k-quant de 4 bits con tamaño de bloque 32, dejando en 8 bits el LM head y las capas más sensibles, de forma análoga a Q4_K_M de llama.cpp. Los embeddings permanecen en float32 y las multiplicaciones de matrices de 4 bits usan activaciones int8 en CPU (nivel de precisión 4). El flujo de trabajo está documentado en el repositorio amazake13/perapera.

## Capacidades

- Traducción bidireccional japonés-inglés e inglés-japonés con decodificación greedy.
- Traducción de frases conversacionales cortas y de texto algo más extenso (probado con FLEURS dev).
- Ejecución en CPU sin dependencias de PyTorch ni CUDA.
- Integración con onnxruntime-genai mediante API de Python (`og.Model`, `og.Generator`).
- Uso del tokenizador original de SentencePiece vía la librería `tokenizers`.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo thinking.
- Capacidades multilingües limitadas a los dos idiomas declarados (ja, en).

## Casos de uso

- Traducción de documentación técnica ja-en en servidores sin GPU: el modelo corre íntegramente en CPU con onnxruntime-genai, por lo que puede desplegarse en instancias económicas o contenedores sin acelerador.
- Localización de interfaces y textos de producto: para pares de cadenas cortas ja-en, la latencia de aproximadamente 2 segundos por frase en un Mac M1 permite procesar lotes moderados en segundo plano.
- Preprocesado de corpus para pipelines de NLP: traducción automática de reseñas, tickets o mensajes de usuario japoneses antes de alimentar un sistema de análisis en inglés.
- Traducción en dispositivos de borde o entornos air-gapped: al no requerir GPU ni PyTorch, encaja en portátiles, mini-PC o entornos con restricciones de instalación.
- Asistencia a la atención al cliente bilingüe: traducción de consultas entrantes en japonés a inglés para agentes que no dominan el idioma, con la salvedad de que no se documenta gestión de contexto largo.
- Prototipado rápido de aplicaciones de traducción: la instalación con `pip install onnxruntime-genai tokenizers` y la descarga del repositorio permiten tener un traductor funcional en minutos.
- Evaluación comparativa de cuantizaciones: sirve como referencia de cuánto degrada INT4 mixto frente al modelo original en bfloat16 (0,91 de similitud media de caracteres en la prueba de 12 frases).

## Benchmarks y rendimiento

La model card reporta una comparación contra el modelo original en transformers (bfloat16) sobre 12 frases conversacionales cortas (6 por dirección, decodificación greedy): los tokens de prompt coinciden en las 12, y la exportación INT4 produce el mismo texto en 7 de las 12, con una similitud media de caracteres de 0,91.

Resultados en FLEURS dev (60 frases por dirección, chrF de sacrebleu):

| Metrica | ja → en | en → ja |
|---|---|---|
| chrF | 53,78 | 41,94 |
| Segundos por frase (mediana, CPU Mac M1) | 2,19 | 1,77 |

El autor advierte que estas cifras solo demuestran que la exportación funciona en CPU y no son comparables con las puntuaciones BLEU de la model card original, que proceden de otros conjuntos de test. No se publican resultados de MMLU, HumanEval ni GSM8K, que además no aplican a un modelo especializado en traducción.

## Requisitos de hardware

- VRAM: no aplica; el modelo está diseñado para ejecución en CPU. El repositorio ocupa 3,5 GB en disco y los pesos se cargan en memoria RAM.
- RAM estimada: no especificada en la información disponible; por el tamaño de los pesos, se recomienda al menos 4-6 GB de RAM libre para la carga y la inferencia.
- GPU: no necesaria. No se documenta soporte GPU para esta exportación concreta.
- CPU de referencia: Mac M1, con latencias medianas de 2,19 s (ja→en) y 1,77 s (en→ja) por frase.
- Despliegue: onnxruntime-genai 0.20 o superior, con `tokenizers` para el tokenizador. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Throughput: no disponible más allá de la latencia por frase reportada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| CAT-Translate-3.3b-onnx-int4 (esta ficha) | 3,3 B | no disponible | ja, en | MIT | ONNX INT4, CPU |
| cyberagent/CAT-Translate-3.3b (original) | 3,3 B | no disponible | ja, en | MIT | PyTorch / safetensors, requiere GPU o CPU con transformers |
| NLLB-200 (variantes pequeñas) | 0,6 B - 54 B | no disponible | multilingüe (200 idiomas) | CC-BY-NC (no comercial) | PyTorch, CTranslate2 |
| M2M-100 (418M / 1,2B) | 0,418 B - 1,2 B | no disponible | multilingüe (100 idiomas) | MIT | PyTorch |

La ventaja principal frente al original es la ejecución en CPU sin PyTorch y un tamaño reducido a 3,5 GB. Frente a NLLB o M2M-100, esta exportación está especializada en un único par de idiomas y no cubre el multilingüismo amplio; además, NLLB tiene restricciones de uso comercial que aquí no existen. No se dispone de datos comparativos de calidad entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Exportación no oficial: no está afiliada ni respaldada por CyberAgent; la calidad y el mantenimiento dependen del autor de la exportación.
- Idiomas limitados a japonés e inglés; no se debe esperar un rendimiento fiable fuera de ese par.
- La cuantización INT4 introduce divergencias respecto al original: en la prueba de 12 frases, 5 de 12 difirieron en formulación (similitud media 0,91).
- El tokenizador es crítico: usar `og.Tokenizer` de onnxruntime-genai 0.20 o `AutoTokenizer` de transformers 5.26 degrada notablemente la traducción; hay que emplear `tokenizers` con el `tokenizer.json` original o SentencePiece.
- Riesgo de alucinación y de traducciones inexactas en textos largos, dominios especializados o terminología técnica; no se documenta evaluación en esos escenarios.
- No se documenta longitud de contexto máxima, lo que limita la planificación de cargas con documentos extensos.
- Sesgos: no se documentan sesgos específicos, pero al derivar de un modelo entrenado mayoritariamente en japonés e inglés puede reflejar sesgos culturales y lingüísticos de esos corpus.
- Licencia MIT permite uso comercial, pero conviene conservar el aviso de copyright de CyberAgent AI Lab incluido en el repositorio.
- Sin métricas de benchmarks estándar (MMLU, HumanEval, GSM8K) por tratarse de un modelo de traducción; las cifras chrF no son directamente comparables con BLEU de otras publicaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/amazake13/CAT-Translate-3.3b-onnx-int4
- Modelo base original: https://huggingface.co/cyberagent/CAT-Translate-3.3b
- Repositorio del flujo de exportación: https://github.com/amazake13/perapera
- Documentación de onnxruntime-genai: https://onnxruntime.ai/docs/genai/
- Modelo base de SB Intuitions (sarashina2.2): no disponible en la información proporcionada
