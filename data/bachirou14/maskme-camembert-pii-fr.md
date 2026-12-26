# bachirou14/maskme-camembert-pii-fr

## Resumen

Maskme es un modelo de deteccion de datos personales (PII) en frances basado en un fine-tuning completo de CamemBERT-base (almanach/camembert-base), con 110.041.357 parametros. Lo desarrolla el autor de Hugging Face bachirou14 (repositorio GitHub IngenieurKonate/Maskme) y su proposito es localizar entidades personales en texto frances para enmascararlas antes de enviar el texto a un LLM.

El modelo cubre 6 categorias mediante etiquetado de tokens en esquema BIO: NOM, TELEPHONE, ADRESSE, DATE_NAISSANCE, EMAIL y MOT_DE_PASSE. Forma parte de un sistema de dos detectores: el modelo neuronal y un detector heuristico basado en expresiones regulares que anade 7 categorias de formato fijo (IBAN, CARTE_BANCAIRE, IP, CLE_API, CRYPTO, PIN, PASSEPORT) y refuerza e-mails y contrasenas. Juntos cubren 13 categorias.

Es relevante para flujos de privacidad en produccion: permite anonimizar prompts antes de enviarlos a APIs de terceros o a modelos alojados, con un rappel de masquage del 99,3 % de caracteres personales en el test manual del autor. El modelo esta entrenado con datasets sinteticos multilingues de PII (ai4privacy/pii-masking-200k y gretelai/synthetic_pii_finance_multilingual) y su licencia es la ai4privacy-license, no una licencia abierta estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (CamemBERT-base, RoBERTa adaptado a frances) para token classification (NER) |
| Parametros totales | 110.041.357 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (limite de CamemBERT; la model card recomienda stride=128 para textos mas largos) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no se documentan versiones cuantizadas) |
| Idiomas soportados | fr (frances) |
| Licencia | ai4privacy-license (licencia "other", enlazada al dataset ai4privacy/pii-masking-200k) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Maskme es un fine-tuning completo (no adaptadores) de CamemBERT-base orientado a token classification con esquema BIO (`B-`, `I-`, `O`). La cabeza de clasificacion emite etiquetas para 6 categorias de PII, con 110 millones de parametros totales y un tamano de repositorio de 0,4 GB. No se documenta en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion detallada del dataset, ni si se aplicaron tecnicas de RLHF o DPO; en un encoder de clasificacion de tokens como este, el ajuste se realiza tipicamente con perdida de entropia cruzada supervisada sobre secuencias etiquetadas.

Los datos de entrenamiento citados son dos datasets sinteticos de PII: ai4privacy/pii-masking-200k y gretelai/synthetic_pii_finance_multilingual. El modelo se combina con un detector heuristico independiente (`rules_detector.py`) que aplica validaciones estructurales: control modulo 97 para IBAN, clave de Luhn para tarjetas bancarias, validez de direcciones IP, suma de comprobacion para criptodirecciones y proximidad de palabras clave para PIN y pasaporte. En caso de solapamiento entre ambos detectores, la regla prevalece sobre el modelo, lo que reduce los falsos positivos en formatos fijos.

## Capacidades

- Deteccion de entidades personales en frances con contexto: nombres, telefonos, direcciones, fechas de nacimiento, correos electronicos y contrasenas.
- Distincion contextual entre fechas de nacimiento y fechas de reunion (una fecha de reunion no se etiqueta como DATE_NAISSANCE).
- Etiquetado a nivel de token con esquema BIO y salida compatible con el pipeline `token-classification` de transformers (`aggregation_strategy="simple"`).
- Fragmentacion de textos largos con solapamiento (`stride=128`) para cubrir documentos de mas de 512 tokens.
- Combinacion con deteccion heuristica de 7 categorias adicionales de formato fijo: IBAN, tarjeta bancaria, IP, clave API, cripto, PIN y pasaporte.
- No soporta generacion de texto, tool calling, function calling, razonamiento multi-paso, agentes, vision ni audio: es un modelo exclusivamente de clasificacion de tokens.
- Capacidad multilingue limitada al frances (etiqueta de idioma fr).

## Casos de uso

- Anonimizacion de prompts antes de enviarlos a un LLM externo: el modelo enmascara nombres, telefonos, direcciones, fechas de nacimiento y correos en el texto frances con un rappel de masquage del 92,3 % en modelo solo y del 99,3 % con el sistema completo, evitando la fuga de datos personales a terceros.
- Atencion al cliente con registros de conversacion: permite preprocesar transcripciones en frances para eliminar PII antes de almacenarlas o analizarlas con herramientas de analitica, manteniendo utilidad del texto para revision humana.
- Cumplimiento de RGPD en pipelines de datos: como paso previo a la ingesta de documentos en un data lake o en un sistema de busqueda, se aplica el detector sobre textos franceses para enmascarar entidades personales y dejar trazabilidad del proceso.
- Procesamiento de correos y formularios: deteccion de e-mail y contrasena en cuerpo de mensajes, reforzada con el detector heuristico que alcanza F1 de 0,981 en el subconjunto de contrasenas y correos.
- Redaccion segura de documentos legales o medicos: anonimizacion de informes en frances antes de compartirlos con proveedores externos o de enviarlos a modelos de resumen.
- Filtrado previo en sistemas de logging y observabilidad: antes de enviar logs de aplicacion a plataformas de terceros, se detectan telefonos, correos, IPs y claves API mediante el sistema combinado.
- Evaluacion de modelos de privacidad y benchmarking interno: como referencia de partida para comparar detectores de PII en frances o para construir un conjunto de pruebas etiquetado manualmente.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card. La metrica de deteccion considera correcta una entidad si coinciden exactamente los limites y la categoria; el "rappel de masquage" es la fraccion de caracteres personales cubiertos por alguna deteccion, independientemente de la categoria.

