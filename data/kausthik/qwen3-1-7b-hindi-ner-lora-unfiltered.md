# kausthik/qwen3-1.7b-hindi-ner-lora-unfiltered

## Resumen

`kausthik/qwen3-1.7b-hindi-ner-lora-unfiltered` es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3-1.7B, desarrollado por el usuario kausthik, especializado en reconocimiento de entidades nombradas (NER) en hindi con salida en formato JSON. El adaptador convierte una tarea de etiquetado secuencial clásica en una tarea de generación de texto estructurado: dada una frase en hindi, devuelve un objeto JSON con las entidades extraídas y su tipo (PER, ORG, LOC).

Se trata de un modelo de ablación: es idéntico al adaptador principal `kausthik/qwen3-1.7b-hindi-ner-lora`, salvo que se entrenó con 10.000 filas del conjunto `kausthik/naamapadam-hi-ner-json` sin aplicar cinco reglas de corrección de errores de etiquetado. Su propósito es medir si esas reglas aportan mejora real. Los resultados muestran que no hay diferencia estadísticamente significativa entre ambos (F1 global de 0,770 frente a 0,761), lo que lo convierte en una referencia útil para investigar la robustez del ajuste fino en NER multilingüe con modelos pequeños.

El adaptador ocupa 0,1 GB, entrena solo 17,4 millones de parámetros (1,00 % del total) y está pensado para ejecutarse en hardware modesto, como una única GPU T4. La licencia es Apache 2.0 y el idioma soportado es exclusivamente hindi.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA sobre proyecciones q, k, v, o, gate, up y down |
| Parametros totales | 1,7 mil millones (modelo base Qwen3-1.7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens durante el entrenamiento (límite de la ventana de entrenamiento); el modelo base Qwen3-1.7B soporta contextos mayores, pero el adaptador se entrenó con 512 |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | Hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-1.7B, un transformer decoder-only de 1,7 mil millones de parámetros cuyos pesos permanecen congelados durante el ajuste. La configuración LoRA usa r = 16, alpha = 32 y dropout = 0,05 sobre las proyecciones q, k, v, o, gate, up y down, lo que da 17.432.576 parámetros entrenables (1,00 % del total). El entrenamiento se realizó durante 1 época con tasa de aprendizaje 2e-4, schedule coseno, 3 % de warmup, 2 frases por paso con 8 pasos de acumulación (16 frases por actualización), y pérdida calculada únicamente sobre los tokens de la respuesta JSON (los tokens del prompt están enmascarados).

Se usaron 9.827 filas de 10.000 (173 filas más largas de 512 tokens fueron descartadas). El checkpoint se seleccionó por menor pérdida de validación sobre 500 filas de validación (0,0601 en el paso final 615), sin usar el split de test para selección. El entrenamiento duró 54,7 minutos en una NVIDIA Tesla T4 con gradient checkpointing, precisión mixta fp16 y semilla 42. La diferencia clave respecto al adaptador principal es que este modelo de ablación no aplicó las cinco reglas de corrección de errores de etiquetado, lo que permite comparar el efecto de esas reglas.

## Capacidades

- Extracción de entidades nombradas en hindi con tipos PER (persona), ORG (organización) y LOC (localización).
- Generación de salida JSON estructurada con el formato `{"entities": [{"text": ..., "type": ...}]}`.
- Manejo explícito de frases sin entidades, devolviendo `{"entities": []}`.
- Generación de texto conversacional (heredada del modelo base Qwen3-1.7B).
- Modo de razonamiento desactivado obligatoriamente (`enable_thinking=False`) para la tarea NER; el modelo base soporta etiquetas think, pero este adaptador se evaluó con decodificación greedy y sin modo thinking.
- Capacidad multilingüe limitada al hindi para esta tarea (el modelo base Qwen3 soporta más idiomas, pero el adaptador está especializado en hindi).

## Casos de uso

- Extracción de entidades en pipelines de procesamiento de noticias en hindi: el modelo recibe frases de artículos periodísticos y devuelve JSON con personas, organizaciones y localizaciones, listo para indexar en una base de datos o un motor de búsqueda.
- Anonimización y enmascarado de documentos: en flujos de protección de datos (RGPD o equivalentes), el modelo identifica nombres de personas y organizaciones en textos hindi para sustituirlos por marcadores antes de compartir documentos.
- Construcción de grafos de conocimiento: los JSON de entidades alimentan procesos de extracción de relaciones y construcción de grafos a partir de corpus hindi (por ejemplo, Naamapadam), con el modelo ejecutándose en una GPU T4 o incluso en CPU con cuantización.
- Enriquecimiento de bases de datos de atención al cliente: al procesar transcripciones o correos en hindi, el modelo extrae entidades para poblar campos estructurados (nombre, empresa, ciudad) sin necesidad de un NER clásico basado en CRF.
- Investigación en ablaciones de datos: este adaptador sirve como referencia experimental para estudiar el impacto de la limpieza de etiquetas en el ajuste fino de modelos pequeños, comparando directamente con el adaptador filtrado.
- Evaluación de robustez de modelos pequeños en NER: con 1,7B parámetros y un adaptador de 0,1 GB, es adecuado para experimentos reproducibles en entornos de recursos limitados (Kaggle, T4) y para validar metodologías de evaluación con intervalos de confianza bootstrap.
- Integración en sistemas de búsqueda semántica sobre corpus hindi: las entidades extraídas pueden usarse como filtros o facetas en motores de búsqueda, ejecutando el modelo en modo batch con decodificación greedy para garantizar salidas deterministas.

## Benchmarks y rendimiento

Evaluación sobre 867 frases del split de test de Naamapadam Hindi etiquetadas manualmente, con el mismo scorer para ambos adaptadores:

| Metrica | Filtrado (modelo principal) | Este adaptador (sin filtrar) |
|---|---|---|
| PER F1 | 0,790 | 0,804 |
| ORG F1 | 0,698 | 0,711 |
| LOC F1 | 0,781 | 0,780 |
| F1 global (IC 95 %) | 0,761 [0,737; 0,785] | 0,770 [0,744; 0,795] |
| JSON inválido | 1,0 % | 1,0 % |

La diferencia entre filtrado y sin filtrar es de -0,009 en F1 global (IC 95 % [-0,021; +0,003], bootstrap emparejado), sin diferencia medible. Ambos superan ampliamente al modelo base (F1 0,494): este adaptador mejora +0,277 (IC 95 % [+0,249; +0,304]).

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3-1.7B en fp16 requiere aproximadamente 3,4 GB de VRAM; el adaptador LoRA añade unos 0,07 GB en fp32 (17,4 M de parámetros). En cuantización de 4 bits, el modelo base puede bajar a ~1 GB.
- GPU recomendadas: NVIDIA Tesla T4 (usada en el entrenamiento), RTX 3060, RTX 4090, A100 o H100. Cabe en cualquier GPU consumer con al menos 4 GB de VRAM en fp16.
- Cabe en GPU consumer: sí, en RTX 3060, RTX 4090, RTX 3090, etc., y también en CPU con cuantización adecuada.
- Opciones de despliegue: transformers + peft (como en el ejemplo de la model card), vLLM (tras fusionar el adaptador con `merge_and_unload()`), llama.cpp u Ollama (requiere convertir el modelo fusionado a GGUF), TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El entrenamiento completo (9.827 filas, 1 época) tardó 54,7 minutos en una T4, lo que da una referencia aproximada del coste de cómputo, pero no se reportan métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 NER hindi | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen3-1.7B + LoRA sin filtrar) | 1,7B (17,4M entrenables) | 512 tokens (entrenamiento) | 0,770 | Apache 2.0 | Hugging Face |
| kausthik/qwen3-1.7b-hindi-ner-lora (filtrado) | 1,7B (17,4M entrenables) | 512 tokens (entrenamiento) | 0,761 | Apache 2.0 | Hugging Face |
| Qwen3-1.7B (modelo base, sin ajuste) | 1,7B | Mayor que 512 (según Qwen3) | 0,494 | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos NER en hindi en la información proporcionada para ampliar la comparativa.

