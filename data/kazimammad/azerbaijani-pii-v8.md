# kazimammad/azerbaijani-pii-v8

## Resumen

`kazimammad/azerbaijani-pii-v8` es un modelo de clasificacion de tokens (NER) especializado en la deteccion de datos personales (PII) en texto en azerbaiyano. Lo desarrolla el usuario kazimammad (Kazim Mammadli) y parte de `microsoft/mdeberta-v3-base`, un encoder de la familia DeBERTa-v2/v3 afinado como token classifier con 15 etiquetas de PII: nombres, apellidos, telefonos, correos electronicos, numeros de identificacion, fiscales y bancarios, direcciones, fechas y matriculas de vehiculo.

El problema que resuelve es la redaccion o pseudonimizacion de PII en un idioma con pocos recursos como el azerbaiyano, donde las soluciones genericas multilingues suelen fallar en formatos locales (prefijo telefonico +994, numeros fiscales, matriculas). La relevancia actual radica en su enfoque de despliegue local: el modelo y la capa de reglas del repositorio se ejecutan en la maquina del usuario, de modo que el texto sensible no sale del entorno, algo critico para cumplir con normativas de proteccion de datos.

Tiene 278.251.819 parametros (tamano del encoder mdeberta-v3-base), licencia CC BY 4.0 para los pesos y un unico test final reportado con F1 estricto de 0,933 sobre 1.044 textos y 6.009 elementos de PII.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v2/v3, `microsoft/mdeberta-v3-base`) para clasificacion de tokens |
| Parametros totales | 278.251.819 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (no se especifica en la informacion proporcionada) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Azerbaiyano (`az`) |
| Licencia | CC BY 4.0 (pesos, credito a Kazim Mammadli); modelo base MIT (Microsoft) |
| Formato de pesos | safetensors (repo de 1,1 GB) |

## Arquitectura y entrenamiento

Es un `mdeberta-v3-base` afinado como token classifier con 15 etiquetas. El modelo solo etiqueta tokens; no genera texto. Las inferencias se evaluan junto a una capa de umbrales y reglas externas del repositorio de GitHub, por lo que el pipeline estandar de `transformers` carga los pesos pero se salta esas reglas y no fue evaluado.

La ultima etapa de entrenamiento uso 280.499 filas: aproximadamente el 62 % procede de `LocalDoc/pii_ner_azerbaijani_extended` (CC BY 4.0), muestreado y con etiquetas corregidas y remapeadas a las etiquetas del modelo; 28.500 son parrafos publicos de FineWeb-2 (ODC-BY 1.0) y de la Wikipedia azerbaiyana (CC BY-SA); el resto son en su mayoria documentos sinteticos y textos de chat creados para el proyecto. Las etiquetas de los datos de test provienen de anotadores LLM y no fueron revisadas por humanos. No se reportan datos de RLHF/DPO (no aplica a un token classifier de este tipo).

## Capacidades

