# EduardGM/dpc-kan-picaro-minigolfo-s101

## Resumen

DPC-KAN-Pícaro (`dpc4_kan_rosa_2h`) es un modelo de lenguaje pequeño de la familia Parámetro Golfo (Minigolfo), publicado por el usuario EduardGM en Hugging Face. Se trata de una fusión de tres propuestas del repositorio `cervanteslabs/parametro-golfo` (denominadas Tramontana/Pícaro, DPCNet 5:1 v3 y Lexical SplineKAN v3) bajo licencia Apache-2.0. El modelo se entrenó sobre los primeros 500 millones de tokens exactos del dataset `rubenfb23/parametro-golfo-train`, con una inversión computacional declarada de 3 × 10¹⁷ FLOPs.

El lanzamiento es relevante como ejercicio de investigación en arquitecturas híbridas para modelos de escala reducida: combina un backbone transformer de 16 capas con módulos DeltaProduct, mezcladores DPCNet, capas KAN basadas en splines y mecanismos de memoria verificada, con el objetivo de maximizar el rendimiento en tareas de modelado de lenguaje en cuatro idiomas ibéricos (español, catalán, gallego y euskera) medido en bits por byte (BPB). El repositorio incluye los cinco cortes oficiales de entrenamiento (`ck_010`, `ck_025`, `ck_050`, `ck_075` y `ck_100`), lo que permite analizar la evolución del modelo a lo largo del entrenamiento.

Con 2,0 GB de tamaño de repositorio y una puntuación BPB ponderada de 1,0205 en el corte final, el modelo está orientado a tareas de investigación, evaluación de arquitecturas alternativas y experimentación con modelos multilingües de pequeña escala, más que a producción generalista.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido de 16 capas con módulos DeltaProductR2V2, mezcladores DPCNetV3Mixer, capas KAN (SplineKAN v3) y mecanismos de atención con GQA-5, CanonConv, XSA, Gated Attention, Value Residual y U-Net skips |
| Parámetros totales | No disponible (solo se indica el tamaño del repositorio: 2,0 GB) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors FP32 para las capas KAN y FP16/BF16 en el resto, no confirmado) |
| Idiomas soportados | Español (es), catalán (ca), gallego (gl), euskera (eu) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (estructura por subcarpetas `ck_010` a `ck_100`) |

## Arquitectura y entrenamiento

El modelo es una fusión de tres propuestas del repositorio `cervanteslabs/parametro-golfo`:

