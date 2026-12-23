# AryanM121/kyc-name-match-judge-qwen3.5-4b-v6

## Resumen

El modelo `AryanM121/kyc-name-match-judge-qwen3.5-4b-v6` es un adaptador LoRA (PEFT) sobre el modelo base `Qwen/Qwen3.5-4B`, entrenado por el usuario AryanM121 con la plataforma AutoScientist de Adaption. Su proposito es actuar como juez de coincidencia de nombres en procesos de KYC (Know Your Customer) en la India: recibe dos nombres escritos en latin, devanagari, tamil, telugu, bengali o gujarati y devuelve una decision estructurada (`SAME`, `NEEDS_PROOF` o `DIFFERENT`) junto con una justificacion.

La relevancia practica del modelo radica en su enfoque de despliegue local: al ser un adaptador de 0,4 GB sobre un base de 4B, puede ejecutarse en una unica GPU (o incluso en CPU mediante GGUF), lo que permite a entidades financieras procesar nombres de clientes sin sacarlos de su red. La version v6 corrige la debilidad principal de v5: los pares de nombres en scripts distintos que difieren en una sola letra (por ejemplo, Kumar frente a कुमारी o Rana frente a Rane).

El modelo se distribuye con licencia Apache 2.0, soporta seis idiomas (ingles, hindi, tamil, telugu, bengali y gujarati) y esta etiquetado con el pipeline `image-text-to-text`, aunque su uso documentado es exclusivamente textual para comparacion de nombres.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-4B) con adaptador LoRA (PEFT) |
| Parametros totales | 4B (modelo base); adaptador LoRA con r=64, alpha=128, dropout=0,05 y 128 capas LoRA |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp16, NF4 (4-bit), GGUF Q8_0 |
| Idiomas soportados | Ingles (en), hindi (hi), tamil (ta), telugu (te), bengali (bn), gujarati (gu) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF disponible en repositorio separado |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre `Qwen/Qwen3.5-4B`, una arquitectura transformer de 4.000 millones de parametros. El adaptador tiene rango 64, alpha 128 y dropout 0,05, con 128 capas LoRA que deben cargarse mediante `PeftModel` sobre el modelo base. La model card advierte que `AutoModelForCausalLM` descarta silenciosamente las 128 capas LoRA en Qwen3.5, por lo que es obligatorio usar `AutoModelForImageTextToText`.

El entrenamiento se realizo con AutoScientist (run `f8868b6a-738b-4901-a5ba-5679773191ed`), 3 iteraciones, mejor win rate de 0,6243, 3 epocas y learning rate maximo de 2e-4. El dataset consta de 18.999 filas: las 15.576 de v5 mas 3.423 pares minimos cross-script extraidos del split de entrenamiento de AI4Bharat Aksharantar (licencia CC-BY 4.0), compuestos por 1.924 pares `DIFFERENT` (sufijo de genero, vocal final, una consonante), 1.000 variantes `SAME` de mismo script y 499 variantes ortograficas `SAME`. El solapamiento normalizado de tokens con los 7 conjuntos de test es 0.

La innovacion tecnica destacable es el enfoque de evaluacion: dos conjuntos ciegos congelados (document formats y Aksharantar-blind-200) fueron construidos y hasheados antes de existir los datos de entrenamiento del modelo evaluado, lo que reduce el riesgo de contaminacion.

## Capacidades

- Clasificacion de pares de nombres en tres categorias: `SAME`, `NEEDS_PROOF` y `DIFFERENT`, con justificacion textual.
- Comparacion cross-script entre latin, devanagari, tamil, telugu, bengali y gujarati, incluyendo transliteracion implicita.
- Deteccion de pares minimos que difieren en una sola letra, sufijo de genero o vocal final.
- Salida estructurada en JSON (`{"decision": ..., "reason": ...}`).
- Generacion muy concisa: mediana de aproximadamente 19 tokens de salida por par, frente a 2.148 tokens del Qwen3.5-397B con razonamiento.
- Modo de pensamiento desactivado recomendado (greedy, thinking off) para inferencia.
- Guardas opcionales en `strict_mode.py`: guarda cross-script (`xscript_guard`) y guarda de simetria (si intercambiar A y B produce decisiones distintas, devuelve `NEEDS_PROOF`).
- Propiedad de reflexividad verificada: `judge(A, A)` devuelve `SAME` en 60 de 60 nombres en 6 scripts.

