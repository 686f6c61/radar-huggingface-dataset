# ddcnb/Iris-Translate-31B

## Resumen

Iris-Translate-31B es un modelo de traducción automática desarrollado por el usuario ddcnb, obtenido mediante ajuste fino del modelo base google/gemma-4-31B-it. Está especializado en la traducción entre kazajo (kk), ruso (ru) e inglés (en), y se distribuye con licencia Apache 2.0 a través de Hugging Face, con acceso restringido que requiere aceptar las condiciones de uso. Su publicación es reciente (diciembre de 2026) y cuenta con un volumen de descargas todavía nulo, aunque registra algunas muestras de interés por parte de la comunidad.

El modelo resuelve el problema de la traducción de alta calidad en el par lingüístico kazajo, un idioma de bajos recursos para el que los modelos generalistas suelen ofrecer resultados limitados. Al partir de una arquitectura de gran tamaño (31B parámetros) y aplicar un ajuste específico sobre corpus de traducción, Iris-Translate-31B busca competir con sistemas especializados en traducción automática neuronal.

La relevancia actual del modelo radica en su enfoque: en lugar de entrenar un transformer especializado desde cero, aprovecha el conocimiento multilingüe y las capacidades de razonamiento de un modelo de lenguaje grande para la tarea de traducción. Los resultados declarados por el autor en el conjunto FLORES+ devtest muestran métricas COMET cercanas a 0,89-0,91 en las cuatro direcciones evaluadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de google/gemma-4-31B-it) |
| Parametros totales | 31B (según el nombre del modelo y el modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | kk (kazajo), ru (ruso), en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo se basa en google/gemma-4-31B-it, un transformer decoder-only de 31.000 millones de parámetros, y ha sido ajustado mediante fine-tuning supervisado para la tarea de traducción. La información disponible no detalla la composición exacta del dataset de entrenamiento, aunque la model card referencia dos conjuntos de datos: issai/kazparc y HuggingFaceFW/finetranslations. No se especifica el número de tokens de entrenamiento, la proporción de cada dirección de traducción ni si se emplearon técnicas de RLHF o DPO.

No se dispone de información sobre innovaciones técnicas específicas del ajuste (por ejemplo, decodificación especulativa, atención lineal o modos de razonamiento). El modelo conserva la arquitectura del modelo base, por lo que hereda sus características de atención y tokenización, si bien la ficha no las detalla.

## Capacidades

- Traducción automática entre kazajo, ruso e inglés en las cuatro direcciones evaluadas: en→kk, kk→en, ru→kk y kk→ru.
- Generación de texto multilingüe heredada del modelo base Gemma 4.
- Capacidad de razonamiento y comprensión de contexto propia de un modelo de 31B parámetros.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Traducción de documentación técnica del inglés al kazajo: el modelo puede traducir manuales y guías aprovechando su conocimiento del dominio técnico adquirido del modelo base, con métricas COMET de 0,91 en en→kk.
- Localización de interfaces y contenido web para el mercado kazajo: integrado en pipelines de localización, permite traducir cadenas de texto del ruso o inglés al kazajo de forma automatizada.
- Traducción de noticias y contenido editorial entre ruso y kazajo: adecuado para medios de comunicación que publican en ambos idiomas, con métricas COMET de 0,90 en ru→kk y 0,8887 en kk→en.
- Atención al cliente bilingüe kazajo-ruso: el modelo puede traducir consultas y respuestas en tiempo real entre ambos idiomas, facilitando la comunicación en regiones donde coexisten las dos lenguas.
- Traducción de documentación legal o administrativa: para organismos que necesitan versiones en kazajo y ruso de documentos oficiales, con revisión humana posterior.
- Generación de subtítulos y transcripciones multilingües: traducción de subtítulos del inglés al kazajo o del kazajo al ruso en plataformas de vídeo.
- Investigación lingüística y creación de corpus paralelos: el modelo puede emplearse para generar traducciones de referencia en estudios comparativos de lenguas de bajos recursos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto FLORES+ devtest (métricas no verificadas):

| Direccion | chrF++ | BLEU | COMET |
|---|---|---|---|
| en→kk | 54,8 | 24,03 | 0,9103 |
| kk→en | 62,44 | 39,12 | 0,8887 |
| ru→kk | 49,37 | 18,21 | 0,9000 |
| kk→ru | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 62 GB para 31B parámetros, lo que requiere GPU de clase profesional.
- Cuantización a 8 bits: alrededor de 31 GB de VRAM, viable en una A100 de 40 GB o H100.
- Cuantización a 4 bits: aproximadamente 16-18 GB de VRAM, lo que permitiría su ejecución en GPUs de consumo como la RTX 4090 (24 GB).
- GPU recomendadas: A100 (40/80 GB), H100 (80 GB) para fp16; RTX 4090 o RTX 3090 para cuantizaciones de 4 bits.
- Opciones de despliegue: transformers (librería indicada en la model card); no se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia, el modelo base google/gemma-4-31B-it es un modelo generalista de 31B parámetros con licencia Gemma, mientras que Iris-Translate-31B se distribuye con licencia Apache 2.0 y está especializado en traducción kk/ru/en. No se conocen otros modelos especializados en kazajo de este tamaño en la información disponible.

## Limitaciones y advertencias

- Acceso restringido: el modelo requiere aceptar condiciones en Hugging Face antes de su descarga.
- Métricas no verificadas: los resultados de benchmarks son declarados por el autor y no han sido validados de forma independiente.
- Cobertura limitada de idiomas: solo se soportan kazajo, ruso e inglés; no se garantiza un rendimiento adecuado en otros idiomas.
- Riesgo de alucinación: como modelo derivado de un LLM, puede generar traducciones plausibles pero incorrectas, especialmente en terminología especializada o textos ambiguos.
- Sesgos potenciales: hereda los sesgos del modelo base y del corpus de ajuste, que no se detalla.
- Restricciones de licencia: aunque la licencia es Apache 2.0, el acceso está condicionado a la aceptación de términos en Hugging Face; conviene revisar las condiciones del modelo base Gemma para uso comercial.
- Sin datos sobre contexto máximo: se desconoce la longitud de contexto soportada, lo que limita la planificación para documentos largos.
- Sin información sobre cuantizaciones oficiales ni formatos GGUF: la integración en herramientas de inferencia local no está documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ddcnb/Iris-Translate-31B
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Dataset issai/kazparc: https://huggingface.co/datasets/issai/kazparc
- Dataset HuggingFaceFW/finetranslations: https://huggingface.co/datasets/HuggingFaceFW/finetranslations
- Dataset FLORES+: https://huggingface.co/datasets/openlanguagedata/flores_plus
