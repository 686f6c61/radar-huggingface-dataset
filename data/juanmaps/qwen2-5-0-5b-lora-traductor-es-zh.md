# Juanmaps/qwen2.5-0.5b-lora-traductor-es-zh

## Resumen

El modelo `Juanmaps/qwen2.5-0.5b-lora-traductor-es-zh` es un adaptador LoRA de traducción español → chino simplificado construido sobre el modelo base Qwen2.5-0.5B-Instruct. Lo desarrollan Blanca Gamarra López de Abechuco y Juan Manuel Pérez Sánchez en el marco de la microcredencial «Más allá de ChatGPT» de la Universidad Carlos III de Madrid. Resuelve un problema muy acotado: convertir frases cotidianas breves en español a mandarín escrito en caracteres simplificados, sin preentrenamiento adicional y con un coste de ajuste mínimo.

Técnicamente es un adaptador PEFT de rango 16 y alfa 32 aplicado sobre siete proyecciones lineales de las 24 capas del transformer causal de Qwen2.5-0.5B-Instruct (494 millones de parámetros base). El adaptador añade 8.798.208 parámetros entrenables, un 1,75 % del total de 502.830.976. La ventana de contexto del modelo base es de 32.768 tokens, aunque el entrenamiento se limitó a 256 tokens de entrada y 96 de salida.

