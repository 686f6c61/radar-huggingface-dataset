# muskan-424/distilroberta-ner-english-b-nofin

## Resumen

`muskan-424/distilroberta-ner-english-b-nofin` es un modelo de reconocimiento de entidades nombradas (NER) para ingles, construido mediante fine-tuning de `distilroberta-base` con una cabeza de clasificacion de tokens. Lo desarrolla el usuario muskan-424 en el contexto del Language Annotation Tool de la UPES, donde se usa como modelo ingles por defecto bajo el alias `english-b-nofin`. Resuelve la tarea de etiquetado de personas (PER), organizaciones (ORG), localizaciones (LOC) y miscelanea (MISC) en texto en ingles, con enfasis en texto web no visto durante el entrenamiento (correos, resenas, foros).

El modelo tiene 81.534.729 parametros (82 M), 6 capas y una ventana de entrenamiento de 128 tokens. Su propuesta de valor es sustituir a `dslim/bert-base-NER` en el mismo pipeline sin cambios en el codigo, con un F1 estricto de 0,762 +- 0,009 frente a 0,703 en el banco de pruebas English Web Treebank (UNER), siendo un 25 % mas pequeno y entre 1,4x y 2x mas rapido en CPU de portatil (2,3x-2,9x con la build ONNX).

La relevancia actual radica en que demuestra que un student model compacto, entrenado solo con etiquetas humanas (sin destilacion de un teacher) y con aumento de mayusculas/minusculas, puede superar a un BERT-base mas grande en dominios ruidosos como redes sociales y correo electronico, a costa de peor rendimiento en organizaciones (F1 0,604).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa) con cabeza de clasificacion de tokens; base `distilroberta-base` de 6 capas |
| Parametros totales | 81.534.729 (82 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (longitud maxima de entrenamiento); para textos largos se recomienda trocear en frases o bloques de ~800 caracteres |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; el autor menciona una build ONNX con salida identica, sin detallar cuantizaciones) |
| Idiomas soportados | ingles unicamente (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers); existe build ONNX mencionada por el autor |
| Etiquetas | 9 en formato BIO: `O`, `B-PER`, `I-PER`, `B-ORG`, `I-ORG`, `B-LOC`, `I-LOC`, `B-MISC`, `I-MISC` (mismo orden que `dslim/bert-base-NER`) |
| Tamano del repo | 0,3 GB |
| Tarea (pipeline) | token-classification |

## Arquitectura y entrenamiento

El modelo es un fine-tuning estandar de `distilroberta-base` (RoBERTa destilado, 6 capas, 82 M de parametros) con una cabeza lineal de token classification sobre 9 etiquetas BIO. No hay destilacion desde un teacher en esta version: el autor indica explicitamente "plain fine-tuning with human labels (no teacher model, no distillation)", con el nombre interno de proyecto `B_noFIN_plain`. El entrenamiento se realizo con el script `training/distill.py` usando `--alpha 1.0` (solo etiquetas gold) y `--sources conll2003,wnut2017,btc`, durante 4 epocas, batch 32, learning rate 5e-5, AdamW, maximo 128 tokens, precision mixta y una unica GPU Colab T4.

Los datos de entrenamiento suman 21.197 frases de tres corpus publicos mapeados a un unico conjunto de etiquetas: CoNLL-2003 (12.589 frases de noticias Reuters, etiquetas PER/ORG/LOC/MISC tal cual), WNUT-2017 (2.296 frases de redes sociales y foros, con mapeo person->PER, corporation/group->ORG, location->LOC, product/creative-work->MISC) y Broad Twitter Corpus (6.312 tuits, PER/ORG/LOC tal cual). Antes de entrenar se eliminaron 326 frases de CoNLL y 10 de BTC que aparecian en los test sets reportados (exactas o tras quitar URLs, menciones y puntuacion). El dataset financiero FIN se excluyo deliberadamente por no poder verificar su licencia original, de ahi el sufijo "noFIN". La validacion para elegir checkpoint uso 1.997 frases de validacion de WNUT-2017 y BTC.

La innovacion tecnica destacable es el **case augmentation**: en cada epoca cada frase se presenta en su forma original (65 %), todo en minusculas (30 %) o todo en mayusculas (5 %), de modo que el modelo tolera texto escrito sin mayusculas. Se hicieron tres entrenamientos con semillas 0, 1 y 2; los pesos publicados corresponden a la semilla 1, elegida por F1 de validacion.

## Capacidades

