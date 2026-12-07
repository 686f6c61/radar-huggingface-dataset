# galinilin/SaProt_1.3B_AF2-nf4

## Resumen

SaProt 1.3B AF2 en NF4 es una versión cuantizada a 4 bits del modelo de lenguaje de proteínas SaProt 1.3B, desarrollado originalmente por el grupo Westlake-Retrieval (Su et al., ICLR 2024). El checkpoint original se publica bajo licencia MIT y esta cuantización la firma el usuario galinilin. El modelo resuelve el problema de obtener representaciones densas de proteínas (embeddings) y predicción de residuos enmascarados, incorporando información estructural mediante el alfabeto 3Di de Foldseek. Cada residuo se codifica como un par de caracteres: el aminoácido en mayúscula y la letra 3Di estructural en minúscula (por ejemplo, "Md").

La arquitectura es un transformer tipo ESM (EsmForMaskedLM) con 1.300.928.519 parámetros. La innovación de esta versión concreta es la cuantización NF4 de bitsandbytes (bloques de 64, cómputo en fp16), que reduce el peso de los pesos de 2,5 GB en fp16 a 0,6 GB, manteniendo la cabeza de masked-LM en precisión completa. Según las mediciones del autor, la pérdida de precisión es pequeña pero real: 0,7 puntos en predicción de residuos enmascarados con estructura y una diferencia prácticamente nula en la tarea de temperatura de fusión sin estructura.

Es relevante ahora porque permite ejecutar un modelo de proteínas de 1.3B parámetros en GPUs de consumo con un pico de memoria de 0,9 GB, manteniendo una velocidad de 10,9 proteínas por segundo (frente a 11,2 en fp16) en la T4 de referencia. El modelo está pensado exclusivamente para investigación en representación de proteínas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo ESM (EsmForMaskedLM), masked language model de proteínas |
| Parametros totales | 1.300.928.519 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el autor menciona lotes de hasta 4.096 tokens) |
| Tipos de cuantizacion | NF4 (bitsandbytes, bloques de 64, cómputo fp16); se comparan fp32, fp16 e int8 |
| Idiomas soportados | No aplica (modelo de secuencias de proteínas, no de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 0,7 GB) |

## Arquitectura y entrenamiento

El modelo base SaProt 1.3B AF2 es un transformer tipo ESM entrenado como masked language model sobre secuencias de proteínas enriquecidas con estructura. La clave del diseño es el alfabeto de pares: cada token combina el aminoácido (mayúscula) con su descriptor 3Di de Foldseek (minúscula), de modo que el modelo aprende simultáneamente información de secuencia y de estructura local. El carácter `#` marca la mitad desconocida, de forma que `"M#"` representa un residuo sin estructura disponible. Los pesos originales se entrenaron en fp32 (5,2 GB) y se distribuyen en fp16 (2,5 GB).

Esta versión concreta aplica cuantización NF4 de bitsandbytes sobre las capas lineales, dejando la cabeza de masked-LM en precisión completa. No se ha reentrenado ni ajustado el modelo: es una cuantización post-entrenamiento. El autor advierte que el checkpoint original no incluye una cabeza de contactos entrenada (transformers la inicializa de forma aleatoria), por lo que no debe usarse `predict_contacts`. Las pruebas se realizaron con transformers 5.26 y bitsandbytes 0.50.

## Capacidades

- Predicción de residuos enmascarados (fill-mask) en secuencias de proteínas, con y sin información estructural.
- Generación de embeddings por proteína mediante la media del último estado oculto (mean pooling).
- Incorporación de estructura 3D a través de descriptores 3Di de Foldseek (PDB, mmCIF o modelos AlphaFold).
- Manejo de residuos sin estructura mediante el marcador `#`.
- Representaciones útiles para predicción de propiedades (por ejemplo, temperatura de fusión).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No soporta visión, audio ni lenguaje natural.
- Capacidades multilingües: no aplica.

## Casos de uso

- Predicción de propiedades de proteínas: se extraen embeddings medios del modelo y se entrena una regresión ridge encima; el autor demuestra esta pauta con la temperatura de fusión en FLIP Meltome (Spearman 0,654 en NF4 frente a 0,655 en fp16).
- Anotación de residuos enmascarados: dado un alineamiento con huecos, se enmascaran posiciones y se predice el aminoácido, útil para validación de anotaciones y análisis de conservación (59,0 % de acierto con 3Di en NF4).
- Búsqueda y agrupamiento de proteínas: los embeddings medios (coseno ≥ 0,994 frente a fp16) sirven para similitud, deduplicación y clustering de grandes conjuntos de estructuras.
- Enseñanza y prototipado en bioinformática: el reducido consumo (0,9 GB de pico en GPU) permite ejecutarlo en portátiles con GPU de consumo y en cuadernos de Colab.
- Extracción de características para modelos downstream: los embeddings alimentan clasificadores de familia, localización o función sin reentrenar el backbone.
- Análisis estructural asistido: combinado con Foldseek `structureto3didescriptor`, permite comparar la aportación de la estructura frente a la secuencia (13,5 puntos de mejora con 3Di en la tarea del autor).
- Filtrado previo en pipelines de plegamiento: puntuar candidatos generados por AlphaFold u otros predictores antes de cálculos más costosos.