- **Tramontana/Pícaro** (PR #81/#82): backbone de 16 capas con dimensión `d=640`, GQA de 5 cabezas, `CanonConv`, `XSA` (eXclusive Self-Attention), Gated Attention, Value Residual, U-Net skips, atención con `lag+lag2`, doble tabla coprima de bigramas, mezcla de salida de 3 ramas con continuación 1..4-gram, optimizador NorMuon V4, programación `1-sqrt WSD`, EMA=0,005 y ponderación progresiva suave por idioma/dominio.
- **DPCNet 5:1 v3** (PR #88): 4 capas híbridas `DPCNetV3Mixer` situadas en las capas 0, 4, 8 y 12, con `8×64` `DeltaProductR2V2` + `128` `AxisWrite` + caché `VerifiedPKMCache` LRU-816, y un lector causal de trigramas ROSA en la capa 0 con aislamiento intradocumento por `<eos>`.
- **Lexical SplineKAN v3** (PR #89/#90): 36.864 splines cuadráticas C¹ de 7 nudos en FP32 en las 16 capas FFN (`ffn=2304`) y un puntero de copia causal de 2 cabezas.

El entrenamiento se realizó con los primeros 500.000.000 tokens exactos del dataset `rubenfb23/parametro-golfo-train` (revisión `afaac338583a34e7437504a26f2bfb12f7424285`), con un coste declarado de 3 × 10¹⁷ FLOPs (2,964 × 10¹⁷ en auditoría entera conservadora). No se han publicado datos sobre RLHF, DPO ni fases de ajuste posteriores.

## Capacidades

- Generación de texto autoregresiva en español, catalán, gallego y euskera.
- Modelado de lenguaje con métrica BPB evaluada por idioma y ponderada.
- Capacidad de copia léxica mediante el puntero de copia causal de 2 cabezas de Lexical SplineKAN.
- Memoria verificada por caché LRU-816 en las capas DPCNet.
- Procesamiento de secuencias con continuación 1..4-gram en la mezcla de salida.
- No se ha documentado soporte de tool calling, function calling, agentes o razonamiento multi-paso.
- No se ha documentado soporte de visión, audio ni modo thinking (etiquetas think).

## Casos de uso

- **Investigación en arquitecturas híbridas**: el modelo sirve como banco de pruebas para evaluar el efecto de sustituir capas FFN por capas SplineKAN y de intercalar mezcladores DPCNet en un transformer de 16 capas, comparando la curva de BPB entre los cinco cortes publicados.
- **Evaluación de modelos multilingües ibéricos**: permite medir el rendimiento en español, catalán, gallego y euskera con la métrica BPB v1.2 y comparar la degradación relativa entre idiomas a lo largo del entrenamiento (los cortes muestran una brecha creciente entre español y euskera).
- **Experimentos de memoria y copia léxica**: el puntero de copia causal y la caché VerifiedPKMCache pueden estudiarse en tareas de repetición de entidades o nombres propios en contextos cortos.
- **Reproducción de entrenamientos a pequeña escala**: el repositorio incluye los cinco checkpoints intermedios, lo que facilita reproducir curvas de aprendizaje con 50, 125, 250, 375 y 500 millones de tokens.
- **Análisis de mecanismos de atención alternativa**: GQA-5, XSA, Gated Attention y Value Residual pueden compararse frente a atención estándar en condiciones controladas.
- **Prototipado de sistemas de modelado de lenguaje para lenguas minoritarias**: con licencia Apache-2.0 y pesos abiertos, es adecuado para experimentos académicos en catalán, gallego y euskera sin restricciones de uso comercial.

## Benchmarks y rendimiento

Resultados oficiales publicados en la model card (evaluación con `lm_eval==0.4.13`, `transformers==4.57.6`, `prefix_token_id=1`, examen BPB v1.2):

| Corte | Tokens | ES | CA | GL | EU | BPB ponderado ↓ |
|---|---:|---:|---:|---:|---:|---:|
| `ck_010` | 49,98 M | 1,1038 | 1,2320 | 1,2899 | 1,4277 | **1,2314** |
| `ck_025` | 124,99 M | 1,0233 | 1,1407 | 1,1967 | 1,3203 | **1,1409** |
| `ck_050` | 249,98 M | 0,9831 | 1,0844 | 1,1432 | 1,2502 | **1,0888** |
| `ck_075` | 374,98 M | 0,9627 | 1,0601 | 1,1201 | 1,2215 | **1,0654** |
| `ck_100` | 500,00 M | 0,9267 | 1,0137 | 1,0723 | 1,1630 | **1,0205** |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible explícitamente. Con un repositorio de 2,0 GB repartido en cinco cortes, cada checkpoint ocupa aproximadamente 400 MB, lo que sugiere que la inferencia cabe en GPUs de gama media, aunque el dato no está confirmado.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: probable en GPUs con al menos 4-8 GB de VRAM, aunque no está documentado.
- Opciones de despliegue: carga mediante `transformers` con `trust_remote_code=True` (ejemplo oficial en la model card). No se ha documentado compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La model card no incluye comparativas con otros modelos de la misma categoría ni se han encontrado referencias externas en la información proporcionada.

## Limitaciones y advertencias

- Entrenado con solo 500 millones de tokens, lo que limita su calidad en tareas generativas generales frente a modelos de mayor escala.
- La brecha de BPB entre idiomas es notable: en el corte final, el euskera (1,1630) presenta un rendimiento claramente inferior al español (0,9267).
- No hay documentación sobre sesgos, alucinación ni evaluación cualitativa de generaciones.
- La longitud de contexto no está especificada, por lo que no se recomienda su uso en tareas que requieran ventanas largas.
- Requiere `trust_remote_code=True` para cargar el modelo, lo que implica ejecutar código del autor del repositorio; conviene auditar dicho código antes de usarlo en producción.
- La licencia Apache-2.0 permite uso comercial, pero la falta de benchmarks estándar y de documentación sobre robustez desaconseja su uso en producción sin evaluación previa.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/EduardGM/dpc-kan-picaro-minigolfo-s101
- Repositorio Parámetro Golfo: https://github.com/cervanteslabs/parametro-golfo
- Dataset de entrenamiento: https://huggingface.co/datasets/rubenfb23/parametro-golfo-train
