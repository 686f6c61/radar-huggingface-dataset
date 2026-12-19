# AryanM121/kyc-name-match-judge-qwen3.5-4b-v6

## Resumen

KYC Name-Mismatch Judge v6 es un adaptador LoRA entrenado sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por AryanM121 con la herramienta AutoScientist de Adaption. Resuelve un problema muy concreto del sector financiero indio: decidir si dos nombres de cliente, potencialmente escritos en sistemas de escritura distintos (latino, devanagari, tamil, telugu, bengali o gujarati), corresponden a la misma persona. La salida es un objeto JSON con una decisión entre tres clases (`SAME`, `NEEDS_PROOF`, `DIFFERENT`) y una justificación textual.

El modelo esta pensado para autoalojarse dentro de la red de un banco o entidad financiera, de modo que los nombres de los clientes no salgan de las instalaciones. Con 4.000 millones de parametros en el modelo base y un adaptador LoRA de rango 64, cabe en una unica GPU T4 (unos 10 GB de VRAM en fp16) o incluso en CPU mediante la version GGUF Q8_0 (4,5 GB de archivo). La version v6 corrige la principal debilidad de la v5: los pares de nombres entre escrituras que difieren en una sola letra (Kumar frente a कुमारी, Rana frente a Rane, Alam frente a Azam).

La relevancia actual radica en que demuestra que un modelo pequeno ajustado con LoRA puede superar a un modelo de razonamiento de 397.000 millones de parametros en una tarea vertical concreta, con una reduccion de dos ordenes de magnitud en tokens de salida (unos 19 frente a 2.148 por par) y sin exponer datos personales a una API externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptador LoRA (r=64, alpha=128, dropout=0,05) sobre Qwen/Qwen3.5-4B |
| Parametros totales | 4B en el modelo base; adaptador LoRA con 128 capas `lora_A.default` |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q8_0 (verificado); fp16 en el adaptador PEFT; fp32 en CPU para v5 |
| Idiomas soportados | Ingles (en), hindi (hi), tamil (ta), telugu (te), bengali (bn), gujarati (gu) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) y GGUF Q8_0 |
| Libreria | peft |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 0,4 GB |
| Modelo base | Qwen/Qwen3.5-4B |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 64 y alpha 128 con dropout 0,05 montado sobre Qwen/Qwen3.5-4B. Se entreno durante 3 epocas con una tasa de aprendizaje maxima de 2e-4, elegida por AutoScientist en una ejecucion de 3 iteraciones con una tasa de victoria mejor de 0,6243 (run `f8868b6a-738b-4901-a5ba-5679773191ed`). El adaptador anade 128 capas `lora_A.default`; la model card advierte que hay que cargarlo con `AutoModelForImageTextToText`, porque `AutoModelForCausalLM` descarta silenciosamente todas las capas LoRA en Qwen3.5.

El conjunto de entrenamiento tiene 18.999 filas: las 15.576 de la v5 mas 3.423 pares minimos entre escrituras extraidos del split de entrenamiento de AI4Bharat Aksharantar (licencia CC-BY 4.0). De esos 3.423 pares, 1.924 son `DIFFERENT` (sufijo de genero, vocal final, una consonante), 1.000 son variantes `SAME` en la misma escritura y 499 son variantes ortograficas `SAME`. El solapamiento normalizado de tokens con los siete conjuntos de test es cero. No se menciona en la informacion disponible el uso de RLHF, DPO ni datos de vision, pese a que el pipeline declarado es image-text-to-text.

## Capacidades

