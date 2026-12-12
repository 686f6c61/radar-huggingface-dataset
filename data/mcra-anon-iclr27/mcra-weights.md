# mcra-anon-iclr27/mcra-weights

## Resumen

MCRA es un conjunto de pesos de adaptación (adapter) publicado por el usuario anónimo `mcra-anon-iclr27` sobre el modelo de lenguaje de proteinas ESM2 de Meta (concretamente `facebook/esm2_t33_650M_UR50D`, 650M parámetros). El modelo se distribuye para la tarea de extracción de características (`feature-extraction`) en el dominio de proteinas y se acompaña de un script `load_adapter.py` que permite cargar los pesos sobre una instancia existente de ESM2.

La propuesta del autor es un esquema de adaptación congelada del backbone ESM2 ("Frozen ESM2") que se evalúa en dos variantes de tamaño: MCRA-Small (18.21M parámetros) y MCRA (125.3M parámetros). Sobre un conjunto de 13 tareas de proteinas (DeepSol, Fold Cls, Contact, Human-PPI, Anti. Res., Sor. Sig., Thermo., M. I. Bin., DL Bin, DL2 Multi, Clo. CLF, DeepSoluE y Mat. Pro.) reporta métricas medias con desviación estándar sobre múltiples semillas, y las compara con alternativas como VenusPLM, ESM-C, ProtGPT2, PGLM, DPLM, ProtST y ESM3.

El interés del modelo es acotado pero concreto: no es un modelo generativo ni un LLM, sino un extractor de representaciones de proteinas que busca mejorar el rendimiento de ESM2 en tareas downstream sin reentrenar el backbone completo. La información pública disponible es muy escasa (0 descargas, 0 likes, sin licencia declarada, sin model card extendida más allá de las tablas de resultados), por lo que esta ficha se limita a lo que el autor publica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptación sobre ESM2 (transformer encoder de proteinas, `esm2_t33_650M_UR50D`, 33 capas); esquema de backbone congelado + pesos adaptadores |
| Parámetros totales | No disponible para el modelo completo; variantes reportadas: MCRA-Small 18.21M y MCRA 125.3M (parámetros del adaptador) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de ESM2 t33 650M, típicamente 1024 tokens de aminoácidos; no confirmado por el autor) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No aplica (modelo de proteinas, no de lenguaje natural) |
| Licencia | No disponible |
| Formato de pesos | safetensors (`adapter.safetensors`) |

## Arquitectura y entrenamiento

El modelo se apoya en ESM2 (`esm2_t33_650M_UR50D`), un transformer encoder de 33 capas y 650M parámetros entrenado por Meta sobre secuencias de aminoácidos. MCRA añade pesos adaptadores que se cargan sobre el backbone congelado mediante `load_adapter.load_mcra_weights`. El autor describe el enfoque como "Frozen ESM2", es decir, el backbone no se actualiza y solo se entrenan los módulos adaptadores, lo que explica el reducido número de parámetros de las variantes (18.21M y 125.3M).

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF/DPO (no aplicables en este dominio). Tampoco se detalla la innovación arquitectónica concreta del adaptador más allá del esquema de congelación. La evaluación se realiza con múltiples semillas y se reporta media ± desviación estándar de la muestra, lo que sugiere un protocolo de evaluación reproducible, aunque el autor no publica los detalles del mismo en la model card.

## Capacidades

- Extracción de representaciones (embeddings) de secuencias de proteinas para tareas downstream.
- Predicción de solubilidad (DeepSol, DeepSoluE).
- Clasificación de pliegues proteicos (Fold Cls).
- Predicción de contactos en la estructura 3D (Contact, Top-L/5).
- Predicción de interacciones proteina-proteina humanas (Human-PPI).
- Predicción de resistencia a antibióticos (Anti. Res.).
- Predicción de señales de sorting (Sor. Sig.).
- Predicción de estabilidad térmica (Thermo.).
- Predicción de interacciones metal-ion (M. I. Bin.).
- Predicción de enlaces disulfuro (DL Bin, DL2 Multi).
- Clasificación de localización celular (Clo. CLF).
- Predicción de propiedades de materiales proteicos (Mat. Pro.).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un extractor de features de un solo dominio.

## Casos de uso

