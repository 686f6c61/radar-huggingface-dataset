# Arjunnn2/s1x-w70-it2

## Resumen

s1x-w70-it2 es un ajuste fino de Qwen3.5-9B orientado a una tarea muy concreta: la extraccion de JSON guiada por esquema (schema-guided JSON extraction), en el marco de la competicion System One Extraction Challenge. Lo publica el usuario Arjunnn2 en Hugging Face bajo licencia Apache 2.0, con un unico objetivo de diseno: recibir un documento y un esquema y devolver un unico objeto JSON valido que lo cumpla. No es un modelo generalista, sino una especializacion deliberada sobre una base ya capaz de razonamiento y generacion de codigo.

Tecnicamente es un transformer denso de 9.653.104.368 parametros (9,65B), heredado de Qwen3.5-9B, con ventana de contexto de 32K tokens segun la model card. El ajuste se hizo con LoRA de rango 64 sobre supervision de un conjunto de practica de la competicion, con aumento de datos basado en esquemas (unas 19 variantes por registro) y unos 3.000 documentos sinteticos ficticios de estilo juguete; posteriormente los pesos se fusionaron y se interpolaron con la base en una proporcion 0,7 ajustado / 0,3 base.

Su relevancia es acotada pero clara: cubre el nicho de extraccion estructurada fiable con contexto largo, donde los modelos generalistas suelen fallar por JSON mal formado o por deriva respecto al esquema. Al estar pensado para decodificacion greedy y salida de un unico objeto JSON, encaja en pipelines de extraccion deterministas. La model card no aporta datos de benchmarks, idiomas ni evaluaciones cuantitativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.5-9B) |
| Parametros totales | 9.653.104.368 (9,65B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32K tokens (segun model card) |
| Tipos de cuantizacion | no disponible (repo en safetensors sin variantes publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 19,3 GB) |

## Arquitectura y entrenamiento

La base es Qwen3.5-9B, un transformer denso de la familia Qwen 3.5. Sobre el se aplico un ajuste fino supervisado con LoRA de rango 64, entrenado sobre el conjunto de practica de la System One Extraction Challenge con una estrategia de aumento centrada en esquemas (aproximadamente 19 variantes por registro) y complementado con cerca de 3.000 documentos sinteticos ficticios de estilo juguete. El entrenamiento uso un contexto de 32K tokens. Tras el ajuste, los adaptadores se fusionaron en los pesos base y el resultado se interpolo con el modelo original en una mezcla 0,7 / 0,3 (ajustado / base), una tecnica habitual para conservar capacidades generales y reducir el olvido catastrofico.

La model card no detalla el volumen total de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO. La configuracion de generacion publicada es greedy (generation_config.json), y el modo de razonamiento (etiquetas think) esta desactivado por defecto: el modelo debe emitir directamente un unico objeto JSON. No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Extraccion de JSON guiada por esquema: dada una entrada y un esquema, produce un unico objeto JSON conforme.
- Generacion de texto y conversacion multi-turno heredadas de Qwen3.5-9B.
- Razonamiento y generacion de codigo como capacidades de base del modelo original.
- Modo de razonamiento desactivado por defecto; la salida esperada es JSON directo, sin etiquetas think.
- Procesamiento de documentos largos gracias a la ventana de 32K tokens.
- Decodificacion greedy configurada por defecto, lo que favorece la reproducibilidad.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision y audio: no disponibles.

## Casos de uso

- Extraccion de datos de facturas y albaranes: el modelo recibe el texto del documento y un esquema con campos como importe, fecha, emisor e IVA, y devuelve un JSON listo para insertar en base de datos; la ventana de 32K permite procesar documentos extensos sin trocear.
- Procesamiento de contratos y documentos legales: con un esquema de clausulas, partes y vigencias, el ajuste por esquema reduce la probabilidad de campos omitidos o mal tipados frente a un modelo generalista.
- Ingesta de curriculos en sistemas de RRHH: se define un esquema de experiencia, formacion y habilidades y el modelo normaliza cada CV a una estructura comun para su indexacion.
- Enriquecimiento de tickets de soporte: extraccion de categoria, producto, severidad y datos de cliente a partir de conversaciones largas, aprovechando el contexto de 32K para hilos completos.
- Pipelines ETL de documentos no estructurados: el modelo actua como etapa de normalizacion a JSON antes de cargar en un almacen analitico, con decodificacion greedy para resultados reproducibles.
- Extraccion de metadatos bibliograficos o cientificos: a partir de articulos o fichas, se obtienen autores, afiliaciones, DOI y resumen segun un esquema predefinido.
- Prototipado de APIs de extraccion: al devolver siempre un unico objeto JSON, se puede envolver en un servicio HTTP con validacion de esquema posterior sin necesidad de postprocesado complejo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: en torno a 19-20 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 24 GB para contexto moderado.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 10-11 GB de pesos.
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 5-6 GB de pesos, con perdida de calidad no evaluada.
- GPU recomendadas: A100 40/80 GB o H100 para contexto completo de 32K y lotes grandes; L40S o RTX 6000 Ada como alternativas de 48 GB.
- GPU de consumo: una RTX 4090 (24 GB) puede ejecutar el modelo en BF16 con contexto limitado o en cuantizacion de 8/4 bits con contexto amplio; una RTX 3090 (24 GB) es viable en cuantizacion.
- Opciones de despliegue: vLLM o TGI para servido en produccion con safetensors; llama.cpp u Ollama si se generan variantes GGUF (no publicadas en el repo).
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| s1x-w70-it2 | 9,65B | 32K | Extraccion JSON guiada por esquema | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible | Proposito general | no disponible en la informacion | Hugging Face |
| Modelos generalistas de ~7-9B para extraccion | ~7-9B | variable | Generica, sin ajuste por esquema | variable | Hugging Face |

La comparacion cuantitativa con alternativas no puede establecerse porque no hay benchmarks publicados para s1x-w70-it2 ni datos de rendimiento del modelo base en la informacion disponible.

## Limitaciones y advertencias

- Modelo altamente especializado: su rendimiento fuera de la extraccion JSON guiada por esquema no ha sido evaluado y puede degradarse respecto a la base.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad, por lo que conviene validar contra un conjunto propio antes de produccion.
- Entrenado con datos sinteticos ficticios de estilo juguete: puede generalizar mal a documentos reales con ruido, OCR deficiente o esquemas muy distintos de los vistos.
- Idiomas soportados no documentados: el comportamiento multilingue es incierto.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar valores para campos ausentes en el documento; se recomienda validacion de esquema y comprobaciones de campos obligatorios.
- Modo de razonamiento desactivado por defecto: si se activan las etiquetas think, el formato de salida JSON puede romperse.
- Decodificacion greedy por defecto: reduce la diversidad y puede producir salidas repetitivas en entradas ambiguas.
- Sin cuantizaciones publicadas: el despliegue en hardware limitado requiere generar los pesos cuantizados por cuenta propia.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Arjunnn2/s1x-w70-it2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