- Clasificacion de pares de nombres en tres clases: `SAME`, `NEEDS_PROOF` y `DIFFERENT`, con salida JSON estructurada (`{"decision": ..., "reason": ...}`).
- Emparejamiento de entidades entre sistemas de escritura: latin, devanagari, tamil, telugu, bengali y gujarati.
- Manejo de transliteraciones y variantes ortograficas (por ejemplo, Prakash/Prakas, Sourabh/Sourav).
- Deteccion de pares minimos entre escrituras que difieren en una sola letra (Kumar frente a कुमारी, Rana frente a Rane, Alam frente a Azam).
- Simetria: intercambiar el nombre A y el nombre B solo cambio 2 de 180 respuestas en el conjunto de formatos de documento (frente a 6 en la v5).
- Reflexividad: `judge(A, A)` devuelve `SAME` en 60 de 60 nombres en 6 escrituras.
- Guardas opcionales en `strict_mode.py`: `xscript_guard` (reduce los falsos aceptados entre escrituras del 46,2 % al 21,2 % en Aksharantar-230 y del 42,0 % al 17,0 % en blind-200, medido sobre la v5) y guarda de simetria (desacuerdo -> `NEEDS_PROOF`).
- Generacion con modo de pensamiento desactivado y decodificacion codiciosa (greedy).
- No se documentan capacidades de tool calling, agentes, vision, audio ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Verificacion de identidad en el alta de clientes (onboarding KYC): el modelo compara el nombre del documento oficial con el nombre declarado por el cliente y devuelve `SAME`, `NEEDS_PROOF` o `DIFFERENT`, lo que permite automatizar la aprobacion de coincidencias exactas y enrutar a revision humana solo los casos dudosos.
- Conciliacion entre documentos en distintos sistemas de escritura: en un banco indio, un pasaporte en latin y un documento en devanagari o tamil pueden compararse directamente; el modelo alcanza un 98,8 % de macro-F1 y un 0,0 % de falsos aceptados en el conjunto cross-script de 330 pares.
- Revision de sanciones y listas de vigilancia: para descartar falsos positivos de listas de sanciones, el modelo distingue entre variantes ortograficas legitimas y nombres realmente distintos, reduciendo el volumen de alertas enviadas a analistas.
- Procesamiento de formularios y documentos escaneados: el conjunto de formatos de documento (180 pares, ciego y congelado) obtiene un 100,0 % de macro-F1 y un 0,0 % de falsos aceptados, lo que lo hace apto para pipelines de extraccion de documentos.
- Despliegue en el perimetro del banco: al caber en una T4 con unos 10 GB de VRAM en fp16 o ejecutarse en CPU con el GGUF Q8_0 de 4,5 GB, los nombres de los clientes no salen de la red interna, a diferencia de una llamada a una API externa.
- Clasificacion masiva por lotes en CPU: con unos 19 tokens de salida por par (frente a 2.148 del modelo de 397B con razonamiento), el coste por par es minimo y permite procesar colas de verificacion retroactiva de clientes existentes.
- Integracion en pipelines de CI/CD de reglas de cumplimiento: la salida JSON determinista y la decodificacion greedy permiten usar el modelo como un componente verificable dentro de pruebas automatizadas de sistemas de identidad.

## Benchmarks y rendimiento

Resultados de macro-F1 y porcentaje de falsos aceptados sobre conjuntos de test:

| Conjunto de test | Fuzzy | Qwen3.5-397B (razonamiento) | v5 4B | v6 4B |
|---|---|---|---|---|
| test_v1 (440) | 54,3 / 11,2 | no ejecutado | 99,2 / 0,0 | 100,0 / 0,0 |
| test_v2 (440) | 54,2 / 13,3 | no ejecutado | 99,8 / 0,0 | 99,1 / 0,0 |
| cross-script (330) | 16,4 / 0,0 | 96,1 / 0,5 | 98,2 / 1,4 | 98,8 / 0,0 |
| OOD India (150), diagnostico | 45,7 / 21,0 | 85,9 / 14,0 | 88,7 / 15,0 | 94,1 / 3,0 |
| Formatos de documento (180), ciego congelado | 45,0 / 30,0 | 97,8 / 2,5 | 98,3 / 1,7 | 100,0 / 0,0 |

Resultados sobre los conjuntos Aksharantar (precision y nombres distintos aceptados):

| Conjunto Aksharantar | Fuzzy | Qwen3.5-397B | v5 4B | v6 4B |
|---|---|---|---|---|
| Aksharantar-230, diagnostico | 34,8 % / 0 de 80 | no ejecutado | 81,7 % / 37 de 80 | 95,7 % / 8 de 80 |
| Aksharantar-blind-200, ciego congelado | 50,0 % / 0 de 100 | 73,5 % / 40 de 100 | 76,0 % / 42 de 100 | 94,0 % / 5 de 100 |

Pruebas pareadas (McNemar exacto, intervalo de confianza bootstrap sobre la diferencia de F1):

| Comparacion | Diferencia F1 | p-valor |
|---|---|---|
| test_v1 (440): v6 vs v5 | +0,8 [0,0; 1,9] | 0,25 |
| test_v2 (440): v6 vs v5 | -0,7 [-1,5; 0,0] | 0,25 |
| cross-script (330): v6 vs v5 | +0,6 [-1,0; 2,5] | 0,727 |
| cross-script (330): v6 vs 397B | +2,7 [0,8; 4,8] | 0,000311 |
| OOD India (150): v6 vs v5 | +5,4 [-0,1; 10,8] | 0,0963 |
| OOD India (150): v6 vs 397B | +8,2 [1,6; 14,4] | 0,0146 |
| Formatos de documento (180): v6 vs v5 | +1,7 [0,0; 4,0] | 0,25 |
| Formatos de documento (180): v6 vs 397B | +2,2 [0,5; 5,0] | 0,125 |
| Aksharantar-230: v6 vs v5 | +12,1 [8,4; 16,1] | 4,66e-10 |
| Aksharantar-blind-200: v6 vs v5 | +12,4 [8,5; 16,6] | 4,41e-08 |
| Aksharantar-blind-200: v6 vs 397B | +13,6 [9,4; 18,0] | 1,31e-08 |

