# AryanM121/kyc-name-match-judge-qwen3.5-4b-v5

## Resumen

KYC Name-Mismatch Judge v5 es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por AryanM121 y entrenado con AutoScientist de Adaption. Resuelve un problema muy concreto del sector financiero indio: determinar si dos nombres de cliente, que pueden aparecer en distintos alfabetos (latin, devanagari, tamil, telugu, bengali, gujarati) y con ruido de OCR o variaciones de transliteracion, corresponden a la misma persona. La salida es estructurada: `{"decision": SAME | NEEDS_PROOF | DIFFERENT, "reason": ...}`.

El modelo esta pensado para autoalojarse dentro de la red de un banco, de modo que los nombres de los clientes no salgan de las instalaciones. Con 4.000 millones de parametros en el base y un adaptador LoRA de rango 64, el repositorio ocupa 0,4 GB, lo que permite ejecutarlo en una sola GPU. La relevancia actual radica en que el autor reporta resultados que igualan o superan a un Qwen3.5-397B con razonamiento en tareas de resolucion de entidades entre alfabetos, a una fraccion del coste computacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5) con adaptador LoRA (r64, alpha 128, dropout 0,05) sobre el modelo base |
| Parametros totales | No disponible (base Qwen3.5-4B; adaptador LoRA r64) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles, hindi, tamil, telugu, bengali, gujarati |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT); libreria `peft` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-4B, un transformer multimodal de la familia Qwen3.5. El adaptador LoRA tiene rango 64, alpha 128 y dropout 0,05, y se entrena durante 2 epocas con una tasa de aprendizaje maxima de 2e-4, elegida por AutoScientist. El pipeline declarado es `image-text-to-text`, por lo que el modelo base admite entradas de imagen y texto; el adaptador se carga con `AutoModelForImageTextToText` y `PeftModel`.

El entrenamiento se realizo con AutoScientist de Adaption (ejecucion `bb1caa44-20f0-47ea-a22f-4626de99d6af`, 3 iteraciones, mejor win rate 0,640). El dataset consta de 15.576 filas: las 10.886 de la version v4 mas 4.690 filas nuevas orientadas a las debilidades detectadas en v4 (nombres de pila con una letra de diferencia bajo titulos, etiquetas de relacion, ruido de OCR, espacios fusionados y otros alfabetos), cada una con un contraste SAME con el mismo ruido. El solapamiento de tokens con los cinco conjuntos de test es 0. La model card indica que los nombres son sinteticos, aunque los formatos de documento son reales.

## Capacidades

- Comparacion de nombres para KYC con salida estructurada en JSON (`decision` y `reason`).
- Clasificacion en tres clases: SAME, NEEDS_PROOF y DIFFERENT.
- Manejo de transliteraciones y variaciones ortograficas entre latin, devanagari, tamil, telugu, bengali y gujarati.
- Robustez frente a ruido de OCR, espacios fusionados, titulos y etiquetas de relacion.
- Soporte multilingue limitado a los seis idiomas declarados.
- Capacidad de imagen-texto heredada del modelo base (pipeline `image-text-to-text`).
- Modo de alta seguridad opcional (`strict_mode.py` en el repositorio de GitHub) que enruta variantes ortograficas a revision.
- Generacion con thinking desactivado y decodificacion greedy recomendada por el autor.

## Casos de uso

- Triaje de nombres en onboarding KYC: el modelo compara el nombre del documento de identidad con el declarado por el cliente y devuelve SAME, NEEDS_PROOF o DIFFERENT, reduciendo la carga manual en el area de cumplimiento.
- Revision de expedientes con OCR ruidoso: al estar entrenado con ruido de OCR y espacios fusionados, puede procesar nombres extraidos automaticamente de documentos escaneados sin depender de una limpieza previa perfecta.
- Verificacion entre alfabetos: para clientes que presentan documentacion en devanagari, tamil, telugu, bengali o gujarati frente a registros en latin, el modelo resuelve la correspondencia sin un motor de transliteracion externo.
- Deteccion de suplantacion o coincidencias sospechosas: la clase DIFFERENT y la tasa de falsos positivos reportada (0,0 % en test_v1 y test_v2) permiten filtrar pares que no deberian aceptarse automaticamente.
- Despliegue en red interna bancaria: al ejecutarse en una sola GPU y no requerir llamadas a APIs externas, los nombres de clientes permanecen dentro de las instalaciones, lo que facilita el cumplimiento de requisitos de privacidad.
- Enrutado a revision humana: la clase NEEDS_PROOF y el modo `strict_mode.py` permiten construir un flujo human-in-the-loop donde solo los casos ambiguos llegan a un analista.
- Auditoria y explicabilidad: el campo `reason` de la salida permite registrar justificaciones por par comparado, util en auditorias de cumplimiento.

## Benchmarks y rendimiento

Resultados reportados por el autor (macro-F1 / porcentaje de falsos positivos):

