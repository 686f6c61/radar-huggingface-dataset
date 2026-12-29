# FABIOLO222/peseta-extract

## Resumen

`FABIOLO222/peseta-extract` es un conjunto de modelos GGUF derivados por ajuste fino QLoRA de `Qwen/Qwen2.5-0.5B-Instruct` y `Qwen/Qwen2.5-1.5B-Instruct`, pensados para la extracción estructurada de datos (JSON) en facturas y pólizas espanolas de los sectores de luz, gas, telco y seguros. El autor, FABIOLO222, los publica como pieza de la herramienta CLI `peseta`, que ejecuta el modelo en local detrás de un escudo *fail-closed* de redacción de información personal.

La relevancia práctica está en que permite procesar documentos sensibles sin enviarlos a APIs externas: el modelo por defecto (`peseta-extract-0.5b-v2-q4_k_m.gguf`, 379,38 MB) alcanza un 98,65 % de *exact match* en GPU y un 98,44–98,83 % en CPU, con un pico de memoria de 511–577 MB en CPU, lo que lo hace viable en portátiles y entornos con poca RAM. La variante `1.5b-v2-q8_0` (1570,30 MB) se ofrece como opción de mayor capacidad a costa de una latencia media de 11,76 s en CPU.

Los modelos están cuantizados y empaquetados para `llama.cpp` y `ollama`, con licencia Apache 2.0, y se publican con exclusiones explícitas (la variante 1,5B Q4_K_M no se distribuye por fuga de PII y peor rendimiento). Esto refleja un enfoque de publicación conservador orientado a privacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen2.5-0.5B-Instruct y Qwen2.5-1.5B-Instruct; ajuste QLoRA v2 con pérdida `--response-only`) |
| Parametros totales | 494.032.768 (metadatos del Hub para la variante 0,5B); la variante 1,5B no indica cifra exacta en la información disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible como especificación oficial; en los ejemplos de despliegue se usa `--ctx-size 1536` |
| Tipos de cuantizacion | Q4_K_M (variante 0,5B) y Q8_0 (variante 1,5B) |
| Idiomas soportados | es (espanol) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con `Modelfile` para Ollama) |

## Arquitectura y entrenamiento

Los modelos parten de las variantes instruct de Qwen2.5 (0,5B y 1,5B), que son transformers decoder-only con atención de contexto largo y soporte de chat. El ajuste se realizó con QLoRA (`v2`) y pérdida `--response-only`, es decir, optimizando únicamente sobre el turno de respuesta del asistente, práctica habitual para tareas de extracción estructurada y JSON.

El conjunto de entrenamiento tiene 5.200 ejemplos sintéticos de facturas y pólizas espanolas de luz, gas, telco y seguros, sin PII real. No se documentan número de tokens, mezcla exacta de datos, ni fases de RLHF/DPO en la información disponible. La variante 0,5B se publica en cuantización Q4_K_M por su equilibrio entre exactitud y huella de memoria; la 1,5B se publica en Q8_0 y se descarta su versión Q4_K_M por presentar un 2,08 % (1/48) de fuga de PII en modo standalone y un *exact match* de 96,88 % en CPU, inferior al 98,83 % de la 0,5B Q4_K_M. También se descartan las variantes SmolLM2-135M/360M porque, aunque superaban el test sintético, solo completaron 2/6 PDFs reales fuera de distribución.

## Capacidades

- Extracción estructurada a JSON de campos de facturas y pólizas espanolas (consumos, importes, fechas, identificadores de contrato), en tareas concretas de luz, gas, telco y seguros.
- Generación de texto y conversación en espanol (pipeline `text-generation`, etiqueta `conversational`).
- Instrucciones en formato chat con `Modelfile` para Ollama, lo que incluye plantilla de chat y configuración de muestreo.
- Ejecución local en CPU o GPU vía `llama.cpp` u `ollama`, sin llamadas a APIs externas.
- Compatibilidad con el flujo `peseta redactar --extraer-local`, que orquesta extracción y redacción de PII.
- No se documentan capacidades de visión, audio, tool calling, agentes o razonamiento multi-paso en la información proporcionada.

