# ai3inc/bioq-codon-5b

## Resumen

BioQ-Codon-5B es un modelo de lectura, puntuación y diseño de ARN mensajero humano a resolución de codón, desarrollado por AI3 Inc. como parte de su familia BioQ. Se construye sobre los pesos de NVIDIA CodonFM-Encodon-5B (en sus variantes v1 y CDWT-v1), un modelo de lenguaje genómico de 5.000 millones de parámetros entrenado sobre secuencias de codones. BioQ añade tres cabezales de lectura entrenados (eficiencia de traducción, vida media del ARNm y abundancia proteica) sobre las representaciones congeladas de CodonFM, conserva la puntuación zero-shot de variantes sinónimas del backbone y añade un optimizador de codones que preserva la secuencia proteica al 100 %.

El problema que resuelve es concreto: dos proteínas con idéntica secuencia de aminoácidos pueden producirse en cantidades muy distintas según los codones elegidos. BioQ-Codon-5B permite predecir esas diferencias y rediseñar la secuencia codificante para maximizar la expresión sin alterar la proteína. Es relevante porque ofrece pesos abiertos y código (Apache-2.0 en GitHub) para una tarea habitualmente cubierta por herramientas propietarias o heurísticas simples como el índice CAI.

Los pesos del repositorio (221 MB el híbrido principal) no incluyen los backbones de NVIDIA, que deben descargarse por separado (~10 GB en bf16 cada uno). La licencia es la NVIDIA Open Model License, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer sobre codones (CodonFM-Encodon-5B) con cabezales de lectura superpuestos; híbrido de doble backbone (5B y 5B-CDWT) más LoRA de 24 capas |
| Parametros totales | 5.000 millones en el backbone; cabezales BioQ: 221 MB (híbrido), 69 MB (LoRA multitarea), 28 MB (MLP), 0,7 MB (ridge 5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en safetensors y el backbone se carga en bf16 |
| Idiomas soportados | en (inglés); el dominio real es secuencia genómica humana |
| Licencia | NVIDIA Open Model License (pesos); código Apache-2.0 |
| Formato de pesos | safetensors y JSON (ridge); sin pickle |

## Arquitectura y entrenamiento

El modelo es un híbrido de dos backbones CodonFM-Encodon-5B (v1 y CDWT-v1) de NVIDIA, de los que se extraen representaciones en las capas 20 y 24. Sobre esas representaciones se combinan tres componentes: un cabezal ridge de 82 características de secuencia, un LoRA de rango 16 sobre las 24 capas (144 módulos, 34,7 millones de parámetros) con cabezal multitarea, y un MLP residual sobre embeddings congelados. El híbrido "3-Crown v2" mezcla las dos ramas del backbone y permite activar o desactivar el LoRA según la tarea.

El entrenamiento de los cabezales se realizó sobre 14.246 genes humanos de entrenamiento y se evaluó en 3.561 genes de test en clústeres de secuencia nunca vistos (holdout estricto de parálogos y de clústeres de 4-mer). No se especifica el número de tokens de entrenamiento del backbone ni la composición completa del dataset. No hay información sobre RLHF o DPO; el ajuste es supervisado sobre medidas experimentales de eficiencia de traducción, vida media y abundancia. La innovación destacable es el optimizador de codones guiado por las propias lecturas del modelo, con verificación de problemas de manufactura (homopolímeros, sitios Golden Gate).

## Capacidades

- Predicción de eficiencia de traducción (TE) a partir de la secuencia codificante.
- Predicción de vida media del ARNm.
- Predicción de abundancia proteica.
- Puntuación zero-shot de variantes sinónimas mediante cociente de verosimilitud (AUROC 0,7075 en ClinVar).
- Optimización de codones guiada que mantiene la proteína idéntica y corrige banderas de manufactura.
- Control de calidad (QC) de secuencias sintetizables y cálculo de PLL (pseudo-log-likelihood).
- Puntuación de variantes genéticas con fines de interpretación clínica.
- No dispone de tool calling, capacidades de agente, visión ni audio; es un modelo de dominio biológico, no un LLM conversacional.
- Soporte multilingüe limitado al inglés en metadatos; la entrada real es secuencia nucleotídica.

## Casos de uso

- Optimización de codones para producción recombinante: dado un gen de interés (por ejemplo, eGFP o luciferasa), el optimizador eleva la puntuación predicha de TE de 1,034 a 2,548 y reduce las banderas de manufactura de 2 a 0, lo que permite diseñar construcciones con mayor expresión esperada antes de sintetizar.
- Priorización de variantes sinónimas en genómica clínica: el modelo puntúa variantes sinónimas de ClinVar con AUROC 0,7075 frente a 0,5403 de una línea base de adaptación de codones, útil para triaje de variantes de significado incierto.
- Diseño de vacunas de ARNm: la predicción de vida media y eficiencia de traducción permite comparar candidatos de secuencia codificante antes de ensayos in vitro, reduciendo el número de construcciones a sintetizar.
- Ingeniería de proteínas terapéuticas: para una proteína fija, se generan variantes sinónimas y se elige la de mayor abundancia predicha, manteniendo la secuencia aminoacídica intacta.
- Análisis de datos de expresión a escala: con 3,2 a 4,7 segundos por proteína en una GPU B300, se pueden procesar bibliotecas de miles de construcciones en pocas horas para priorizar experimentos.
- Filtrado de secuencias problemáticas para síntesis: el control de calidad integrado detecta homopolímeros y sitios Golden Gate, lo que evita pedidos de síntesis que fallarían.
- Investigación en biología de la traducción: las tres lecturas (TE, vida media, abundancia) permiten estudiar qué codones explican las diferencias de expresión entre genes parálogos.

## Benchmarks y rendimiento

Conjunto de test: 3.561 genes humanos en clústeres no vistos. Métrica: correlación de Spearman con intervalo bootstrap del 95 %.

| Tarea (n test) | Solo características de secuencia | CodonFM-5B congelado + lectura | BioQ-Codon-5B Hybrid 3-Crown v2 | Cambio vs congelado |
|---|---:|---:|---:|---:|
| Eficiencia de traducción (2.120) | 0,6871 | 0,7656 [0,743; 0,785] | 0,7733 [0,752; 0,793] | +0,0077 |
| Vida media del ARNm (2.944) | 0,3792 | 0,5542 [0,527; 0,579] | 0,5659 [0,539; 0,590] | +0,0117 |
| Abundancia proteica (2.782) | 0,5250 | 0,7474 [0,729; 0,766] | 0,7664 [0,749; 0,783] | +0,0190 |

Variantes sinónimas (ClinVar, 500 patogénicas frente a 500 benignas, 729 genes): AUROC 0,7075 [0,676; 0,737] frente a 0,5403 de la línea base de adaptación de codones. El componente LoRA se desactiva en esta tarea, por lo que la puntuación corresponde al backbone CodonFM-5B. El modelo de 80M no se evalúa aquí (AUROC 0,4935).

Optimización de codones (predicción del modelo, 3,2 a 4,7 s por proteína en una B300): eGFP (239 aa) pasa de 1,034 (codones CAI humanos ingenuos) a 2,548, con banderas de manufactura de 2 a 0; luciferasa (550 aa) pasa de 0,781 a 1,578 corrigiendo homopolímeros y sitios Golden Gate. No hay validación de laboratorio húmedo.

## Requisitos de hardware

- El backbone de 5B ocupa aproximadamente 10 GB en bf16; el híbrido carga dos backbones, por lo que requiere alrededor de 20 GB de VRAM más los cabezales (221 MB).
- GPU recomendadas: A100 40/80 GB, H100, B300 (usada en las mediciones del autor); una RTX 4090 de 24 GB puede alojar el híbrido con holgura justa si se descargan los dos backbones en bf16.
- El modelo de 80M con su cabezal ridge corre en CPU, lo que permite puntuaciones básicas sin GPU.
- Opciones de despliegue: el repositorio proporciona código propio (`bioq_codon.encodon`, `bioq_codon.serve`) con `CodonEngine` y `load_head_auto`; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia: 3,2 a 4,7 segundos por proteína en una B300 para el optimizador guiado; el resto de tareas no tiene cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BioQ-Codon-5B | 5B (backbone) + cabezales | no disponible | TE, vida media, abundancia, variantes sinónimas, optimización | NVIDIA Open Model License | Pesos en HF, código Apache-2.0 |
| CodonFM-Encodon-5B (NVIDIA) | 5B | no disponible | Modelo genómico de codones; base de BioQ | NVIDIA Open Model License | Pesos en HF |
| Línea base de adaptación de codones (CAI) | no aplica (heurística) | no aplica | Solo optimización de codones | no aplica | Pública |

No se dispone de datos de benchmarks de otros modelos de codones comparables en la información proporcionada.

## Limitaciones y advertencias

- No hay validación de laboratorio húmedo de los diseños generados; las puntuaciones del optimizador proceden de las mismas lecturas que el optimizador maximiza, por lo que muestran consistencia, no expresión real.
- La mejora frente al backbone congelado es pequeña y los intervalos de confianza se solapan; debe interpretarse como una ganancia consistente en estimaciones puntuales, no como una separación probada.
- El modelo de 80M no supera la puerta de calidad en la tarea de variantes sinónimas (AUROC 0,4935) y queda excluido de ella.
- Riesgo de alucinación en el sentido de predicciones biológicas no validadas: las lecturas son correlaciones, no mecanismos causales.
- Sesgos potenciales derivados del dataset: solo genes humanos y sesgo hacia las condiciones experimentales de las que provienen las medidas de TE, vida media y abundancia.
- La licencia NVIDIA Open Model License impone restricciones al uso comercial; debe revisarse antes de desplegar en producción.
- El repositorio no redistribuye los backbones; es necesario descargarlos por separado desde NVIDIA con las revisiones fijadas.
- Idioma limitado al inglés en documentación y metadatos; no es un modelo conversacional ni multilingüe.
- No se documentan la longitud de contexto ni los tipos de cuantización soportados.

## Enlaces

- Hugging Face: https://huggingface.co/ai3inc/bioq-codon-5b
- Código (Apache-2.0): https://github.com/ai3inc/bioq-codon
- Resultados completos: https://github.com/ai3inc/bioq-codon/tree/main/results
- README en coreano: https://github.com/ai3inc/bioq-codon/blob/main/README.ko.md
- Modelo base: https://huggingface.co/nvidia/CodonFM-Encodon-5B-v1
- Modelo base CDWT: https://huggingface.co/nvidia/CodonFM-Encodon-5B-CDWT-v1
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Web del autor: https://ai3discovery.com
