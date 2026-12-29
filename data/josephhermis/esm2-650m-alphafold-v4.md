# Josephhermis/esm2-650m-alphafold-v4

## Resumen

`esm2-650m-alphafold-v4` es un adaptador ligero (una cabeza de regresión denominada "additive RSA head") publicado por el usuario Josephhermis sobre el modelo congelado `biohub/esm2_t33_650M_UR50D` (ESM-2 650M, de Meta). Su propósito no es la generación de texto, sino la predicción del efecto de variantes en proteínas (*variant-effect prediction*): combinar las representaciones internas de ESM-2 con la accesibilidad relativa al disolvente calculada sobre estructuras de AlphaFold (Shrake-Rupley RSA) y la confianza de plegado (`pLDDT`).

El modelo resuelve un problema concreto de biología computacional: escalar la puntuación de mutaciones cuando no hay alineamiento múltiple (MSA) fiable o cuando el organismo no es humano, donde herramientas como AlphaMissense no publican pesos entrenables. La model card reporta que añadir una cabeza aditiva de 10 parámetros (895 bytes) entrenada con 1.626 variantes humanas de ClinVar sobre ESM-2 650M congelado eleva la Spearman media en ProteinGym v1.3 (148 ensayos de mutantes simples) de +0.4104 a +0.4637.

