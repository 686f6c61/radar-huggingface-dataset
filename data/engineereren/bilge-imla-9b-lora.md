# EngineerEren/bilge-imla-9b-lora

## Resumen
Bilgeİmla-9B-LoRA es un adaptador LoRA en turco para la corrección de ortografía, puntuación y espaciado, desarrollado por el usuario EngineerEren sobre el modelo base BILGEM-AI/Bilge-9B-base de TÜBİTAK BİLGEM. El adaptador está entrenado con QLoRA de 4 bits (Unsloth) sobre un conjunto de datos de 3.000 ejemplos de tipo clean-to-noisy de ortografía turca. Su objetivo es corregir sufijos como -de/-da, -ki y -mi, aplicar las reglas de la TDK (Türk Dil Kurumu), colocar correctamente apóstrofos y corregir caracteres turcos (ç, ğ, ı, İ, ö, ş, ü) y puntuación.

El modelo está orientado exclusivamente al idioma turco (etiqueta `tr`) y se distribuye como pesos safetensors con un tamaño de repositorio de 0,2 GB. No se han publicado resultados de benchmarks ni datos sobre la longitud de contexto en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre un modelo base de 9B (BILGEM-AI/Bilge-9B-base); arquitectura del modelo base no disponible |
| Parámetros totales | No disponible (tamaño del modelo base: 9B por el nombre; el adaptador LoRA ocupa 0,2 GB) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el entrenamiento se realizó con QLoRA de 4 bits) |
| Idiomas soportados | Turco (tr) |
| Licencia | Other |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo es un adaptador LoRA (Low-Rank Adaptation) montado sobre el modelo base BILGEM-AI/Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM. El adaptador se entrenó mediante QLoRA de 4 bits con la librería Unsloth, sobre un conjunto de datos de 3.000 ejemplos de ortografía turca en formato clean-to-noisy (pares de texto con errores y texto corregido). La arquitectura interna del modelo base (transformer, MoE, SSM, etc.), el número de tokens de entrenamiento y el uso de técnicas como RLHF o DPO no están disponibles en la información proporcionada.

El objetivo declarado es corregir únicamente errores de ortografía, puntuación y espaciado del turco sin alterar el significado ni el tono natural del texto. Se presta especial atención a los sufijos -de/-da, -ki y -mi, las reglas de la TDK, el uso del apóstrofo y los caracteres turcos (ç, ğ, ı, İ, ö, ş, ü).

## Capacidades
- Corrección de ortografía y gramática en turco.
- Corrección de puntuación y espaciado.
- Normalización de caracteres turcos (ç, ğ, ı, İ, ö, ş, ü).
- Aplicación de las reglas de escritura de la TDK.
- Corrección de sufijos -de/-da, -ki y -mi.
- Colocación correcta de apóstrofos en nombres propios y sufijos.
- No se ha documentado soporte de tool calling, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidad multilingüe: no disponible (solo turco).

## Casos de uso
- Corrección de textos académicos en turco: el adaptador puede normalizar redacciones, tesis o artículos antes de su entrega, aplicando las reglas de la TDK y corrigiendo sufijos y puntuación sin reescribir el contenido.
- Limpieza de mensajes en atención al cliente: se puede integrar en un pipeline que recibe mensajes de usuarios con errores ortográficos y devuelve el texto corregido antes de almacenarlo o analizarlo.
- Preprocesado de datos para entrenamiento: normalizar corpus de texto turco obtenidos de fuentes informales (redes sociales, formularios) para mejorar la calidad de otros modelos.
- Corrección de correos y comunicaciones internas: aplicar el adaptador a borradores de correo electrónico para corregir ortografía y puntuación antes del envío.
- Postprocesado de salidas de OCR: corregir errores de caracteres turcos (ç, ğ, ı, İ, ö, ş, ü) y espaciado en textos extraídos de imágenes o escaneos.
- Normalización de formularios y encuestas: corregir respuestas abiertas de usuarios para facilitar su análisis posterior.
- Edición de contenidos en plataformas: corregir automáticamente comentarios o publicaciones antes de su moderación o publicación.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible. El adaptador LoRA ocupa 0,2 GB, pero requiere cargar el modelo base de 9B; la VRAM dependerá de la cuantización del modelo base (no especificada).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (el adaptador es compatible con safetensors y se entrenó con Unsloth; no se especifican frameworks de inferencia como vLLM, llama.cpp, Ollama o TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
No disponible. No se han proporcionado modelos comparables en la información.

## Limitaciones y advertencias
- El adaptador está entrenado exclusivamente para turco; no se ha documentado su comportamiento en otros idiomas.
- El conjunto de entrenamiento es reducido (3.000 ejemplos), lo que puede limitar la generalización a dominios o estilos no representados.
- No se han publicado benchmarks ni evaluaciones cuantitativas de precisión.
- La licencia es "other"; no se especifican las restricciones para uso comercial, por lo que es necesario consultar los términos exactos antes de utilizarlo en producción.
- El modelo base (BILGEM-AI/Bilge-9B-base) tiene su propia licencia y condiciones de uso que deben verificarse.
- Riesgo de alucinación y sesgos: no disponible.
- Longitud de contexto: no disponible, lo que impide conocer el límite para textos largos.
- El adaptador no está pensado para tareas generativas generales, sino para corrección ortográfica y de puntuación.

## Enlaces
- Hugging Face: https://huggingface.co/EngineerEren/bilge-imla-9b-lora
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