La v6 se evaluo como GGUF Q8_0 fusionado a traves de llama.cpp (greedy, sin modo de pensamiento); la v5 en CPU en fp32. Q8_0 igualo exactamente a fp32 en el test de formatos de documento para la v5. Los dos conjuntos ciegos se construyeron y hashearon antes de que existiera el modelo que evaluan. OOD India y Aksharantar-230 se usaron para detectar debilidades entre versiones, por lo que son diagnosticos y no ciegos.

## Requisitos de hardware

- VRAM estimada: unos 10 GB en fp16 en una GPU T4 para el modelo fusionado; el adaptador PEFT sobre el base de 4B requiere el mismo orden de magnitud.
- GGUF Q8_0: archivo de 4,5 GB, ejecutable en CPU.
- GPU recomendadas: NVIDIA T4 (verificado con el cuaderno T4 de la model card); no se especifican otras GPU en la informacion disponible.
- Cabe en GPU de consumo: no se detalla en la informacion disponible; por tamano (4B en fp16, ~10 GB), una GPU con 12-16 GB de VRAM deberia poder alojarlo, aunque no esta verificado en la model card.
- Opciones de despliegue: transformers con PEFT (`AutoModelForImageTextToText` + `PeftModel`), llama.cpp (GGUF) y Ollama (Modelfile con `temperature 0`, `num_predict 64` y `"think": false` en `/api/chat`). Ollama se verifico con el archivo Q8_0 de la v5, de la misma arquitectura.
- Latencia y throughput: no disponibles; la model card solo indica unos 19 tokens de salida por par frente a 2.148 del modelo de 397B con razonamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro-F1 (cross-script) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KYC Name-Match Judge v6 (Qwen3.5-4B LoRA) | 4B | no disponible | 98,8 / 0,0 | Apache 2.0 | Hugging Face (adaptador y GGUF) |
| KYC Name-Match Judge v5 | 4B | no disponible | 98,2 / 1,4 | Apache 2.0 | Hugging Face |
| Qwen3.5-397B con razonamiento | 397B | no disponible | 96,1 / 0,5 | no disponible | API alojada |
| Emparejamiento difuso (fuzzy, linea base) | no aplica | no aplica | 16,4 / 0,0 | no aplica | no aplica |

La comparativa se limita a los modelos evaluados en la model card: la v5, el modelo base de 397B con razonamiento y una linea base de emparejamiento difuso. No se proporcionan datos de otros modelos de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- Los nombres de entrenamiento son sinteticos o provienen de Aksharantar; los formatos de documento son reales.
- Las escrituras fuera de las seis soportadas (gurmukhi, odia, malayalam, kannada) no se han probado.
- En Aksharantar-blind-200, 5 de 100 nombres distintos siguen aceptandose como `SAME`. Conviene mantener una persona en el bucle para decisiones `SAME` con nombres casi identicos o activar las guardas.
- En test_v2 la v6 obtiene 99,1 frente al 99,8 de la v5 (ambas medidas como Q8_0, p = 0,25): rechazo 4 variantes ortograficas latinas (Prakash/Prakas, Sourabh/Sourav). Son errores del lado seguro, que se envian a revision humana.
- La guarda de simetria (desacuerdo -> `NEEDS_PROOF`) solo reduce el F1 en formatos de documento (100,0 -> 98,9), ya que la v6 tiene 0 falsos aceptados ahi.
- Hay que cargar el adaptador con `AutoModelForImageTextToText`; `AutoModelForCausalLM` descarta silenciosamente las 128 capas LoRA en Qwen3.5.
- El pipeline declarado es image-text-to-text, pero no hay evidencia en la informacion disponible de capacidades de vision en el adaptador.
- No se documentan sesgos concretos ni riesgos de alucinacion mas alla de los falsos aceptados medidos; la salida es JSON corto y determinista con decodificacion greedy.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-4B tiene su propia licencia que debe verificarse por separado (no disponible en esta informacion).

## Enlaces

- Hugging Face (adaptador PEFT): https://huggingface.co/AryanM121/kyc-name-match-judge-qwen3.5-4b-v6
- Hugging Face (GGUF Q8_0): https://huggingface.co/AryanM121/kyc-name-match-judge-qwen3.5-4b-v6-GGUF
- Codigo y evidencia: https://github.com/AryanMashalkar/kyc-name-match-judge
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Conjunto de datos: https://huggingface.co/datasets/AryanM121/indian-kyc-name-pairs-v6
- Aksharantar (AI4Bharat, CC-BY 4.0): no se proporciona URL en la informacion disponible.
