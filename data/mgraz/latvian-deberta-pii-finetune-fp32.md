# mgraz/latvian-deberta-pii-finetune-fp32

## Resumen

Latvian PII redactor es un modelo de deteccion y redaccion de datos personales (PII) para leton, desarrollado por el usuario mgraz sobre el encoder AiLab-IMCS-UL/lv-deberta-base. Su funcion es identificar entidades sensibles en texto leton y sustituirlas por etiquetas de tipo, de modo que el texto resultante pueda compartirse o procesarse sin exponer informacion personal. El modelo se distribuye como un repositorio completo que incluye un adaptador de inferencia (`LatvianPIIRedactor`), una CLI y los pesos en formato FP32.

La relevancia practica del modelo esta en su enfoque offline: una vez instaladas las dependencias, la carga de pesos y la inferencia funcionan sin conexion, lo que lo hace adecuado para entornos con requisitos de privacidad estrictos (sanidad, banca, administracion publica). El modelo cubre siete etiquetas: `PERSON`, `ADDRESS`, `EMAIL`, `PERSONAL_CODE`, `PHONE`, `ID_CARD` y `PASSPORT`.

El repositorio ocupa 0,9 GB y esta pensado para ejecucion en CPU en FP32 como configuracion por defecto y probada. No se dispone de informacion sobre el numero de parametros, la longitud de contexto nativa ni los detalles del conjunto de entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa), fine-tuning sobre AiLab-IMCS-UL/lv-deberta-base |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible como valor nativo; la inferencia usa ventanas solapadas de 512 tokens para textos largos |
| Tipos de cuantizacion | no disponible; el checkpoint publicado es FP32 |
| Idiomas soportados | leton (`lv`) |
| Licencia | no disponible (el repositorio incluye textos de licencia en `notices/`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder DeBERTa afinado para etiquetado de tokens (token classification) orientado a la deteccion de PII. Parte del checkpoint AiLab-IMCS-UL/lv-deberta-base, un modelo base en leton, y anade una cabeza de clasificacion sobre las siete etiquetas de PII definidas. El adaptador de inferencia aplica ventanas solapadas de 512 tokens para procesar textos largos y devuelve los offsets en caracteres Unicode originales, con el limite `end` exclusivo.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas adicionales mas alla del pipeline de ventanas y del filtrado de predicciones `EMAIL` dentro de nombres de host HTTP(S) o `www.`. El checkpoint citado en los ejemplos de la model card es el 208.

## Capacidades

- Deteccion y redaccion de PII en texto leton con siete etiquetas: `PERSON`, `ADDRESS`, `EMAIL`, `PERSONAL_CODE`, `PHONE`, `ID_CARD`, `PASSPORT`.
- Salida estructurada con `redacted_text` y lista de `spans` con offsets en caracteres Unicode.
- Procesamiento de textos largos mediante ventanas solapadas de 512 tokens; rechaza entradas de mas de 100.000 caracteres por defecto.
- Ejecucion offline tras la instalacion de dependencias.
- Soporte de CLI para ficheros UTF-8 (`--input`, `--output`) y de API Python (`LatvianPIIRedactor`).
- Filtrado de predicciones `EMAIL` dentro de hostnames de sitios web, para preservar URLs.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Desidentificacion de conversaciones de atencion al cliente: el modelo redacta nombres y direcciones en dialogos multi-turno manteniendo legibles numeros de pedido y horarios, como muestra el ejemplo de la model card.
- Preprocesado de datos para entrenamiento de modelos: eliminar PII de corpus letones antes de compartirlos o reutilizarlos en pipelines de ML.
- Cumplimiento del RGPD en entornos sanitarios o financieros: redaccion local y offline de notas y formularios antes de su almacenamiento o envio a terceros.
- Anonimizacion de registros de soporte tecnico: procesar tickets en leton con la CLI sobre ficheros UTF-8 y generar JSON con spans para auditoria.
- Enmascarado previo a la publicacion de documentos: detectar codigos personales, telefonos y numeros de pasaporte en textos destinados a portales publicos.
- Integracion en pipelines de datos con Python: usar `LatvianPIIRedactor` con `num_threads` configurable para procesar lotes en CPU dentro de un servicio interno.
- Filtrado de correos y mensajes entrantes: redactar direcciones de email y telefonos antes de reenviar contenido a sistemas externos.

## Benchmarks y rendimiento

La model card remite a resultados externos en https://benchmark.lv/personas-dati?metric=span_f1. No se incluyen cifras de benchmark en la informacion proporcionada, por lo que no se presentan numeros concretos.

## Requisitos de hardware

- Inferencia en CPU en FP32 como configuracion probada y por defecto.
- CUDA aceptado por el adaptador pero no probado; MPS no expuesto.
- VRAM estimada: no disponible; el checkpoint es FP32 y el repositorio ocupa 0,9 GB, por lo que la inferencia en CPU es viable sin GPU.
- GPU recomendadas: no disponible; no se documenta un perfil de GPU objetivo.
- Despliegue: adaptador propio (`pii_redactor.LatvianPIIRedactor`) y CLI incluidos en el repositorio; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el adaptador permite configurar `num_threads` para paralelizar en CPU.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de deteccion de PII en leton en la documentacion proporcionada. Como referencia estructural, el modelo se apoya en el encoder AiLab-IMCS-UL/lv-deberta-base, pero no se han publicado comparativas de rendimiento frente a alternativas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mgraz/latvian-deberta-pii-finetune-fp32 | no disponible | ventanas de 512 tokens | no disponible | Hugging Face |
| AiLab-IMCS-UL/lv-deberta-base | no disponible | no disponible | no disponible | Hugging Face (modelo base) |

## Limitaciones y advertencias

- El propio autor advierte de que las predicciones pueden omitir o clasificar mal PII; es necesario validar sobre datos propios antes de usarlo en produccion.
- La preservacion de URLs no garantiza el anonimato de todos los enlaces.
- El filtrado de `EMAIL` en hostnames solo se aplica a traves del adaptador; cargar los pesos directamente con Transformers omite ese filtro.
- Las entradas de mas de 100.000 caracteres se rechazan por defecto.
- Solo se documenta soporte para leton; el rendimiento en otros idiomas no esta garantizado.
- CUDA no esta probado y MPS no esta expuesto.
- La licencia no esta indicada en la informacion disponible; antes de un uso comercial debe revisarse el contenido de `notices/` en el repositorio.
- No se documentan sesgos especificos ni evaluaciones de robustez mas alla del benchmark externo enlazado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mgraz/latvian-deberta-pii-finetune-fp32
- Modelo base: https://huggingface.co/AiLab-IMCS-UL/lv-deberta-base
- Benchmark de referencia: https://benchmark.lv/personas-dati?metric=span_f1
