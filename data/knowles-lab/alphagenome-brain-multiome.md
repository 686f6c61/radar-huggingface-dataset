# Knowles-Lab/alphagenome-brain-multiome

## Resumen

AlphaGenome brain multiome es un conjunto de modelos de prediccion genomica derivados de AlphaGenome, el modelo de DeepMind para predecir funciones del genoma a partir de secuencia de ADN. Esta publicacion, mantenida por Knowles-Lab, contiene tres bundles de inferencia obtenidos al hacer fine-tuning del checkpoint JAX `FOLD_1` de AlphaGenome sobre cinco estudios de pseudobulk single-cell multiome, cubriendo diez fuentes nativas en humano, macaco, titi y raton. El objetivo es predecir accesibilidad de cromatina (ATAC) y expresion genica (RNA) a nivel de elemento genomico y grupo celular.

El modelo no es un LLM ni un modelo de lenguaje: es un modelo de secuencia genomica que opera sobre ventanas de 131.072 pb y produce matrices de prediccion elemento x grupo celular. Se distribuye unicamente con las cabezas de salida entrenadas y los adaptadores (LoRA, LoCon), no con los pesos del backbone, que deben obtenerse por separado. Esto lo hace relevante para investigadores en genomica computacional que ya dispongan de acceso a AlphaGenome y quieran evaluar adaptaciones especificas a datos multiome de cerebro.

La relevancia actual reside en que demuestra tres estrategias de fine-tuning (head-only, LoRA y LoRA+LoCon) sobre un backbone congelado, con resultados de correlacion medidos en regiones held-out, y publica de forma reproducible los splits, listas de exclusion y codigo asociado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | AlphaGenome (JAX), backbone congelado con cabezas de salida y adaptadores LoRA/LoCon |
| Parametros totales | no disponible (solo se distribuyen cabezas y adaptadores; el backbone no se incluye) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 131.072 pb (ventana de secuencia genomica) |
| Tipos de cuantizacion | no disponible (pesos en formato Orbax/JAX) |
| Idiomas soportados | no aplica (modelo de secuencia genomica, no linguistico) |
| Licencia | alphagenome-license (uso no comercial por organizaciones no comerciales) |
| Formato de pesos | Orbax (checkpoint JAX); configuracion en `config.json`, definiciones en `heads.json` |

## Arquitectura y entrenamiento

El backbone es el checkpoint pretrained AlphaGenome JAX `FOLD_1`, compartido entre todas las fuentes. Sobre el se anaden 20 cabezas inicializadas aleatoriamente (una ATAC y una RNA por fuente nativa; los estudios multiespecie tienen una cabeza por especie). El bundle `head_only` deja el backbone congelado; `lora` anade adaptadores de bajo rango (rank 16, alpha 16) en las proyecciones de atencion y de pares; `lora_locon` anade ademas adaptadores de convolucion de bajo rango (rank 4, alpha 1) en los bloques de downsampling 2 a 5.

El entrenamiento se realizo en dos fases: primero las cabezas sobre el backbone congelado durante 10 epocas (el mejor checkpoint de validacion fue la epoca 5, que constituye `head_only`); despues, ambos runs con adaptadores parten de esas cabezas con un optimizador AdamW nuevo a tasa de aprendizaje 3e-4, entrenando cabezas y adaptadores conjuntamente hasta la epoca 18. La seleccion de checkpoint se hizo por correlacion media de validacion sobre las 20 cabezas, y cada epoca otorga el mismo numero de actualizaciones a cada fuente. Ademas de la perdida de verosimilitud por track, algunas cabezas incorporan una perdida de correlacion con doble centrado. Los objetivos ATAC son cobertura de accesibilidad pseudobulk y los de RNA son CPM por gen, supervisados solo a nivel de gen. Las regiones held-out se definieron usando los folds de AlphaGenome no vistos en pretraining, con ventanas de macaco y titi asignadas por liftover a hg38 y excluyendo regiones artefacto de ATAC y regiones de alta senal de ENCODE.

## Capacidades

- Prediccion de accesibilidad de cromatina (ATAC) en pseudobulk por elemento genomico y grupo celular.
- Prediccion de expresion genica (RNA) en CPM por gen, a partir de anotaciones de exones incluidas en el bundle.
- Soporte multi-especie: humano, macaco, titi y raton, con cabezas especificas por especie en estudios multiespecie.
- Evaluacion de estructura relativa entre elementos y grupos celulares mediante correlacion de Pearson con doble centrado.
- Tres variantes de adaptacion (head-only, LoRA, LoRA+LoCon) para comparar estrategias de fine-tuning.
- No soporta tool calling, agentes, generacion de texto ni capacidades linguisticas: es un modelo de secuencia genomica.
- No dispone de modo thinking ni de capacidades de vision o audio.

## Casos de uso