- Reconocimiento de entidades nombradas en ingles con cuatro tipos: PER (personas), ORG (organizaciones), LOC (localizaciones) y MISC (miscelanea).
- Etiquetado a nivel de token con formato BIO y agregacion de entidades (compatible con `aggregation_strategy="first"` del pipeline de transformers).
- Robustez ante texto sin mayusculas o todo en mayusculas gracias al case augmentation.
- Buen rendimiento en texto web informal: correos, resenas, foros, tuits y respuestas (evaluado en English Web Treebank, WNUT-2017 y BTC).
- Compatibilidad drop-in con `dslim/bert-base-NER`: mismo orden de etiquetas, por lo que puede sustituirlo sin cambios en codigo.
- Integracion nativa en el Language Annotation Tool (UPES) como modelo por defecto, con fallback automatico a `dslim/bert-base-NER` si no se puede descargar.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking: es exclusivamente un clasificador de tokens.
- Capacidad multilingue: nula; solo ingles.

## Casos de uso

- **Anonimizacion y seudonimizacion de PII en texto libre**: el modelo detecta PER, LOC y ORG en correos y documentos, lo que permite enmascarar nombres antes de almacenar o enviar texto a otros sistemas. Es adecuado por su buen F1 en PER (0,862 en EWT) y su bajo coste computacional.
- **Enriquecimiento de CRM y correo electronico**: extraer automaticamente personas y empresas mencionadas en hilos de correo para poblar fichas de contacto. El modelo esta entrenado con datos de emails (EWT) y funciona en CPU, por lo que se puede desplegar en el backend sin GPU.
- **Moderacion y analisis de redes sociales**: identificar personas y lugares en tuits y posts de foro para tareas de monitorizacion. Su F1 de 0,792 en BTC (nombres) frente a 0,401 de bert-base-NER lo hace especialmente indicado en este dominio ruidoso.
- **Preprocesado para pipelines de RAG o busqueda**: etiquetar entidades en documentos antes de indexarlos, de modo que las consultas puedan filtrar por persona, organizacion o lugar. La ventana de 128 tokens obliga a trocear en frases o bloques de ~800 caracteres, algo trivial en un pipeline de ingestion.
- **Anotacion asistida en herramientas de etiquetado**: como modelo por defecto del Language Annotation Tool, pre-etiqueta corpus en ingles para que anotadores humanos corrijan, acelerando la creacion de datasets NER.
- **Extraccion de entidades en noticias y boletines**: CoNLL-2003 (Reuters) es el corpus mayoritario de entrenamiento, por lo que el modelo rinde bien en texto periodistico para tareas de resumen o generacion de metadatos.
- **Deteccion de menciones en soporte al cliente**: extraer nombres de productos, empresas y ubicaciones de tickets y conversaciones para enrutamiento automatico, aprovechando su velocidad en CPU (1,4x-2x mas rapido que bert-base-NER).

## Benchmarks y rendimiento

F1 estricto a nivel de entidad (tipo y ambos limites exactos), solo PER/ORG/LOC, con intervalos bootstrap del 95 %.

**English Web Treebank (UNER, 2.077 frases; ningun modelo entrenado en el):**

| Modelo | F1 estricto |
|---|---|
| `dslim/bert-base-NER` | 0,703 [0,674; 0,729] |
| Este modelo, semillas 0 / 1 / 2 | 0,755 / 0,772 / 0,760; media 0,762 +- 0,009 |
| Diferencia vs bert-base-NER por semilla (pareado, IC 95 %) | +0,052 [+0,027; +0,075]; +0,069 [+0,044; +0,095]; +0,057 [+0,035; +0,081] |
| `Jean-Baptiste/roberta-large-ner-english` (355 M, referencia) | 0,793 [0,771; 0,816] |

**Desglose por tipo (semilla 1, EWT):** PER 0,862 (P 0,835, R 0,891); ORG 0,604 (P 0,572, R 0,640); LOC 0,818 (P 0,771, R 0,871). Organizaciones es el tipo mas debil.

**Redes sociales (solo nombres, media +- sd de tres semillas):**

| Test set | Este modelo | bert-base-NER |
|---|---|---|
| WNUT-2017 (1.287 frases), solo nombres | 0,590 +- 0,015 | 0,493 (puntuacion estandar; solo nombres no registrado) |
| WNUT-2017, puntuacion estandar | 0,483 +- 0,012 | 0,493 |
| BTC (2.000 tuits), solo nombres | 0,792 +- 0,007 | 0,401 (puntuacion estandar) |

## Requisitos de hardware

