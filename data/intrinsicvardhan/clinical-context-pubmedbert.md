# intrinsicvardhan/clinical-context-pubmedbert

## Resumen

Clinical context classifier (PubMedBERT, entity markers) es un modelo de clasificacion de texto en ingles desarrollado por el usuario de Hugging Face intrinsicvardhan, afinado sobre el encoder biomedicalo microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract-fulltext. Dado un fragmento de texto clinico y el span de caracteres de una entidad biomedica (por ejemplo, "chest pain"), el modelo predice su estado de asercion: presente, ausente (negada) o incierta (hedged o posible). Tiene ~109,5 millones de parametros (BERT-base) y resuelve un problema clasico de NLP clinico: la deteccion de negacion y atribucion de contexto, que hasta ahora solia abordarse con reglas de tipo ConText.

Es relevante por su evaluacion rigurosa: el autor congela el plan de evaluacion antes de puntuar un test held-out de 1.786 ejemplos en 30 documentos no vistos, y reporta +0,188 de macro-F1 (95% CI +0,080 a +0,276) frente a reglas ConText extendidas. El modelo se distribuye como safetensors y como exportacion ONNX, y se carga mediante un modulo PyTorch propio del paquete `clinical-insights-pipeline`, no via `transformers.AutoModel`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (encoder transformer), con marcadores de entidad `[E]`/`[/E]` y cabecera lineal sobre el estado oculto en `[E]` |
| Parametros totales | 109.486.083 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | max_length 192 tokens (recorte centrado en la entidad) |
| Tipos de cuantizacion | No disponible (el Hub indica una variante cuantizada del modelo base en los tags) |
| Idiomas soportados | Ingles (en) |
| Licencia | cc-by-4.0 (pesos); paquetes y codigo del proyecto, MIT |
| Formato de pesos | safetensors; exportacion ONNX (`model.onnx` + `model.onnx.data` + tokenizer) |

## Arquitectura y entrenamiento

El modelo es un BERT-base biomedicalo (BiomedBERT-base-uncased-abstract-fulltext, licencia MIT) afinado para clasificacion de tres clases. El tratamiento de la entidad es por insercion de marcadores: el texto se tokeniza con marcadores `[E]` y `[/E]` alrededor del span, y la prediccion lee el estado oculto en la posicion `[E]` para pasarlo por una capa lineal. El modulo de inferencia es un classifier PyTorch de ~100 lineas dentro del paquete del proyecto (`clinical_insights.context.model`), lo que exige instalarlo en vez de usar `AutoModel`. El checkpoint publica `model.safetensors`, `config.json` (etiquetas, max_length y config del encoder) y `tokenizer.json` (tokenizador PubMedBERT mas los tokens `[E]` y `[/E]`).

Datos: MACCROBAT2020, 200 informes de caso clinico en ingles anotados en brat (figshare, DOI 10.6084/m9.figshare.9764942.v2, licencia CC BY 4.0). Un ejemplo por evento anotado; la etiqueta proviene del atributo POLARITY (NEG → absent; UNCERTAIN/MAYBE_POS/MAYBE_NEG → uncertain; ausencia → present). Particion por documento (ningun informe en dos splits). Entrenamiento: 8.979 ejemplos en scope (8.045 present, 770 absent, 164 uncertain). Configuracion: AdamW, lr 3e-05, batch 16, max length 192, 4 epocas, seed 0, seleccion del mejor macro-F1 de dev (epoca 4), una ejecucion en Tesla T4 en 258 s. Los tipos de entidad que nunca son negados o inciertos en train (Date, Duration, Lab_value, Outcome, Time) quedan fuera de alcance.

## Capacidades

