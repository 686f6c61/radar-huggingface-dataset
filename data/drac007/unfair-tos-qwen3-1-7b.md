# drac007/unfair-tos-qwen3-1.7b

## Resumen

drac007/unfair-tos-qwen3-1.7b es un ajuste fino mediante LoRA del modelo Qwen/Qwen3-1.7B, desarrollado por el usuario drac007 en el marco de un proyecto de laboratorio de IA universitario. Su tarea es clasificar frases individuales de términos y condiciones de servicio como "fair" (justas) o "unfair" (injustas) para el consumidor, indicando ademas la categoria de clausula abusiva cuando corresponde. Resuelve el problema del analisis automatizado de contratos de adhesion, un caso especialmente relevante en el ámbito de proteccion al consumidor de la Union Europea. El modelo cuenta con 1.720.574.976 parametros de pesos completos, un contexto heredado de la familia Qwen3, se distribuye en formato safetensors con licencia Apache 2.0 y ha sido entrenado exclusivamente sobre frases en ingles del dataset UNFAIR-ToS de LexGLUE.

El modelo representa un ejemplo de clasificacion de textos legales de nicho mediante ajuste fino eficiente de parametros sobre un modelo de lenguaje de proposito general pequeno, lo que permite su despliegue en hardware modesto. Su interes radica en que muestra como aplicar tecnicas de LoRA a modelos de ~1.7B para tareas de moderacion y revision contractual con resultados medibles (F1 de 82.4% tras el entrenamiento frente al 28.4% previo).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Qwen3 (ajustado con LoRA) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (heredada de Qwen/Qwen3-1.7B; no especificada en la model card) |
| Tipos de cuantizacion | No disponible (solo se indica que los pesos estan en safetensors) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repositorio: 3.5 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer decoder-only de la familia Qwen3, y fue ajustado mediante LoRA (Low-Rank Adaptation). El conjunto de datos de entrenamiento es el subconjunto UNFAIR-ToS de LexGLUE (Lippi et al. 2019; Chalkidis et al. 2022), consistente en frases en ingles de terminos y condiciones etiquetadas con arreglo a la legislacion europea de proteccion del consumidor. El autor no detalla el numero de tokens ni hiperparametros de entrenamiento, pero indica que el conjunto de prueba tiene 1607 frases.

La tarea se formula como una generacion con formato de chat: se proporciona un mensaje de sistema que define las categorias de clausula abusiva (limitacion de responsabilidad, terminacion unilateral, cambio unilateral, retirada de contenido, contratacion por uso, eleccion de ley, jurisdiccion, arbitraje) y una instruccion de usuario con la frase a clasificar. El modelo debe responder "fair" o "unfair: <tipo>" dentro de la estructura habitual de etiquetas think de Qwen3. No hay datos sobre refuerzo con feedback humano, DPO ni decodificacion especulativa.

## Capacidades

- Clasificacion binaria de frases contractuales en "fair" o "unfair".
- Identificacion de la categoria de clausula abusiva entre ocho clases (limitacion de responsabilidad, terminacion unilateral, cambio unilateral, retirada de contenido, contratacion por uso, eleccion de ley, jurisdiccion y arbitraje).
- Generacion de texto mediante el formato de chat `<|im_start|>` / `<|im_end|>` con intervalo de etiquetas think.
- Procesamiento de frases en ingles, limitado a la tarea de clasificacion de terminos y condiciones.
- Capacidad multilingue: no disponible (el modelo ha sido entrenado solo en ingles).
- Soporte de tool calling y function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multietapa: no disponible (no documentado).

## Casos de uso

