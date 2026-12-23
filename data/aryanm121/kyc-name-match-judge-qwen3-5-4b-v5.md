# AryanM121/kyc-name-match-judge-qwen3.5-4b-v5

## Resumen

El modelo `AryanM121/kyc-name-match-judge-qwen3.5-4b-v5` es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por AryanM121 y entrenado con la herramienta AutoScientist de Adaption. Resuelve un problema concreto de cumplimiento normativo: la verificacion de nombres en procesos KYC (Know Your Customer) en India, donde los nombres pueden aparecer en latin, devanagari, tamil, telugu, bengali o gujarati, con transliteraciones y ruido OCR. El modelo recibe dos nombres y devuelve una decision estructurada en JSON (`SAME`, `NEEDS_PROOF` o `DIFFERENT`) junto con una justificacion.

Su relevancia radica en que sustituye a la coincidencia difusa (fuzzy matching) tradicional, que obtiene un macro-F1 de entre el 16% y el 54% segun el conjunto de prueba, por un juez autoalojable que alcanza entre el 88% y el 99,8% de macro-F1 en los cinco conjuntos evaluados, con tasas de falso positivo cercanas al 0% en los conjuntos en escritura latina. Al ser un adaptador LoRA de 0,4 GB sobre un modelo de 4B, puede ejecutarse en una sola GPU dentro de la red del banco, sin enviar datos de clientes a terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-4B) con adaptador LoRA (r=64, alpha=128, dropout=0,05) |
| Parametros totales | 4B en el modelo base; el adaptador LoRA ocupa 0,4 GB en el repositorio |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles, hindi, tamil, telugu, bengali, gujarati (en, hi, ta, te, bn, gu) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen/Qwen3.5-4B, un transformer decoder-only multimodal (pipeline `image-text-to-text`). El adaptador se aplica con `AutoModelForImageTextToText` y `PeftModel`; la model card advierte que `AutoModelForCausalLM` descarta silenciosamente las 128 capas LoRA en Qwen3.5, por lo que es obligatorio usar la clase multimodal. El adaptador tiene rango 64, alpha 128 y dropout 0,05, y se entreno durante 2 epocas con una tasa de aprendizaje maxima de 2e-4 elegida por AutoScientist.

El entrenamiento se realizo con AutoScientist (run `bb1caa44-20f0-47ea-a22f-4626de99d6af`, 3 iteraciones, mejor win rate 0,640) sobre 15.576 pares de nombres del dataset `AryanM121/indian-kyc-name-pairs-v5`, compuesto por los 10.886 pares de la version v4 mas 4.690 pares nuevos orientados a las debilidades de v4: nombres de pila que difieren en una letra bajo titulos, etiquetas de relacion, ruido OCR, espacios fusionados y escrituras no latinas. Cada par nuevo incluye un contraste SAME con el mismo ruido. El solapamiento de tokens con los cinco conjuntos de prueba es cero. No se menciona uso de RLHF ni DPO.

## Capacidades

- Juzgar si dos nombres de una solicitud KYC corresponden a la misma persona, devolviendo una decision estructurada en JSON (`SAME`, `NEEDS_PROOF`, `DIFFERENT`) con un campo `reason`.
- Manejo de transliteraciones y comparacion entre escrituras: latin, devanagari, tamil, telugu, bengali y gujarati.
- Tolerancia a ruido tipico de documentos: ruido OCR, espacios fusionados, titulos y etiquetas de relacion.
- Capacidad multimodal heredada del modelo base (pipeline `image-text-to-text`), aunque el caso de uso documentado es textual.
- Generacion con modo de razonamiento desactivado y decodificacion greedy, segun las instrucciones de la model card.
- Multilingue en seis idiomas (en, hi, ta, te, bn, gu).

## Casos de uso

- Triaje de nombres en onboarding KYC bancario: el modelo compara el nombre del documento de identidad con el nombre declarado por el cliente y emite `SAME`, `NEEDS_PROOF` o `DIFFERENT`, reduciendo la carga de revision manual en un proceso donde la coincidencia difusa falla en mas de la mitad de los casos.
- Verificacion de nombres en escrituras indigenas: para clientes que presentan documentos en devanagari, tamil, telugu, bengali o gujarati frente a formularios en latin, el modelo alcanza un macro-F1 de 98,2 en el conjunto cross-script, frente al 16,4 de la coincidencia difusa.
- Procesamiento de documentos con ruido OCR: en el conjunto de formatos de documento (180 pares congelados) obtiene un macro-F1 de 98,3 y un 1,7% de falsos positivos, adecuado para pipelines de digitalizacion de identificaciones.
- Revision humana asistida en cumplimiento normativo: el modelo actua como herramienta de triaje que enruta los casos dudosos a revision, con un modo opcional de alta seguridad (`strict_mode.py`) que envia las variantes ortograficas a revision manual.
- Despliegue autoalojado en la red del banco: al ser un LoRA de 0,4 GB sobre un modelo de 4B, puede ejecutarse en una sola GPU dentro del perimetro de la entidad, de modo que los nombres de los clientes no salen de las instalaciones.
- Deteccion de suplantacion o errores de identidad en bases de clientes existentes: comparacion por lotes de pares de nombres para auditar duplicados o discrepancias entre registros, con la salvedad de que el 15% de los pares no coincidentes en el conjunto OOD se aceptan.

## Benchmarks y rendimiento

Resultados publicados en la model card (macro-F1 / porcentaje de falsos positivos):