## Limitaciones y advertencias

- Falsos positivos en palabras comunes y abreviaturas.
- Confusión entre los tipos ORG y LOC.
- División incorrecta de nombres con guion.
- Entrenado con etiquetas proyectadas automáticamente (machine-projected), lo que introduce ruido en las anotaciones.
- Solo soporta hindi; no debe usarse con otros idiomas.
- Requiere modo thinking desactivado (`enable_thinking=False`) y decodificación greedy para reproducir la evaluación; otros ajustes pueden degradar la calidad.
- El límite de 512 tokens durante el entrenamiento implica que frases más largas no están cubiertas por el adaptador.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3-1.7B tiene su propia licencia que debe verificarse por separado.
- Es un modelo de ablación, no el modelo principal recomendado para producción; para uso real se sugiere el adaptador filtrado, aunque el rendimiento es estadísticamente equivalente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kausthik/qwen3-1.7b-hindi-ner-lora-unfiltered
- Adaptador principal (filtrado): https://huggingface.co/kausthik/qwen3-1.7b-hindi-ner-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/kausthik/naamapadam-hi-ner-json
- Dataset original Naamapadam: https://huggingface.co/datasets/ai4bharat/naamapadam
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio de código e informe: https://github.com/kausthik/hindi-ner-qwen3