## Casos de uso

- Verificacion de identidad en onboarding bancario: el modelo compara el nombre del documento de identidad con el nombre declarado por el cliente y devuelve `SAME`, `NEEDS_PROOF` o `DIFFERENT`, permitiendo automatizar la primera revision sin exponer datos personales fuera de la red del banco.
- Procesamiento de documentos KYC en multiples scripts: al soportar latin, devanagari, tamil, telugu, bengali y gujarati, puede emparejar nombres de documentos oficiales indios con formularios en ingles sin requerir transliteracion manual previa.
- Revision de listas de sanciones y PEP: el modelo puede usarse como filtro de falsos positivos al comparar nombres de clientes con entradas de listas de vigilancia, reduciendo alertas innecesarias antes de la revision humana.
- Despliegue en sucursales con hardware limitado: con 4,5 GB en GGUF Q8_0 y ejecucion en CPU, es viable en entornos sin GPU dedicada, como sucursales rurales o sistemas legacy.
- Auditoria de decisiones KYC: la salida incluye una justificacion textual, lo que facilita el registro de trazas para cumplimiento normativo y revisiones posteriores.
- Integracion en pipelines de resolucion de entidades: el modelo puede alimentar un sistema de entity resolution que consolide registros duplicados de clientes entre bases de datos con distintos alfabetos.
- Evaluacion de calidad de datos: puede detectar variantes ortograficas legitimas (por ejemplo, diferencias de transliteracion) frente a nombres genuinamente distintos, util para limpieza de bases de datos de clientes.

## Benchmarks y rendimiento

Resultados de macro-F1 y porcentaje de falsos positivos (false-accept %) en los conjuntos de evaluacion:

| Test set | Fuzzy | Qwen3.5-397B (reasoning) | v5 4B | v6 4B |
|---|---|---|---|---|
| test_v1 (440) | 54,3 / 11,2 | no ejecutado | 99,2 / 0,0 | 100,0 / 0,0 |
| test_v2 (440) | 54,2 / 13,3 | no ejecutado | 99,8 / 0,0 | 99,1 / 0,0 |
| cross-script (330) | 16,4 / 0,0 | 96,1 / 0,5 | 98,2 / 1,4 | 98,8 / 0,0 |
| OOD India (150), diagnostico | 45,7 / 21,0 | 85,9 / 14,0 | 88,7 / 15,0 | 94,1 / 3,0 |
| Document formats (180), ciego congelado | 45,0 / 30,0 | 97,8 / 2,5 | 98,3 / 1,7 | 100,0 / 0,0 |

Resultados en conjuntos Aksharantar (precision / nombres distintos aceptados como iguales):

| Conjunto | Fuzzy | Qwen3.5-397B | v5 4B | v6 4B |
|---|---|---|---|---|
| Aksharantar-230, diagnostico | 34,8% / 0 de 80 | no ejecutado | 81,7% / 37 de 80 | 95,7% / 8 de 80 |
| Aksharantar-blind-200, ciego congelado | 50,0% / 0 de 100 | 73,5% / 40 de 100 | 76,0% / 42 de 100 | 94,0% / 5 de 100 |

Verificacion en Kaggle T4 (cuantizacion y VRAM):

| Modelo | test_v1 | test_v2 | cross-script | OOD | docformat | Aksharantar-230 | Blind-200 | VRAM |
|---|---|---|---|---|---|---|---|---|
| v6 4B fp16 | 100,0/0,0 | 99,1/0,0 | 98,8/0,0 | 94,1/3,0 | 100,0/0,0 | 95,7% / 8 de 80 | 94,0% / 5 de 100 | 10,1 GB |
| v6 4B NF4 | 99,7/0,0 | 98,7/0,0 | 97,9/0,5 | 95,4/4,0 | 99,4/0,0 | 96,5% / 4 de 80 | 93,0% / 5 de 100 | 4,7 GB |
| v5 4B fp16 | 99,2/0,0 | 99,8/0,0 | 98,2/1,4 | 88,7/15,0 | 98,3/1,7 | 82,6% / 36 de 80 | 76,5% / 41 de 100 | 10,1 GB |

