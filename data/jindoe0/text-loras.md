# JinDoe0/text-loras

## Resumen

`JinDoe0/text-loras` es un repositorio agregador publicado en Hugging Face que reúne cinco adaptadores LoRA y QLoRA de texto desarrollados por terceros. El autor del repositorio no ha entrenado los pesos: se limita a recopilarlos, enlazar a sus publicaciones originales y distribuir los archivos sin modificar en forma de archivos ZIP. El repositorio ocupa 0,5 GB e incluye adaptadores para modelos base como Qwen2.5-1.5B-Instruct, Mistral-7B-v0.3 (en cuantización 4 bits de Unsloth) y Flan-T5-large.

La relevancia de este paquete es logística más que técnica. Facilita descargar en un único lugar adaptadores especializados para tareas concretas —extracción de recibos (SROIE), generación de SQL (text2sql), resumen de diarios (DialogSum), clasificación bancaria (Banking77) y resumen de revistas— sin tener que recorrer cinco repositorios distintos. La licencia declarada del repositorio es Apache-2.0, pero cada adaptador conserva la licencia y las condiciones de su modelo base, que deben consultarse por separado.

Es importante tener presente que el autor indica explícitamente que no se han ejecutado pruebas de inferencia, que los archivos `adapter_config.json` se reconstruyeron a partir de configuraciones publicadas con algunos campos por defecto omitidos y que cada descarga contiene los pesos sin cambios. Cualquier uso en producción requiere validar la configuración contra el repositorio upstream.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA/QLoRA sobre modelos base transformer (Qwen2.5-1.5B-Instruct, Mistral-7B-v0.3, Flan-T5-large) |
| Parámetros totales | No disponible (el repositorio empaqueta pesos LoRA, no modelos completos) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | QLoRA (adaptador `qwen2.5-1.5b-sroie-qlora`, base cuantizada de Mistral-7B 4 bits en `unsloth/mistral-7b-v0.3-bnb-4bit`); el resto de adaptadores se distribuye en formato LoRA estándar |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 para el repositorio y los adaptadores listados; los modelos base tienen términos propios |
| Formato de pesos | Archivos ZIP que contienen los archivos PEFT del adaptador (incluye `adapter_config.json` reconstruido); sin formato safetensors ni GGUF declarados |

## Arquitectura y entrenamiento

El repositorio no entrena modelo alguno. Contiene cinco adaptadores de bajo rango (LoRA/QLoRA) que se acoplan a modelos base mediante PEFT:

- `qwen2.5-1.5b-sroie-qlora`: adaptador QLoRA de 73,91 MB sobre Qwen2.5-1.5B-Instruct, orientado a extracción de información de recibos (dataset SROIE).
- `qwen25-15b-text2sql-lora-r32`: adaptador LoRA con rango 32 de 147,77 MB sobre Qwen2.5-1.5B-Instruct, para conversión de texto a SQL.
- `summary-journals-mistral-7b-lora-adapter`: adaptador de 167,83 MB sobre `unsloth/mistral-7b-v0.3-bnb-4bit`, para resumen de diarios.
- `qwen2.5-1.5b-instruct-banking77-lora`: adaptador de 73,91 MB sobre Qwen2.5-1.5B-Instruct, para clasificación de intenciones del dataset Banking77.
- `flan-t5-dialogsum-lora`: adaptador de 18,92 MB sobre Flan-T5-large, para resumen de diálogos (DialogSum).

No se dispone de información sobre los detalles de entrenamiento de los adaptadores originales (número de pasos, hiperparámetros, datos exactos, técnicas de RLHF o DPO), salvo lo que indica la propia model card sobre el origen de cada uno. Los archivos `adapter_config.json` han sido reconstruidos y algunos campos por defecto faltan, por lo que conviene cotejarlos con la configuración publicada upstream antes de cargarlos.

## Capacidades

- Extracción de información estructurada en recibos y documentos (adaptador SROIE).
- Generación de consultas SQL a partir de lenguaje natural (adaptador text2sql con rango 32).
- Clasificación de intenciones de usuario en contexto bancario (adaptador Banking77).
- Resumen de entradas de diario (adaptador sobre Mistral-7B).
- Resumen de diálogos (adaptador sobre Flan-T5-large).
- Heredan las capacidades de sus modelos base (generación de texto, razonamiento, código y, en el caso de Qwen2.5, soporte multilingüe), pero estas no se han verificado sobre los adaptadores cargados.
- No se documenta soporte específico de tool calling, function calling, uso de agentes ni modos de razonamiento extendido.
- No hay pruebas de inferencia registradas por el autor.

## Casos de uso