- Clasificacion de estado de asercion en tres clases: present, absent (negacion) y uncertain (hedging o posibilidad).
- Funciona a nivel de entidad, localizando el span de caracteres en la oracion y prediciendo el contexto del termino.
- Deteccion de negacion sin palabras clave explicitas: recall de absent 0,806 cuando no hay un termino de negacion clasico cerca, frente a 0,514 de reglas ConText extendidas (n=72).
- Clasificacion de negacion en texto clinico en ingles (informes de caso, notas medicas).
- Inferencia en solo CPU verificada (torch 2.16.0+cpu) y exportacion ONNX para despliegue ligero.
- No soporta tool calling, agentes, multimodalidad, codigo ni conversacion multi-turno: es un clasificador discriminativo.

## Casos de uso

- Extraccion estructurada de hallazgos clinicos: identificar si un sintoma o diagnostico mencionado en una nota se afirma presente o se niega, util para poblar historiales y bases de datos clinicas.
- Post-procesado de sistemas de NER biomedicalo: enriquecer las entidades detectadas por un tagger previo con su estado de asercion, reduciendo falsos positivos en cribados.
- Analisis retrospectivo de corpus de case reports: clasificar automaticamente la polaridad de eventos anotados en MACCROBAT o colecciones comparables para estudios epidemiologicos o de calidad asistencial.
- Deteccion de hedging y lenguaje probabilistico: marcar como inciertas afirmaciones formuladas como "suspicious for" o "possible", relevante en investigacion de incertidumbre diagnóstica.
- Pipeline de vigilancia de eventos adversos: detectar menciones de farmacos o efectos adversos negados frente a afirmados en informes, para priorizar revisiones manuales.
- Componente de verificacion en sistemas de extraccion de informacion clinica: comparar contra reglas ConText y usar el modelo como capa de mayor precision (macro-F1 0,826 en test frente a 0,638 de las reglas extendidas).
- Fine-tuning sobre datos propios: la curva de aprendizaje muestra que con 1.000-2.000 ejemplos se superan las reglas (macro-F1 0,792-0,796 en dev) y con 500 se igualan (0,724), por lo que sirve como punto de partida para nuevos dominios clinicos.

## Benchmarks y rendimiento

Resultados en test (1.786 ejemplos en scope, 30 documentos no vistos), puntuados una sola vez tras congelar plan y reglas:

| Metodo | Macro-F1 test | IC 95% | Absent F1 | Uncertain F1 |
|---|---|---|---|---|
| Siempre "present" | 0.315 | 0.310–0.319 | 0.000 | 0.000 |
| Reglas ConText (medspaCy defaults) | 0.577 | 0.514–0.659 | 0.655 | 0.118 |
| Reglas ConText extendidas | 0.638 | 0.572–0.713 | 0.721 | 0.227 |
| Este modelo | 0.826 | 0.758–0.885 | 0.879 | 0.615 |

Diferencia primaria pre-registrada frente a reglas extendidas: +0,188 macro-F1 (IC 95% +0,080 a +0,276); accuracy 0,967.

Resultados en dev (1.748 ejemplos en scope):

| Etiqueta | Precision | Recall | F1 | Soporte |
|---|---|---|---|---|
| present | 0.991 | 0.988 | 0.989 | 1605 |
| absent | 0.878 | 0.923 | 0.900 | 117 |
| uncertain | 0.692 | 0.692 | 0.692 | 26 |

Macro-F1 dev 0,861 (media de 3 seeds: 0,855; rango 0,846–0,861); accuracy dev 0,979. Comparativa dev: siempre "present" 0,319; ConText default 0,594; ConText extendido 0,682; este modelo 0,861 (diferencia pareada +0,178, IC 95% +0,104 a +0,264). Verificacion de exportacion: al recargar el safetensors en CPU, el modelo coincide con las predicciones dev del entrenamiento en el 100,00% de los ejemplos (macro-F1 0,861).

## Requisitos de hardware