- Filtrado de librerías de proteinas en descubrimiento temprano: usar los embeddings de MCRA para puntuar solubilidad (DeepSol AUROC 0.8444 en MCRA-Small) y descartar candidatos insolubles antes de expresarlos en laboratorio.
- Anotación funcional de proteinas no caracterizadas: clasificación de pliegues (Fold Cls, 0.8065 de accuracy en MCRA) para asignar familias estructurales a secuencias de metagenómica.
- Predicción de interacciones proteina-proteina en dianas terapéuticas: Human-PPI con AUROC 0.9108 (MCRA-Small) para priorizar pares candidatos en estudios de interactómica.
- Ingeniería de estabilidad térmica: usar la cabeza de Thermo. (AUROC 0.9703 en MCRA) para cribar variantes de enzimas antes de ensayos de estabilidad experimental.
- Predicción de resistencia a antibióticos: clasificador Anti. Res. (accuracy 0.6811 en MCRA) como señal preliminar en pipelines de vigilancia genómica, siempre con validación experimental.
- Diseño de materiales proteicos: Mat. Pro. (accuracy 0.8312 en MCRA-Small) para filtrar secuencias candidatas en ingeniería de biomateriales.
- Anotación de contactos para modelado estructural: Contact Top-L/5 de 0.8500 (MCRA-Small) como señal auxiliar en pipelines de predicción de estructura cuando no se dispone de AlphaFold u homólogos.

## Benchmarks y rendimiento

Resultados reportados por el autor (media ± desviación estándar de la muestra). Se comparan las dos variantes MCRA con los baselines publicados en la model card.

| Tarea (métrica) | MCRA-Small (18.21M) | MCRA (125.3M) | VenusPLM | ESM-C | ProtGPT2 | PGLM | DPLM | ProtST | ESM3 |
|---|---|---|---|---|---|---|---|---|---|
| DeepSol (AUROC) | **0.8444 ± 0.0017** | 0.8290 ± 0.0187 | 0.6782 ± 0.1366 | 0.7458 ± 0.1614 | 0.7083 ± 0.1300 | 0.6858 ± 0.1314 | 0.6492 ± 0.1552 | 0.6528 ± 0.1447 | -- |
| Fold Cls (Acc.) | 0.8045 ± 0.0025 | **0.8065 ± 0.0057** | 0.7209 ± 0.0292 | 0.6751 ± 0.0482 | 0.6286 ± 0.0162 | 0.7381 ± 0.0282 | 0.7748 ± 0.0170 | 0.5826 ± 0.1240 | 0.6325 ± 0.0803 |
| Contact (Top-L/5) | **0.8500 ± 0.0008** | 0.8466 ± 0.0044 | 0.6731 ± 0.0724 | 0.7944 ± 0.0642 | 0.0441 ± 0.0236 | 0.7237 ± 0.0772 | 0.7903 ± 0.0636 | 0.4592 ± 0.0537 | -- |
| Human-PPI (AUROC) | **0.9108 ± 0.0232** | 0.8526 ± 0.0085 | 0.8114 ± 0.0199 | 0.7630 ± 0.1386 | 0.7237 ± 0.1303 | 0.8411 ± 0.0331 | 0.8089 ± 0.0422 | 0.6325 ± 0.1532 | -- |
| Anti. Res. (Acc.) | 0.6794 ± 0.0221 | **0.6811 ± 0.0310** | 0.6608 ± 0.0135 | 0.6736 ± 0.0017 | 0.6598 ± 0.0251 | 0.6785 ± 0.0128 | 0.6490 ± 0.0332 | 0.5624 ± 0.0754 | 0.6136 ± 0.0257 |
| Sor. Sig. (F1-max) | **0.8682 ± 0.0074** | 0.8640 ± 0.0172 | 0.8371 ± 0.0242 | 0.8681 ± 0.0128 | 0.8150 ± 0.0330 | 0.8495 ± 0.0332 | 0.8599 ± 0.0218 | 0.8614 ± 0.0103 | 0.8225 ± 0.0242 |
| Thermo. (AUROC) | 0.9701 ± 0.0001 | **0.9703 ± 0.0003** | 0.9013 ± 0.0170 | 0.9511 ± 0.0014 | 0.8831 ± 0.0368 | 0.9401 ± 0.0020 | 0.9483 ± 0.0077 | 0.9096 ± 0.0304 | -- |
| M. I. Bin. (Acc.) | 0.7433 ± 0.0167 | 0.7437 ± 0.0024 | 0.7294 ± 0.0279 | 0.6941 ± 0.0403 | 0.6992 ± 0.0242 | **0.7484 ± 0.0121** | 0.7345 ± 0.0322 | 0.6054 ± 0.0808 | 0.7043 ± 0.0418 |
| DL Bin (AUROC) | 0.9411 ± 0.0026 | **0.9426 ± 0.0010** | 0.9206 ± 0.0022 | 0.9094 ± 0.0040 | 0.9051 ± 0.0034 | 0.9176 ± 0.0044 | 0.9189 ± 0.0125 | 0.9299 ± 0.0093 | -- |
| DL2 Multi (F1-max) | **0.7868 ± 0.0032** | 0.7828 ± 0.0062 | 0.7664 ± 0.0251 | 0.7824 ± 0.0247 | 0.7423 ± 0.0337 | 0.7713 ± 0.0204 | 0.7781 ± 0.0182 | 0.7744 ± 0.0221 | 0.7023 ± 0.0379 |
| Clo. CLF (AUROC) | **0.8427 ± 0.0023** | 0.8340 ± 0.0091 | 0.7946 ± 0.0321 | 0.8026 ± 0.0173 | 0.7829 ± 0.0052 | 0.8159 ± 0.0184 | 0.7907 ± 0.0203 | 0.7110 ± 0.0840 | -- |
| DeepSoluE (AUROC) | **0.7664 ± 0.0104** | 0.7579 ± 0.0065 | 0.6195 ± 0.1423 | 0.6319 ± 0.1284 | 0.6958 ± 0.0154 | 0.7138 ± 0.0392 | 0.7315 ± 0.0096 | 0.6114 ± 0.1026 | 0.6707 ± 0.0119 (n=2) |
| Mat. Pro. (Acc.) | **0.8312 ± 0.0023** | — | 0.8063 ± 0.0202 | 0.8049 ± 0.0126 | 0.7761 ± 0.0075 | 0.7852 ± 0.0358 | 0.8095 ± 0.0070 | 0.7054 ± 0.0240 | 0.7997 ± 0.0216 |