- Extracción de datos de facturas y recibos: el adaptador SROIE sobre Qwen2.5-1.5B-Instruct está afinado para devolver campos estructurados (comercio, fecha, total) a partir de texto de recibos. Adecuado en pipelines de contabilidad o gastos si se valida el formato de salida antes de producción.
- Automatización de consultas a bases de datos: el adaptador text2sql (r32) puede integrarse en un asistente interno que traduzca preguntas en lenguaje natural a SQL sobre un esquema conocido; conviene añadir validación sintáctica y control de acceso.
- Enrutado de tickets bancarios: el adaptador Banking77 clasifica intenciones de atención al cliente. Útil como clasificador previo en sistemas de triaje de conversaciones.
- Resumen de diarios personales: el adaptador sobre Mistral-7B permite resumir entradas largas de journaling; el uso debe restringirse por privacidad y por los términos del modelo base.
- Resumen de transcripciones de diálogo: el adaptador DialogSum sobre Flan-T5-large sirve para condensar conversaciones de call center o entrevistas.
- Prototipado rápido de experimentos LoRA: el repositorio funciona como punto de partida para investigadores que quieran comparar adaptadores especializados sin descargar de cinco sitios.
- Reproducción de líneas base para evaluación de PEFT: al contener archivos de configuración reconstruidos, es útil como banco de pruebas para validar procedimientos de carga y evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del repositorio no reporta métricas y advierte de que no se han realizado pruebas de inferencia.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base y no del adaptador. Para Qwen2.5-1.5B-Instruct (adaptadores SROIE, text2sql y Banking77) se estima en torno a 3-4 GB en precisión 16 bits y menos de 2 GB en cuantización 4 bits; el adaptador SROIE está pensado para QLoRA y requiere cargar el base cuantizado.
- Para el adaptador sobre `unsloth/mistral-7b-v0.3-bnb-4bit` se estima un consumo en torno a 4-6 GB de VRAM cargando el base en 4 bits.
- Para el adaptador DialogSum sobre Flan-T5-large se estima en torno a 3 GB en 16 bits.
- GPU recomendadas: los adaptadores Qwen2.5-1.5B y Flan-T5-large caben en cualquier GPU consumer con 6-8 GB (RTX 3060, RTX 4060, RTX 4090). El adaptador Mistral-7B en 4 bits cabe en GPUs consumer de 8-12 GB (RTX 3060 Ti 12 GB, RTX 4070).
- Opciones de despliegue: carga mediante PEFT/Hugging Face Transformers; para producción con mayor rendimiento puede usarse vLLM con soporte LoRA o TGI, y llama.cpp/Ollama si se fusiona el adaptador con una versión GGUF del modelo base (no se distribuyen pesos GGUF en el repositorio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo / repositorio | Tipo | Modelos base | Tamaño de archivos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JinDoe0/text-loras | Agregador de LoRA (5 adaptadores) | Qwen2.5-1.5B-Instruct, Mistral-7B-v0.3 4-bit, Flan-T5-large | 0,5 GB en paquete ZIP | Apache-2.0 (repo y adaptadores) | Público en HF, sin descargas ni likes |
| Repositorios upstream individuales (titouhiomar, W-Kaski, HaiderKH, Hedmm, daggar) | Adaptadores LoRA individuales | Mismos modelos base | 18-168 MB por adaptador | Apache-2.0 según tabla | Públicos y enlazados desde la model card |
| AdapterHub / PEFT Hub | Repositorios generalistas de adaptadores | Amplio catálogo de modelos base | Variable | Varias (según adaptador) | Plataformas consolidadas con años de uso |

No se dispone de comparativas de rendimiento porque el repositorio no publica métricas ni pruebas de inferencia.

## Limitaciones y advertencias

- Los archivos `adapter_config.json` han sido reconstruidos a partir de configuraciones publicadas con campos por defecto omitidos. Es obligatorio validar la configuración contra el repositorio original antes de cargar el adaptador.
- El autor declara explícitamente que no se han ejecutado pruebas de inferencia; no consta validación funcional ni evaluación de calidad.
- Los pesos se distribuyen sin cambios; cualquier problema de sesgos, calidad o alucinaciones proviene del adaptador original y del modelo base, no del agregador.
- La licencia Apache-2.0 del repositorio no cubre necesariamente los modelos base (Qwen2.5-1.5B-Instruct, Mistral-7B-v0.3, Flan-T5-large) ni los datos de entrenamiento, que tienen términos propios y deben consultarse antes de uso comercial.
- No hay idiomas declarados; no se puede asumir cobertura multilingüe sin pruebas.
- No se documenta longitud de contexto; el contexto efectivo dependerá del modelo base y de la reconstrucción de configuración del adaptador.
- El repositorio tiene 0 descargas y 0 likes y fue creado el 30 de diciembre de 2026; no existe evidencia de uso en comunidad.
- Los archivos se distribuyen en ZIP, lo que obliga a extraerlos por directorio antes de cargarlos y complica la verificación de integridad.
- Riesgo de alucinación alto en los adaptadores (SROIE, text2sql) hasta que no se validen con datos reales; en particular, el adaptador text2sql debería acompañarse de validación sintáctica y controles de seguridad en la base de datos.
- El adaptador sobre Mistral-7B depende de una versión en 4 bits de Unsloth (`unsloth/mistral-7b-v0.3-bnb-4bit`), no del repositorio oficial de Mistral, lo que puede alterar el comportamiento esperado.
- Antes de producción se recomienda fusionar el adaptador con el modelo base, congelar la versión y ejecutar una suite de evaluación propia, dado que el autor no ha verificado el funcionamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/JinDoe0/text-loras
- Adaptador original SROIE: https://huggingface.co/titouhiomar/qwen2.5-1.5b-sroie-qlora
- Adaptador original text2sql r32: https://huggingface.co/W-Kaski/qwen25-15b-text2sql-lora-r32
- Adaptador original de resumen de diarios: https://huggingface.co/HaiderKH/summary-journals-mistral-7b-lora-adapter
- Adaptador original Banking77: https://huggingface.co/Hedmm/qwen2.5-1.5b-instruct-banking77-lora
- Adaptador original DialogSum: https://huggingface.co/daggar/flan-t5-dialogsum-lora
- Modelo base Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Modelo base Mistral-7B-v0.3 en 4 bits (Unsloth): https://huggingface.co/unsloth/mistral-7b-v0.3-bnb-4bit
- Modelo base Flan-T5-large: https://huggingface.co/google/flan-t5-large
