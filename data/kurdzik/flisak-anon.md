# Kurdzik/flisak-anon

## Resumen
flisak-anon es un modelo de reconocimiento de entidades nombradas (NER) especializado en la deteccion de nombres de personas en correos electronicos y textos breves en polaco, desarrollado por Mateusz Kurdziel para la funcion de anonimizacion del sistema de gestion documental Flisak. Se construye sobre clarin-pl/FastPDN, un modelo basado en HerBERT (12 capas, tamano oculto 768) entrenado originalmente con el corpus KPWr-NER, y anade un fine-tuning especifico sobre correo sintetico para cubrir las formas que FastPDN no detecta: vocativos, diminutivos, nombres en minuscula y firmas.

La motivacion es que FastPDN funciona bien en prosa formal pero falla en las formas propias del correo: pierde terminaciones en vocativos ("Krzysztofie" -> "Krzyszto"), no detecta diminutivos como "aniu", fragmenta nombres compuestos ("Mate | uszem") y deja partes de firmas en mayuscula sin anonimizar. flisak-anon mantiene byte a byte la arquitectura, las 165 etiquetas, la configuracion y el tokenizador de FastPDN, por lo que es un reemplazo directo sin cambios de codigo.

El modelo se disena como segunda etapa de una pipeline de anonimizacion en dos fases: primero una capa de expresiones regulares sustituye correos, telefonos, PESEL, IBAN y documentos por placeholders (`<EMAIL_1>`, `<PHONE_1>`); despues este modelo localiza nombres de personas y los sustituye por `<PERSON_n>`, numerados de forma consistente por peticion. Su relevancia actual radica en la combinacion de precision muy alta sobre textos de negocio simulados y una mejora sustancial en el test publico de KPWr-NER.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `BertForTokenClassification` (HerBERT base, 12 capas, tamano oculto 768) |
| Parametros totales | no disponible (el autor indica que el recuento de parametros no esta verificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo de 1.0 GB; formatos de pesos no detallados) |
| Idiomas soportados | Polaco; un cuarto del correo sintetico de entrenamiento esta en ingles, pero solo se evaluo polaco |
| Licencia | CC BY 4.0 |
| Formato de pesos | Pesos de transformers/PyTorch (repositorio de 1.0 GB) |

## Arquitectura y entrenamiento
El modelo reutiliza integramente la arquitectura de clarin-pl/FastPDN, que a su vez deriva de allegro/herbert-base-cased. Se trata de un transformer BERT base con 12 capas y dimension oculta de 768 configurado para clasificacion de tokens con 165 etiquetas. La unica diferencia respecto a FastPDN son los pesos; configuracion, tokenizador y etiquetas son identicos, lo que garantiza compatibilidad total con la pipeline `token-classification` de transformers.

El entrenamiento combina correo sintetico en polaco e ingles disenado explicitamente para contener las formas problematicas (vocativos, diminutivos, nombres en minuscula, firmas en mayuscula) con un "replay" del corpus KPWr-NER para conservar el comportamiento general de FastPDN. Todo texto de entrenamiento paso primero por la etapa de regex, de modo que el modelo aprende a detectar nombres junto a placeholders como `<EMAIL_1>`. No se documentan detalles como numero total de tokens, esquema de optimizacion ni si se uso RLHF/DPO; el autor no los proporciona.

## Capacidades
- Deteccion de nombres de personas en polaco con spans exactos, en cuatro etiquetas de persona heredadas de FastPDN.
- Manejo de vocativos y otras formas flexivas ("Krzysztofie", "pani Krygier") que FastPDN truncaba.
- Deteccion de nombres en minuscula y diminutivos ("hej aniu").
- Deteccion de nombres en firmas en mayuscula sin fragmentarlos.
- Funcionamiento tanto sobre texto con placeholders (`<EMAIL_1>`) como sobre texto plano.
- Capacidad de dejar legibles entidades derivadas de nombres propios (empresas, calles, marcas, instituciones) como "Kowalski Sp. z o.o.", "ul. Jana Pawla II" o "Makita".
- Etiquetado de tokens con pipeline `transformers` usando `aggregation_strategy="simple"` y `stride=64`.
- No incluye tool calling, agentes, vision, audio, modo razonamiento ni capacidades multilingues mas alla de polaco e ingles no evaluado.

## Casos de uso
- Anonimizacion de correo corporativo antes de reenviar o almacenar: el modelo detecta nombres y los sustituye por `<PERSON_n>`, de modo que un revisor puede distinguir a dos personas distintas a lo largo de un hilo.
- Cumplimiento de RGPD en sistemas de gestion documental (como Flisak): la pipeline de dos etapas elimina datos personales identificables antes de que el texto pase a indexacion, busqueda o exportacion.
- Enmascarado de firmas y saludos en bandejas de correo: al cubrir vocativos y diminutivos, reduce las fugas tipicas de una NER generica en texto informal.
- Procesamiento previo a entrenamiento o evaluacion de modelos: permite generar corpus de correo despersonalizados sin perder la estructura del hilo ni la coherencia entre personas.
- Analitica de correo y soporte al cliente: anonimizar el hilo antes de enviarlo a un sistema de analisis o a un proveedor externo, manteniendo la trazabilidad por placeholder.
- Servicio de API de anonimizacion: desplegando el repositorio `flisak-anon-inference` (Apache 2.0), que ya sirve esta pipeline con la etapa de regex incluida.
- Limpieza de conjuntos de datos personales en entornos de investigacion con textos en polaco: al apoyarse en KPWr-NER, mantiene un rendimiento razonable sobre prosa general, no solo en correo.

