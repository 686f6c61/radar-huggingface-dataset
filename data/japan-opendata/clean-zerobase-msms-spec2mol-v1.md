# japan-opendata/clean-zerobase-msms-spec2mol-v1

## Resumen

`clean-zerobase-msms-spec2mol-v1` es un modelo de quimioinformática desarrollado por Japan Open Data Lab, entrenado desde cero (sin pesos preentrenados) para la tarea de recuperación de estructura molecular a partir de espectros de masas en tándem (MS/MS) y para la ordenación de isómeros con la misma fórmula molecular. El modelo, denominado `ZeroBaseSpec2MolNet`, combina un codificador dual (espectro y molécula) con una cabeza auxiliar de huella dactilar de 2048 bits tipo Morgan, y se distribuye como un único checkpoint de PyTorch de 23,5 MB en precisión float32.

Su relevancia radica en su política estricta de procedencia: se ha entrenado exclusivamente con datos con licencias permisivas (CC-BY-4.0 y CC0-1.0), sin emplear conjuntos restringidos (NIST, METLIN, MoNA, MassSpecGym, ChEMBL, COCONUT) ni activos derivados de la competición CASMI 2026, algo poco habitual en el dominio de metabolómica por espectrometría de masas. El modelo está pensado para pipelines de identificación de moléculas en metabolómica no dirigida, donde la búsqueda en catálogos químicos abiertos requiere modelos ligeros, auditables y con licencia comercial clara.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `ZeroBaseSpec2MolNet`: codificador dual (Transformer de hasta 4 capas, `d_model=256`, `nhead=8` + MLP residual) con cabeza auxiliar de huella dactilar de 2048 bits |
| Parametros totales | No disponible de forma explícita; el checkpoint en float32 ocupa 23.558.435 bytes, lo que sugiere del orden de 5-6 millones de parámetros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de dominio específico, no es un LLM de texto) |
| Tipos de cuantizacion | No disponible (checkpoint distribuido en float32) |
| Idiomas soportados | Inglés y japonés (etiquetas de la model card; el modelo opera sobre espectros y estructuras, no sobre texto libre) |
| Licencia | CC BY 4.0, con atribuciones de terceros en `THIRD_PARTY_NOTICES.md` |
| Formato de pesos | PyTorch checkpoint (`.pt`, `state_dict` en CPU, float32) |

## Arquitectura y entrenamiento

El modelo es una red de codificador dual con fusión multitarea. Por un lado codifica el espectro MS/MS; por otro, codifica la molécula a partir de 2224 características (Morgan, MACCS y descriptores fisicoquímicos) mediante un MLP residual. La cabeza principal puntúa pares espectro-molécula para la recuperación, mientras que una cabeza auxiliar predice una huella dactilar de 2048 bits tipo Morgan. En inferencia, la puntuación final es una fusión ponderada 0,70 / 0,30 entre el codificador dual y la cabeza de huella.

El entrenamiento se realizó desde cero (`zero_base_scratch = true`) sobre 811.943 espectros auditados de `japan-opendata/clean-open-msms-spectra-v1` (444.127 con CC-BY-4.0 y 367.816 con CC0-1.0). Se empleó un esquema de validación cruzada por folds con separación estricta: 649.554 espectros en los folds 1-4 para entrenamiento y 162.389 en el fold 0 reservado para validación, sin solapamiento de `InChIKey-14` ni de esqueletos de Murcko. La configuración fue de 12 épocas, `batch_size=1024`, precisión `bfloat16` con AMP sobre una NVIDIA L4, EMA con decaimiento 0,995 y un tiempo total de 1.022,99 segundos. Se verificó mediante auditoría AST estática y comprobaciones SPDX que no hubo referencias a activos de competición ni a conjuntos con licencias no permitidas.

## Capacidades

- Recuperación de estructura molecular a partir de espectros MS/MS: dado un espectro, ordena candidatos de un catálogo químico por probabilidad de correspondencia.
- Ordenación de isómeros con la misma fórmula molecular: ranking dentro de un conjunto de candidatos que comparten fórmula.
- Predicción de huella dactilar molecular de 2048 bits tipo Morgan como tarea auxiliar (cabeza multitarea).
- Puntuación por fusión de dos modos (codificador dual y cabeza de huella), configurable con pesos 0,70 / 0,30.
- Operación sobre características químicas (Morgan, MACCS, descriptores fisicoquímicos) y espectros de masas; no es un modelo de lenguaje ni procesa texto libre.
- No dispone de tool calling, razonamiento multi-paso, agentes ni capacidades multimodales en el sentido de LLM.
- Soporte de idiomas limitado a las etiquetas declaradas (inglés y japonés) en la documentación, no como capacidad de generación de texto.

## Casos de uso

- Identificación de metabolitos en metabolómica no dirigida: dado un espectro MS/MS experimental, el modelo ordena los candidatos de un catálogo químico abierto por probabilidad de coincidencia, integrable en pipelines de anotación de picos.
- Anotación de isómeros en estudios de fórmula molecular conocida: cuando la espectrometría de alta resolución determina la fórmula pero no la estructura, el modelo puntúa isómeros candidatos y reduce el espacio de búsqueda.
- Construcción de índices de búsqueda espectrales con licencia comercial: al estar entrenado solo con datos CC-BY-4.0 y CC0-1.0, puede desplegarse en productos comerciales sin arrastrar restricciones de NIST, METLIN o MoNA.
- Validación de candidatos en flujos de descubrimiento de fármacos: como filtro previo a la confirmación por estándares auténticos, ordenando candidatos por similitud espectral.
- Investigación reproducible en quimioinformática: el paquete incluye informes de auditoría (`audit_master_report.json`, `stage3_train_report.json`) y sumas SHA-256 que permiten reproducir y verificar el entrenamiento.
- Integración en herramientas de espectrometría de código abierto: el checkpoint en PyTorch float32 de 23,5 MB es ligero y puede cargarse en CPU o en GPU de gama baja para inferencia por lotes.
- Benchmarking de modelos spec2mol: sirve como línea base auditable y libre de contaminación para comparar enfoques de recuperación espectral.