| Conjunto de test | Fuzzy | 4B sin entrenar | Qwen3.5-397B con razonamiento | v4 4B | v5 4B |
|---|---|---|---|---|---|
| test_v1 (440) | 54,3 / 11,2 | 75,7 / 5,8 | no ejecutado | 98,4 / 0,0 | 99,2 / 0,0 |
| test_v2 (440) | 54,2 / 13,3 | 72,7 / 7,1 | no ejecutado | 99,5 / 0,0 | 99,8 / 0,0 |
| cross-script (330) | 16,4 / 0,0 | 43,9 / 32,4 | 96,1 / 0,5 | 97,9 / 0,9 | 98,2 / 1,4 |
| OOD India (150) | 45,7 / 21,0 | no ejecutado | 85,9 / 14,0 | 78,6 / 27,0 | 88,7 / 15,0 |
| Formatos de documento (180, congelado) | 45,0 / 30,0 | no ejecutado | 97,8 / 2,5 | 92,2 / 11,7 | 98,3 / 1,7 |

Pruebas de McNemar exactas reportadas: v5 supera a v4 en OOD (+10,1 F1, IC 95 % de 4,6 a 16,1, p = 0,004) y en formatos de documento (+6,1, IC de 1,6 a 10,8, p = 0,013); supera al 397B en cross-script (p = 0,002) y empata en OOD (p = 0,41) y formatos de documento (p = 1,0). v4 y v5 se evaluaron en CPU a partir de respuestas guardadas por par; el 397B uso su razonamiento por defecto (mediana de aproximadamente 1.600 a 2.300 tokens de pensamiento por par) y un par sin respuesta final cuenta como incorrecto. El test de formatos de documento se construyo y se hasheo antes de que existieran datos de entrenamiento de v5.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el adaptador ocupa 0,4 GB y el modelo base Qwen3.5-4B en float16 requiere aproximadamente 8 GB, por lo que una GPU de 16 GB o superior es suficiente segun el autor ("runs on one GPU").
- GPU recomendadas: no disponible; el autor indica que se ejecuta en una sola GPU dentro de la red del banco.
- Cabe en GPU de consumo: previsiblemente si, en tarjetas con 16 GB o mas, aunque el autor no lo confirma.
- Opciones de despliegue: `transformers` con `AutoModelForImageTextToText` y `peft` (`PeftModel.from_pretrained`); el autor advierte que `AutoModelForCausalLM` descarta silenciosamente las 128 capas LoRA en Qwen3.5. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor recomienda decodificacion greedy y thinking desactivado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (OOD India F1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KYC Name-Mismatch Judge v5 (LoRA sobre Qwen3.5-4B) | Base 4B + LoRA r64 | No disponible | 88,7 | Apache 2.0 | Hugging Face (adaptador PEFT) |
| KYC Name-Mismatch Judge v4 (LoRA sobre Qwen3.5-4B) | Base 4B + LoRA | No disponible | 78,6 | Apache 2.0 | Version anterior del mismo autor |
| Qwen3.5-397B con razonamiento | 397B | No disponible | 85,9 | No disponible en la informacion | Uso general, no especializado en KYC |
| 4B sin entrenar (base Qwen3.5-4B) | 4B | No disponible | No ejecutado | Apache 2.0 (base) | Hugging Face |

## Limitaciones y advertencias

- Los nombres del conjunto de entrenamiento son sinteticos, aunque los formatos de documento son reales; el rendimiento en nombres reales de produccion puede diferir.
- En el test OOD, el 15 % de los pares que no son iguales se aceptan como SAME, por lo que el autor recomienda usarlo como ayuda de triaje con revision humana.
- La tasa de falsos positivos en cross-script es del 1,4 %, superior a la de v4 (0,9 %), aunque la F1 mejora.
- El modelo esta especializado exclusivamente en comparacion de nombres para KYC en India; no es un modelo de proposito general.
- La carga requiere `AutoModelForImageTextToText`; usar `AutoModelForCausalLM` descarta las capas LoRA sin aviso.
- El prompt debe ser el texto de politica del campo `prompt` del dataset, con thinking desactivado y decodificacion greedy.
- La longitud de contexto y los tipos de cuantizacion no estan documentados.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B tiene su propia licencia que debe verificarse por separado.
- Existe un modo `strict_mode.py` opcional para entornos de alta seguridad que enruta variantes ortograficas a revision.

## Enlaces

- Hugging Face: https://huggingface.co/AryanM121/kyc-name-match-judge-qwen3.5-4b-v5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset: https://huggingface.co/datasets/AryanM121/indian-kyc-name-pairs-v5
- Pagina de evidencia: https://aryanmashalkar.github.io/kyc-name-match-judge/
- Codigo: https://github.com/AryanMashalkar/kyc-name-match-judge
- Imagen de benchmark: https://raw.githubusercontent.com/AryanMashalkar/kyc-name-match-judge/main/assets/benchmark_v5.png
