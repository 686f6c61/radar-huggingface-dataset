# jjerphan/plamo-3-translate-gguf

## Resumen

PLaMo 3 Translate 2B es un modelo de traduccion automatica desarrollado por Preferred Networks (PFN) bajo la familia PLaMo, disenado especificamente para traduccion entre pares de idiomas. Esta ficha cubre la version cuantizada en GGUF publicada por jjerphan, que incorpora una importance matrix (imatrix) calculada sobre los prompts reales de Tolka, un interprete de voz offline para telefonos. El modelo base cuenta con 2.878.595.584 parametros y esta orientado a traduccion multilingue entre frances, ingles, ruso, espanol y aleman, cubriendo las 20 direcciones posibles entre estos cinco idiomas.

La relevancia de esta publicacion radica en su enfoque practico: las cuantizaciones Q4_0, Q3_K_M y Q2_K con imatrix permiten ejecutar un modelo de traduccion de casi 2.900 millones de parametros en dispositivos con recursos limitados, incluyendo telefonos moviles, manteniendo una calidad medida con chrF y COMET muy cercana a la de los ficheros oficiales de PFN. La imatrix se calculo especificamente sobre los prompts de Tolka en formato PFML3, con un peso doble para el ruso, lo que refleja un caso de uso real de interpretacion de voz.

El modelo base es `pfnet/plamo-3-translate-2b`, y esta version GGUF se distribuye bajo la licencia PLaMo Community License, gratuita para uso personal y no comercial. El repositorio ocupa 4,4 GB e incluye los ficheros cuantizados, la propia imatrix y la documentacion de licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base PLaMo 3 Translate 2B; detalles de capas y atencion no disponibles) |
| Parametros totales | 2.878.595.584 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la imatrix se calculo con `-c 512`, pero no se especifica la ventana nativa del modelo) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, Q4_0 (con importance matrix); BF16 para conversion |
| Idiomas soportados | Frances (fr), ingles (en), ruso (ru), espanol (es), aleman (de) |
| Licencia | PLaMo Community License (uso personal y no comercial gratuito) |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano de ficheros | Q4_0-imat: 1699 MB; Q3_K_M-imat: 1496 MB; Q2_K-imat: 1226 MB; imatrix: 3,4 MB |
| Version de llama.cpp | b12387 (commit a956a852c) |
| Modelo base | pfnet/plamo-3-translate-2b |

## Arquitectura y entrenamiento

El modelo base es un transformer de 2.878.595.584 parametros especializado en traduccion. La model card de esta version GGUF no detalla la arquitectura interna del modelo base (numero de capas, dimensiones, mecanismo de atencion ni composicion del dataset de entrenamiento original), por lo que esos datos deben consultarse en la model card de `pfnet/plamo-3-translate-2b`. Lo que si se documenta es el proceso de cuantizacion: se convirtio el modelo a BF16 con `convert_hf_to_gguf.py`, se calculo una importance matrix con `llama-imatrix` sobre 1600 prompts (unos 150.000 tokens) en formato PFML3, y se generaron las cuantizaciones Q4_0, Q3_K_M y Q2_K con `llama-quantize --imatrix`.

El corpus de calibracion de la imatrix esta compuesto por prompts de traduccion de Tolka, cada uno seguido de la traduccion de referencia, con aproximadamente un 30% de los prompts incluyendo una frase anterior como contexto. Las frases provienen de los splits dev y train de FLEURS (`google/fleurs`), que no comparten frases con el split de test usado para las puntuaciones. La imatrix cubre las 20 direcciones entre los cinco idiomas, con el ruso ponderado al doble. El autor indica que la imatrix no aporto una mejora medible respecto a los ficheros oficiales de PFN en estos idiomas.

## Capacidades

- Traduccion automatica entre las 20 direcciones posibles de frances, ingles, ruso, espanol y aleman.
- Traduccion con contexto: aproximadamente el 30% de los prompts de calibracion incluian una frase previa como contexto, lo que sugiere soporte para traduccion contextual multi-frase.
- Formato de prompt PFML3 (formato propio de PLaMo para instrucciones de traduccion).
- Ejecucion en llama.cpp, compatible con endpoints y despliegue local.
- Conversacional (tag `conversational` en el repositorio).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Interpretacion de voz offline en telefonos: es el caso de uso original de Tolka, para el que se generaron estas cuantizaciones. El modelo traduce entre los cinco idiomas en el dispositivo sin conexion, gracias al tamano reducido de los ficheros Q2_K (1226 MB) y Q3_K_M (1496 MB).
- Traduccion de documentos y textos en produccion con llama.cpp: las cuantizaciones Q4_0-imat ofrecen la mayor calidad (chrF 61,7 en fr/en/ru, COMET 88,0) con 1699 MB, adecuadas para pipelines de traduccion por lotes.
- Traduccion en tiempo real de subtitulos o transcripciones: el modelo soporta contexto de frase anterior, lo que permite mantener coherencia en traducciones consecutivas de audio o video.
- Aplicaciones de mensajeria multilingue: integracion en clientes de chat que necesiten traducir mensajes entre frances, ingles, ruso, espanol y aleman de forma local, sin enviar datos a servidores externos.
- Despliegue en dispositivos de recursos limitados (Raspberry Pi, moviles de gama media): las cuantizaciones Q2_K y Q3_K_M reducen el modelo a 1,2-1,5 GB, viables en hardware con poca memoria.
- Traduccion especializada en ruso: la imatrix pondera el ruso al doble, lo que puede ser relevante para aplicaciones centradas en ese idioma dentro del conjunto soportado.
- Prototipado e investigacion en traduccion automatica: el formato GGUF y la imatrix publicada permiten reproducir y comparar cuantizaciones con llama.cpp.