Tests pareados destacados (McNemar exacto, IC bootstrap sobre la diferencia de F1): en Aksharantar-blind-200, v6 frente a v5 mejora +12,4 F1 [8,5; 16,6] con p = 4,41e-08; v6 frente a 397B mejora +13,6 F1 [9,4; 18,0] con p = 1,31e-08. En cross-script (330), v6 frente a 397B mejora +2,7 F1 [0,8; 4,8] con p = 0,000311. En OOD India, v6 frente a 397B mejora +8,2 F1 [1,6; 14,4] con p = 0,0146. Las diferencias frente a v5 en test_v1, test_v2, cross-script y document formats no son estadisticamente significativas (p >= 0,25).

## Requisitos de hardware

- VRAM estimada: 10,1 GB en fp16; 4,7 GB en cuantizacion NF4; 4,5 GB de archivo GGUF Q8_0 que puede ejecutarse en CPU.
- GPU recomendadas: funciona en una unica NVIDIA T4 (verificado en Kaggle), asi como en GPUs de 16 GB o superiores (RTX 4090, A100, H100). En consumer GPU cabe en RTX 4090 en fp16 y en GPUs de 8 GB en NF4.
- Cabe en consumer GPU: si, en fp16 en tarjetas de 12 GB o mas; en NF4 en tarjetas de 8 GB.
- Opciones de despliegue: llama.cpp mediante GGUF Q8_0 (verificado con resultados identicos a fp16 en los conjuntos de test), transformers con PEFT (`PeftModel` sobre `AutoModelForImageTextToText`), y despliegue en CPU para entornos sin GPU.
- Latencia y throughput: no disponibles en la informacion proporcionada. La mediana de tokens de salida por par es de aproximadamente 19, lo que sugiere baja carga de generacion por inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Blind-200 (acc / FA) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kyc-name-match-judge v6 (este) | 4B + LoRA | no disponible | 94,0% / 5 de 100 | Apache 2.0 | Hugging Face (adaptador y GGUF) |
| kyc-name-match-judge v5 | 4B + LoRA | no disponible | 76,0% / 42 de 100 | Apache 2.0 | Hugging Face |
| Qwen3.5-397B (reasoning) | 397B | no disponible | 73,5% / 40 de 100 | no disponible | no disponible |
| Fuzzy matching (baseline clasico) | no aplica | no aplica | 50,0% / 0 de 100 | no aplica | no aplica |

El modelo v6 supera tanto a su version anterior (v5) como al modelo de 397B con razonamiento en el conjunto ciego Aksharantar-blind-200, con una huella de memoria de aproximadamente 10 GB frente al servidor multi-GPU necesario para el 397B.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en comparacion de nombres para KYC indio; no es un modelo generalista y su uso fuera de ese dominio no esta validado.
- La evaluacion OOD India (150 pares) es diagnostica, no ciega, y muestra un 3,0% de falsos positivos en v6; en escenarios fuera de distribucion los errores pueden aumentar.
- El pipeline declarado es `image-text-to-text`, pero no hay evidencia en la model card de capacidades de vision utilizadas; el uso documentado es textual.
- Es obligatorio cargar con `AutoModelForImageTextToText`; usar `AutoModelForCausalLM` descarta silenciosamente las 128 capas LoRA.
- La generacion debe hacerse con thinking off y greedy; no se documentan resultados con otras configuraciones de decodificacion.
- La guarda de simetria en `strict_mode.py` reduce el F1 de 100,0 a 98,9 en document formats, aunque elimina el riesgo de respuestas asimetricas.
- El modelo puede devolver `NEEDS_PROOF` en casos ambiguos; en produccion debe combinarse con revision humana para decisiones de rechazo.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3.5-4B tiene sus propias condiciones que deben verificarse.
- No se dispone de informacion sobre sesgos demograficos o linguisticos mas alla de los conjuntos de evaluacion publicados.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/AryanM121/kyc-name-match-judge-qwen3.5-4b-v6
- Hugging Face (GGUF): https://huggingface.co/AryanM121/kyc-name-match-judge-qwen3.5-4b-v6-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset: https://huggingface.co/datasets/AryanM121/indian-kyc-name-pairs-v6
- Repositorio de codigo y evidencia: https://github.com/AryanMashalkar/kyc-name-match-judge
- Notebook de verificacion en Kaggle: https://www.kaggle.com/code/aryanmashalkar/kyc-name-match-judge-v6-verify
