# allthingsgenome/helixa-k562

## Resumen

Helixa K562 es un modelo de predicción de actividad de promotores humanos entrenado sobre datos de MPRA (Massively Parallel Reporter Assay) en la línea celular K562 (eritroleucemia). Lo desarrolla el proyecto allthingsgenome y se distribuye como un ensemble de 5 pliegues de validación cruzada de la arquitectura HelixaNet, con 517.143 parámetros por pliegue en formato safetensors. Resuelve un problema concreto de genómica reguladora: predecir cuantitativamente la actividad transcripcional de secuencias promotoras y puntuar variantes no codificantes (SNVs e indels) a resolución de nucleótido.

La relevancia del modelo radica en su rendimiento frente a alternativas de mayor tamaño. Según los resultados verificados en la model card, supera al ensemble PARM preentrenado (742.251 parámetros por pliegue, publicado en Nature 2026) en todas las métricas reportadas sobre el conjunto de test `v2_MH4_test` (771.323 fragmentos), con un Pearson por fragmento de 0,87225 frente a 0,83557. Además, incorpora herramientas de mutagénesis in silico y escaneo de motivos de factores de transcripción, lo que lo convierte en un instrumento útil para priorización de variantes y descubrimiento de gramática de motivos.

El modelo se apoya en un dataset público (GSE301246, variante `v2_MH4`) y se publica bajo licencia MIT, con código y CLI en un repositorio de GitHub. Está pensado exclusivamente para genómica reguladora en K562, no como modelo de lenguaje general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HelixaNet: stem híbrido multi-escala RC+direccional (k=7/11/15) con epistasia dinucleotídica ANOVA-ortogonal triple-centrada, tronco PreAct Grouped ResNeXt-SE dilatado con máscaras en 3 etapas, transformer de posición relativa asimétrica con SwiGLU y readout de cross-attention multi-query con máscara |
| Parametros totales | 517.143 por pliegue (ensemble de 5 pliegues) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | fragmentos de hasta 600 pb (con adaptadores CAGTGAT/CACGACG) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precisión completa) |
| Idiomas soportados | no disponible (modelo de genómica, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | safetensors (con checksums SHA-256) |

## Arquitectura y entrenamiento

HelixaNet combina varias capas de procesamiento de secuencia de ADN. El stem procesa la secuencia a múltiples escalas (k=7, 11 y 15) con un diseño híbrido de codificación reversa-complementaria y direccional, e incorpora epistasia dinucleotídica mediante ANOVA ortogonal triple-centrada. El tronco es un ResNeXt agrupado con atención SE (squeeze-excitation), dilataciones y PreAct en tres etapas con manejo explícito de máscaras. Sobre él se aplica un transformer de posición relativa asimétrica con activación SwiGLU, y la lectura final se realiza mediante cross-attention multi-query con máscara. El modelo predice actividad cuantitativa de promotor en escala Log2RPM.

El entrenamiento se realizó sobre el dataset de MPRA de promotores humanos en K562 GSE301246 (`v2_MH4`), con validación cruzada de 5 pliegues. Cada pliegue incluye parámetros de calibración afín (`y_hat = cal_a * (raw * y_std + y_mean) + cal_b`) almacenados en `config.json`. Los mejores epochs por pliegue oscilan entre 11 y 12, con Pearson de validación entre 0,85485 y 0,86340. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables a este dominio).

## Capacidades

