# biohub/ESMFold2.1-Fast

## Resumen

ESMFold2.1-Fast es un modelo de predicción de estructura de proteínas desarrollado por Biohub (Chan Zuckerberg Initiative). Predice estructuras 3D de alta resolución, todos los átomos, directamente a partir de secuencias de aminoácidos, sin necesidad de alineamiento múltiple de secuencias (MSA). Es la variante optimizada para inferencia de la familia ESMFold2, con 6.533.751.875 parámetros y un peso de repositorio de 26,1 GB en formato safetensors.

La versión 2.1 corrige un problema documentado en la versión anterior (issue #434) por el que las cabezas de confianza asignaban puntuaciones pLDDT demasiado altas a regiones proteicas desordenadas. Solo se reentrenaron las cabezas de confianza; el resto de pesos son idénticos a ESMFold2-Fast. La arquitectura y la API de inferencia se mantienen sin cambios.

Frente a ESMFold original, ESMFold2 amplía el alcance a todo tipo de biomoléculas: proteínas, ADN, ARN, residuos modificados y ligandos de molécula pequeña. La variante Fast sacrifica el condicionamiento por MSA a cambio de velocidad, lo que la hace adecuada para cribados a gran escala y despliegues de alta throughput donde el MSA no está disponible o es costoso de calcular.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ESMFold2 (transformer de plegamiento con modulo de difusion para generacion de coordenadas) |
| Parametros totales | 6.533.751.875 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (la entrada es secuencia biologica, no texto natural) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ESMFold2 es un modelo de plegamiento de proteínas que combina un codificador de secuencia de la familia ESM con un modulo generativo de estructuras 3D. La variante Fast opera en modo single-sequence, es decir, no requiere MSA, y esta optimizada para inferencia. El proceso de generacion utiliza un bucle de difusion controlado por los parametros `num_loops` y `num_sampling_steps` (por defecto 3 y 50 en los ejemplos de la model card), y permite generar multiples muestras mediante `num_diffusion_samples`.

El modelo produce coordenadas de todos los atomos (esqueleto y cadenas laterales) junto con metricas de confianza: pLDDT, pAE, pTM e iPTM. Ademas puede emitir predicciones de distograma para analisis estructural detallado. Soporta entradas heterogeneas mediante `StructurePredictionInput`, combinando `ProteinInput`, `DNAInput` (con modificaciones via CCD), `LigandInput` y residuos modificados. El corte de datos de entrenamiento indicado es septiembre de 2021. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Prediccion de estructura 3D de proteinas a resolucion atomica a partir de secuencia, sin MSA.
- Prediccion de estructuras de complejos multimoleculares: proteinas, ADN, ARN, residuos modificados y ligandos de molecula pequeña.
- Estimacion de confianza por residuo y por par de residuos (pLDDT, pAE, pTM, iPTM).
- Generacion de distogramas para analisis estructural.
- Plegamiento de proteinas desordenadas con cabezas de confianza recalibradas en la version 2.1.
- Inferencia con multiples muestras de difusion para mejorar la calidad en objetivos dificiles.
- Integracion con la API de Biohub Platform mediante `esmfold2_client`.
- Compatibilidad con la libreria `transformers` y con el paquete `esm` de PyPI.
- No soporta tool calling ni razonamiento multi-paso en el sentido de los LLM; su dominio es estructural y biologico.

## Casos de uso

- Prediccion estructural a gran escala: cribado de proteomas completos donde el coste de calcular MSAs es prohibitivo, aprovechando el modo single-sequence y la optimizacion de inferencia de la variante Fast.
- Diseño de proteinas: evaluacion rapida de candidatos generados por modelos de diseño, comprobando el plegamiento y la confianza (pLDDT/pTM) antes de sintesis experimental.
- Prediccion de complejos proteina-ligando: uso de `LigandInput` y `DNAInput` para modelar sitios de union y complejos con cofactores o acidos nucleicos, como en el ejemplo del PDB 1MHT.
- Analisis de regiones desordenadas: la recalibracion de las cabezas de confianza en 2.1 evita la sobreconfianza en segmentos intrinsecamente desordenados, util en estudios de IDPs.
- Integracion en pipelines bioinformaticos: llamada programatica via `esm` o via API de Biohub para incorporar el plegamiento a flujos automatizados de anotacion estructural.
- Modelado de antigeno-anticuerpo: la model card reporta que ESMFold2 iguala o supera a AlphaFold3 en prediccion de complejos antigeno-anticuerpo en FoldBench, con mejora adicional al aumentar el computo de inferencia.
- Docencia y prototipado: plegado de ubiquitina (1UBQ) en pocas lineas de codigo como ejemplo reproducible de inferencia estructural.

## Benchmarks y rendimiento

La model card indica que ESMFold2 fue evaluado en FoldBench contra modelos de prediccion estructural single-sequence y basados en MSA, y que iguala o supera a AlphaFold3 en prediccion de complejos antigeno-anticuerpo, complejos proteina-proteina y en los benchmarks Runs N' Poses. No se proporcionan cifras numericas concretas en la informacion disponible.

| Benchmark | Resultado | Comparacion |
|---|---|---|
| FoldBench (antigeno-anticuerpo) | iguala o supera a AlphaFold3 (sin cifra) | AlphaFold3 |
| FoldBench (complejo proteina-proteina) | iguala o supera a AlphaFold3 (sin cifra) | AlphaFold3 |
| Runs N' Poses | iguala o supera a AlphaFold3 (sin cifra) | AlphaFold3 |

No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 6.533.751.875 parametros en safetensors (26,1 GB de repositorio), la inferencia en precision completa requiere del orden de decenas de GB de VRAM.
- GPU recomendadas: A100, H100 u otras GPU de datacenter con suficiente memoria; el ejemplo de la model card usa `device_map="auto"` y `device="cuda"`.
- GPU de consumo: no se confirma que quepa en RTX 4090 (24 GB) en precision completa; requeriria cuantizacion o descarga parcial, no documentada.
- Opciones de despliegue: paquete `esm` de PyPI, `transformers` (`EsmFold2Model`), y API remota de Biohub Platform (`esmfold2_client`).
- Latencia y throughput: no disponibles; la variante Fast esta optimizada para inferencia pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | MSA | Alcance | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ESMFold2.1-Fast | 6.533.751.875 | No | Proteinas, ADN, ARN, ligandos | MIT | Hugging Face, API Biohub |
| ESMFold2.1 | no disponible | Si | Proteinas, ADN, ARN, ligandos | MIT | Hugging Face, API Biohub |
| AlphaFold3 | no disponible | Si | Proteinas y complejos | no disponible | no disponible |

ESMFold2.1-Fast se posiciona como alternativa sin MSA y optimizada para velocidad frente a ESMFold2.1 (con MSA, mayor precision en objetivos dificiles) y frente a AlphaFold3, respecto al cual la model card reporta paridad o mejora en varios benchmarks de complejos.

## Limitaciones y advertencias

- La variante Fast no esta condicionada por MSA, lo que puede reducir la precision en objetivos dificiles frente a ESMFold2.1.
- Riesgo de sobreconfianza residual en regiones desordenadas pese a la recalibracion de la version 2.1.
- El corte de datos de entrenamiento es septiembre de 2021; no cubre estructuras ni variantes posteriores.
- Licencia MIT permite uso comercial, pero debe revisarse el aviso de terceros enlazado en la model card (`THIRD_PARTY_NOTICE.md`).
- La entrada es secuencia biologica; el modelo no procesa lenguaje natural ni soporta tool calling.
- No se documentan sesgos especificos ni tasas de alucinacion estructural; la calidad depende de la similitud con el conjunto de entrenamiento.
- Requisitos de memoria elevados para precision completa; no se confirma viabilidad en GPU de consumo.
- Idiomas: solo en, aunque irrelevante para el dominio estructural.

## Enlaces

- Hugging Face: https://huggingface.co/biohub/ESMFold2.1-Fast
- Variante con MSA: https://huggingface.co/biohub/ESMFold2.1
- Paper (bioRxiv): https://www.biorxiv.org/content/10.64898/2026.06.03.729735
- Biohub Platform: https://biohub.ai/
- API keys: https://biohub.ai/developer-console/api-keys
- Repositorio esm: https://github.com/Biohub/esm
- Aviso de terceros: https://github.com/Biohub/esm/blob/main/THIRD_PARTY_NOTICE.md
- Issue #434 (confianza en regiones desordenadas): https://github.com/Biohub/esm/issues/434
- Runs N' Poses: https://www.biorxiv.org/content/10.1101/2025.02.03.636309v1