- Prediccion de accesibilidad en regiones no medidas: dado un intervalo genomico de hasta 131.072 pb, el modelo estima la cobertura ATAC esperada por grupo celular, util para priorizar experimentos en regiones sin datos.
- Imputacion de expresion genica en tipos celulares de cerebro: usando la cabeza RNA correspondiente, se puede estimar CPM por gen en grupos celulares de los estudios de entrenamiento.
- Comparacion de estrategias de adaptacion en genomica: los tres bundles permiten evaluar el compromiso entre coste (head-only) y rendimiento (LoRA, LoCon) en un mismo backbone.
- Analisis multi-especie de elementos regulatorios: las cabezas por especie permiten comparar predicciones en macaco, titi y raton sobre regiones liftover a hg38.
- Validacion de variantes en regiones regulatorias: evaluando el cambio de prediccion entre secuencias de referencia y alternativas en ventanas de 131 kb.
- Reproduccion de benchmarks internos: el repositorio incluye `evaluation.md` con correlaciones por fuente, lo que permite replicar la evaluacion con los splits publicados.
- Filtrado de candidatos en estudios de asociacion: usar la prediccion de estructura relativa para descartar regiones con baja senal esperada antes de validacion experimental.

## Benchmarks y rendimiento

Resultados de correlacion de Pearson con doble centrado en test, promediados sobre las diez fuentes nativas (segun la model card):

| Bundle | Backbone | Epoca | R media test | R ATAC test | R RNA test |
|---|---|---:|---:|---:|---:|
| `head_only` | congelado | 5 | 0.454 | 0.628 | 0.280 |
| `lora` | LoRA | 18 | 0.505 | 0.660 | 0.350 |
| `lora_locon` | LoRA + LoCon | 15 | 0.500 | 0.668 | 0.332 |

La metrica mide recuperacion de estructura relativa, no escala absoluta. Los valores por fuente estan en `evaluation.md` de cada bundle. No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- GPU CUDA obligatoria; los bundles se probaron con JAX 0.9.2 en una NVIDIA L40S de 48 GB.
- El backbone AlphaGenome debe obtenerse por separado y no esta incluido en el repositorio (0,2 GB solo con cabezas y adaptadores).
- No cabe en GPU de consumo para el backbone completo; las cabezas y adaptadores son ligeros pero requieren el backbone cargado.
- Despliegue mediante `alphagenome-ft` en el tag `v0data-fold1-v1`, con versiones fijadas de `alphagenome` y `alphagenome_research` (commits concretos) y JAX CUDA 12.
- Instalacion recomendada con `uv` y Python 3.12 usando `build-constraints.txt`.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| AlphaGenome brain multiome (este) | Fine-tune de AlphaGenome sobre multiome | 131.072 pb | alphagenome-license (no comercial) | Pesos de cabezas/adaptadores en HF; backbone aparte |
| AlphaGenome `FOLD_1` (base) | Modelo genomico de DeepMind | no disponible en esta ficha | licencia AlphaGenome | Requiere acceso separado |
| Otros fine-tunes de AlphaGenome | Adaptaciones especificas | no disponible | segun derivado | no disponible |

No se dispone de datos de benchmarks de modelos alternativos en la informacion proporcionada para una comparacion cuantitativa.

## Limitaciones y advertencias

- Licencia restrictiva: uso no comercial por organizaciones no comerciales unicamente; los terminos se aplican tambien a cualquier modelo derivado.
- Los pesos del backbone no se incluyen; sin acceso a AlphaGenome el bundle es inutilizable.
- Dependencia estricta de versiones: `alphagenome_research` 0.3.0 o posterior elimina un modulo que usa el loader, y los pins son obligatorios.
- La metrica reportada mide estructura relativa, no escala absoluta; las predicciones no deben interpretarse como valores absolutos de cobertura o expresion.
- Rendimiento RNA limitado (R test entre 0,280 y 0,350) frente a ATAC (0,628 a 0,668).
- Solo cubre las diez fuentes nativas de los cinco estudios de entrenamiento; la generalizacion a otros tejidos, especies o protocolos no esta validada.
- Riesgo de sobreajuste a los splits y listas de exclusion publicados; la evaluacion en regiones fuera de esos conjuntos puede diferir.
- No es un modelo linguistico: no admite prompts en lenguaje natural, tool calling ni razonamiento multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/Knowles-Lab/alphagenome-brain-multiome
- Codigo, splits y listas de exclusion: https://github.com/davidaknowles/alphagenome_ft/releases/tag/v0data-fold1-v1
- DOI del release: https://doi.org/10.5281/zenodo.24764544
- Repositorio `alphagenome-ft`: https://github.com/davidaknowles/alphagenome_ft
- AlphaGenome (DeepMind): https://github.com/google-deepmind/alphagenome
- AlphaGenome research: https://github.com/google-deepmind/alphagenome_research