- Inferencia en CPU viable: se ha verificado la ejecucion en CPU con torch 2.16.0+cpu y el export ONNX permite despliegue sin GPU.
- VRAM estimada en fp16: ~220 MB para los 109,5 M de parametros, mas activaciones; en fp32 ~440 MB. Cabe holgadamente en cualquier GPU consumer.
- GPUs objetivo: cualquier GPU moderna (Tesla T4, RTX 4090, A100, H100) y, por tamaño, tambien GPUs consumer de gama baja (GTX 1660, RTX 3060 o inferior) para batch pequeno.
- Entrenamiento observado en Tesla T4 en 258 s (1 epoca? no; 4 epocas totales, seed 0); reentrenar en una T4 o similar es trivial.
- Opciones de despliegue: el paquete propio `clinical-insights-pipeline` (instalacion via pip desde git), exportacion ONNX (`onnx/model.onnx` + `model.onnx.data`) para runtime ONNX, y la libreria de inferencia standard de PyTorch. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no es un modelo generativo).
- Latencia y throughput: no disponibles en la informacion proporcionada; con 192 tokens de max length y 109 M de parametros se espera inferencia de milisegundos en CPU y microsegundos en GPU, pero no hay medicion publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clinical-context-pubmedbert | 109,5 M | 192 tokens | Macro-F1 test 0.826; dev 0.861 | CC BY 4.0 | HF safetensors + ONNX |
| Reglas ConText (medspaCy) | No aplica (reglas) | No aplica | Macro-F1 test 0.577; dev 0.594 | Codigo abierto (medspaCy) | Paquete Python |
| Reglas ConText extendidas (autor) | No aplica (reglas) | No aplica | Macro-F1 test 0.638; dev 0.682 | Proyecto MIT | Repositorio del proyecto |
| BiomedBERT-base (modelo base) | ~110 M | 512 tokens (BERT-base) | No es clasificador de asercion por si mismo | MIT | HF |
| Otros clasificadores de negacion clinica | No disponibles en la informacion | No disponible | No disponibles | No disponible | No disponible |

## Limitaciones y advertencias

- Artefacto de investigacion: el propio autor indica que no es para decisiones clinicas.
- Dominio restringido a informes de caso clinico en ingles (MACCROBAT2020); el rendimiento puede degradarse en otros generos (notas de urgencias, historia clinica electronica real, texto en otros idiomas).
- Tipos de entidad fuera de alcance: Date, Duration, Lab_value, Outcome y Time, por no presentar casos negados o inciertos en train.
- Clase minoritaria: el split dev tiene solo 26 ejemplos de "uncertain", con F1 0,692 y recall igual; la incertidumbre es la clase mas debil (F1 test 0,615).
- Sesgo de clase fuerte: 92% de los ejemplos dev son "present"; la accuracy alta (0,979) no es una metrica representativa, hay que usar macro-F1.
- Datos de entrenamiento pequenos (8.979 ejemplos, 200 documentos) con evaluacion en 30 documentos; los intervalos de confianza son amplios en test (0,758–0,885).
- El modelo no es compatible con `transformers.AutoModel`; hay que usar el modulo del proyecto (dependencia extra).
- Licencia CC BY 4.0 en pesos: permite uso comercial con atribucion; el codigo del proyecto es MIT, pero el dataset MACCROBAT2020 es CC BY 4.0.
- Riesgo de alucinacion no aplica como generador, pero si de clasificaciones erroneas en spans ambiguos o mal delimitados; el modelo depende de que el span de caracteres sea correcto.
- No hay garantia de comportamiento en entidades no vistas o de spans solapados; la evaluacion solo cubre entidades en scope.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/intrinsicvardhan/clinical-context-pubmedbert
- Modelo base BiomedBERT: https://huggingface.co/microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract-fulltext
- Repositorio del proyecto (codigo, experimentos y evaluacion): https://github.com/aadityadas-procDNA/clinical-insights-pipeline
- Dataset MACCROBAT2020 (figshare): https://doi.org/10.6084/m9.figshare.9764942.v2