- Revision automatizada de terminos y condiciones en portales de comercio electronico: el modelo puede clasificar cada frase de un contrato de adhesion e identificar clausulas abusivas antes de mostrarlo al consumidor.
- Alertas para equipos legales y de cumplimiento: integrar el modelo en un pipeline que procese textos contractuales y marque las frases etiquetadas como "unfair" junto con su categoria, acelerando el triaje humano.
- Extensiones de navegador o herramientas de consumo: resumiendo el contrato en tiempo real y destacando las clausulas marcadas con una advertencia.
- Formacion universitaria e investigacion en procesamiento de lenguaje juridico: como ejemplo reutilizable de ajuste LoRA sobre un modelo de ~1.7B para tareas de clasificacion legal con datos de LexGLUE.
- Analisis de cohorte de contratos en auditorias: procesar en lote frases de varios contratos y calcular la proporcion de clausulas abusivas por proveedor o sector.
- Sistemas de recomendacion y moderacion de aplicaciones: integrados en un backend para filtrar avisos legales en formularios de registro o suscripcion.
- Investigacion comparativa sobre modelos de pequeno tamano: reproducir la evaluacion del autor (1607 frases de prueba) y comparar con otros ajustes de Qwen3 o modelos legales especializados.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de prueba de 1607 frases:

| Modelo / configuracion | Accuracy | Precision | Recall | F1-score |
|---|---|---|---|---|
| Baseline trivial (siempre "fair") | 89.3% | 0.0% | 0.0% | 0.0% |
| Qwen3-1.7B antes del entrenamiento | 73.6% | 20.0% | 48.8% | 28.4% |
| Qwen3-1.7B ajustado (este modelo) | 96.3% | 84.7% | 80.2% | 82.4% |

No hay otros benchmarks publicados (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3.5 a 4 GB en precision de 16 bits (el tamano del repositorio es de 3.5 GB); en cuantizacion de 8 bits se reduciria a unos 1.8 GB, y en 4 bits a menos de 1 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: hardware con al menos 6-8 GB de VRAM para FP16, como RTX 3060/4060 de 8 GB, RTX 4070, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en FP16; en cuantizacion de 4/8 bits podria ejecutarse incluso en GPUs de 4-6 GB.
- Opciones de despliegue: vLLM, llama.cpp, Ollama o TGI usando los pesos safetensors o sus conversiones a GGUF; la model card no documenta un formato de chat alternativo al de Qwen.
- Latencia y throughput: no disponibles (no publicados).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drac007/unfair-tos-qwen3-1.7b | 1.720.574.976 | No disponible (heredado de Qwen3-1.7B) | F1 82.4% en UNFAIR-ToS (prueba) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-1.7B (base) | ~1.7B | No disponible en esta ficha | F1 28.4% en UNFAIR-ToS antes de ajustar | Apache 2.0 | Hugging Face |
| Baseline trivial ("siempre fair") | 0 | No aplica | Accuracy 89.3%, F1 0.0% | No aplica | No aplica |

No se dispone de resultados de otros modelos especializados en clasificacion de terminos y condiciones en la informacion proporcionada.

## Limitaciones y advertencias

- No constituye asesoramiento legal: el autor lo describe como un sistema de advertencia que puede equivocarse.
- Sesgo de idioma: entrenado y evaluado solo en ingles, aunque las etiquetas se basan en la legislacion europea de proteccion al consumidor.
- Desequilibrio de clases: la precision (84.7%) y el recall (80.2%) muestran que aun hay errores significativos en la deteccion de clausulas abusivas; el accuracy del 96.3% no debe interpretarse aisladamente.
- Riesgo de alucinacion en la generacion de texto libre del modelo: al ser un modelo generativo y no un clasificador discriminativo, puede producir respuestas fuera del formato esperado ("fair" o "unfair: <tipo>").
- Licencia Apache 2.0: permite uso comercial con atribucion, pero el autor no garantiza idoneidad para producción.
- El proyecto tiene un proposito universitario y no hay datos de versionado, mantenimiento o evaluacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/drac007/unfair-tos-qwen3-1.7b
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset UNFAIR-ToS en LexGLUE: https://huggingface.co/datasets/coastalcph/lex_glue
- Referencia UNFAIR-ToS (Lippi et al. 2019): no disponible
- Referencia LexGLUE (Chalkidis et al. 2022): no disponible
