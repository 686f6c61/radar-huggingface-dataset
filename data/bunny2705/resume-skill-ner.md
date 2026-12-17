# bunny2705/resume-skill-ner

## Resumen

`bunny2705/resume-skill-ner` es un modelo de reconocimiento de entidades nombradas (NER) para extraccion de habilidades tecnicas y herramientas en frases de curriculos, desarrollado por el usuario bunny2705. Se trata de un fine-tuning de `distilbert-base-cased` sobre la tarea de token classification con esquema BIO (`O`, `B-SKILL`, `I-SKILL`), disenado para etiquetar competencias tecnicas dentro de oraciones de CV.

El modelo resuelve un problema acotado: detectar herramientas y tecnologias que no aparecen en una taxonomia curada de habilidades, de modo que la plataforma que lo consume (Resume Intelligence Platform) pueda senalarlas sin alterar las puntuaciones del sistema. Su interes practico radica en que generaliza mejor que un extractor basado en reglas cuando las habilidades son desconocidas, a costa de un rendimiento inferior en frases escritas manualmente.

Con 65,19 millones de parametros y una arquitectura encoder-only derivada de DistilBERT, el modelo es ligero, cabe en CPU y esta pensado para inferencia de baja latencia en pipelines de procesamiento de documentos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (DistilBERT, fine-tuning de `distilbert-base-cased`) |
| Parametros totales | 65.193.219 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (DistilBERT base usa 512 tokens, dato no confirmado en la model card) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | No disponible |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `distilbert-base-cased`, un encoder Transformer destilado de BERT con atencion bidireccional y tokenizacion sensible a mayusculas. Sobre esa base se aplica un cabezal de token classification con etiquetas BIO (`O`, `B-SKILL`, `I-SKILL`) para delimitar spans de habilidades tecnicas y herramientas dentro de frases de curriculos. El pipeline declarado en el Hub es `token-classification`.

El entrenamiento se realizo sobre 4.000 frases sinteticas con estilo de curriculo, en las que los spans gold se conocen por construccion y no provienen de un extractor basado en reglas. Se entrenaron 3 epocas con tamano de batch 32 y tasa de aprendizaje 5e-5, en CPU. No se documentan fases de RLHF, DPO ni ajuste por preferencias, algo coherente con una tarea extractiva supervisada. Tampoco se detalla la composicion exacta del dataset ni el numero de tokens de entrenamiento.

## Capacidades

- Extraccion de entidades de tipo habilidad (`SKILL`) en texto en ingles mediante etiquetado BIO.
- Deteccion de herramientas y tecnologias no incluidas en una taxonomia curada, que es el caso de uso declarado por el autor.
- Procesamiento de frases con estilo de curriculo (listas de competencias, descripciones de experiencia).
- Inferencia ligera en CPU, apta para pipelines de procesamiento por lotes.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo de pensamiento (etiquetas think) ni capacidades de vision o audio.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Extraccion de habilidades en curriculos: el modelo etiqueta spans de herramientas y tecnologias en frases de CV, permitiendo construir un inventario de competencias por candidato a partir de texto libre.
- Deteccion de habilidades fuera de taxonomia: en plataformas de reclutamiento con un catalogo cerrado de skills, el modelo senala terminos no catalogados (por ejemplo, herramientas emergentes) para revision humana o ampliacion del catalogo, que es exactamente el uso declarado en la model card.
- Normalizacion previa a matching de ofertas: extraer las habilidades mencionadas en una descripcion de puesto o en un curriculo para alimentar un motor de comparacion y calcular solapamiento entre candidato y vacante.
- Enriquecimiento de bases de datos de talento: procesar lotes de curriculos en un pipeline batch en CPU para poblar campos estructurados de habilidades sin depender de reglas manuales por cada herramienta.
- Filtrado y busqueda semantica de candidatos: indexar los spans extraidos como terminos de busqueda para consultas del tipo "candidatos con experiencia en Redis o Kafka".
- Analisis de brechas formativas: agregar las habilidades detectadas en cohortes de curriculos para identificar tecnologias demandadas y disenar itinerarios de formacion.
- Preetiquetado para anotacion humana: usar las predicciones como borrador inicial en herramientas de etiquetado de entidades, reduciendo el tiempo de anotacion de spans de habilidades.