## Casos de uso

- Extracción de campos de facturas de la luz en un flujo documental local: se invoca `peseta redactar factura.pdf --extraer-local --json --no-input` y el modelo devuelve un diccionario con consumo, importe y fechas; encaja por su *exact match* del 98,65 % en GPU con contexto de 1.536 tokens.
- Procesamiento de pólizas de seguros en entornos sin conexión o con requisitos de privacidad estrictos: el modelo se ejecuta bajo `llama-server` con `--no-mmap` y un pico de 511–577 MB, lo que permite procesar lotes en un portátil o servidor pequeño.
- Pipeline de digitalización de facturas de gas y telco en entornos con poca RAM: la variante 0,5B Q4_K_M ocupa 379,38 MB y es la opción recomendada por el autor para CPU, con una mediana de 3,53 s por extracción.
- Triaje documental previo a una revisión humana: el modelo produce JSON estructurado y `sanitize_structured_dict()` limpia el resultado antes de mostrarlo, reduciendo el tiempo de captura manual en departamentos de administración.
- Integración en una CLI o servicio local de gestión documental: se expone `llama-server` en `127.0.0.1:11434` y se apunta `PESETA_LOCAL_SLM_URL` al endpoint, de modo que el procesamiento queda contenido en la red local.
- Evaluación de variantes con mayor capacidad: la versión `1.5b-v2-q8_0` (1570,30 MB, 98,83 % de exact match en CPU) se usa cuando la máquina tiene RAM suficiente y se prioriza cobertura de campos frente a latencia.
- Validación de privacidad en documentos fuera de distribución: se usa el modelo como extractor junto a `FABIOLO222/peseta-pii-ner` (beto-int8 ONNX, 100 % de recall, 0,00 % de fugas verbatim) y `PiiShield` para asegurar que no se filtran fragmentos de entrada.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 332 ejemplos sintéticos (`EM`, `missing_f1`) y 6 PDFs reales fuera de distribución (`local_complete`, comprobación de PII). No hay MMLU, HumanEval ni GSM8K en la información disponible.

| Modelo | GGUF | GPU EM (332) | missing_f1 GPU | CPU EM | CPU p50 | VmHWM CPU | 6 PDFs OOD local_complete | 6 PDFs PII |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| **peseta-extract 0.5B v2 Q4_K_M (default)** | 379,38 MB | 98,65 % | 87,56 % | 98,44–98,83 % | 3,53 s (ext.) | 511–577 MB | 4/6 (0 timeouts) | 6/6 PASS |
| peseta-extract 1.5B v2 Q8_0 (opcional) | 1.570,30 MB | 97,94 % | 84,62 % | 98,83 % | 11,76 s | 2.425,7 MB | No disponible | 100 % mask_pii_recall |
| SmolLM2-360M-v3 Q4_K_M (descartado) | 258,06 MB | 99,51 % | 91,28 % | 99,63 % | 4,34 s | 649,3 MB | 2/6 (1 timeout) | 6/6 PASS |
| SmolLM2-135M-v3 Q4_K_M (descartado) | 100,57 MB | 98,99 % | 90,26 % | 99,22 % | 1,80 s | 355,1 MB | 2/6 (0 timeouts) | 6/6 PASS |

Nota del autor: en `03_home_leap_year.pdf`, `PiiShield` interceptó y bloqueó 1 fragmento con PII emitido por SmolLM2-360M-v3 (0 fugas finales). Los resultados de los SmolLM2 se incluyen como referencia aunque el autor no los recomienda por su bajo rendimiento en PDFs reales fuera de distribución.

## Requisitos de hardware