## Benchmarks y rendimiento

Evaluación en el fold 0 reservado (162.389 espectros) con cero solapamiento de `InChIKey-14` y cero solapamiento de esqueletos de Murcko respecto a los folds de entrenamiento.

Grupo de candidatos de isómeros con la misma fórmula (2.000 consultas, tamaño medio del grupo 231,71, mediana 112, hasta 1.000 candidatos por consulta):

| Modo de puntuación | MRR@25 | Top-1 | Top-5 | Top-25 |
|---|---:|---:|---:|---:|
| Línea base aleatoria | 0,11652 | 0,04500 | 0,19400 | 0,41000 |
| Solo cabeza de huella | 0,19795 | 0,10050 | 0,29100 | 0,59900 |
| Solo codificador dual | 0,25841 | 0,15300 | 0,37750 | 0,63050 |
| Fusión dual + huella (0,70 / 0,30) | 0,27798 | 0,16750 | 0,40350 | 0,67350 |

Recuperación dentro del fold 0 (27.472 moléculas únicas de validación, mejor época 12 con EMA):

| Métrica | Valor |
|---|---:|
| `val_mrr25` | 0,09698 |
| `val_r1` | 0,04325 |
| `val_r5` | 0,14650 |
| `val_r25` | 0,34575 |
| `val_fp_cos` | 0,45496 |

No se han publicado resultados de benchmarks frente a modelos externos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 dado el tamaño del checkpoint (23,5 MB) y la arquitectura (Transformer de 4 capas con `d_model=256`); el consumo real dependerá del tamaño de lote y de los candidatos a puntuar.
- GPU recomendadas: cualquier GPU con soporte de PyTorch; el entrenamiento se realizó en una NVIDIA L4 con `bfloat16`. Para inferencia, GPU de gama media o incluso CPU son suficientes.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con al menos 1-2 GB de VRAM; también en CPU.
- Opciones de despliegue: carga directa del checkpoint con `torch.load(..., weights_only=True)` en PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles; el entrenamiento completo requirió 1.022,99 segundos en una L4 para 12 épocas y 649.554 espectros, lo que da una referencia aproximada de coste por muestra, pero no se reportan cifras de inferencia.

## Comparativa con modelos similares

No se dispone de datos comparativos frente a otros modelos spec2mol en la información proporcionada. Como referencia interna del propio modelo, la fusión dual + huella supera a cada rama por separado (MRR@25 de 0,27798 frente a 0,25841 del codificador dual solo y 0,19795 de la cabeza de huella sola) en el grupo de isómeros con la misma fórmula.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `clean-zerobase-msms-spec2mol-v1` | ~5-6 M (estimado) | No aplica | MRR@25 0,27798 (grupo isómeros) | CC BY 4.0 | Hugging Face |
| Alternativas spec2mol | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos, pero el entrenamiento se limita a espectros con licencias CC-BY-4.0 y CC0-1.0, lo que puede infrarrepresentar clases químicas presentes solo en conjuntos restringidos (NIST, METLIN, MoNA).
- Riesgo de alucinación: en recuperación, el modelo ordena candidatos existentes en el catálogo; no genera estructuras nuevas. Un ranking alto no garantiza identidad correcta, como refleja el Top-1 de 0,16750 en el grupo de isómeros.
- Limitaciones de contexto o idioma: no es un modelo de texto; las etiquetas de idioma (en, ja) se refieren a la documentación, no a capacidad multilingüe de generación.
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribución; es obligatorio conservar `THIRD_PARTY_NOTICES.md` al redistribuir o desplegar, y respetar las atribuciones de las fuentes de datos de nivel 1 y nivel 2.
- Caveats para producción: el checkpoint es un `state_dict` en float32 con metadatos; no se documenta una API de inferencia empaquetada, por lo que la integración requiere implementar el pipeline de codificación de espectros y moléculas. Los resultados de benchmarks provienen de un único fold reservado y de un subconjunto de 2.000 consultas en la evaluación de isómeros, por lo que la generalización a otros catálogos no está verificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/japan-opendata/clean-zerobase-msms-spec2mol-v1
- Dataset de espectros MS/MS (nivel 2): https://huggingface.co/datasets/japan-opendata/clean-open-msms-spectra-v1
- Dataset de catálogo químico (nivel 1): https://huggingface.co/datasets/japan-opendata/clean-open-chemical-catalog-v1
- Checkpoint: `clean_zerobase_spec2mol_fold0.pt` (23.558.435 bytes) en el repositorio del modelo
- Informe de entrenamiento: `stage3_train_report.json` en el repositorio del modelo
- Auditoría maestra: `audit_master_report.json` en el repositorio del modelo
- Atribuciones de terceros: `THIRD_PARTY_NOTICES.md` en el repositorio del modelo
- Sumas de verificación: `SHA256SUMS.txt` en el repositorio del modelo