Los resultados no han sido verificados de forma independiente: provienen exclusivamente de la model card del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El backbone ESM2 t33 650M ocupa aproximadamente 2.6 GB en fp32 y 1.3 GB en fp16; los adaptadores añaden 18.21M (MCRA-Small) o 125.3M (MCRA) parámetros, lo que supone un incremento aproximado de 36 MB o 250 MB en fp16 respectivamente.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cualquier GPU con al menos 4-6 GB de VRAM debería poder ejecutar el backbone en fp16, incluyendo RTX 3060, RTX 4060, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer con 6 GB o más de VRAM, dado el tamaño del backbone.
- Opciones de despliegue: el autor proporciona un script `load_adapter.py` con la función `load_mcra_weights(model, "adapter.safetensors")` que carga los pesos sobre una instancia de ESM2 de Hugging Face Transformers. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un extractor de features de proteinas).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (media en 13 tareas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MCRA | 125.3M (adaptador) | No disponible | Mejor en Fold Cls, Anti. Res., Thermo., M. I. Bin., DL Bin | No disponible | Hugging Face (repo `mcra-anon-iclr27/mcra-weights`) |
| MCRA-Small | 18.21M (adaptador) | No disponible | Mejor en DeepSol, Contact, Human-PPI, Sor. Sig., DL2 Multi, Clo. CLF, DeepSoluE, Mat. Pro. | No disponible | Hugging Face (mismo repo) |
| VenusPLM | No disponible | No disponible | Inferior en la mayoría de tareas (p. ej. DeepSol 0.6782, Contact 0.6731) | No disponible | No disponible |
| ESM-C | No disponible | No disponible | Competitivo en Sor. Sig. (0.8681) y DL2 Multi (0.7824); inferior en DeepSol y Contact | No disponible | No disponible |
| PGLM | No disponible | No disponible | Ligeramente superior en M. I. Bin. (0.7484); inferior en el resto | No disponible | No disponible |
| ESM3 | No disponible | No disponible | Inferior en las tareas con datos (p. ej. Fold Cls 0.6325) | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo de dominio específico (proteinas): no es un LLM, no genera texto, no soporta tool calling ni agentes. No debe compararse con modelos de lenguaje generales.
- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor. El modelo base ESM2 tiene su propia licencia (MIT en el caso de `facebook/esm2_t33_650M_UR50D`), pero los pesos adaptadores no especifican términos.
- Modelo anónimo con 0 descargas y 0 likes: no hay evidencia de uso en producción ni validación independiente de los resultados reportados.
- Resultados de benchmarks reportados únicamente por el autor, sin código de evaluación público ni conjuntos de datos de validación detallados en la model card.
- Riesgo de sobreajuste a las tareas de benchmark incluidas: el conjunto de 13 tareas es el mismo sobre el que se reporta el rendimiento, sin conjunto de validación independiente descrito.
- Sin información sobre sesgos, calibración ni comportamiento fuera de distribución en secuencias de proteinas atípicas (p. ej. proteínas intrínsecamente desordenadas o de membrana).
- Sin información sobre el número de tokens de entrenamiento, composición del dataset ni protocolo de evaluación, lo que dificulta la reproducibilidad.
- El repositorio ocupa 21.4 GB, lo que sugiere que incluye pesos de baselines además de los adaptadores; conviene revisar el contenido antes de descargarlo.
- El identificador del modelo base aparece como `biohub/esm2_t33_650M_UR50D` en los tags y como `facebook/esm2_t33_650M_UR50D` en el campo `base_model`; la discrepancia no está aclarada por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/mcra-anon-iclr27/mcra-weights
- Modelo base ESM2 (Meta): https://huggingface.co/facebook/esm2_t33_650M_UR50D
- Repositorio de baselines (referenciado en la model card): `baselines/README.md` dentro del repositorio de Hugging Face
- Script de carga: `load_adapter.py` dentro del repositorio de Hugging Face
