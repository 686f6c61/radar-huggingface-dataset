# CU269/qwen3-1.7b-hindi-ner-lora

## Resumen

El modelo `CU269/qwen3-1.7b-hindi-ner-lora` es un adaptador LoRA sobre el modelo base Qwen/Qwen3-1.7B, entrenado para realizar reconocimiento de entidades nombradas (NER) en hindi y devolver el resultado como JSON. Lo desarrolla el usuario CU269 y está publicado en Hugging Face bajo licencia Apache 2.0. El adaptador extrae únicamente tres tipos de entidad: persona (PER), organización (ORG) y localización (LOC).

El problema que resuelve es la extracción estructurada de entidades en hindi, un idioma con menos recursos que el inglés, donde los modelos base generalistas suelen producir salidas inconsistentes o mal formadas. El adaptador se ha entrenado con 10.000 filas limpias del corpus Naamapadam (etiquetado por máquina) y logra una F1 global de 0,7821 en el conjunto de test etiquetado por humanos, frente a 0,5767 de un baseline con 3 ejemplos (few-shot).

Es relevante porque demuestra un caso práctico de ajuste fino ligero (LoRA, 17,4 millones de parámetros entrenables sobre un modelo de 1.720 millones) para una tarea de extracción estructurada en un idioma de bajos recursos, con una tasa de salidas JSON inválidas del 0,23 % y sin entidades alucinadas fuera de la frase (0,0 %). El modelo base tiene una ventana de contexto amplia (Qwen3-1.7B soporta hasta 32.768 tokens, aunque la model card no lo especifica explícitamente).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-1.7B) con adaptador LoRA |
| Parametros totales | 1.720.574.976 (base) + 17.432.576 (LoRA) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el base Qwen3-1.7B soporta hasta 32.768 tokens) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-1.7B, un transformer decoder-only de 1.720.574.976 parámetros. El ajuste se realiza con LoRA de rango 16, alpha 32 y dropout 0,05, aplicado a las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. El modelo base no se cuantiza durante el entrenamiento.

Los datos de entrenamiento son 10.000 filas limpias del corpus Naamapadam en hindi (etiquetado por máquina), con 2 épocas, tasa de aprendizaje 2e-4, batch efectivo de 2 x 8, semilla 42, entrenado en una Tesla T4 durante 73,1 minutos. El checkpoint seleccionado es el de mejor F1 de entidades en el conjunto de validación reservado. No se menciona uso de RLHF ni DPO.

## Capacidades

- Extracción de entidades nombradas en hindi en formato JSON, limitada a los tipos PER (persona), ORG (organización) y LOC (localización).
- Generación de texto conversacional (pipeline `text-generation` del modelo base).
- Salida estructurada en JSON con baja tasa de formatos inválidos (0,23 % en el conjunto de test).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio en la model card.
- Capacidad multilingüe limitada al hindi; el modelo base Qwen3-1.7B es multilingüe, pero el adaptador está entrenado solo para hindi.

## Casos de uso

- Extracción de entidades en textos periodísticos en hindi: el modelo puede procesar frases y devolver un JSON con las personas, organizaciones y localizaciones mencionadas, facilitando la indexación y búsqueda estructurada en un archivo de noticias.
- Anonimización previa de documentos: al identificar nombres de personas (PER) con F1 de 0,8213, el modelo puede servir como primer paso para localizar y enmascarar datos personales en textos en hindi antes de su publicación o compartición.
- Enriquecimiento de bases de datos de clientes o proveedores: extracción de organizaciones (ORG) y localizaciones (LOC) de descripciones libres en hindi para poblar campos estructurados en un CRM o sistema de gestión documental.
- Análisis de redes de relaciones: a partir de artículos o informes en hindi, extraer conjuntamente personas, organizaciones y localizaciones para construir grafos de entidades y detectar vínculos entre actores.
- Procesamiento de formularios o denuncias en hindi: extraer automáticamente nombres de personas y localizaciones de campos de texto libre para su clasificación y enrutamiento posterior.
- Pipeline de preprocesado para tareas downstream: usar el JSON de entidades como entrada para sistemas de resumen, clasificación temática o búsqueda semántica, aprovechando que la salida es estructurada y validable.
- Evaluación de calidad de datos en hindi: el adaptador puede emplearse para detectar entidades en corpus no etiquetados y comparar con etiquetados automáticos, dado su bajo porcentaje de salidas inválidas.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test etiquetado por humanos (coincidencia exacta de texto y tipo; salida no parseable cuenta como sin predicción):