- VRAM/RAM para la variante por defecto (0,5B Q4_K_M, 379,38 MB): pico de 511–577 MB en CPU con `--no-mmap`; en GPU la huella es del orden del tamaño del archivo más caché KV y buffers, no cuantificada en la información disponible.
- VRAM/RAM para la variante opcional (1,5B Q8_0, 1570,30 MB): pico de 2.425,7 MB en CPU.
- Cabe en GPU de consumo: sí, la 0,5B Q4_K_M entra sin problema en tarjetas con 4–8 GB; la 1,5B Q8_0 entra en tarjetas con 4 GB o más, aunque el autor no publica cifras de VRAM por GPU concreta.
- GPU recomendadas: no disponibles en la información proporcionada; el autor reporta resultados en "GPU congelado" sin especificar modelo.
- Opciones de despliegue: `ollama create` con `Modelfile` / `Modelfile.1.5b`, `llama-server` de `llama.cpp` con `--ctx-size 1536 --batch-size 256 --parallel 1 --cache-type-k q8_0 --cache-type-v q8_0 --no-mmap`, e integración vía `PESETA_LOCAL_SLM_URL` y `PESETA_LOCAL_SLM_MODEL`.
- Latencia y *throughput*: mediana en CPU de 3,53 s por extracción para la 0,5B y 11,76 s para la 1,5B; no se publica throughput (tokens/s) ni latencias en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | EM CPU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| peseta-extract 0.5B v2 Q4_K_M | ~0,5B | 1.536 (uso documentado) | 98,44–98,83 % | Apache 2.0 | GGUF en HF, Ollama |
| peseta-extract 1.5B v2 Q8_0 | ~1,5B | 1.536 (uso documentado) | 98,83 % | Apache 2.0 | GGUF en HF, Ollama |
| SmolLM2-360M-v3 Q4_K_M | 360M | No disponible | 99,63 % | No disponible en la información | Descartado por el autor (2/6 OOD) |
| SmolLM2-135M-v3 Q4_K_M | 135M | No disponible | 99,22 % | No disponible en la información | Descartado por el autor (2/6 OOD) |

No se dispone de datos de modelos comparables de propósito general (por ejemplo, Qwen2.5-Instruct sin ajuste) en la información proporcionada.

## Limitaciones y advertencias

- El autor advierte explícitamente de no usar estos modelos como única barrera de privacidad: en documentos fuera de distribución el extractor puede copiar fragmentos textuales de entrada.
- Se recomienda ejecutarlos siempre detrás de `FABIOLO222/peseta-pii-ner` (`beto-int8` ONNX: 100,0 % de recall, 0,00 % de fugas verbatim) y de `PiiShield` *fail-closed* junto con `sanitize_structured_dict()`.
- La variante 1,5B Q4_K_M no se publica por fuga de PII del 2,08 % (1/48) en modo standalone y peor *exact match* en CPU (96,88 %).
- Las variantes SmolLM2-135M/360M-v3 no se recomiendan: completaron solo 2/6 PDFs reales fuera de distribución.
- Alcance limitado a espanol y a dominios concretos (luz, gas, telco, seguros) según los datos de entrenamiento sintéticos; se desconoce el comportamiento en otros idiomas o tipologías documentales.
- Rendimiento en documentos reales fuera de distribución: 4/6 completados sin *timeouts* en la variante por defecto, es decir, existe un riesgo relevante de fallo en entradas no representativas.
- La información no detalla sesgos conocidos, tasas de alucinación ni restricciones comerciales adicionales, más allá de la licencia Apache 2.0.
- En `llama.cpp` reciente, `--load-mode none` equivale a `--no-mmap`; conviene verificar la versión del binario.
- El modelo base pertenece a la familia Qwen2.5-Instruct; cualquier condición de uso derivada del modelo base debe revisarse en su licencia original (la redistribución se hace bajo Apache 2.0).

## Enlaces

- Hugging Face: https://huggingface.co/FABIOLO222/peseta-extract
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Modelo de NER de apoyo: https://huggingface.co/FABIOLO222/peseta-pii-ner
- Repositorio de la CLI: https://github.com/FabioBuron/peseta-cli
