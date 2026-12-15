# hssling/genomerisklab-prs

## Resumen

`hssling/genomerisklab-prs` es un repositorio de Hugging Face que aloja modelos de puntuación de riesgo poligénico (PRS, *Polygenic Risk Score*) para distintas enfermedades. El autor es el Dr. Siddalingaiah H S, profesor del Departamento de Medicina Comunitaria del Shridevi Institute of Medical Sciences and Research Hospital (Tumkur, India). El repositorio se publica como plantilla parametrizada: el identificador real adopta la forma `genomerisklab-prs-{DISEASE_CODE}`, con marcadores como `{DISEASE_NAME}`, `{PGS_ID}`, `{GWAS_SOURCE}`, `{N_VARIANTS}` o `{AUC}` que se sustituyen por los valores concretos de cada enfermedad.

No se trata de un modelo de lenguaje ni de una red neuronal: es un modelo lineal aditivo de pesos genéticos, donde la puntuación se calcula como la suma del número de alelos de efecto ponderado por el peso log-odds (o beta) de cada variante, tomado del PGS Catalog. Su relevancia radica en que ofrece una envoltura reproducible y estandarizada para desplegar scores del PGS Catalog junto con calibración por ascendencia y etiquetas obligatorias de uso exclusivamente investigador.

La licencia es CC-BY-4.0, el repositorio está etiquetado como `region:us` y no registra descargas ni *likes* en el momento de la consulta. El pipeline declarado es `other` y la model card indica expresamente que el uso previsto es investigación poblacional y demostración educativa, no diagnóstico clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo lineal aditivo de PRS: PRS = Σ (dosage_i × effect_weight_i), con dosage_i ∈ {0, 1, 2} |
| Parametros totales | No aplica (no es una red neuronal; el número de variantes es un marcador `{N_VARIANTS}` no resuelto) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No aplica (los pesos son coeficientes numéricos, no tensores cuantizables) |
| Idiomas soportados | Inglés (`en` en la model card) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | No disponible (la model card no especifica formato; se describe como pesos procedentes del PGS Catalog) |

## Arquitectura y entrenamiento

La arquitectura es un modelo lineal aditivo clásico de riesgo poligénico. Para cada variante `i` se toma el recuento de alelos de efecto (`dosage_i`, con valores 0, 1 o 2) y se multiplica por el peso `effect_weight_i` procedente del PGS Catalog, que puede ser un log-odds o un coeficiente beta. La suma de todos los términos produce la puntuación bruta del individuo.

Los pesos no se entrenan en este repositorio: se derivan de un meta-análisis GWAS identificado en la model card mediante el marcador `{GWAS_SOURCE}`, y el score concreto se referencia por su identificador del PGS Catalog (`{PGS_ID}`) y su versión (`{PGS_VERSION}`). La model card también declara el *genome build* (`{GENOME_BUILD}`) y la ascendencia de entrenamiento (`{TRAINING_ANCESTRY}`), ambos sin resolver en la plantilla publicada.

El componente diferenciador es la calibración: las puntuaciones brutas se calibran frente a distribuciones del 1000 Genomes Project Phase 3, publicadas en el dataset `hssling/genomerisklab-calibration-1kg`. El percentil y la banda de riesgo resultantes son específicos de cada ascendencia. No se menciona ningún proceso de RLHF, DPO ni ajuste por gradiente.

## Capacidades

- Cálculo de puntuaciones de riesgo poligénico a partir de genotipos en formato VCF, mediante suma ponderada de alelos de efecto.
- Calibración de la puntuación bruta frente a distribuciones de referencia del 1000 Genomes Project Phase 3.
- Asignación de percentil y banda de riesgo específicos por ascendencia.
- Control de calidad por completitud: si menos del 80 % de las variantes del modelo están presentes en el VCF de entrada, el resultado se marca como no fiable.
- Separación estricta entre anotación PRS y anotación de variantes raras, para evitar confundir riesgo poblacional con riesgo individual de una variante.
- Etiquetado obligatorio de "RESEARCH USE ONLY" en todas las capas de salida.
- No dispone de generación de texto, razonamiento, código, visión, *tool calling* ni capacidades de agente.

## Casos de uso