Es relevante ahora como *baseline* reproducible: demuestra que un control de 10 parámetros y menos de un kilobyte puede superar a modelos con miles de millones de parámetros en varios ensayos de ProteinGym, lo que lo convierte en un punto de comparación obligado para arquitecturas sensibles a estructura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ESM-2 650M (transformer tipo encoder, 33 capas) congelado + cabeza aditiva de regresión RSA/ClinVar como adaptador |
| Parametros totales | No disponible de forma explícita; el modelo base esm2_t33_650M_UR50D tiene ~650M y la cabeza añade 10 parámetros entrenables |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (es un modelo de secuencias proteicas, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (dominio proteico: secuencias de aminoácidos en notación de una letra FASTA) |
| Licencia | MIT |
| Formato de pesos | No disponible (repo de 0,0 GB; el adaptador ocupa 895 bytes según la model card) |

## Arquitectura y entrenamiento

El modelo no entrena ESM-2 desde cero: parte del checkpoint `biohub/esm2_t33_650M_UR50D` congelado y le acopla una cabeza aditiva de regresión (región de 10 parámetros) supervisada con 1.626 variantes humanas de ClinVar repartidas en 18 genes. La característica clave es que incorpora información estructural derivada de AlphaFold: accesibilidad relativa al disolvente calculada mediante Shrake-Rupley y puntuaciones de confianza `pLDDT` del modelo de plegado, de modo que el predictor combina las representaciones de ESM-2 con el enterramiento estructural del residuo.

Según la model card, la cabeza se entrenó específicamente sobre ClinVar y **no es en sí misma un modelo *zero-shot***; sin embargo, se evalúa contra los 96 modelos oficiales zero-shot de ProteinGym porque requiere únicamente la secuencia más una estructura PDB (de AlphaFold DB o local), sin pipeline de MSA. Para ensayos con múltiples mutantes simultáneos, la model card describe una formulación de sitio independiente del tipo `Σ softplus(z_i)`.

## Capacidades

- Predicción de efecto de variantes (*variant-effect prediction*) en proteínas: devuelve una puntuación de patogenicidad o de impacto funcional para mutaciones puntuales.
- Puntuación de librerías de saturación completa (*deep mutational scanning*): la model card indica que `predict.py --scan` y `--csv` permiten ordenar miles de mutaciones en segundos.
- Uso sin MSA: solo requiere secuencia más estructura plegada, lo que cubre organismos no modelo con entrada en AlphaFold DB.
- Integración de señal estructural (RSA de Shrake-Rupley y `pLDDT`) con representaciones de ESM-2.
- Extensión a ensayos de múltiples mutantes mediante suma de sitios independientes.
- No soporta tool calling, agentes, visión, audio ni generación de texto.

## Casos de uso

- **Control mínimo para predictores de variantes sensibles a estructura:** cualquier trabajo que publique una PLM o arquitectura multimodal con conciencia estructural puede compararse contra este adaptador de 895 bytes y 10 parámetros como línea base reproducible.
- **Vigilancia de variantes y escape en virus:** la model card reporta las mayores mejoras en el cohorte viral (+0,1681 de media, 27 de 31 ensayos ganados), útil para puntuar mutaciones en gripe, SARS-CoV-2, VIH, dengue o zika sin MSA.
- **Proteínas con alineamiento escaso u huérfanas:** en ensayos *Low-MSA* (30 de 36 ganados) el adaptador rinde mejor que herramientas basadas en alineamiento, que degradan cuando `Neff/L` es bajo.
- **Filtrado rápido en portátil antes de un ensayo húmedo:** la model card cifra entre 5 y 20 segundos el ordenado de miles de sustituciones candidatas, suficiente para descartar mutaciones que colapsan el núcleo antes de sintetizar ADN.
- **Organismos no modelo (cultivos, ganado, bacterias, hongos, biología marina):** funciona con cualquier proteína con entrada en AlphaFold DB o PDB local, bajo licencia MIT, al contrario de las tablas precalculadas de AlphaMissense limitadas al proteoma humano.
- **Priorización de librerías de mutagénesis:** ordenar variantes por efecto predicho para diseñar una librería de menor tamaño sin perder los candidatos de interés.

## Benchmarks y rendimiento

Datos reportados en la model card (ProteinGym v1.3, Spearman medio):

| Evaluacion | ESM-2 650M congelado | Adaptador v5 | Δρ medio | Ensayos ganados |
|---|---|---|---|---|
| Mutantes simples, 148 ensayos (625.683 mutaciones) | +0,4104 | +0,4637 | +0,0533 (IC 95% +0,0366 a +0,0721) | 102/148 (68,9%) |
| Mutantes simples excluyendo genes de ClinVar (140 ensayos) | no disponible | +0,4599 | no disponible | no disponible |
| Todos los 217 ensayos, media sin ponderar (2.465.767 mutaciones) | no disponible | +0,4970 | +0,0580 | 156/217 |
| Todos los 217, media ponderada por las 5 categorías oficiales | no disponible | +0,4830 | no disponible | no disponible |

Posición frente a los 96 modelos zero-shot oficiales con cobertura completa: puesto 8 de 97 en mutantes simples (subida de 35 posiciones), puesto 9 de 97 en el total y puesto 8 de 97 en la media ponderada. Otros datos de la model card: mediana de Δρ +0,0205, media recortada al 10% +0,0361, p = 4,8 × 10⁻⁶, 30 ganancias superiores a +0,10 y ninguna pérdida inferior a -0,10.

Comparativa frente a otros modelos citada en la model card (mutantes simples):

| Modelo | Spearman medio |
|---|---|
| AIDO 16B, VenusREM, S3F/S2F-MSA, ProSST K=2048, ESCOTT, PoET | por encima del adaptador |
| Adaptador esm2-650m-alphafold-v4 (v5) | +0,4637 |
| VespaG | +0,4581 |
| ProSST K=4096 | +0,4541 |
| S3F | +0,4530 |
| GEMME | +0,4475 |
| RSALOR | +0,4449 |
| EVE | +0,4365 |
| SaProt 650M | +0,4338 |
| ESM3 1,4B | +0,4305 |
| ESM-2 650M congelado (base) | +0,4104 |
| ESM-2 15B | +0,4038 |

Resultados por cohorte: virus +0,1681 (27/31 ganados, mediana Δρ +0,1204); Low-MSA +0,1153 (30/36); expresión +0,0681 (15/18); estabilidad +0,0533 (54/66); High-MSA profundo +0,0302 (mediana +0,0180).

Para patogenicidad humana, la model card reporta un AUROC de 0,896 frente a 0,947 de AlphaMissense y recomienda REVEL o AlphaMissense en ese caso.

## Requisitos de hardware

- VRAM estimada para el modelo base ESM-2 650M: no disponible en la información proporcionada; por tamaño de checkpoint, cabe en GPUs de consumo.
- GPU recomendadas: no disponible de forma explícita; la model card menciona ejecución en portátil, sin detallar tarjeta ni memoria.
- Capacidad en GPU de consumo: la model card indica ejecución en portátil (5-20 segundos para ordenar miles de variantes), sin modelo de GPU especificado.
- Opciones de despliegue: no se indican servidores de inferencia del tipo vLLM, Ollama o TGI; la model card referencia scripts propios (`predict.py` con `--scan` y `--csv`).
- Latencia y throughput: 5-20 segundos por barrido de miles de mutaciones en portátil, según la model card, sin especificar el hardware exacto.
- Dependencia adicional: requiere una estructura PDB de AlphaFold DB o local para calcular RSA y `pLDDT`.

## Comparativa con modelos similares

| Modelo | Enfoque | Requiere MSA | Mutantes simples (148) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Adaptador esm2-650m-alphafold-v4 | ESM-2 650M congelado + cabeza RSA/ClinVar (10 parámetros) | No | +0,4637 | MIT | Hugging Face |
| AlphaMissense | Predictor entrenado con estructura y alineamientos | No en inferencia | no disponible en la información (0,947 AUROC en patogenicidad humana) | Uso gratuito limitado al proteoma humano precalculado | Tablas precalculadas de DeepMind |
| VespaG | Estructura + PLM | No | +0,4581 | no disponible | disponible públicamente |
| ESM-2 650M congelado | PLM de secuencia | No | +0,4104 | MIT (checkpoint de Meta) | Hugging Face |
| ESM-2 15B | PLM de secuencia | No | +0,4038 | MIT (checkpoint de Meta) | Hugging Face |
| S3F / S2F-MSA | PLM con estructura y MSA | Sí | +0,4530 | no disponible | disponible públicamente |

## Limitaciones y advertencias

- La cabeza no es un modelo zero-shot: se entrenó con 1.626 variantes de ClinVar en 18 genes, por lo que puede estar parcialmente sesgada hacia esos genes (la model card reporta resultados casi idénticos excluyéndolos: +0,4599 en 140 ensayos).
- No debe usarse para interpretación clínica de variantes humanas: la propia model card advierte que es un prototipo de investigación y educación, no un dispositivo médico, y recomienda AlphaMissense o REVEL en ese uso (0,896 frente a 0,947 de AUROC).
- Solo modela estructuras monoméricas: no ve interfaces de unión entre cadenas ni cofactores covalentes (por ejemplo, el cromóforo de la GFP).
- Requiere una estructura plegada disponible; sin PDB de AlphaFold DB ni estructura local, el cálculo de RSA y `pLDDT` no es posible.
- Precisión inferior a modelos pesados o respaldados por MSA (AIDO 16B, VenusREM, S3F-MSA, ProSST K=2048) cuando hay cómputo y alineamientos disponibles.
- Rendimiento menor en alineamientos profundos High-MSA (+0,0302 de media).
- Licencia MIT heredada del checkpoint base; el autor no impone restricciones adicionales, pero el uso clínico queda excluido por la advertencia anterior.
- Repositorio de 0,0 GB y metadatos incompletos: no se especifican pipeline, idiomas ni formatos de pesos, y el checkpoint base aparece citado como `biohub/esm2_t33_650M_UR50D` frente a `facebook/esm2_t33_650M_UR50D` en los metadatos de Hugging Face.
- La model card titula el modelo "v5" mientras que el ID del repositorio es `esm2-650m-alphafold-v4`: posible inconsistencia de versionado a verificar antes de citarlo.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/Josephhermis/esm2-650m-alphafold-v4)
- [Modelo base ESM-2 650M (biohub)](https://huggingface.co/biohub/esm2_t33_650M_UR50D)
- [Modelo base ESM-2 650M (facebook)](https://huggingface.co/facebook/esm2_t33_650M_UR50D)
- [Modelo hermano v6-Human](https://huggingface.co/Josephhermis/esm-alphafold-mtr3d-v6-human)
- [Demo interactiva](https://hermisjoseph.github.io/model.html)
- [Registro de investigación](https://hermisjoseph.github.io/research.html)
