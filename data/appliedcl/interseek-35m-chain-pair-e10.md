# appliedCL/interseek-35m-chain-pair-e10

## Resumen

InterSeek 35M Chain-Pair E10 es un modelo de prediccion de interacciones proteina-proteina (PPI) desarrollado por appliedCL. Se trata de un ajuste fino supervisado del backbone ESM-2 de 35 millones de parametros (especificamente `facebook/esm2_t12_35M_UR50D`), al que se le anade una cabeza de interaccion especifica que combina representaciones de ambas cadenas para emitir una puntuacion binaria de interaccion. El modelo resuelve el problema de determinar, a partir unicamente de las secuencias de aminoacidos, si dos proteinas interactuan fisicamente.

La arquitectura parte de un transformer ESM-2 de 12 capas con tamano oculto 480 y 20 cabezas de atencion. La cabeza de interaccion, de 128 unidades y dropout 0.1, fusiona la representacion CLS con la diferencia absoluta y el producto elemento a elemento de las representaciones medias de cada cadena. Las puntuaciones se agregan por ventana de secuencia en ambos ordenes y se promedian antes de aplicar una sigmoide.

Su relevancia radica en que ofrece una alternativa compacta (33,5 millones de parametros, repo de 0,1 GB) para cribado de PPI a gran escala, con licencia MIT y pesos en safetensors. El checkpoint liberado corresponde a la actualizacion 4.064 de 10.160, seleccionado por AUROC de validacion sobre el conjunto Intra0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ESM-2 (transformer) de 12 capas + cabeza de interaccion chain-pair |
| Parametros totales | 33.521.567 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens empaquetados; hasta dos ventanas seleccionadas por orden de secuencia |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precision completa) |
| Idiomas soportados | no aplica (modelo de secuencias de proteinas, no de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`) + `config.json` |

## Arquitectura y entrenamiento

El modelo se construye sobre el backbone ESM-2 `esm2_t12_35M_UR50D`: 12 capas de transformer con tamano oculto 480 y 20 cabezas de atencion, preentrenado por Meta en secuencias de proteinas. Sobre este backbone se anade una cabeza de interaccion chain-pair de 128 unidades con dropout 0.1. La cabeza combina la representacion CLS con la diferencia absoluta y el producto elemento a elemento de las representaciones medias de ambas cadenas. El modelo puntua cada par en ambos ordenes de secuencia, agrega las puntuaciones de ventanas seleccionadas por orden, las promedia y aplica una sigmoide.

El entrenamiento consistio en un ajuste fino supervisado con modelado de lenguaje enmascarado (MLM), sobre 129.976 pares del conjunto Bernett/HIPPIE Intra1, con 59.260 pares de validacion Intra0. El checkpoint liberado es la actualizacion 4.064 de 10.160, seleccionada por AUROC de validacion. El conjunto de test humano Intra2 se evaluo despues de la seleccion del checkpoint, sin usarse para elegir el modelo ni el umbral.

## Capacidades

- Prediccion binaria de interaccion proteina-proteina a partir de secuencias de aminoacidos.
- Puntuacion simetrica: evalua el par en ambos ordenes de secuencia y promedia.
- Agregacion por ventanas de secuencia para proteinas de hasta 1.024 tokens empaquetados.
- Salida de una puntuacion sigmoide por par (no calibrada como probabilidad de union fisica).
- Integracion con PyTorch 2.3+ y Transformers 4.46-5.x mediante el paquete `interseek`.
- No soporta tool calling, agentes, vision, audio ni generacion de texto libre.
- No es un modelo de lenguaje enmascarado autonomo: es un checkpoint especifico de interaccion.

## Casos de uso

- Cribado de interactomas a gran escala: dado un conjunto de pares candidatos, el modelo puntua cada par de secuencias para priorizar experimentos de validacion, aprovechando su tamano reducido para procesar miles de pares por GPU.
- Priorizacion en estudios de biologia de sistemas: filtrar pares de proteinas de un organismo antes de ensayos de co-inmunoprecipitacion, usando la puntuacion sigmoide como ranking.
- Analisis de redes de interaccion en pipelines bioinformaticos: integrar el modelo en flujos de Python que consuman secuencias FASTA y generen matrices de adyacencia ponderadas.
- Investigacion de mecanismos de union: comparar puntuaciones entre variantes de una misma proteina para identificar regiones que alteran la probabilidad de interaccion predicha.
- Docencia y prototipado en bioinformatica: por su tamano (0,1 GB) y licencia MIT, sirve como ejemplo reproducible de ajuste fino de ESM-2 para tareas de PPI.
- Despliegue en entornos con recursos limitados: el modelo cabe en una GPU consumer y permite inferencia en CPU con precision completa, adecuado para laboratorios sin clúster dedicado.
- Generacion de candidatos para validacion experimental: combinar sus puntuaciones con heuristicas estructurales para seleccionar pares a testear por yeast two-hybrid o similares.

## Benchmarks y rendimiento

| Conjunto de evaluacion | Pares | AUROC | Average precision (AP) | MCC |
|---|---:|---:|---:|---:|
| Bernett human Intra2 test | 52.048 | 0.7060 | 0.7001 | 0.2816 (umbral de validacion) / 0.2887 (umbral 0.5) |

Resultados de una sola semilla. AP calculada con scikit-learn. El conjunto Intra2 no se uso para seleccionar el modelo ni el umbral.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (33,5 M de parametros, checkpoint de 0,1 GB); el consumo real dependera del tamano del lote y de las secuencias empaquetadas.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son sobredimensionadas para este modelo pero validas.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: PyTorch + Transformers con el paquete `interseek` (metodo documentado); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InterSeek 35M Chain-Pair E10 | 33,5 M | 1.024 tokens empaquetados | PPI binaria | MIT | Hugging Face |
| ESM-2 35M (`esm2_t12_35M_UR50D`) | ~35 M | ~1.024 tokens | MLM de proteinas (representaciones) | MIT | Hugging Face |
| ESM-2 650M | ~650 M | ~1.024 tokens | MLM de proteinas | MIT | Hugging Face |

No se dispone de datos de benchmarks de modelos PPI comparables en la informacion proporcionada; la comparativa se limita a tamano, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- El benchmark emplea pares positivos y negativos muestreados y no establece union experimental.
- Las puntuaciones no son probabilidades calibradas de union fisica.
- El modelo evalua un numero acotado de ventanas de secuencia, por lo que regiones de proteinas largas pueden no observarse.
- Resultados de una sola semilla; no se establece mejora sobre metodos comparables.
- No es un checkpoint ESM de MLM autonomo: solo sirve para la tarea de interaccion.
- No dispone de datos de sesgo, robustez ni evaluacion multilingue (no aplica).
- Licencia MIT permite uso comercial, pero el autor no garantiza idoneidad para produccion clinica o diagnostico.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/appliedCL/interseek-35m-chain-pair-e10
- Modelo base ESM-2 35M: https://huggingface.co/facebook/esm2_t12_35M_UR50D
- Repositorio del paquete interseek: https://github.com/appliedCL/interseek
- Protocolo de evaluacion: https://github.com/appliedCL/interseek/blob/main/docs/35m/evaluation.md
- Paper ESM-2 (Lin et al., Science 2023): https://doi.org/10.1126/science.ade2574
- Benchmark Bernett et al.: https://doi.org/10.1093/bib/bbae076
- Secuencias corregidas (Figshare v4): https://doi.org/10.6084/m9.figshare.21591618.v4
