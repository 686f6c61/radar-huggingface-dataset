# chujunlyu/ResiLens

## Resumen

ResiLens es un framework de aprendizaje profundo orientado a la predicción de relevancia funcional a nivel de residuo en proteínas, desarrollado por el autor chujunlyu (afiliación institucional no disponible en la información proporcionada). El modelo parte únicamente de la secuencia de aminoácidos y genera, para cada residuo, una puntuación de relevancia funcional que señala posibles determinantes funcionales dentro de la proteína.

A diferencia de aproximaciones centradas en un único tipo de sitio funcional, ResiLens integra información biológica complementaria procedente de interfaces moleculares, sitios de modificación postraduccional (PTM) y regiones de desorden proteico, con el objetivo de capturar relevancia funcional general en contextos biológicos diversos. No requiere estructuras experimentales, alineamientos múltiples (MSA) ni información evolutiva explícita durante la inferencia.

El repositorio distribuye dos variantes recomendadas: ProtT5-all, construida sobre Rostlab/prot_t5_xl_uniref50 con el checkpoint CQSB/ProtT5-LoRA-SD, y ESM2-all, construida sobre biohub/esm2_t33_650M_UR50D con el checkpoint CQSB/esm2_650M-LoRA-SD. El pipeline declarado en Hugging Face es token-classification, con tamaño de repositorio de 7,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de predicción a nivel de residuo sobre representaciones contextuales de modelos de lenguaje de proteínas (ProtT5 o ESM-2 como backbone) |
| Parametros totales | No disponible de forma explícita; el backbone ESM2-all se basa en un modelo de 650M de parámetros y ProtT5-all en prot_t5_xl_uniref50 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; la model card indica soporte de secuencias largas mediante inferencia con ventana deslizante solapada |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (entrada de secuencias de aminoácidos); el campo de idiomas no está disponible en el repositorio |
| Licencia | No disponible; la model card remite a la licencia aplicable de ResiLens y a las condiciones de los modelos de lenguaje de proteínas subyacentes |
| Formato de pesos | Pesos PyTorch con archivos de configuración asociados (librería pytorch) |

## Arquitectura y entrenamiento

ResiLens se apoya en representaciones contextuales extraídas de modelos de lenguaje de proteínas preentrenados. El repositorio ofrece dos backbones: ProtT5 (Rostlab/prot_t5_xl_uniref50) y ESM-2 (biohub/esm2_t33_650M_UR50D), cada uno combinado con un checkpoint LoRA-SD (CQSB/ProtT5-LoRA-SD y CQSB/esm2_650M-LoRA-SD respectivamente). Sobre esas representaciones, ResiLens produce una puntuación de relevancia funcional por residuo, además de puntuaciones derivadas de atención que aportan interpretabilidad.

La información disponible no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. La model card sí indica que el entrenamiento integra fuentes complementarias de información biológica: interfaces moleculares, sitios de PTM y desorden proteico. La inferencia opera sobre secuencias individuales, dominios proteicos o secuencias largas mediante ventanas deslizantes solapadas cuyas predicciones se agregan. No se requiere MSA ni información evolutiva explícita en el momento de la inferencia.

## Capacidades