- Deteccion de PII en azerbaiyano con 15 etiquetas: nombres, apellidos, telefonos, correos electronicos, numeros de identificacion, fiscales y bancarios, direcciones, fechas y matriculas de vehiculo.
- Redaccion o pseudonimizacion de entidades detectadas (por ejemplo, `[GIVENNAME]`, `[SURNAME]`, `[TELEPHONENUM]`) mediante la capa de reglas del repositorio.
- Ejecucion local en la maquina del usuario, sin envio de texto a servicios externos.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`) y carga via `transformers`.
- No soporta generacion de texto, tool calling, capacidades de agente, vision ni audio.
- No soporta otros idiomas distintos del azerbaiyano.

## Casos de uso

- Redaccion de PII en registros de atencion al cliente: procesar transcripciones o mensajes en azerbaiyano y sustituir nombres, telefonos y numeros bancarios antes de almacenar o reenviar, usando la capa de reglas del repo para aplicar umbrales.
- Cumplimiento normativo en procesamiento de documentos: integrado en un pipeline previo a archivo o indexacion para anonimizar PII en documentos con texto en azerbaiyano.
- Limpieza de datasets para entrenamiento de modelos: filtrar o enmascarar nombres y datos de contacto en corpus azerbaiyanos antes de publicarlos o usarlos.
- Preprocesado de textos de chat: detectar y sustituir telefonos y correos en mensajes de soporte con un F1 estricto de 0,933 reportado, si bien en mensajes cortos el 4,9 % de los items permanece visible.
- Redaccion en formularios y documentos internos con fechas, direcciones y numeros de identificacion, aplicando la capa de reglas para corregir falsos positivos en codigos de producto.
- Auditoria de privacidad en logs: ejecucion local para inspeccionar logs que contienen PII azerbaiyana sin exponerlos a terceros.

## Benchmarks y rendimiento

Evaluacion en un unico test final de 1.044 textos con 6.009 elementos de datos personales, puntuado una vez tras fijar el sistema. Los resultados corresponden al modelo junto con los umbrales y reglas del repositorio.

| Metrica | Resultado | Intervalo de confianza 95 % |
|---|---:|---|
| Items que permanecen visibles (menos de la mitad enmascarado) | 1,95 % (117/6.009) | 1,50-2,43 % |
| Textos sin datos personales con falso enmascarado | 7,1 % (28/392) | 4,8-9,8 % |
| F1 estricto (span y etiqueta) sobre 15 etiquetas | 0,933 | 0,925-0,940 |

De los textos del test, 794 fueron escritos por LLMs y 250 son parrafos reales de web y Wikipedia. No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Con 278 M de parametros en precision completa (fp32) se requeriria del orden de 1,1 GB por pesos, y en fp16/bf16 alrededor de 0,55 GB, mas overhead de inferencia (estimacion no confirmada por el autor).
- GPU recomendadas: no especificadas por el autor.
- Consumer GPU: el tamano del modelo (278 M de parametros) es compatible con GPU consumer, aunque no se documenta ningun requisito concreto.
- Despliegue: carga via `transformers` y el API del repositorio `src.pii_train.api`; se mencionan versiones concretas: torch 2.5.1, transformers 5.16.1, tokenizers 0.23.1, safetensors 0.8.0, huggingface_hub 1.29.0, numpy 2.3.5, Python 3.11. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. Como referencia estructural, el modelo base es `microsoft/mdeberta-v3-base` (encoder multilingue de Microsoft, arquitectura DeBERTa-v2/v3), aunque no es un especialista en PII y no se ofrecen datos confrontados.

## Limitaciones y advertencias

- Aproximadamente el 2 % de los items permanecen visibles; en mensajes cortos de chat asciende al 4,9 %. El enmascarado no garantiza anonimizacion, por lo que material sensible requiere revision humana.
- Los numeros de edificios y codigos postales son los mas frecuentemente omitidos; a veces se enmascaran codigos de pedido o de producto como numeros fiscales.
- Solo funciona con azerbaiyano escrito; no se ha probado con texto escaneado (OCR). No existe etiqueta para nombres de organizaciones.
- Las etiquetas del conjunto de test provienen de anotadores LLM y no fueron revisadas por humanos, lo que introduce incertidumbre en la evaluacion.
- El resultado de F1 de 0,933 solo aplica al sistema con umbrales y reglas del repositorio; el pipeline plano de `transformers` no fue evaluado.
- Licencia de pesos CC BY 4.0 con obligacion de credito a Kazim Mammadli; el modelo base es MIT (Microsoft). LocalDoc no respalda este modelo.
- El entrenamiento con parrafos publicos puede incluir nombres y datos de contacto presentes en la web, lo que conviene considerar en el uso en produccion.
- El repo tiene 0 descargas y 0 likes en el momento de la ficha, lo que sugiere poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/kazimammad/azerbaijani-pii-v8
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/kazimammad/azerbaijani-pii
- Codigo y capa de reglas (GitHub): https://github.com/KazimMammadli/azerbaijani-pii
- Model card completa: https://github.com/KazimMammadli/azerbaijani-pii/blob/main/MODEL_CARD.md
- Test report: https://github.com/KazimMammadli/azerbaijani-pii/blob/main/reports/17_oog_test5.md
- Aviso legal y fuentes: https://github.com/KazimMammadli/azerbaijani-pii/blob/main/NOTICE
- Dataset `LocalDoc/pii_ner_azerbaijani_extended`: https://huggingface.co/datasets/LocalDoc/pii_ner_azerbaijani_extended
- Modelo base: https://huggingface.co/microsoft/mdeberta-v3-base
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