| Conjunto de prueba | Fuzzy | 4B sin entrenar | Qwen3.5-397B con razonamiento | v4 4B | v5 4B |
|---|---|---|---|---|---|
| test_v1 (440) | 54,3 / 11,2 | 75,7 / 5,8 | no ejecutado | 98,4 / 0,0 | 99,2 / 0,0 |
| test_v2 (440) | 54,2 / 13,3 | 72,7 / 7,1 | no ejecutado | 99,5 / 0,0 | 99,8 / 0,0 |
| cross-script (330) | 16,4 / 0,0 | 43,9 / 32,4 | 96,1 / 0,5 | 97,9 / 0,9 | 98,2 / 1,4 |
| OOD India (150) | 45,7 / 21,0 | no ejecutado | 85,9 / 14,0 | 78,6 / 27,0 | 88,7 / 15,0 |
| Formatos de documento (180, congelado) | 45,0 / 30,0 | no ejecutado | 97,8 / 2,5 | 92,2 / 11,7 | 98,3 / 1,7 |

Pruebas de McNemar exactas: v5 supera a v4 en OOD (+10,1 F1, IC 95% de 4,6 a 16,1, p = 0,004) y en formatos de documento (+6,1, IC de 1,6 a 10,8, p = 0,013); supera al modelo de 397B en cross-script (p = 0,002) y empata en OOD (p = 0,41) y formatos de documento (p = 1,0). v4 y v5 se puntuaron en CPU a partir de respuestas guardadas por par; el modelo de 397B uso su razonamiento por defecto (mediana de 1.600 a 2.300 tokens de razonamiento por par).

Prueba adicional con nombres reales (230 nombres con romanizaciones reales de AI4Bharat Aksharantar, construida despues del entrenamiento): 81,7% de precision; 148 de 150 coincidencias reales aceptadas; 37 de 80 (46%) nombres distintos que difieren en una letra se aceptan, principalmente pares cross-script con sufijos de genero o vocal final (Kumar frente a कुमारी, Rana frente a Rane). La coincidencia difusa obtiene un 34,8% en esta prueba.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al ser un modelo de 4B en fp16, se situa aproximadamente en el rango de 8-10 GB, aunque la model card no publica una cifra concreta.
- GPU recomendadas: la model card indica que se ejecuta en una sola GPU dentro de la red del banco; no especifica modelos concretos.
- Cabe en GPU de consumo: si, al tratarse de un modelo de 4B; no se detallan que tarjetas concretas.
- Opciones de despliegue: la model card solo documenta la carga con `transformers` (`AutoModelForImageTextToText`) y `peft` (`PeftModel`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card indica generacion con razonamiento desactivado y decodificacion greedy, pero no publica tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kyc-name-match-judge v5 (este modelo) | 4B + LoRA | No disponible | 88,7-99,8 macro-F1 en cinco conjuntos; 15% de falsos positivos en OOD | Apache 2.0 | Hugging Face, 42 descargas |
| kyc-name-match-judge v4 | 4B + LoRA | No disponible | 78,6-99,5 macro-F1; 27% de falsos positivos en OOD | Apache 2.0 | Hugging Face (version anterior) |
| Qwen3.5-397B con razonamiento | 397B | No disponible | 85,9-97,8 macro-F1; 14% de falsos positivos en OOD | No disponible | No disponible |
| Qwen3.5-4B sin entrenar | 4B | No disponible | 43,9-75,7 macro-F1; 32,4% de falsos positivos en cross-script | No disponible | Modelo base en Hugging Face |
| Coincidencia difusa (baseline) | No aplica | No aplica | 16,4-54,3 macro-F1; hasta 30% de falsos positivos | No aplica | No aplica |

## Limitaciones y advertencias

- Los nombres del conjunto de entrenamiento son sinteticos; solo los formatos de documento son reales. El rendimiento con nombres reales es inferior (81,7% de precision en la prueba Aksharantar).
- En el conjunto OOD India, el 15% de los pares no coincidentes se aceptan como `SAME`; en nombres reales cross-script que difieren en una letra, el 46% se aceptan. Debe usarse como herramienta de triaje con revision humana.
- Existe un modo opcional de alta seguridad (`strict_mode.py` en GitHub) que envia las variantes ortograficas a revision.
- La carga debe hacerse con `AutoModelForImageTextToText`; usar `AutoModelForCausalLM` descarta silenciosamente las 128 capas LoRA en Qwen3.5.
- La generacion debe hacerse con el modo de razonamiento desactivado y decodificacion greedy, segun la model card.
- La longitud de contexto y los tipos de cuantizacion no estan documentados.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales del autor.
- El modelo tiene 42 descargas y 0 likes, lo que indica una validacion externa muy limitada.
- Riesgo de alucinacion en el campo `reason`: no se documenta evaluacion de la calidad de las justificaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AryanM121/kyc-name-match-judge-qwen3.5-4b-v5
- Pagina de evidencia (todos los pares de prueba y respuestas de cada modelo): https://aryanmashalkar.github.io/kyc-name-match-judge/
- Codigo en GitHub: https://github.com/AryanMashalkar/kyc-name-match-judge
- Dataset: https://huggingface.co/datasets/AryanM121/indian-kyc-name-pairs-v5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Imagen de benchmark: https://raw.githubusercontent.com/AryanMashalkar/kyc-name-match-judge/main/assets/benchmark_v5.png
