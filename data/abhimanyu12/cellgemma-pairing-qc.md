# abhimanyu12/cellgemma-pairing-qc

## Resumen

CellGemma pairing QC es un adaptador LoRA para el modelo base google/cellgemma-e4b, desarrollado por el usuario abhimanyu12 (equipo liderado por @Abm32) en el marco de la competición White Circle Halo. Su función es detectar registros de ARN y proteínas de superficie mal emparejados en un mismo experimento CITE-seq (single-cell multiómica), es decir, identificar células a las que se les ha asignado un panel de anticuerpos que no les corresponde. Para ello, dado el perfil de 128 características de ARN filtradas de una célula, el adaptador predice los cuartiles de 17 anticuerpos expresados en escala CLR (centered log-ratio) por célula, y un revisor puntúa cada emparejamiento existente según la verosimilitud de sus cuartiles observados.

El modelo no es un transformer entrenado desde cero, sino un adaptador PEFT de rango 32 y alpha 64 sobre las proyecciones de atención y MLP del base, entrenado con Halo 1.3.0 SFT durante 1.600 pasos sobre una única GPU B200. La revisión v2 (diciembre de 2026) sustituye la normalización log1p por CLR filtrada por célula, lo que elimina estadísticas de lote objetivo y aporta equivariancia total a permutaciones de filas, mejorando la transferencia entre donantes.

Es relevante porque aborda un problema real de control de calidad en datos de célula única: los errores de emparejamiento entre modalidades contaminan análisis posteriores y son difíciles de detectar manualmente. El adaptador permite revisar solo el 1 % de filas más sospechosas y recuperar una fracción sustancial de los emparejamientos erróneos plantados en los conjuntos de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (google/cellgemma-e4b) |
| Parametros totales | no disponible (adaptador LoRA, r=32, alpha=64; repo de 0,4 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento con max length 2.048) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre google/cellgemma-e4b, un modelo base orientado a datos de célula única. Los módulos LoRA se insertan en q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj, con r=32 y alpha=64. El entrenamiento se realizó con Halo 1.3.0 SFT en una GPU Modal B200, durante 1.600 pasos, con batch de 8 × 2, learning rate 2e-4 con scheduler coseno, 20 pasos de warmup y longitud máxima de 2.048 tokens.

La innovación principal de la revisión v2 es el cambio de representación: en lugar de log1p sobre las 128 características de ARN, se usa una vista filtrada (eliminando genes housekeeping RPL/RPS/MT- y priorizando marcadores inmunitarios canónicos) y normalización CLR por célula para las 17 proteínas de superficie. Esto elimina la dependencia de estadísticas del lote objetivo y garantiza equivariancia total ante permutaciones de filas, lo que mejora la transferencia entre donantes y entre librerías. El adaptador se entrena para predecir los cuartiles CLR de cada anticuerpo; la puntuación de emparejamiento se basa en la log-verosimilitud negativa de los cuartiles observados. Existe además un adaptador complementario panel-agnóstico (Universal AO-ARM + PMI amortizado) en el subdirectorio aoarm/.

## Capacidades

- Predicción de cuartiles CLR de 17 anticuerpos de superficie a partir de 128 características de ARN filtradas por célula.
- Detección de emparejamientos erróneos entre modalidades ARN-proteína en datos CITE-seq.
- Puntuación de sospecha por fila mediante log-verosimilitud negativa, para priorizar la revisión manual del 1 % superior.
- Transferencia entre donantes, librerías y laboratorios sin estadísticas del lote objetivo (zero target stats).
- Equivariancia a permutaciones de filas gracias a la normalización CLR por célula.
- Tarea nativa de perturbación génica con baja deriva respecto al modelo base (KL de 0,0102 nats en Tahoe y 0,0186 en K562).
- Adaptador complementario panel-agnóstico (aoarm/) para paneles de anticuerpos variables.
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo.

## Casos de uso