## Benchmarks y rendimiento

Datos medidos por el autor en una Colab T4. Predicción de residuo enmascarado sobre 100 proteínas de una sola cadena del PDB (X-ray ≤ 2,5 Å, 60–300 residuos, 15 % de residuos enmascarados, 3Di de estructuras experimentales con 95 % de cobertura):

| Precisión | Con 3Di | Sin 3Di | Coincidencia con fp16 (con 3Di) |
|---|---|---|---|
| fp32 | 59,7 % | 45,7 % | 99,9 % |
| fp16 | 59,7 % | 45,7 % | — |
| int8 | 59,6 % | 45,7 % | 98,1 % |
| NF4 | 59,0 % | 45,4 % | 93,7 % |

Diferencia pareada NF4 frente a fp16 con estructura: −0,007 [−0,014, −0,000] (bootstrap del 95 % sobre proteínas). Coseno del embedding medio frente a fp16: ≥ 0,994.

Temperatura de fusión sin estructura (FLIP Meltome, split mixto, 3.134 proteínas de test, regresión ridge sobre embeddings medios):

| Precisión | Spearman | NF4 − fp16 (pareado) |
|---|---|---|
| fp16 | 0,655 [0,629, 0,678] | — |
| NF4 | 0,654 [0,628, 0,678] | [−0,005, +0,003] |

Memoria y velocidad (512 proteínas de Meltome, hasta 4.096 tokens por lote):

| Precisión | Pesos | Pico de memoria GPU | Proteínas/s |
|---|---|---|---|
| fp16 | 2,5 GB | 2,7 GB | 11,2 |
| int8 | 1,2 GB | 1,5 GB | 8,7 |
| NF4 | 0,6 GB | 0,9 GB | 10,9 |

Comparación directa del checkpoint frente a fp16 en tres proteínas sin estructura (ubiquitina, lisozima, tioredoxina) y tres con 3Di: coseno del embedding medio 0,996–0,998 y coincidencia top-1 de token enmascarado del 99,6–100 %.

## Requisitos de hardware

- VRAM estimada: 0,9 GB de pico en NF4 (0,6 GB de pesos); 1,5 GB en int8; 2,7 GB en fp16.
- GPU recomendadas: cualquier GPU CUDA con al menos 1 GB libre; el autor valida en una T4 de Colab.
- Cabe en GPU de consumo: sí, en GTX 1650, RTX 3050, RTX 4060 y superiores; también en GPUs integradas con suficiente memoria compartida, aunque con menor throughput.
- Requiere CUDA y bitsandbytes; no funciona en CPU con esta cuantización tal como está publicada.
- Opciones de despliegue: transformers con `EsmForMaskedLM.from_pretrained(..., device_map={"": 0})`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 10,9 proteínas/s en NF4 frente a 11,2 en fp16 y 8,7 en int8 (T4, lotes de hasta 4.096 tokens).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Estructura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SaProt 1.3B AF2 NF4 (este) | 1,3 B | No disponible | Sí (3Di) | MIT | Hugging Face |
| SaProt 1.3B AF2 fp16 | 1,3 B | No disponible | Sí (3Di) | MIT | Hugging Face (westlake-repl) |
| SaProt 1.3B AF2 int8 | 1,3 B | No disponible | Sí (3Di) | MIT | No disponible como checkpoint publicado |
| ESM-2 650M | 650 M | No disponible | No | MIT | Hugging Face (facebook) |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada; las cifras del autor solo comparan precisiones del mismo modelo.

## Limitaciones y advertencias

- No evaluado para uso clínico ni diagnóstico; el autor lo restringe explícitamente a investigación.
- No dispone de cabeza de contactos entrenada: `predict_contacts` devuelve resultados aleatorios.
- La cuantización NF4 introduce una pérdida medible de 0,7 puntos en predicción de residuos enmascarados con estructura (diferencia pareada significativa al 95 %).
- Requiere GPU CUDA y bitsandbytes; no hay soporte documentado para CPU ni para otros runtimes.
- Sin estructura 3Di, el rendimiento cae 13,5 puntos en la tarea del autor; el modelo depende fuertemente de la calidad de los descriptores Foldseek.
- Los residuos sin estructura deben marcarse con `#`; un etiquetado incorrecto degrada las representaciones.
- Riesgo de alucinación en el sentido de predicciones plausibles pero biológicamente incorrectas; validar siempre con evidencia experimental.
- No soporta lenguaje natural, tool calling ni agentes; no es un modelo de propósito general.
- Licencia MIT permite uso comercial, pero el autor no valida el modelo para producción ni para aplicaciones fuera de investigación.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria independiente.

## Enlaces

- Modelo cuantizado: https://huggingface.co/galinilin/SaProt_1.3B_AF2-nf4
- Modelo base: https://huggingface.co/westlake-repl/SaProt_1.3B_AF2
- Foldseek: https://github.com/steineggerlab/foldseek
- Paper de SaProt (Su et al., ICLR 2024): no disponible en la información proporcionada
- Repositorio oficial de SaProt: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