- Predicción a nivel de residuo: genera una puntuación de relevancia funcional para cada aminoácido de la secuencia.
- Perfilado funcional de propósito general: no se limita a una categoría predefinida de sitio funcional.
- Predicción basada solo en secuencia: requiere únicamente la secuencia de aminoácidos, sin estructura experimental ni MSA.
- Representaciones contextuales: explota embeddings contextuales de modelos de lenguaje de proteínas (ProtT5 y ESM-2).
- Interpretabilidad: proporciona puntuaciones derivadas de atención junto a las probabilidades de relevancia funcional predichas.
- Análisis de familias proteicas: permite comparar perfiles funcionales a nivel de residuo entre proteínas homólogas.
- Procesamiento flexible de secuencias: admite proteínas individuales, dominios y secuencias largas mediante ventana deslizante.
- Formatos de entrada: números de acceso UniProt, secuencias de aminoácidos en bruto y secuencias en formato FASTA.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Anotación funcional de proteínas sin estructura: dado que solo necesita la secuencia, ResiLens puede aplicarse a proteínas cuyo plegamiento experimental no está resuelto, priorizando residuos candidatos a ser funcionalmente relevantes para guiar experimentos de mutagénesis.
- Priorización de variantes en estudios genéticos: las puntuaciones por residuo permiten clasificar variantes missense según su proximidad a residuos de alta relevancia funcional predicha, ayudando a filtrar candidatos antes de validación experimental.
- Análisis comparativo de familias proteicas: comparar los perfiles de relevancia residuo a residuo entre homólogos permite identificar posiciones conservadas funcionalmente y divergencias específicas de subfamilias.
- Investigación de sitios de modificación postraduccional: al integrar información de PTM durante el entrenamiento, el modelo puede señalar residuos candidatos a modificación para estudios de señalización o regulación.
- Estudio de regiones desordenadas: la incorporación de información de desorden proteico permite analizar cómo se distribuye la relevancia funcional en regiones intrínsecamente desordenadas.
- Integración en pipelines bioinformáticos: el flujo de inferencia acepta accesos UniProt y FASTA, por lo que puede encadenarse a procesos automáticos de anotación a escala de proteoma mediante ventana deslizante para secuencias largas.
- Exploración de determinantes funcionales en dianas terapéuticas: los perfiles por residuo pueden orientar la selección de epítopos o sitios de unión en el diseño de fármacos y anticuerpos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente indica que, según su evaluación, ProtT5-all y ESM2-all ofrecen un rendimiento predictivo y una eficiencia computacional favorables entre las variantes evaluadas de ResiLens, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia orientativa, el backbone ESM2-all se basa en un modelo de 650M de parámetros y el repositorio completo ocupa 7,6 GB, lo que sugiere requisitos de memoria en el orden de varios GB en precisión completa o media para cada variante.
- GPU recomendadas: no disponibles en la información proporcionada; por el tamaño de los backbones (650M en ESM-2 y prot_t5_xl_uniref50 en ProtT5), caben previsiblemente en GPUs consumer de gama alta, aunque el autor no lo confirma.
- Cabe en GPU consumer: no confirmado en la documentación; depende de la variante y de la precisión empleada.
- Opciones de despliegue: la model card indica que los checkpoints están pensados para usarse con la arquitectura e implementación de inferencia de ResiLens (código en GitLab). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Backbone | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ResiLens ProtT5-all | prot_t5_xl_uniref50 | No disponible | No disponible (ventana deslizante) | Relevancia funcional por residuo | No disponible | Hugging Face (chujunlyu/ResiLens) |
| ResiLens ESM2-all | esm2_t33_650M_UR50D | 650M (backbone) | No disponible (ventana deslizante) | Relevancia funcional por residuo | No disponible | Hugging Face (chujunlyu/ResiLens) |
| ProtT5 (Rostlab) | ProtT5-XL | No disponible en esta ficha | No disponible | Representaciones de proteínas | No disponible en esta ficha | Hugging Face |
| ESM-2 (biohub) | ESM-2 650M | 650M | No disponible en esta ficha | Representaciones de proteínas | No disponible en esta ficha | Hugging Face |

No se dispone de datos comparativos de rendimiento entre ResiLens y alternativas de predicción de sitios funcionales en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse con bases de datos biológicas, podrían heredarse sesgos de anotación de esas fuentes.
- Riesgo de alucinación: las puntuaciones son predicciones probabilísticas de relevancia funcional, no anotaciones experimentales; deben validarse experimentalmente.
- Limitaciones de contexto o idioma: el modelo procesa secuencias de aminoácidos, no texto natural; para secuencias largas se requiere ventana deslizante, con posible pérdida de contexto en los bordes.
- Restricciones de licencia: la licencia de ResiLens no está disponible y el uso y redistribución de los pesos quedan sujetos a la licencia aplicable de ResiLens y a las condiciones de los modelos de lenguaje de proteínas subyacentes (ProtT5 y ESM-2), que deben verificarse antes de uso comercial.
- Caveats para producción: los checkpoints están diseñados para usarse con la arquitectura e implementación de inferencia específicas de ResiLens; no se garantiza compatibilidad con pipelines genéricos de token-classification. La cita bibliográfica aún figura como pendiente ("cite XXX") en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chujunlyu/ResiLens
- Código fuente (GitLab): https://gitlab.lcqb.upmc.fr/clyu/ResiLens
- Backbone ProtT5: https://huggingface.co/Rostlab/prot_t5_xl_uniref50
- Backbone ESM-2: https://huggingface.co/biohub/esm2_t33_650M_UR50D
- Checkpoint LoRA ProtT5: https://huggingface.co/CQSB/ProtT5-LoRA-SD
- Checkpoint LoRA ESM-2: https://huggingface.co/CQSB/esm2_650M-LoRA-SD
