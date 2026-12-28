# LeonidasTGBU/Temple-Small-Spark-X2.6-4B-Complete

## Resumen

Temple-Small-Spark-X2.6-4B-Complete es un ajuste fino (fine-tune) del modelo base XHToken/Spark-X2.6-4B, publicado por el usuario LeonidasTGBU el 28 de diciembre de 2026. Se trata de una variante "Complete" en precisión BF16 de 8,27 GB, con el objetivo declarado de mejorar el rendimiento del modelo base mediante una combinación de pesos (soup, con alpha=0,50) y técnicas propias del autor identificadas como runa-os, temple-models, supertern-v3.5 y engram-v2.

El modelo cuenta con 4.112.079.360 parámetros (aproximadamente 4,1 mil millones) y se distribuye en formato safetensors bajo licencia Apache 2.0. El repositorio ocupa 8,3 GB, coherente con una publicación en BF16. La model card reporta mejoras verificadas sobre el modelo base en tres benchmarks de conocimiento y razonamiento (ARC-Challenge, PIQA y WinoGrande) y una reducción de la pérdida (NLL) en un conjunto de prueba SFT denominado Riemann-8K-SFT.

Su relevancia actual es limitada pero documentada: se presenta como una iteración técnica reproducible con métricas antes/después explícitas, útil para quienes rastrean ajustes de modelos pequeños de ~4B orientados a inferencia local y a técnicas de compresión cuantizada (SuperTern-v3.5). No obstante, el número de descargas y likes es cero en el momento de la consulta y el pipeline no está especificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre/tags "spark", "supertern-v3.5" y "engram-v2" sugieren componentes personalizados; no se detalla si es transformer, MoE u otra) |
| Parametros totales | 4.112.079.360 (~4,1B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (variante Complete); se menciona una variante cuantizada SuperTern-v3.5 (`vq4d_256`) de 1,688 GB, pero no se documenta como disponible en el repo |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (custom_code; requiere código personalizado para carga) |
| Tamano del repositorio | 8,3 GB |
| Variante publicada | BF16 Complete (8,27 GB, alpha=0,50 Soup) |
| Modelo base | XHToken/Spark-X2.6-4B |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

La model card no describe explícitamente la familia arquitectónica del modelo base. Los tags indican "spark", "spark2_5", "runa-os", "temple-models", "supertern-v3.5" y "engram-v2", además de "custom_code", lo que implica una implementación con código propio y posiblemente mecanismos propietarios. Existe un componente denominado "Engram" (referenciado en la métrica "Visit-0 L2 Engram (on vs off)") y un "dflash_drafter.pt", que sugiere un módulo asociado a decodificación especulativa o borrador (drafter) convergido tras el ajuste.

El ajuste fino se realizó como una combinación de pesos con alpha=0,50 (soup) sobre el modelo base XHToken/Spark-X2.6-4B. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card reporta métricas comparativas antes/después que apuntan a un ajuste supervisado (SFT) validado sobre un conjunto denominado Riemann-8K-SFT, con reducción de NLL de 1,53869 a 1,40923 y una KL de prueba reportada de 0,17617.

## Capacidades

- Generación de texto y razonamiento de conocimiento general, evaluado en ARC-Challenge, PIQA y WinoGrande.
- Ajuste supervisado orientado a tareas de tipo SFT (conjunto de validación Riemann-8K-SFT).
- Componente "Engram" con activación configurable (on/off), métrica L2 y recuento de aciertos (453 hits) reportados en la model card.
- Módulo borrador "dflash_drafter.pt" convergido sobre la versión combinada, asociado presumiblemente a decodificación especulativa.
- Soporte de cuantización experimental SuperTern-v3.5 (`vq4d_256`) con coseno medio de 0,9474 respecto a la representación BF16.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponibles explícitamente.
- Capacidades multilingües: no disponibles.
- Capacidades de visión, audio o modo "thinking": no disponibles.

## Casos de uso

- Evaluación técnica comparativa de fine-tunes: la model card proporciona métricas antes/después (ARC-Challenge, PIQA, WinoGrande, NLL) que permiten contrastar el efecto de la combinación de pesos (soup) sobre un mismo modelo base en condiciones reproducibles.
- Investigación en técnicas de compresión cuantizada: la variante SuperTern-v3.5 (`vq4d_256`) reporta una reducción de 8,274 GB (BF16) a 1,688 GB (4,90x) con coseno medio 0,9474, lo que permite estudiar la degradación de rendimiento en cuantización agresiva.
- Experimentos con decodificación especulativa: el módulo `dflash_drafter.pt` convergido (MSE de 2,89746 a 0,01038) resulta adecuado para probar esquemas de borrador/verificador en inferencia local.
- Prototipado en entornos de recursos limitados: con ~4,1B parámetros y licencia Apache 2.0, el modelo es candidato a despliegues en GPUs de consumo si se consigue una cuantización práctica (aunque la cuantización disponible no se distribuye explícitamente en el repo).
- Estudio de arquitecturas personalizadas: los tags `custom_code`, `spark`, `engram-v2` y `supertern-v3.5` señalan componentes no estándar útiles para investigación de arquitecturas alternativas en modelos pequeños.
- Reproducibilidad de recetas de fusión de modelos: el parámetro alpha=0,50 documentado permite replicar el procedimiento de model soup y medir su impacto en benchmarks de conocimiento.

## Benchmarks y rendimiento

Datos reportados en la model card (antes: modelo base XHToken/Spark-X2.6-4B; después: v1):

| Metrica | Antes (base) | Despues (v1) | Delta |
|---|---:|---:|---|
| ARC-Challenge (acc_norm) | 37,20 % | 37,54 % | +0,34 pp |
| PIQA (acc_norm) | 67,41 % | 67,68 % | +0,27 pp |
| WinoGrande (acc) | 59,51 % | 59,67 % | +0,16 pp |
| Media macro de 3 benchmarks | 54,71 % | 54,96 % | +0,26 pp (3/3) |
| NLL en Riemann-8K-SFT (held-out) | 1,53869 | 1,40923 | -0,12946 (true_test_kl = 0,17617) |
| Engram L2 Visit-0 (on vs off) | 2,31387 | 0,78913 | Positivo estricto (453 hits) |
| MSE de dflash_drafter.pt | 2,89746 | 0,01038 | Convergido en v1 |
| SuperTern-v3.5 (vq4d_256) | 8,274 GB (BF16) | 1,688 GB | 4,90x más pequeño (mean_cos = 0,9474) |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8,2-9 GB solo para pesos (el repo ocupa 8,3 GB), más overhead de activaciones y KV-cache; se recomienda al menos 10-12 GB en BF16.
- VRAM estimada para la variante cuantizada SuperTern-v3.5 (`vq4d_256`): 1,688 GB de pesos, lo que permitiría inferencia por debajo de 3-4 GB según longitud de contexto (dato no confirmado por el autor; la cuantización no se distribuye en el repo).
- GPU recomendadas: no especificadas por el autor; por tamaño de modelo, GPUs de consumo como RTX 3060 12 GB, RTX 4070/4080 y RTX 4090 pueden ejecutarlo en BF16. Para cuantización agresiva, GPUs de 8 GB o inferiores serían viables si la cuantización se materializase.
- Despliegue: el repositorio requiere `custom_code`, por lo que no se garantiza compatibilidad directa con vLLM, llama.cpp, Ollama o TGI. Su uso requiere cargar el código personalizado del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada. El único punto de comparación documentado es el modelo base XHToken/Spark-X2.6-4B, recogido en la tabla de benchmarks.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Temple-Small-Spark-X2.6-4B-Complete | ~4,1B | no disponible | ARC 37,54 %; PIQA 67,68 %; WinoGrande 59,67 % (macro 54,96 %) | Apache 2.0 | Hugging Face (0 descargas) |
| XHToken/Spark-X2.6-4B (base) | no disponible | no disponible | ARC 37,20 %; PIQA 67,41 %; WinoGrande 59,51 % (macro 54,71 %) | no disponible | Hugging Face |
| Alternativas de ~4B (p. ej. Phi-3 mini, Qwen2.5-3B) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los benchmarks reportados (ARC-Challenge 37,54 %, PIQA 67,68 %, WinoGrande 59,67 %) son bajos en términos absolutos; el modelo no está indicado para tareas de razonamiento complejo sin validación adicional.
- La model card no documenta sesgos conocidos, composición del dataset ni procedencia de los datos de entrenamiento, lo que dificulta evaluar riesgos de alucinación y sesgo.
- Se requiere `custom_code` para la carga: sin acceso al código del autor, la integración en pipelines estándar (vLLM, TGI, llama.cpp) no está garantizada.
- La cuantización SuperTern-v3.5 (`vq4d_256`) de 1,688 GB se reporta como métrica, no como artefacto distribuido en el repositorio; el repo contiene únicamente la variante BF16 de 8,27 GB.
- La licencia Apache 2.0 permite uso comercial con las condiciones del estándar, pero conviene verificar las obligaciones del modelo base XHToken/Spark-X2.6-4B, cuya licencia no se detalla en la información proporcionada.
- Idiomas soportados no declarados: no apto para producción multilingüe sin evaluación previa.
- Número de descargas y likes igual a cero; el modelo carece de validación comunitaria externa.
- Los experimentos de Engram y del drafter (`dflash_drafter.pt`) dependen de implementaciones propietarias del autor, con reproducibilidad limitada.

## Enlaces

- Hugging Face: https://huggingface.co/LeonidasTGBU/Temple-Small-Spark-X2.6-4B-Complete
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