| Conjunto de test | Detector | Precision | Recall | F1 | Rappel de masquage |
|---|---|---|---|---|---|
| Test manual, 13 categorias | Sistema completo | 0,948 | 0,982 | 0,965 | 0,993 |
| Test manual, 6 categorias | Modelo solo | 0,849 | 0,884 | 0,866 | 0,923 |
| Test manual, 6 categorias | Sistema completo | 0,920 | 0,968 | 0,944 | 0,985 |
| Test, 6 categorias | Modelo solo | 0,963 | 0,980 | 0,971 | 0,989 |
| Test, 6 categorias | Sistema completo | 0,949 | 0,979 | 0,964 | 0,990 |
| Contrasenas y correos | Modelo solo | 0,778 | 0,259 | 0,389 | 0,344 |
| Contrasenas y correos | Sistema completo | 1,000 | 0,963 | 0,981 | 0,978 |

El conjunto de test descrito en la model card contiene 6.638 textos (la informacion proporcionada se corta en ese punto). No se publican resultados en benchmarks generales como MMLU, HumanEval o GSM8K, que no aplican a un modelo de clasificacion de tokens.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 440 MB para los pesos (0,4 GB de repositorio) mas overhead de activaciones; en fp16/bf16 entorno a 220-250 MB. Cabe holgadamente en cualquier GPU consumer de 4 GB o mas.
- GPU recomendadas: cualquier GPU capaz de ejecutar transformers con fp16, incluidas RTX 3060, RTX 4090, A10, L4, A100 o H100. No requiere una GPU de datacenter: el modelo tambien funciona en CPU con latencias de decenas de milisegundos por secuencia corta.
- Despliegue: compatible con el pipeline `token-classification` de transformers; no se documenta soporte especifico para vLLM, llama.cpp, Ollama ni TGI (son formatos orientados a generacion, no a clasificacion). El despliegue de referencia es via `transformers` y `huggingface_hub.snapshot_download` para el sistema combinado con reglas.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Categorias PII | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| bachirou14/maskme-camembert-pii-fr | CamemBERT-base | 110 M | 512 tokens | 6 (modelo) / 13 (sistema con reglas) | ai4privacy-license | Hugging Face + GitHub IngenieurKonate/Maskme |
| Modelos CamemBERT-base NER (almanach/camembert-base y derivados) | CamemBERT-base | 110 M | 512 tokens | no disponible (orientados a NER generalista: PER, LOC, ORG, MISC) | MIT | Hugging Face |
| Modelos de PII en ingles basados en RoBERTa/BERT | BERT/RoBERTa | 110-125 M | 512 tokens | no disponible | variable | Hugging Face |

La comparativa con alternativas francesas equivalentes de PII no esta documentada en la informacion disponible; no se dispone de cifras de rendimiento de terceros para confrontar con los resultados del autor.

## Limitaciones y advertencias

- Cobertura limitada a frances; no esta entrenado ni evaluado en castellano u otros idiomas.
- Ventana de 512 tokens: los textos mas largos requieren fragmentacion con solapamiento y pueden producir entidades partidas en los bordes, aunque el sistema combinado del repositorio aplica ajuste de bordes.
- Rendimiento asimetrico en categorias sensibles: en contrasenas y correos el modelo solo alcanza un recall de 0,259 (F1 0,389), muy inferior a la del sistema completo con reglas (F1 0,981). No usar el modelo solo para estas categorias.
- Alucinacion de etiquetas no aplica estrictamente (es clasificacion, no generacion), pero existe riesgo de falsos positivos y falsos negativos en nombres y direcciones fuera del dominio de los datos sinteticos de entrenamiento.
- Sesgos potenciales de los datasets sinteticos multilingues (ai4privacy/pii-masking-200k y gretelai/synthetic_pii_finance_multilingual): la distribucion de nombres, formatos bancarios y telefonos puede estar sesgada hacia determinados paises o formatos franceses.
- Licencia ai4privacy-license en lugar de una licencia abierta estandar: revisar los terminos en el enlace al fichero license.md del dataset ai4privacy/pii-masking-200k antes de un uso comercial. No se garantiza uso comercial libre.
- El rappel de masquage del 99,3 % proviene de un test manual del propio autor; no hay evaluacion independiente ni auditoria externa publicada.
- El repositorio tiene 0 descargas y 0 likes en Hugging Face, lo que indica ausencia de validacion por la comunidad por el momento.
- El modelo no genera texto: no puede sustituir tareas de generacion, resumen ni dialogo, solo enmascarar entidades en la entrada.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/bachirou14/maskme-camembert-pii-fr)
- [Modelo base almanach/camembert-base](https://huggingface.co/almanach/camembert-base)
- [Repositorio GitHub Maskme](https://github.com/IngenieurKonate/Maskme)
- [Detector heuristico rules_detector.py](https://github.com/IngenieurKonate/Maskme/blob/main/src/models/rules_detector.py)
- [Detector CamemBERT camembert_detector.py](https://github.com/IngenieurKonate/Maskme/blob/main/src/models/camembert_detector.py)
- [Detector combinado combined_detector.py](https://github.com/IngenieurKonate/Maskme/blob/main/src/models/combined_detector.py)
- [Dataset ai4privacy/pii-masking-200k](https://huggingface.co/datasets/ai4privacy/pii-masking-200k)
- [Licencia ai4privacy-license](https://huggingface.co/datasets/ai4privacy/pii-masking-200k/blob/main/license.md)
- [Dataset gretelai/synthetic_pii_finance_multilingual](https://huggingface.co/datasets/gretelai/synthetic_pii_finance_multilingual)
