# AryanM121/kyc-name-match-judge-qwen3.5-4b-v4

## Resumen

KYC Name-Mismatch Judge v4 es un adaptador LoRA publicado por AryanM121 sobre el checkpoint base Qwen/Qwen3.5-4B, disenado para comparar pares de nombres en el contexto de procesos KYC (Know Your Customer) en la India. El modelo recibe dos nombres escritos en latin, devanagari, tamil, telugu, bengali o gujarati y devuelve un JSON con la decision `SAME`, `NEEDS_PROOF` o `DIFFERENT` junto con una razon textual. Resuelve un problema concreto de cumplimiento normativo: la verificacion automatica de identidad cuando el nombre del cliente aparece en distintos sistemas con variaciones ortograficas, transliteraciones entre escrituras o ruido de OCR procedente de documentos como PAN o Aadhaar.

El adaptador se entreno con AutoScientist de Adaption en 3 iteraciones sobre un dataset sintetico de 10.886 pares (`indian-kyc-name-pairs-v4`), con LoRA de rango 32, alpha 64 y dropout 0.05 durante 3 epocas. Su relevancia practica radica en que puede desplegarse en la infraestructura del propio banco: en cuantizacion 4-bit NF4 ocupa 4,57 GiB de VRAM, de modo que los nombres de los clientes no salen de la red interna. El modelo base Qwen3.5-4B es un checkpoint vision-lenguaje, lo que obliga a cargarlo con `AutoModelForImageTextToText` para que PEFT enganche correctamente las 128 capas LoRA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5-4B) con adaptador LoRA (r=32, alpha=64, dropout=0.05) |
| Parametros totales | No disponible (adaptador LoRA sobre base de 4B; tamano del repo 0,2 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp16 y 4-bit NF4 (medidos por el autor); otros formatos no disponibles |
| Idiomas soportados | Ingles, hindi, marati, tamil, telugu, bengali, gujarati |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen/Qwen3.5-4B, un checkpoint vision-lenguaje de 4.000 millones de parametros. El adaptador se aplica sobre 128 modulos objetivo del backbone y se entrena con rango 32, alpha 64 y dropout 0.05 durante 3 epocas. El entrenamiento lo orquesto AutoScientist de Adaption (run `2833ceab-b9a5-4294-91e4-3fb8c5486052`, 3 iteraciones, mejor win rate 0,656 frente a 0,627 en v3).

Los datos provienen del dataset sintetico `indian-kyc-name-pairs-v4` (10.886 filas), construido con reglas y no con registros KYC reales. La version v4 anade 226 trampas de apellidos casi identicos (Patel/Patil, Mehta/Mehra, Gupta/Gupte), honorificos en minuscula, prefijos S/O-W/O-D/O, ruido OCR de PAN/Aadhaar, gemelos con inicial al principio propios del sur de la India y pares en tamil, telugu, bengali y gujarati. Cada fila no latina se convierte de forma determinista y se verifica contra su bloque Unicode. El autor declara solapamiento nulo de nombres completos normalizados entre train_v4 y los cuatro conjuntos de test.

## Capacidades

- Clasificacion de pares de nombres en tres clases: `SAME`, `NEEDS_PROOF` y `DIFFERENT`.
- Salida en JSON valido con campos `decision` y `reason` (100 % de JSON valido en todas las filas de benchmark).
- Comparacion entre escrituras (cross-script): latin, devanagari, tamil, telugu, bengali y gujarati.
- Manejo de variantes ortograficas, transliteraciones, honorificos, prefijos de filiacion (S/O, W/O, D/O) y ruido de OCR.
- Capacidad multilingue limitada a los siete idiomas listados.
- No dispone de tool calling, modo thinking, agentes multi-paso ni capacidades de audio documentadas.

## Casos de uso

- Verificacion de identidad en onboarding bancario: el modelo compara el nombre del formulario con el extraido de PAN o Aadhaar y devuelve `SAME`, `NEEDS_PROOF` o `DIFFERENT`, reduciendo revisiones manuales en casos de variantes ortograficas o transliteraciones.
- Deteccion de fraude por suplantacion: en pares con apellidos casi identicos (Patel/Patil, Mehta/Mehra) el modelo marca `NEEDS_PROOF` en lugar de aceptar, lo que ayuda a bloquear intentos de apertura de cuentas con identidades parecidas.
- Conciliacion de registros entre sistemas internos: al cruzar el nombre de un cliente entre core bancario, CRM y expediente documental, el modelo resuelve discrepancias de escritura o de formato sin intervencion humana.
- Revision de expedientes historicos: en procesos de remediacion KYC masiva, el modelo clasifica pares ya almacenados y prioriza los `NEEDS_PROOF` para revision humana.
- Despliegue en entorno aislado: al ocupar 4,57 GiB en 4-bit NF4, cabe en una GPU de gama media y permite ejecutar la comparacion dentro de la red del banco sin enviar nombres a servicios externos.
- Filtro previo a verificacion documental: el modelo descarta rapidamente los `DIFFERENT` evidentes y reserva la comparacion manual o la solicitud de documentacion adicional para los `NEEDS_PROOF`.
- Modo de alta seguridad: con `strict_mode.py` (sin reentrenamiento) se envian a revision humana todos los `SAME` en escritura latina, lo que reduce los falsos positivos OOD del 27,0 % al 10,0 % a costa de menor macro-F1.

## Benchmarks y rendimiento

Resultados publicados por el autor (macro-F1 / % de falsos positivos, Kaggle T4, una unica ejecucion de notebook):

| Conjunto de test | Fuzzy clasico | 4B sin entrenar (few-shot) | v3 fp16 | v4 fp16 | v4 4-bit NF4 |
|---|---|---|---|---|---|
| test_v1 (440) | 54,3 / 11,2 | 75,7 / 5,8 | 97,8 / 0,0 | 98,4 / 0,0 | 95,7 / 0,0 |
| test_v2 (440, mas dificil) | 54,2 / 13,3 | 72,7 / 7,1 | 97,9 / 1,2 | 99,5 / 0,0 | 97,9 / 0,0 |
| cross-script (330) | 16,4 / 0,0 | 43,9 / 32,4 | 94,2 / 2,3 | 97,6 / 0,9 | 96,0 / 0,5 |
| OOD India (150, nuevo) | 45,7 / 21,0 | no ejecutado | 70,0 / 29,0 | 78,6 / 27,0 | 78,8 / 26,0 |

Desglose OOD India por categoria (macro-F1, v3 a v4): lookalikes adversariales 37,6 a 72,5; prefijos de relacion y titulos en minuscula 54,9 a 67,5; ruido OCR 54,9 a 64,9; iniciales del sur de la India 100,0 a 100,0; multi-script 86,1 a 82,2 en fp16 (89,8 en 4-bit).

## Requisitos de hardware

- VRAM pico medida por el autor: 9,91 GiB en fp16 y 4,57 GiB en 4-bit NF4.
- GPU de referencia en los benchmarks: Kaggle T4 (16 GB).
- Cabe en GPU de consumo con al menos 8 GB en 4-bit; en fp16 requiere al menos 12 GB.
- Despliegue: el autor documenta carga con `transformers` (`AutoModelForImageTextToText`), `peft` y `torch`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KYC Name-Match Judge v4 (este) | LoRA sobre base 4B | no disponible | macro-F1 98,4-99,5 en test_v1/v2; 78,6 en OOD India | Apache 2.0 | Hugging Face, Kaggle |
| KYC Name-Match Judge v3 | LoRA sobre base 4B | no disponible | macro-F1 97,8-97,9 en test_v1/v2; 70,0 en OOD India | Apache 2.0 | Hugging Face |
| Qwen3.5-4B sin entrenar (few-shot) | 4B | no disponible | macro-F1 72,7-75,7 en test_v1/v2; 43,9 en cross-script | Apache 2.0 | Hugging Face |
| Fuzzy matching clasico | no aplica | no aplica | macro-F1 54,2-54,3 en test_v1/v2; 16,4 en cross-script | no disponible | implementacion propia |

No se han identificado en la informacion disponible otros modelos comparables especificos de name matching KYC para la India.

## Limitaciones y advertencias

- Los lookalikes de nombre de pila con una sola letra de diferencia (Tejas/Tejal, Pranav/Pranay) y sus versiones con ruido OCR se aceptan aun como variantes ortograficas en algunos casos.
- Los falsos positivos OOD son del 27 %, por lo que se recomienda mantener revision humana para las decisiones `SAME` en nombres casi identicos.
- Los datos de entrenamiento son sinteticos y generados por reglas, no registros KYC reales; el test OOD se construyo junto a los datos de v4, por lo que esta sesgado hacia lo que v4 anade.
- El F1 multi-script OOD bajo de 86,1 a 82,2 en fp16 (aunque subio a 89,8 en 4-bit).
- Cargar con `AutoModelForCausalLM` en lugar de `AutoModelForImageTextToText` hace que PEFT no encuentre los 128 modulos objetivo y ejecute silenciosamente el modelo base sin entrenar.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B tiene su propia licencia que debe verificarse por separado.
- No hay datos publicados sobre longitud de contexto, latencia ni throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AryanM121/kyc-name-match-judge-qwen3.5-4b-v4
- Version v3: https://huggingface.co/AryanM121/kyc-name-match-judge-qwen3.5-4b
- Dataset: https://huggingface.co/datasets/AryanM121/indian-kyc-name-pairs-v4
- Repositorio GitHub: https://github.com/AryanMashalkar/kyc-name-match-judge
- Notebook de verificacion en Kaggle: https://www.kaggle.com/code/aryanmashalkar/kyc-name-match-judge-v4-verify
- Modelo en Kaggle: https://www.kaggle.com/models/aryanmashalkar/kyc-name-match-judge-v4
- Dataset en Kaggle: https://www.kaggle.com/datasets/aryanmashalkar/indian-kyc-name-pairs-v4
