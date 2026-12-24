# BBuSang/koelectra-small-ko-spam-sms-int8

## Resumen

KoELECTRA-small coreano para clasificación binaria de spam y smishing en SMS/MMS. Lo publica el usuario BBuSang como un único archivo ONNX de 14,7 MB con cuantización dinámica int8, pensado para ejecutarse en el propio teléfono. Parte de `monologg/koelectra-small-v3-discriminator` y se ha afinado con unos 29.886 mensajes etiquetados durante 3 épocas con longitud máxima de 128 tokens.

El modelo devuelve dos logits por mensaje; tras softmax, la clase 1 corresponde a la probabilidad de spam. Es relevante porque ofrece una alternativa ligerísima (14,7 MB, ~19 ms por mensaje en 1 hilo de CPU en un PC de sobremesa) para filtrar spam y smishing en coreano sin depender de la nube, con un umbral por defecto de 0,8627 calibrado para mantener falsos positivos bajos.

La ficha refleja únicamente los datos publicados por el autor. La licencia figura como "other / unspecified" y parte de los datos de entrenamiento tiene procedencia no confirmada, por lo que el uso comercial requiere verificación previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo ELECTRA (base: `monologg/koelectra-small-v3-discriminator`), clasificación binaria con cabeza de 2 logits |
| Parametros totales | No disponible (modelo base "small" de KoELECTRA; el autor no publica el recuento exacto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (max_len usado en entrenamiento) |
| Tipos de cuantizacion | Int8 dinámica (ONNX, opset 17); no se publican otros formatos |
| Idiomas soportados | Coreano (ko) |
| Licencia | "other" / "unspecified"; el modelo base (KoELECTRA) se distribuye bajo Apache-2.0, pero el autor advierte que parte de los datos de entrenamiento tiene licencia sin confirmar |
| Formato de pesos | ONNX (`model.int8.onnx`, 14,7 MB) |

Otros datos del repositorio: pipeline `text-classification`; entradas `input_ids`, `attention_mask` y `token_type_ids`; incluye `tokenizer/`, `normalize.py`, `inference.py`, `rules.py`, `textnorm.py` y `result.json`. Tamaño del repo: 0,0 GB.

## Arquitectura y entrenamiento

El modelo es un encoder ELECTRA pequeño (reemplazo de tokens mediante discriminador) adaptado a clasificación binaria sobre SMS/MMS en coreano. Se ha afinado desde `monologg/koelectra-small-v3-discriminator` con aproximadamente 29.886 mensajes, 3 épocas, `max_len` 128 y semilla 0, en unos 4 minutos sobre una RTX 2060. El preprocesado durante el entrenamiento elimina `[Web발신]`, sustituye URL por `<URL>` y borra teléfonos, correos, códigos de verificación y secuencias numéricas largas; el autor insiste en aplicar la misma normalización (`norm_for_model` en `normalize.py`) en inferencia.

Los datos de entrenamiento son internos y no se redistribuyen: incluyen mensajes reales recibidos por el equipo (con privacidad enmascarada), mensajes sintéticos y aumentados, y una parte del dataset público `meal-bbang/Korean_message` (sin licencia declarada). El dataset `jmjmjm3/kor-smishing-message` (CC BY-NC-SA 4.0) se excluyó explícitamente. Se eliminaron del entrenamiento las frases casi idénticas a las de evaluación (Jaccard de 3-gramas de esqueleto ≥ 0,8). El etiquetado considera normales los anuncios legales con marca `(광고)` y spam los de apuestas, smishing, fraude, préstamos ilegales y promoción de adultos.

Además del modelo, el autor añade una regla heurística (`rules.py`) que multiplica por 0,1 la probabilidad cuando, tras quitar el prefijo de operador (`[Web발신]`), el mensaje empieza por `(광고)`, incluye un número 080 de baja y no contiene señales de apuestas o captación (Telegram, "첫충", casino, etc.). La regla se puede desactivar con `spam_prob(texts, use_rule=False)`. No se documenta RLHF ni DPO (no corresponde a este tipo de modelo).

## Capacidades

- Clasificación binaria de texto en coreano: devuelve `logits` de forma (B, 2); la clase 1 tras softmax es la probabilidad de spam.
- Detección de smishing y spam en SMS/MMS, incluyendo señales típicas de fraude y apuestas.
- Funcionamiento offline en dispositivo: inferencia con `onnxruntime`, sin API ni red.
- Regla auxiliar para anuncios legales conformes con la normativa coreana de información y telecomunicaciones, aplicada en `inference.py`.
- Entrada con normalización determinista (URL → `<URL>`, eliminación de números, correos y códigos) para alinear inferencia con entrenamiento.
- No soporta tool calling, agentes, visión, audio, razonamiento multi-paso ni generación de texto: es un clasificador, no un modelo generativo.

## Casos de uso

- Filtrado de spam en aplicaciones de mensajería móvil: el modelo ocupa 14,7 MB en int8 y se ejecuta en CPU, por lo que puede integrarse en el cliente de SMS para puntuar cada mensaje entrante antes de mostrarlo o marcarlo como sospechoso.
- Detección de smishing en un gateway de SMS corporativo: procesar lotes con `onnxruntime` y aplicar el umbral 0,8627 o recalibrarlo con datos propios para priorizar alertas.
- Clasificación previa en un buzón de soporte: separar mensajes de spam o fraude antes de asignarlos a agentes humanos, aprovechando el bajo coste por inferencia (~19 ms/mensaje en 1 hilo de CPU).
- Etiquetado asistido de datasets de mensajes coreanos: usar el modelo como preanotador y revisar manualmente los casos cercanos al umbral.
- Moderación de remitentes comerciales: combinar la puntuación con la regla de anuncios legales (prefijo `(광고)` y número 080) para no bloquear publicidad conforme a la normativa.
- Monitorización de fraude financiero en banca móvil: integrar la puntuación como señal adicional, junto a listas de remitentes y reglas de negocio, para alertar al usuario ante mensajes que suplantan a entidades.
- Evaluación comparativa de filtros en investigación: servir como línea base ligera frente a clasificadores más grandes o basados en LLM.

## Benchmarks y rendimiento

Evaluación sobre un conjunto de mensajes reales no usados en entrenamiento (conjunto común del equipo v0: 1.539 mensajes reales divididos 50:50 en val/test por grupos de casi-duplicados; umbral elegido solo en val):

| Metrica | Valor |
|---|---|
| Recall / falsos positivos en test | 0,976 (161/165) / 0,50% (3/603) |
| Intervalo de confianza al 95% | Recall 0,952–0,994; FP 0,0–1,15% |
| AUC | 0,999 |
| FP en 100 repeticiones de la partición | Mediana 1,16% (percentiles 5–95: 0,33–2,0%); 53% de las particiones superan el 1% |
| Variación por semilla (seed 0/1/2, mismo test) | FP 0,50% / 0,66% / 1,16% |

Evaluación con mensajes reales nuevos (diciembre de 2025 a diciembre de 2026, no usados en entrenamiento ni evaluación; 378 normales y 18 spam) con umbral 0,8627:

| Configuracion | Falsos positivos | Recall |
|---|---|---|
| Solo modelo | 16/378 (4,2%) | 16/18 |
| Modelo + regla de anuncio legal | 6/378 (1,6%) | 16/18 |

No se han publicado resultados con benchmarks estándar (MMLU, GLUE, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: al ser un ONNX int8 de 14,7 MB, la huella en memoria es de decenas de MB, apta para móvil y CPU de escritorio; el autor no publica un desglose exacto de memoria.
- CPU: ~19 ms por mensaje con 1 hilo en un PC de escritorio (medición del autor); no hay mediciones en teléfono.
- GPU: no se requiere; el entrenamiento se hizo en una RTX 2060 en ~4 minutos, pero la inferencia está pensada para CPU.
- Cabe en cualquier GPU de consumo (y en dispositivos sin GPU) por su tamaño; no se requiere A100, H100 ni RTX 4090.
- Despliegue: `onnxruntime` en Python o en móvil; no se documentan soportes para vLLM, TGI, llama.cpp ni Ollama (no aplican a un clasificador ONNX de este tamaño).
- Latencia/throughput: ~19 ms por mensaje en CPU de escritorio con 1 hilo; sin datos de throughput en lote ni en móvil.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `BBuSang/koelectra-small-ko-spam-sms-int8` | No disponible (KoELECTRA-small) | 128 tokens | ONNX int8 (14,7 MB) | other/unspecified | Clasificador spam/smishing en coreano; recall 0,976, FP 0,50% en test real |
| `monologg/koelectra-small-v3-discriminator` | No disponible | 512 tokens (modelo base) | PyTorch/safetensors (no confirmado en esta ficha) | Apache-2.0 | Modelo base general; requiere afinado para clasificación de spam |
| `jmjmjm3/kor-smishing-message` | No disponible | No disponible | No disponible | CC BY-NC-SA 4.0 | Dataset de smishing excluido del entrenamiento; no es un modelo |

No se dispone de comparativas con otros clasificadores de spam en coreano en la información proporcionada.

## Limitaciones y advertencias

- El autor no garantiza un límite de falsos positivos ≤1%: la evaluación normal tiene unos 600 ejemplos, insuficiente para estimarlo con precisión (se necesitarían ~1.500 en val y test).
- Gran variabilidad entre ejecuciones de entrenamiento: cambiando solo la semilla, los FP en el mismo test pasan de 0,50% a 1,16%. Este archivo corresponde solo a seed 0.
- El conjunto de evaluación procede de los móviles de pocos usuarios; el rendimiento puede degradarse con otros usuarios, operadoras o periodos. En datos públicos no usados en entrenamiento el FP fue de ~2%.
- Los spammers pueden adaptar el texto y reducir la detección; no debe usarse como única señal de bloqueo, sino junto a confirmación del usuario y flujo de denuncia.
- La puntuación int8 varía según CPU y versión de onnxruntime: el autor reporta 10 de 500 mensajes con diferencias >0,01 (máximo 0,23) y 2 cambios de decisión al comparar AVX2 y AVX-VNNI; hay que recalibrar el umbral en el dispositivo de despliegue.
- La regla de anuncio legal puede dejar pasar spam que imite el formato `(광고)` con número 080; con los datos nuevos evaluados no se observó ningún caso, pero la muestra es pequeña.
- Licencia no especificada y procedencia de parte de los datos sin confirmar (`meal-bbang/Korean_message`); el uso comercial no está garantizado y debe verificarse.
- Solo coreano y solo clasificación binaria; no genera texto ni cubre otros idiomas.
- No se ha validado en dispositivos móviles reales.

## Enlaces

- Hugging Face: https://huggingface.co/BBuSang/koelectra-small-ko-spam-sms-int8
- Modelo base: https://huggingface.co/monologg/koelectra-small-v3-discriminator
- Dataset público mencionado: `meal-bbang/Korean_message` (sin licencia declarada)
- Dataset excluido: `jmjmjm3/kor-smishing-message` (CC BY-NC-SA 4.0)