- Control de calidad en pipelines de CITE-seq: el adaptador puntúa cada emparejamiento célula-anticuerpo y permite revisar solo el 1 % de filas más sospechosas, reduciendo el esfuerzo manual de validación en experimentos de decenas de miles de células.
- Auditoría de datos públicos antes de reanálisis: en conjuntos como GSE161918 (33.242 células, 11 donantes nuevos) el adaptador detecta emparejamientos erróneos sin necesidad de etiquetas ni estadísticas del lote objetivo, lo que facilita la reutilización de datos depositados.
- Transferencia entre plataformas: al ser invariante a la librería, se puede aplicar un adaptador entrenado en 10x PBMC 5′ a datos Next GEM 5′ u otras plataformas con un rendimiento razonable (371 detecciones crudas de 1.062 plantadas en Next GEM).
- Integración en pipelines de preprocesado: el adaptador se carga con peft y transformers sobre el modelo base y puede insertarse como paso de filtrado antes del análisis diferencial o de la integración multiómica.
- Validación de paneles de anticuerpos personalizados: la variante aoarm/ permite trabajar con paneles de distinto número de anticuerpos, útil en laboratorios que diseñan sus propios cócteles.
- Detección de lotes problemáticos: la baja deriva en tareas de perturbación (KL de 0,0102 nats) permite usar el adaptador como sonda de calidad sin alterar sustancialmente el comportamiento del modelo base en otras tareas.
- Reproducción y auditoría metodológica: el repositorio incluye comandos de evaluación y entrenamiento reproducibles en contenedores públicos, lo que facilita replicar los resultados en otros conjuntos.

## Benchmarks y rendimiento

Resultados sobre células fuente reservadas (donante 10x PBMC 5′, 1.652 células, 9 ensayos, 144 emparejamientos plantados, presupuesto de revisión del 1 %):

| Metodo | Val detectados (de 480) | Test detectados (de 144) | Test AP medio | Alertas limpias (de 1.652) |
|---|---:|---:|---:|---:|
| CellGemma base (mismo prompt y puntuación) | 3 (0,0127) | 3 | 0,0141 | 30 |
| v1 log1p top | 198 (0,4172) | 62 | 0,4307 | 23 |
| Ridge, ARN completo → residuo CLR proteína | 223 (0,4689) | 67 | 0,4527 | 19 |
| Logístico cuartil NLL sobre vista ARN emparejada | 211 (0,4435) | 69 | 0,4776 | 17 |
| Este adaptador (impute1600-s44-clr-filtered) | 214 (0,4608) | 68 | 0,4832 | 19 |
| Este adaptador + Ridge CLR ARN completo (ponderado val) | 232 (0,5141) | 71 | 0,4999 | 17 |
| Adaptador complementario aoarm/ | 222 (0,4661) | 67 | 0,4699 | 16 |

Transferencia entre librerías y laboratorios (adaptador congelado, entrenado solo con células fuente):

| Cohorte reservada | v1 log1p | Este adaptador (clr-filtered) | aoarm/ | Híbrido CellGemma puro |
|---|---:|---:|---:|---:|
| Next GEM 5′ (11.715 células, 1.062 plantadas) | 222 crudo / 293 ratio (0,2579) | 371 crudo / 379 ratio (0,3537); +ridge: 472, 0,4469 | 375 crudo / 374 PMI / 376 ratio (0,3558) | 407 (0,3794) |
| GSE161918 (11 donantes nuevos, 33.242 células, 15ch, sin estadísticas objetivo) | 122 (0,0229) | 593 crudo / 663 ratio (0,1712); media 3 semillas 653,3 | 674 crudo / 688 2-orden / 710 ratio (0,1955) | 715 (0,1844) |
| GSE161918 (15ch, cuantiles por carril invariantes a permutación, 0 etiquetas) | 577 crudo / 688 ratio (0,1920) | 609 crudo / 712 ratio (0,2078); s43: 731 / 0,2164 | 711 crudo / 732 PMI / 754 ratio (0,2235) | 773 (0,2335) |
| GSE161918 (17ch sensibilidad, cuantiles por carril) | 565 crudo / 720 ratio (0,2029) | 665 crudo / 765 ratio (0,2274); s43: 778 | — | 823 (0,2510) |