## Benchmarks y rendimiento

Las puntuaciones son chrF sobre 50 frases del test set de FLEURS, con la misma herramienta y frases que el README de Tolka (`tools/eval`). Las cifras son la media sobre las seis direcciones entre frances, ingles y ruso, las seis con espanol y las ocho con aleman. Menos de medio punto se considera ruido. COMET es wmt22-comet-da multiplicado por 100 sobre las mismas salidas.

| Fichero | fr/en/ru (chrF) | es (chrF) | de (chrF) | COMET fr/en/ru | Tamano |
|---|---|---|---|---|---|
| pfnet Q4_0 | 61,7 | 55,5 | 59,4 | 88,0 | 1700 MB |
| este Q4_0-imat | 61,7 | 55,6 | 59,3 | 88,0 | 1699 MB |
| pfnet Q3_K_M | 61,5 | 55,6 | 59,5 | 87,9 | 1496 MB |
| este Q3_K_M-imat | 61,8 | 55,5 | 59,3 | 87,8 | 1496 MB |
| pfnet Q2_K | 61,1 | 54,6 | 58,9 | 87,2 | 1226 MB |
| este Q2_K-imat | 61,1 | 55,0 | 58,8 | 87,3 | 1226 MB |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, ya que el modelo esta especializado en traduccion.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB para Q2_K, 1,5 GB para Q3_K_M y 1,7 GB para Q4_0, mas el overhead de llama.cpp y el contexto.
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM libre; el modelo cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, A100 y H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna e incluso en iGPU con memoria compartida suficiente.
- Despliegue: llama.cpp (version b12387 o compatible), con soporte de endpoints; tambien puede ejecutarse en CPU.
- Latencia y throughput: no se publican cifras de latencia ni throughput en la informacion disponible. El caso de uso original (Tolka) es interpretacion de voz en telefonos, lo que sugiere viabilidad en tiempo real en moviles, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | Licencia | Formato | Calidad (chrF fr/en/ru) |
|---|---|---|---|---|---|---|
| plamo-3-translate-2b (Q4_0-imat, esta ficha) | 2,88 B | fr, en, ru, es, de | no disponible | PLaMo Community License | GGUF | 61,7 |
| plamo-3-translate-2b (Q4_0 oficial PFN) | 2,88 B | fr, en, ru, es, de | no disponible | PLaMo Community License | GGUF | 61,7 |
| plamo-3-translate-2b (Q2_K-imat) | 2,88 B | fr, en, ru, es, de | no disponible | PLaMo Community License | GGUF | 61,1 |

No se dispone en la informacion proporcionada de datos sobre otros modelos de traduccion comparables (por ejemplo, NLLB, M2M-100 o Seamless) que permitan una comparativa cruzada con cifras verificadas. La comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- Licencia PLaMo Community License: gratuita para uso personal y no comercial; el uso comercial requiere consultar los terminos de la licencia en el enlace del repositorio.
- Cobertura limitada a cinco idiomas (fr, en, ru, es, de); no soporta otros idiomas.
- La imatrix no aporto mejora medible sobre los ficheros oficiales de PFN en estos idiomas, segun el propio autor; la ventaja practica es la disponibilidad de cuantizaciones con la imatrix publicada y el proceso reproducible.
- Riesgo de alucinacion y errores de traduccion inherente a modelos de este tamano; las puntuaciones chrF en espanol (55,5-55,6) y aleman (58,8-59,5) son inferiores a las de fr/en/ru (61,1-61,8).
- Las puntuaciones se basan en 50 frases de FLEURS; no constituyen una evaluacion exhaustiva de calidad en dominios especializados.
- No se documentan sesgos especificos, pero al ser un modelo entrenado sobre datos no detallados en esta ficha, pueden existir sesgos de dominio y de registro.
- La longitud de contexto nativa no esta documentada; la imatrix se calculo con `-c 512`, lo que no implica que el modelo no soporte contextos mayores.
- Compatibilidad ligada a llama.cpp b12387 (commit a956a852c); versiones muy distintas pueden requerir ajustes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jjerphan/plamo-3-translate-gguf
- Modelo base: https://huggingface.co/pfnet/plamo-3-translate-2b
- GGUF oficial de PFN: https://huggingface.co/pfnet/plamo-3-translate-2b-GGUF
- Proyecto Tolka: https://github.com/jjerphan/tolka
- Licencia: https://huggingface.co/jjerphan/plamo-3-translate-gguf/blob/main/LICENSE/en
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