## Benchmarks y rendimiento

La model card reporta evaluacion a nivel de span (F1) comparando el modelo con un extractor basado en reglas:

| Conjunto de test | Reglas | Este modelo |
|---|---|---|
| Habilidades vistas, plantillas de frase no vistas | 1.000 | 0.875 |
| Habilidades no vistas (30 herramientas nunca vistas en entrenamiento) | 0.545 | 0.864 |
| 40 frases escritas a mano | 0.964 | 0.720 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (fp32) para 65,19 millones de parametros; alrededor de 0,3 GB en fp16. El tamano del repositorio en el Hub es de 0,3 GB.
- GPU recomendadas: no requiere GPU; el autor entreno en CPU. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es mas que suficiente y aporta margen de sobra.
- Cabe en GPU consumer y en CPU: si, con amplio margen en ambos casos.
- Opciones de despliegue: `transformers` (pipeline `token-classification`), exportacion a ONNX para inferencia en CPU y servidores de inferencia compatibles con el formato del Hub (`endpoints_compatible`). No se documenta soporte especifico de vLLM, llama.cpp, Ollama ni TGI, que no son el objetivo natural de un encoder de 65 millones de parametros.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bunny2705/resume-skill-ner` | 65,19 M | No disponible | NER de habilidades en curriculos (BIO, 3 etiquetas) | No disponible | Hugging Face |
| `distilbert-base-cased` (base) | 65,19 M | 512 tokens (segun documentacion de DistilBERT) | Modelo base sin fine-tuning para NER | Apache 2.0 (segun documentacion de DistilBERT) | Hugging Face |
| `dslim/bert-base-NER` | 110 M | 512 tokens | NER generico (PER, ORG, LOC, MISC) | MIT (segun su model card) | Hugging Face |

La comparativa se limita a modelos de la misma familia y tamano porque no se dispone de informacion sobre otros modelos especializados en NER de habilidades en curriculos. Frente a `dslim/bert-base-NER`, este modelo es mas pequeno y esta especializado en el dominio de curriculos, pero su esquema de etiquetas es mucho mas reducido (solo habilidades) y su licencia no esta declarada.

## Limitaciones y advertencias

- Entrenado exclusivamente con frases sinteticas; el rendimiento en curriculos reales puede degradarse respecto a los numeros de evaluacion.
- Los limites de los spans pueden ser imprecisos: por ejemplo, etiquetar "Redis caching" en lugar de "Redis".
- No maneja negacion: frases como "no experience with Kubernetes" siguen etiquetandose como habilidad.
- Rendimiento notablemente inferior al extractor de reglas en frases escritas a mano (F1 de 0,720 frente a 0,964), por lo que conviene combinarlo con reglas o revision humana en ese escenario.
- Solo soporta ingles.
- La licencia no esta disponible, lo que impide confirmar si se permite uso comercial; es un bloqueo potencial para produccion.
- El modelo tiene 0 descargas y 0 likes en el Hub, sin senales de adopcion ni mantenimiento.
- No se documenta la longitud maxima de contexto efectiva ni el comportamiento con entradas largas.
- Riesgo de alucinacion de spans: al ser un extractor, puede marcar terminos tecnicos que no son habilidades reales en el contexto de la frase.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bunny2705/resume-skill-ner
- Proyecto que lo consume (Resume Intelligence Platform): https://github.com/Achyuth0508/Resume-Intelligence-Platform
- Modelo base: https://huggingface.co/distilbert/distilbert-base-cased