Tarea nativa de perturbación: KL de 0,0102 nats en Tahoe (86,1 % de acuerdo greedy con el base) y 0,0186 nats en K562 (89,7 % de acuerdo greedy). Reproducibilidad con 3 semillas (s42/s43/s44): validación 217/204/214 (media 211,7, AP 0,4631), test 69/65/68 (media 67,3, AP 0,4752), +Ridge 69/72/71 (media 70,7, AP 0,4988).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El adaptador LoRA ocupa 0,4 GB, pero requiere cargar el modelo base google/cellgemma-e4b completo.
- GPU recomendadas: el entrenamiento se realizó en una B200; para inferencia se recomienda una GPU con memoria suficiente para el modelo base (no especificada).
- ¿Cabe en GPU de consumo? No disponible; depende del tamaño del modelo base, que no se detalla.
- Opciones de despliegue: carga mediante peft y transformers (PeftModel sobre AutoModelForCausalLM); evaluación en contenedores públicos public.ecr.aws/whitecircle/halo:blackwell-1.3.0 o hopper-1.3.0; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este adaptador (cellgemma-pairing-qc) | LoRA sobre cellgemma-e4b | Predicción de cuartiles CLR de anticuerpos para QC de emparejamiento | apache-2.0 | Hugging Face |
| aoarm/ (mismo repo, subcarpeta) | LoRA complementario | Panel-agnóstico, Universal Any-Order + PMI amortizado | apache-2.0 | Hugging Face (subfolder) |
| Ridge ARN completo → CLR proteína | Modelo lineal | Baseline estadístico sin aprendizaje profundo | no disponible | No publicado como modelo |
| CellGemma base con mismo prompt | Modelo base | Sin adaptación al QC de emparejamiento | no disponible | Hugging Face (google/cellgemma-e4b) |

No se dispone de comparación con otros adaptadores de QC de CITE-seq de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El adaptador está entrenado sobre un panel concreto de 17 anticuerpos y 128 características de ARN filtradas; su aplicación a paneles con distinto número de anticuerpos requiere la variante aoarm/ o un reentrenamiento.
- El rendimiento en transferencia entre donantes es modesto en términos absolutos: en GSE161918 detecta 593 de 3.006 emparejamientos plantados (ratio 0,1712), por lo que no sustituye la revisión completa.
- La puntuación se basa en la verosimilitud de cuartiles observados; emparejamientos con perfiles de proteína atípicos pero correctos pueden generar falsas alertas (19 alertas limpias de 1.652 en células fuente).
- No se documentan sesgos demográficos ni de población celular; el entrenamiento se limita a los conjuntos citados (10x PBMC 5′, Next GEM 5′, GSE161918).
- Riesgo de alucinación: al ser un adaptador sobre un modelo generativo, las predicciones de cuartiles son estimaciones probabilísticas, no mediciones directas.
- Licencia apache-2.0 permite uso comercial, pero el modelo base google/cellgemma-e4b puede tener sus propias condiciones que deben verificarse.
- No se documentan idiomas soportados ni capacidades de contexto largo más allá de la longitud de entrenamiento de 2.048 tokens.
- La información disponible no incluye datos sobre cuantización ni despliegue en producción a gran escala.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/abhimanyu12/cellgemma-pairing-qc
- Modelo base: https://huggingface.co/google/cellgemma-e4b
- Dataset de entrenamiento: https://huggingface.co/datasets/abhimanyu12/cellgemma-pairing-qc-data
- Repositorio Halo: https://github.com/whitecircle/halo
- Contenedor de evaluación: public.ecr.aws/whitecircle/halo:blackwell-1.3.0 y public.ecr.aws/whitecircle/halo:hopper-1.3.0
- Conjunto de datos GSE161918: no disponible como enlace directo en la información proporcionada.