- Investigación poblacional en epidemiología genética: el modelo permite calcular puntuaciones PRS estandarizadas sobre cohortes de estudio y comparar distribuciones entre subpoblaciones, gracias a la calibración por ascendencia frente al 1000 Genomes.
- Docencia y formación en genética estadística: al ser un modelo lineal explícito (suma de dosis por pesos), sirve para ilustrar de forma transparente cómo se construye e interpreta un PRS sin cajas negras.
- Validación metodológica de pipelines bioinformáticos: el control de completitud del 80 % y la separación entre PRS y variantes raras lo hacen útil para probar flujos de control de calidad en VCF antes de aplicar scores en producción analítica.
- Reproducibilidad de estudios publicados: al referenciar el `{PGS_ID}` y la versión del PGS Catalog, permite reproducir exactamente un score concreto y auditar los pesos utilizados frente a la fuente original.
- Comparación de scores alternativos para una misma enfermedad: al estar parametrizado por `{DISEASE_CODE}` y `{PGS_ID}`, facilita evaluar distintos scores del PGS Catalog sobre la misma cohorte y con la misma metodología de calibración.
- Demostraciones educativas de riesgo poligénico: la model card lo declara explícitamente como caso de uso previsto, con la advertencia de que no debe emplearse para comunicación de riesgo individual ni decisiones de salud directas al consumidor.

## Benchmarks y rendimiento

La model card incluye una tabla de rendimiento con los campos `AUC` y `Nagelkerke R²` evaluados sobre `{EVAL_POPULATION}`, pero los valores están sin resolver en la plantilla publicada. No se han publicado resultados de benchmarks concretos en la información disponible.

| Metrica | Valor | Poblacion |
|---|---|---|
| AUC | No disponible (marcador `{AUC}` sin resolver) | No disponible (`{EVAL_POPULATION}`) |
| Nagelkerke R² | No disponible (marcador `{R2}` sin resolver) | No disponible (`{EVAL_POPULATION}`) |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica. No es un modelo de red neuronal; el cálculo es una suma ponderada sobre genotipos y puede ejecutarse en CPU.
- GPU recomendadas: no aplica. No se requiere GPU para la inferencia del score.
- Cabe en GPU de consumo: sí, en el sentido de que no necesita GPU en absoluto; el cuello de botella es el tamaño del VCF de entrada y la memoria RAM para procesarlo.
- Opciones de despliegue: no se especifican en la model card. Al ser un modelo lineal de pesos, el despliegue típico sería un script de cálculo sobre VCF o su integración en un pipeline bioinformático; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento de alternativas. Como referencia contextual, los scores del PGS Catalog son la fuente de la que proceden los pesos, pero no se aportan métricas comparativas en esta ficha.

## Limitaciones y advertencias

- Uso exclusivamente investigador: la model card prohíbe expresamente el uso clínico, el diagnóstico, la comunicación de riesgo a pacientes individuales y las decisiones de salud directas al consumidor.
- Sesgo por ascendencia: el rendimiento de los PRS varía sustancialmente entre grupos de ascendencia; los modelos entrenados predominantemente en cohortes europeas pueden rendir peor en otras poblaciones.
- Las puntuaciones brutas no son probabilidades y no indican riesgo absoluto de enfermedad.
- No captura factores ambientales, de estilo de vida ni variantes raras.
- Umbral de fiabilidad: una completitud inferior al 80 % de las variantes del modelo en el VCF de entrada marca el resultado como no fiable.
- La plantilla publicada contiene marcadores sin resolver (`{DISEASE_NAME}`, `{PGS_ID}`, `{N_VARIANTS}`, `{AUC}`, etc.), por lo que el repositorio tal cual no permite ejecutar un score concreto sin sustituirlos.
- No es un dispositivo médico y no ha sido evaluado por ninguna autoridad reguladora.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero la restricción de uso investigador de la model card debe respetarse por encima de la licencia.
- El rendimiento real debe validarse en cohortes independientes antes de cualquier uso.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hssling/genomerisklab-prs
- Dataset de calibración: https://huggingface.co/datasets/hssling/genomerisklab-calibration-1kg
- PGS Catalog (referencia general): https://www.pgscatalog.org/
- Entrada PGS Catalog del score: https://www.pgscatalog.org/score/{PGS_ID}/
- ORCID del autor: https://orcid.org/0000-0002-4771-8285
- GitHub del autor: https://github.com/hssling
- Cita del PGS Catalog: Lambert et al., *Nature Genetics*, 2021, doi:10.1038/s41588-021-00783-5
