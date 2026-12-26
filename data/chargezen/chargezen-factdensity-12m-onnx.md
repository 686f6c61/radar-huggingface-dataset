# Chargezen/Chargezen-FactDensity-12M-ONNX

## Resumen

Chargezen-FactDensity-12M-ONNX es un codificador de texto de 12 millones de parametros orientado a clasificacion de citabilidad estructural: predice si un parrafo concreto tiene densidad factual suficiente para que un motor de respuestas con IA (AEO/GEO) lo cite como fuente. Lo desarrolla Chargezen y se distribuye en formato ONNX con cuantizacion dinamica INT8, pensado para ejecutarse en navegador (WebAssembly) o en CPU sin salida de datos a la nube.

El modelo combina un Transformer dilatado con convoluciones 1D sobre un vocabulario hash FNV-1a de 4.096 entradas con ocho indicadores deterministas (anclas numerico-unitarias, marcadores de fuente o estandar, superlativos publicitarios, cuantificadores vagos, anclas temporales, sobreafirmaciones absolutistas, ratio hecho/adjetivo e indice de citabilidad). Sobre esa salida aplica un umbral conformal de particion calibrado en validacion (`q_hat = 0.0183`, `alpha = 0.02`), lo que permite controlar la tasa de falsas alarmas.

Es relevante ahora porque el coste de evaluar cada edicion de un parrafo con un LLM en la nube resulta prohibitivo en un CMS, mientras que este modelo resuelve la tarea en aproximadamente 9 ms por ventana de 128 tokens en un solo hilo de CPU, con un artefacto de 18,01 MB apto para ejecucion local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Conv1D dilatada (encoder de dominio) |
| Parametros totales | 11.533.477 |
| Parametros activos | 9.911.461 |
| Longitud de contexto | 128 tokens por ventana |
| Tipos de cuantizacion | Dinamica INT8 (artefacto publicado) y FP32 (variante de referencia) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (encoder_int8.onnx) con tokenizador JSON |

## Arquitectura y entrenamiento

`ChargezenDomainEncoder11M` es un encoder de tipo Transformer en el que los bloques de atencion se sustituyen por convoluciones 1D dilatadas, lo que reduce el coste computacional para ventanas cortas de 128 tokens y favorece la inferencia en CPU y WebAssembly. La entrada se tokeniza con un vocabulario FNV-1a de 4.096 entradas ajustado estrictamente sobre el split `train` del dataset `Chargezen/CiteWorthBench-2027`, de modo que las palabras fuera del vocabulario se proyectan a cubos hash deterministas. La representacion contextual de los tokens se fusiona con un vector de ocho caracteristicas calculadas de forma determinista, lo que inyecta senales estructurales que el encoder no tiene que aprender por si solo.

El repo declara 11.533.477 parametros totales y 9.911.461 activos. La evaluacion se realiza una unica vez sobre el split `test` retenido, disjunto por CIK y por documento, con 300 filas. La calibracion conformal (`q_hat = 0.0183` con `alpha = 0.02`) se calcula solo con datos de validacion y no se reajusta en test. No se informa del numero de tokens de entrenamiento ni de la composicion completa del dataset en la informacion disponible.

## Capacidades

- Clasificacion de texto en 4 clases de citabilidad estructural por parrafo.
- Salida de riesgo de baja citabilidad con umbral conformal calibrado (`q_hat = 0.0183`).
- Mapas de saliencia por token junto a los logits (cuarta salida del grafo ONNX).
- Deteccion de indicadores estructurales: anclas numerico-unitarias, marcadores de fuente, superlativos, cuantificadores vagos, anclas temporales, sobreafirmaciones y ratio hecho/adjetivo.
- Ejecucion en ONNX Runtime, WebAssembly y CPU sin acceso a red.
- Solo ingles; no se declaran capacidades multilingues.

## Casos de uso

- Auditoria de citabilidad en CMS: integrar el modelo en el editor como componente WebAssembly para puntuar cada parrafo en aproximadamente 9 ms antes de publicar, sin enviar contenido a servicios externos.
- Control de calidad editorial en CI: ejecutar el ONNX en un paso de pipeline para bloquear articulos con densidad factual baja antes de mergear, usando el umbral conformal para limitar falsos positivos.
- Optimizacion AEO/GEO: identificar que parrafos carecen de anclas numerico-unitarias o temporales y priorizar su reescritura para aumentar la probabilidad de citacion por motores de respuesta con IA.
- Scoring en el borde (edge): desplegar el modelo en un dispositivo o navegador con cero egress, adecuado para entornos con requisitos de confidencialidad documental.
- Prefiltrado antes de un rewriter: usar la puntuacion de riesgo como senal de entrada al modelo emparejado `Chargezen-CiteWorth-4B-GGUF`, que exige marcadores `[ADD_VERIFIED_METRIC]` para que el editor aporte cifras auditadas.
- Analisis de corpus retrospectivo: clasificar lotes de parrafos historicos por clase de citabilidad para medir la evolucion editorial sin coste de inferencia en nube.
- Deteccion de puffery y sobreafirmaciones: el modelo separa claims extraibles de lenguaje vago o absolutista sobre las mismas entidades, aprovechable en revision legal o de compliance de marketing.