Su relevancia es doble: por un lado, demuestra que un ajuste supervisado de una sola época sobre 1.000 pares de Tatoeba puede multiplicar por más de dos el BLEU de un modelo base pequeño (de 20,11 a 47,55) en una tarea de traducción concreta; por otro, documenta con rigor el procedimiento, las métricas y las limitaciones, algo poco habitual en adaptadores de este tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal de solo decodificador (Qwen2.5-0.5B-Instruct) con adaptador LoRA |
| Parametros totales | 502.830.976 (494 M base + 8.798.208 del adaptador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base; entrenado con 256 tokens de entrada y 96 de salida |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base admite las cuantizaciones de Qwen2.5) |
| Idiomas soportados | es (entrada), zh-Hans (salida) |
| Licencia | Apache 2.0 (incluye la licencia del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen2.5-0.5B-Instruct, un transformer causal de solo decodificador con 24 capas. La configuración LoRA es de rango 16, alfa 32 y dropout 0,05, aplicada a siete proyecciones lineales de cada una de las 24 capas. El ajuste es supervisado (SFT) con pérdida calculada únicamente sobre los tokens de traducción y fin de turno, plantilla de chat incluida.

Los datos provienen de las exportaciones oficiales de Tatoeba en español (`spa`) y mandarín (`cmn`) publicadas el 28 de noviembre de 2026. De 11.594 enlaces quedaron 11.066 pares tras normalizar Unicode y espacios, descartar entradas sin autor o texto y filtrar por longitud, escritura y duplicados por español normalizado. El chino de referencia se convirtió con OpenCC `t2s`. La partición fue 80/10/10 con semilla 42 (8.852/1.107/1.107), sin cruces por texto español normalizado, y se usaron 1.000 pares de entrenamiento, 96 de validación y 200 de prueba.

El entrenamiento se ejecutó en Google Colab con una NVIDIA Tesla T4: una época, 125 pasos, lotes de 8 sin acumulación, AdamW fusionado, tasa de aprendizaje 2e-4 con descenso lineal, FP16 mixto y semilla 42. El ajuste principal con validación tardó 71,5 segundos. El barrido de épocas mostró que una época supera a dos o tres en BLEU y chrF sobre validación; la tasa 2e-4 se conservó por su mejor chrF y pérdida de validación.

## Capacidades

- Traducción directa español → chino simplificado de frases breves y cotidianas.
- Generación de texto conversacional heredada del modelo base Qwen2.5-0.5B-Instruct.
- Salida restringida a caracteres Han: en la evaluación, 0 de 200 frases contuvieron kana y 0 requirieron conversión con OpenCC, frente a 19 y 81 respectivamente en el modelo base.
- Decodificación determinista recomendada: las temperaturas 0,3, 0,8 y 1,5 dieron peores métricas que la generación determinista (BLEU 38,54 y chrF 33,55 en validación).
- Soporte de plantilla de chat del modelo base.
- No se ha evaluado la dirección inversa (zh → es) ni otros pares de idiomas.

## Casos de uso

- Traducción de frases sueltas en aplicaciones de aprendizaje de idiomas: el adaptador convierte frases cotidianas breves en chino simplificado con BLEU 47,55 sobre el conjunto de prueba, adecuado para ejercicios y materiales didácticos.
- Prototipado rápido de asistentes bilingües es-zh: al ejecutarse sobre un modelo de 0,5B, cabe en hardware modesto y permite iterar sobre la interfaz conversacional sin grandes costes de inferencia.
- Preprocesado de textos breves para pipelines de NLP en chino: normalización de entradas en español a caracteres simplificados antes de tareas posteriores como clasificación o búsqueda.
- Investigación y docencia sobre ajuste fino eficiente: el repositorio documenta el procedimiento completo (datos, hiperparámetros, métricas, coste energético) y sirve como caso de estudio reproducible de LoRA con PEFT.
- Generación de subtítulos o microtextos bilingües: para frases cortas de interfaz, notificaciones o mensajes de producto donde el contexto es limitado y la revisión humana está prevista.
- Evaluación comparativa de adaptadores pequeños: el par base + LoRA permite medir el impacto de un ajuste mínimo sobre una tarea concreta con métricas estándar (SacreBLEU, chrF) y firmas reproducibles.

## Benchmarks y rendimiento

Evaluación sobre 200 frases de prueba, una referencia por frase, misma instrucción y decodificación determinista:

| Sistema | BLEU | chrF | Con kana | Convertibles con OpenCC | Sin caracteres Han |
|---|---:|---:|---:|---:|---:|
| Qwen base | 20,11 | 18,17 | 19 | 81 | 6 |
| Qwen + LoRA | 47,55 | 41,25 | 0 | 0 | 0 |

Firmas de SacreBLEU: `nrefs:1|case:mixed|eff:no|tok:zh|smooth:exp|version:2.6.0` (BLEU) y `nrefs:1|case:mixed|eff:yes|nc:6|nw:0|space:no|version:2.6.0` (chrF). En validación, la generación determinista obtuvo BLEU 38,54 y chrF 33,55, superando a las temperaturas 0,3, 0,8 y 1,5.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,5B en FP16 ocupa aproximadamente 1 GB de pesos; con el adaptador LoRA el incremento es de unos 35 MB en FP32 (8,8 M parámetros). En cuantización de 4 bits, el modelo base puede bajar de 0,5 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente. El entrenamiento se realizó en una NVIDIA Tesla T4; para inferencia basta una GTX 1650, RTX 3060 o superior.
- Cabe holgadamente en GPU consumer: sí, en cualquier GPU con al menos 2 GB de VRAM en FP16.
- Opciones de despliegue: Transformers + PEFT (probado con Transformers 5.24.0 y PEFT 0.22.0; versiones anteriores pueden fallar al cargar), vLLM y TGI con soporte de adaptadores LoRA, llama.cpp y Ollama previa conversión del modelo fusionado a GGUF.
- Latencia y throughput: no disponibles de forma medida; el ajuste principal con validación tardó 71,5 s en una T4 con 125 pasos, lo que da una idea del coste de entrenamiento, no de la inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Juanmaps/qwen2.5-0.5b-lora-traductor-es-zh | 502,8 M (8,8 M adaptador) | 32.768 (entrenado a 256/96) | LoRA de traducción es→zh-Hans | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-0.5B-Instruct (base) | 494 M | 32.768 | Modelo instructivo generalista | Apache 2.0 | Hugging Face |
| Adaptadores de traducción es-zh de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de terceros comparables en la información proporcionada; la única comparación cuantitativa disponible es contra el modelo base, recogida en la sección de benchmarks.

## Limitaciones y advertencias

- Corpus de voluntariado (Tatoeba) que favorece frases breves y cotidianas; el rendimiento en textos largos, técnicos o formales no está evaluado.
- Una sola referencia por frase y posible contaminación: se desconoce si el preentrenamiento de Qwen vio algunas frases de Tatoeba, lo que podría inflar las métricas.
- Una puntuación alta de BLEU o chrF no garantiza fidelidad semántica. El autor documenta errores concretos: «dos mil» traducido como «veinte mil» y un imperativo convertido en afirmación.
- Solo se evaluó la dirección español → chino simplificado; no hay evidencia de calidad en la dirección inversa ni en otros pares.
- Uso previsto limitado a aprendizaje y experimentación; para documentos largos, traducciones oficiales o contextos donde un error tenga consecuencias se requiere otro proceso con revisión humana.
- Licencia Apache 2.0, que permite uso comercial, pero hereda las condiciones del modelo base Qwen2.5-0.5B-Instruct.
- Requiere Transformers 5.24.0 y PEFT 0.22.0 o superiores; versiones más antiguas pueden fallar al cargar.
- El adaptador se distribuye como safetensors PEFT; para usarlo con llama.cpp u Ollama es necesario fusionarlo con el modelo base y convertirlo a GGUF.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Juanmaps/qwen2.5-0.5b-lora-traductor-es-zh
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Descargas de Tatoeba: https://tatoeba.org/en/downloads
- Licencia de Tatoeba (CC BY 2.0 FR): https://creativecommons.org/licenses/by/2.0/fr/
- Ejemplo de error documentado (español): https://tatoeba.org/es/sentences/show/453659
- Referencia del ejemplo de error: https://tatoeba.org/en/sentences/show/10610500
- Segundo ejemplo de error (español): https://tatoeba.org/es/sentences/show/2242182
- Referencia del segundo ejemplo: https://tatoeba.org/en/sentences/show/5451949