- Predicción cuantitativa de actividad de promotores humanos (Log2RPM) en K562.
- Puntuación de variantes no codificantes: SNVs e indels.
- Mutagénesis in silico (ISM) a resolución de nucleótido.
- Escaneo de motivos de factores de transcripción en NumPy puro.
- Generación de figuras de publicación del perfil ISM (por ejemplo, promotor CXCR4 con r de Pearson 0,85647 frente a mutagénesis saturada experimental).
- Interfaz Python (`HelixaEnsemble`, `compute_ism`, `plot_ism`) y CLI (`helixa predict`, `helixa score-variants`, `helixa mutagenesis`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (modelo de genómica).
- Capacidad especial: ensemble de 5 pliegues con calibración afín por pliegue y checksums SHA-256.

## Casos de uso

- Priorización de variantes en promotores: dado un VCF y una referencia hg38, `helixa score-variants` puntúa el efecto de SNVs e indels sobre la actividad del promotor, útil para filtrar variantes no codificantes en estudios de asociación.
- Descubrimiento de gramática de motivos: la mutagénesis in silico con escaneo de motivos permite identificar elementos reguladores (SP1, NRF1, TBP/TATA) y su posición relativa en promotores de interés.
- Validación de constructos sintéticos: el modelo predice actividad de promotores sintéticos de 70 pb y 232 pb (Spearman 0,82644 y 0,87061 respectivamente), lo que sirve para cribar bibliotecas de diseño antes de sintetizarlas.
- Análisis de promotores endógenos: predicción de actividad sobre fragmentos de hasta 600 pb con adaptadores, aplicable a estudios de regulación transcripcional en eritroleucemia.
- Docencia y formación en genómica reguladora: la CLI y la API permiten reproducir experimentos de ISM y comparar con datos experimentales publicados.
- Integración en pipelines bioinformáticos: el formato safetensors con checksums y la instalación vía pip facilitan su inclusión en flujos reproducibles de análisis de variantes.

## Benchmarks y rendimiento

Resultados verificados sobre GSE301246 K562 frente al ensemble PARM preentrenado (5 pliegues, 742.251 parámetros por pliegue):

| Benchmark | Metrica | Helixa K562 | PARM | Delta |
|---|---|---:|---:|---:|
| Test retenido (`v2_MH4_test`, 771.323 frags) | Pearson por fragmento | 0,87225 | 0,83557 | +0,03668 (p = 0,0) |
| Test retenido | Spearman por fragmento | 0,76434 | 0,72794 | +0,03640 |
| Test retenido | RMSE por fragmento | 0,94322 | 1,05861 | −0,11539 |
| Test retenido | r agregado por feature (6.259) | 0,91477 | 0,88679 | +0,02798 (p = 0,0) |
| Test retenido | r promotor sentido+ (4.853 promotores) | 0,94588 | 0,91875 | +0,02713 |
| Mutagénesis saturada ISM (10 promotores) | Pearson medio (gana 8/10) | 0,41760 | 0,39852 | +0,01908 |
| Gramática de inserción de motivos (3.600 oligos) | Pearson global | 0,42143 | 0,16598 | +0,25545 |
| Gramática de inserción de motivos | r medio posicional (228 perfiles) | 0,34167 | 0,24313 | +0,09854 |
| Promotores sintéticos (889 constructos) | Spearman global | 0,77267 | 0,73870 | +0,03397 |
| Promotores sintéticos | Spearman / Pearson 70 pb | 0,82644 / 0,73942 | 0,77142 / 0,73762 | +0,05502 / +0,00180 |
| Promotores sintéticos | Spearman 232 pb | 0,87061 | 0,84072 | +0,02989 |

En un split estrictamente emparejado de 1 pliegue sobre `v2_MH4`, el pliegue 0 de Helixa también supera una reimplementación limpia de PARM (0,85910 frente a 0,85627, p = 0,004).

## Requisitos de hardware

- VRAM estimada: muy baja; con 517.143 parámetros por pliegue y 5 pliegues, el ensemble completo ocupa del orden de decenas de MB en precisión completa, por lo que cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; no requiere A100 ni H100.
- Cabe en GPU consumer: sí, en cualquier modelo (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: instalación vía `pip install git+https://github.com/allthingsgenome/helixa.git`; API Python (`HelixaEnsemble.from_pretrained`) y CLI (`helixa predict`, `helixa score-variants`, `helixa mutagenesis`). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros por pliegue | Contexto | Pearson test (fragmento) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Helixa K562 | 517.143 | 600 pb | 0,87225 | MIT | Hugging Face + GitHub |
| PARM (ensemble 5 pliegues) | 742.251 | no disponible | 0,83557 | no disponible | preentrenado oficial (Nature 2026) |
| Reimplementación limpia de PARM (1 pliegue) | no disponible | no disponible | 0,85627 | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado específicamente sobre fragmentos de MPRA episomal de K562 de hasta 600 pb con adaptadores CAGTGAT/CACGACG; no captura actividad específica de otros linajes celulares (HepG2, MCF7, neuronas) ni bucles enhancer-promotor distales de más de 600 pb.
- Para otras líneas celulares o ensayos es necesario reentrenar con `helixa train`; los pesos de K562 no son transferibles directamente.
- Riesgo de alucinación: en este dominio se traduce en predicciones de actividad poco fiables fuera de la distribución de entrenamiento (secuencias muy largas, composiciones atípicas o contextos no representados).
- Sesgos conocidos: no documentados en la información disponible; cabe esperar sesgo hacia la composición del dataset GSE301246.
- Restricciones de licencia: MIT permite uso comercial, pero conviene verificar las condiciones del dataset de origen (GEO GSE301246) para usos derivados.
- El Pearson en mutagénesis saturada ISM es moderado (0,41760 de media en 10 promotores), por lo que las predicciones a resolución de nucleótido deben interpretarse con cautela y validarse experimentalmente.
- Los objetivos del conjunto sintético de 232 pb incluyen entradas ±inf en GEO que provocan NaN en Pearson sin filtrar; solo Spearman es fiable en ese subconjunto.

## Enlaces

- Hugging Face: https://huggingface.co/allthingsgenome/helixa-k562
- Repositorio de código y CLI: https://github.com/allthingsgenome/helixa
- Dataset de origen: GSE301246 (GEO)
- Artículo de referencia del ensemble PARM: Nature 2026 (no se proporciona URL en la información disponible)