## Benchmarks y rendimiento

Evaluacion unica sobre split `test` disjunto de `CiteWorthBench-2027` (`n = 300`):

| Metrica | TF-IDF (1-2g) + L2 LogReg | FactDensity-12M FP32 ONNX | FactDensity-12M INT8 ONNX |
|---|---|---|---|
| Precision 4 clases | 100,00 % | 100,00 % | 100,00 % |
| Macro-F1 | 1,0000 | 1,0000 | 1,0000 |
| Balanced accuracy | 100,00 % | 100,00 % | 100,00 % |
| AUROC / AUPRC de riesgo | 1,0000 / 1,0000 | no disponible | 1,0000 / 1,0000 |
| ECE (10 bins) / Brier | 0,2188 / 0,0812 | no disponible | 0,0122 / 0,0002 |
| Conformal `q_hat` (`alpha = 0.02`) | no disponible | no disponible | 0,0183 (FPR 1,15 %, TPR 100,00 % en test) |
| Tamano de artefacto | no disponible | 44,05 MB | 18,01 MB |
| Latencia Apple M5 Pro, 1 hilo, p50 / p95 | no disponible | no disponible | 9,067 ms / 10,600 ms |

La coincidencia de predicciones top-1 entre FP32 e INT8 se declara del 100,00 % en test.

## Requisitos de hardware

- VRAM: no aplica de forma estricta; el modelo esta pensado para inferencia en CPU y el artefacto INT8 ocupa 18,01 MB en disco y en memoria.
- GPU: no se requieren GPU; el despliegue declarado es ONNX Runtime con `CPUExecutionProvider` y WebAssembly.
- Consumer GPU: compatible con cualquier GPU que soporte ONNX Runtime, aunque no es donde esta optimizado.
- Opciones de despliegue: ONNX Runtime (Python), WebAssembly en navegador, y ejecucion en contenedor sin exportar datos.
- Latencia y throughput: p50 de 9,067 ms y p95 de 10,600 ms por ventana de 128 tokens en un solo hilo de Apple M5 Pro. No se publican cifras de throughput en lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chargezen-FactDensity-12M-ONNX | 11,53 M totales / 9,91 M activos | 128 tokens | Clasificacion de citabilidad (4 clases) + riesgo conformal | Apache 2.0 | ONNX en Hugging Face, demo WASM |
| TF-IDF (1-2g) + L2 LogReg (baseline del autor) | no disponible | no disponible | Clasificacion de citabilidad | no disponible | Baseline interno |
| Chargezen-CiteWorth-4B-GGUF (mismo autor) | no disponible | no disponible | Reescritura guiada con marcadores `[ADD_VERIFIED_METRIC]` | no disponible | GGUF en Hugging Face |
| Clasificadores de texto genericos tipo MiniLM (referencia de categoria) | no disponible | no disponible | Clasificacion general | no disponible | no disponible en esta informacion |

No se proporcionan datos de modelos comparables externos al ecosistema del autor en la informacion disponible.

## Limitaciones y advertencias

- La densidad factual estructural no equivale a veracidad: un porcentaje inventado con simbolo `%` puntua como ancla valida. El modelo no consulta bases externas.
- Ventana de solo 128 tokens por fragmento, lo que obliga a trocear parrafos largos y perder contexto entre fragmentos.
- Solo soporta ingles; el comportamiento en otros idiomas no esta documentado.
- El dataset de evaluacion tiene 300 filas, resultado de un unico pase, lo que limita la generalizacion de las metricas del 100 % de precision y F1.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan condiciones adicionales sobre el dataset derivado.
- El umbral conformal `q_hat` se calibro en el split de validacion; desviaciones en la distribucion del texto en produccion invalidan la garantia de cobertura.
- Descargas y likes nulos en Hugging Face; el modelo es reciente y sin validacion independiente externa.

## Enlaces

- Hugging Face: https://huggingface.co/Chargezen/Chargezen-FactDensity-12M-ONNX
- Dataset: https://huggingface.co/datasets/Chargezen/CiteWorthBench-2027
- Modelo emparejado: https://huggingface.co/Chargezen/Chargezen-CiteWorth-4B-GGUF
- Demo WASM: https://huggingface.co/spaces/Chargezen/Will-AI-Cite-This-Page-Fact-Scorer
- Guia tecnica: https://chargezen.com/blog/will-ai-cite-this-page-fact-density-scorer-mlx
- Auditoria de citacion: https://chargezen.com/bellwether