| Sistema | Tipo | Precision | Recall | F1 | TP | FP | FN |
|---|---|---|---|---|---|---|---|
| Baseline 3-shot | overall | 0,5688 | 0,5848 | 0,5767 | 1.128 | 855 | 801 |
| Baseline 3-shot | PER | 0,7352 | 0,6291 | 0,6780 | 497 | 179 | 293 |
| Baseline 3-shot | ORG | 0,5082 | 0,4724 | 0,4896 | 248 | 240 | 277 |
| Baseline 3-shot | LOC | 0,4676 | 0,6238 | 0,5345 | 383 | 436 | 231 |
| Fine-tuned | overall | 0,7558 | 0,8103 | 0,7821 | 1.563 | 505 | 366 |
| Fine-tuned | PER | 0,8111 | 0,8316 | 0,8213 | 657 | 153 | 133 |
| Fine-tuned | ORG | 0,6806 | 0,7752 | 0,7248 | 407 | 191 | 118 |
| Fine-tuned | LOC | 0,7561 | 0,8127 | 0,7834 | 499 | 161 | 115 |

| Sistema | Salidas invalidas (%) | Problemas | F1 si salida invalida puntua como vacia | Entidades predichas fuera de la frase (%) |
|---|---|---|---|---|
| Baseline 0-shot | 1,27 | invalid_json_syntax: 3, invalid_entity_type: 8 | 0,3112 | 1,04 |
| Baseline 3-shot | 3,24 | invalid_entity_type: 26, invalid_json_syntax: 2 | 0,5742 | 0,96 |
| Fine-tuned | 0,23 | invalid_json_syntax: 2 | 0,7821 | 0,0 |

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA añade 17,4 millones de parámetros sobre el modelo base de 1,72 mil millones. En precisión completa (fp16/bf16) el modelo base ocupa aproximadamente 3,4 GB de VRAM; en cuantización de 8 bits ronda 1,8-2 GB y en 4 bits alrededor de 1-1,2 GB, más el overhead de activaciones y contexto.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para fp16 (por ejemplo, RTX 3060, RTX 4060, RTX 4090, A100, H100). El entrenamiento se realizó en una Tesla T4, lo que indica que el ajuste es viable en GPUs de gama media con 16 GB.
- Cabe en GPU de consumo: sí, en GPUs consumer con 6 GB o más en fp16 y con 4 GB o más en cuantización de 4 bits.
- Opciones de despliegue: el adaptador se carga con `peft` sobre `transformers`; el modelo fusionado o con adaptador puede servirse con vLLM, TGI o llama.cpp (previa conversión a GGUF), y con Ollama si se genera el paquete correspondiente.
- Latencia y throughput: no disponibles en la información proporcionada. El entrenamiento completo (2 épocas sobre 10.000 filas) tardó 73,1 minutos en una T4.

## Comparativa con modelos similares

No se han publicado comparativas con otros adaptadores NER en hindi en la información disponible. Como referencia, el propio autor compara el adaptador ajustado con el modelo base Qwen/Qwen3-1.7B en modo few-shot (0-shot y 3-shot), con los resultados de la tabla de benchmarks anterior: el ajuste fino mejora la F1 global de 0,5767 (3-shot) a 0,7821 y reduce las salidas inválidas del 3,24 % al 0,23 %. No hay datos de otros modelos NER en hindi comparables en la información proporcionada.

## Limitaciones y advertencias

- Entrenado con etiquetas proyectadas automáticamente desde el inglés, lo que puede introducir sesgos y errores sistemáticos en la anotación.
- Solo cubre tres tipos de entidad: PER, ORG y LOC; no reconoce otras categorías (fechas, cantidades, etc.).
- La entrada se espera como tokens separados por espacios, lo que condiciona el preprocesado.
- Riesgo de alucinación: aunque el porcentaje de entidades predichas fuera de la frase es del 0,0 % en el test, el modelo puede generar JSON inválido en un 0,23 % de los casos; se recomienda validar el JSON antes de usarlo.
- Advertencia explícita del autor: no usar el modelo para tomar decisiones sobre personas.
- Licencia Apache 2.0, permisiva para uso comercial, pero el modelo base Qwen/Qwen3-1.7B tiene su propia licencia que debe respetarse.
- Capacidad multilingüe limitada al hindi; no se garantiza su comportamiento en otros idiomas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/CU269/qwen3-1.7b-hindi-ner-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset Naamapadam: https://huggingface.co/datasets/ai4bharat/naamapadam
- Repositorio de código (mencionado en la model card, ruta `src/models/prompting.py`): no disponible como URL en la información proporcionada.