- **VRAM estimada para inferencia**: ~0,33 GB en fp32 (82 M parametros x 4 bytes); ~0,16 GB en fp16. Cabe holgadamente en cualquier GPU consumer.
- **GPU recomendadas**: cualquier GPU con al menos 2 GB de VRAM sirve; no requiere A100 ni H100. Una T4, RTX 3060 o incluso una GTX 1650 son suficientes.
- **CPU**: el autor reporta que es 1,4x-2x mas rapido que `dslim/bert-base-NER` en CPU de portatil, y 2,3x-2,9x mas rapido con la build ONNX (salida identica). Es viable en CPU para throughput moderado.
- **Opciones de despliegue**: pipeline `ner` de transformers; ONNX Runtime (build mencionada por el autor); servidores compatibles con endpoints de Hugging Face (`endpoints_compatible` en los tags). No se mencionan integraciones especificas con vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a modelos generativos, no a token classification).
- **Latencia y throughput**: no se publican numeros absolutos de latencia o throughput, solo los ratios relativos frente a bert-base-NER indicados arriba.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 EWT | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **Este modelo** (`distilroberta-ner-english-b-nofin`) | 82 M | 128 tokens | 0,762 +- 0,009 | Apache-2.0 | Hugging Face (23 descargas) |
| `dslim/bert-base-NER` | ~108 M | 512 tokens (BERT-base) | 0,703 | Apache-2.0 | Hugging Face (muy popular) |
| `Jean-Baptiste/roberta-large-ner-english` | 355 M | 512 tokens (RoBERTa-large) | 0,793 | no disponible en la informacion | Hugging Face |

El modelo se situa entre bert-base-NER (mejor F1, mas pequeno y rapido) y roberta-large-ner-english (mejor F1 absoluto, pero 4x mas grande). Su ventaja frente a bert-base-NER es clara en dominios web y redes sociales; su desventaja es el contexto de 128 tokens frente a los 512 de los BERT/RoBERTa estandar, y un F1 de ORG notablemente inferior.

## Limitaciones y advertencias

- **Idioma**: solo ingles. No se ha probado en texto no ingles.
- **Dominios no cubiertos**: el autor advierte que nunca se probo en texto legal ni medico.
- **Organizaciones**: ORG es el tipo mas debil (F1 0,604 en EWT, P 0,572), con riesgo de falsos positivos y negativos en nombres de empresas.
- **Contexto corto**: 128 tokens de entrenamiento; para documentos largos hay que trocear en frases o bloques de ~800 caracteres, lo que puede partir entidades a caballo entre fragmentos.
- **Rendimiento en WNUT-2017 estandar**: 0,483 frente a 0,493 de bert-base-NER, ligeramente por debajo con la puntuacion estandar (aunque muy por encima con la puntuacion "solo nombres", 0,590 vs 0,493). Conviene elegir la metrica adecuada al caso.
- **Sesgos**: no se documentan analisis de sesgo en la informacion disponible. Al entrenarse con noticias Reuters, tuits y foros, puede heredar sesgos de representacion de esos corpus (por ejemplo, sobrerrepresentacion de entidades occidentales o de ciertos paises).
- **Alucinacion**: al ser un clasificador de tokens, no genera texto; el riesgo equivalente es etiquetar como entidad fragmentos que no lo son (falsos positivos), especialmente en texto sin mayusculas o muy ruidoso.
- **Licencia**: Apache-2.0 permite uso comercial, pero el modelo base `distilroberta-base` tambien es Apache-2.0, por lo que no hay restricciones adicionales conocidas.
- **Madurez**: 23 descargas y 0 likes en el momento de la ficha; es un modelo reciente (creado el 2026-12-02) sin validacion independiente por parte de la comunidad.
- **Exclusion de FIN**: no se entreno con el dataset financiero por problemas de licencia, por lo que no debe esperarse buen rendimiento en contratos financieros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muskan-424/distilroberta-ner-english-b-nofin
- Modelo base: https://huggingface.co/distilbert/distilroberta-base
- Repositorio del Language Annotation Tool (UPES): https://github.com/Astha222/Language-Annotation-Tool-with-NER-and-ML-Translation
- Dataset CoNLL-2003 (tner): https://huggingface.co/datasets/tner/conll2003
- Dataset WNUT-2017 (tner): https://huggingface.co/datasets/tner/wnut2017
- Dataset Broad Twitter Corpus (tner): https://huggingface.co/datasets/tner/btc
- Modelo de referencia `dslim/bert-base-NER`: https://huggingface.co/dslim/bert-base-NER
- Modelo de referencia `Jean-Baptiste/roberta-large-ner-english`: https://huggingface.co/Jean-Baptiste/roberta-large-ner-english