## Benchmarks y rendimiento
Datos declarados por el autor en el model-index; ninguna de las metricas aparece como verificada.

| Tarea | Dataset (split test) | Metrica | Valor |
|---|---|---|---|
| Deteccion de nombres de persona | Synthetic Polish/English business mail, test v2 | Precision (span exacto) | 0,9994 |
| Deteccion de nombres de persona | Synthetic Polish/English business mail, test v2 | Recall (span exacto) | 0,9996 |
| Deteccion de nombres de persona | Synthetic Polish/English business mail, test v2 | F1 (span exacto) | 0,9995 |
| Deteccion de nombres de persona | KPWr-NER (n82), test, rev. a20247f... | Precision (span exacto) | 0,907 |
| Deteccion de nombres de persona | KPWr-NER (n82), test, rev. a20247f... | Recall (span exacto) | 0,958 |
| Deteccion de nombres de persona | KPWr-NER (n82), test, rev. a20247f... | F1 (span exacto) | 0,932 |

La model card anade dos cifras agregadas sin tabla asociada: la proporcion de caracteres de nombre que quedan legibles en el test de correo sintetico baja del 2,31% al 0,003%, y el F1 de persona en KPWr-NER sube de 0,682 (FastPDN) a 0,932. El resto de etiquetas heredadas de FastPDN no se evaluo.

## Requisitos de hardware
- VRAM estimada: no disponible de forma verificada. El autor advierte que el recuento de parametros no esta comprobado y no se deben inferir tamanos de pesos ni VRAM a partir de el.
- GPU recomendadas: no disponible explicitamente; al ser un BERT base de 12 capas, el despliegue en GPU consumer es plausible, pero no se han publicado pruebas por el autor.
- Cabe en GPU consumer: no confirmado en la documentacion disponible.
- Opciones de despliegue: pipeline `token-classification` de transformers; el autor recomienda `aggregation_strategy="simple"` y `stride=64`. Existe un servicio API en `flisak-anon-inference` (Apache 2.0). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Licencia | Disponibilidad | Rendimiento de persona |
|---|---|---|---|---|---|
| flisak-anon | BERT base (HerBERT, 12 capas, 165 etiquetas) | no disponible | CC BY 4.0 | Hugging Face | F1 0,932 (KPWr-NER) y 0,9995 (correo sintetico) |
| clarin-pl/FastPDN | BERT base (HerBERT, mismo cabezal y etiquetas) | no disponible | no disponible en esta informacion | Hugging Face | F1 0,682 en KPWr-NER segun el autor |
| allegro/herbert-base-cased | BERT base (HerBERT, modelo base) | no disponible | no disponible en esta informacion | Hugging Face | no evaluado para NER de personas |
| Otros NER polacos tipo KPWr-NER | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- El modelo solo detecta nombres de personas; correos, telefonos, PESEL, cuentas e IBAN dependen de la capa de regex externa.
- Las etiquetas heredadas de FastPDN (lugares, organizaciones, etiqueta de telefono `nam_num_phone` y resto) no se evaluaron; su precision es desconocida porque solo se mantenian mediante replay de KPWr-NER y, en cuatro casos, negativos duros sinteticos.
- No detecta direcciones postales personales (calle y numero).
- No esta pensado para detectar nombres dentro de direcciones de correo, que debe sustituir la regex al completo.
- No garantiza anonimato: pueden escaparse nombres y hay que revisar la salida donde una fuga sea critica.
- Uso prohibido o fuera de alcance: identificar, perfilar o rastrear personas.
- Idiomas distintos del polaco y el ingles no se han probado; el ingles solo aparece como un cuarto del entrenamiento sintetico y no se evaluo.
- Riesgo de alucinacion: el autor no documenta sesgos concretos ni tasas de falsos positivos fuera de los conjuntos de prueba; los resultados sobre correo sintetico no se pueden extrapolar sin validacion propia.
- La licencia CC BY 4.0 permite uso comercial con atribucion, pero no se han documentado terminos adicionales ni datos cardiicos de procedencia de los pesos derivados de FastPDN.
- Cualquier uso en produccion debe combinar este modelo con la etapa de regex y con controles manuales, dado que el autor no ha verificado las metricas.

## Enlaces
- Hugging Face: https://huggingface.co/Kurdzik/flisak-anon
- Repositorio de inferencia (regex + API, Apache 2.0): https://github.com/Kurdzik/flisak-anon-inference
- Modelo base FastPDN: https://huggingface.co/clarin-pl/FastPDN
- Modelo original HerBERT: https://huggingface.co/allegro/herbert-base-cased
- Dataset de evaluacion KPWr-NER: https://huggingface.co/datasets/clarin-pl/kpwr-ner
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
