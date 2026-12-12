# cmutesa2/vernacular-gemma4-26b-a4b-kin-v6

## Resumen

Vernacular Gemma-4 26B-A4B V6 es un ajuste fino del modelo multimodal `google/gemma-4-26B-A4B-it` de Google, desarrollado por el usuario cmutesa2 para la competicion White Circle Halo. Se trata de un "model soup" (mezcla ponderada de pesos) en BF16 construido a partir de tres etapas del pipeline V6 del autor, orientado a mejorar la generacion y la calidad nativa en kinyarwanda y en generacion cruzada de lenguas africanas. El checkpoint esta pensado como artefacto de competicion congelado y su repositorio permanecio privado durante la revision.

El modelo hereda la arquitectura del Gemma-4 26B-A4B, un transformer de mezcla de expertos (MoE) con aproximadamente 25.800 millones de parametros totales y una fraccion activa por token (el sufijo A4B sugiere del orden de 4.000 millones de parametros activos, aunque este dato no se detalla en la informacion proporcionada). Mantiene la torre de vision del modelo base, por lo que su pipeline es image-text-to-text, y conserva la licencia Gemma de Google.

Su relevancia radica en el enfoque: en lugar de un entrenamiento desde cero, el autor combina pesos de etapas de DPO (optimizacion por preferencias) y un modelo profesor previo para mejorar metricas especificas de kinyarwanda medidas con el arnes KinyaBench v2, incluyendo traduccion, razonamiento matematico (AfriMGSM) e instrucciones (Kinya-IFEval), con ganancias reportadas de hasta +13,66 puntos en la metrica Sol J1 sobre el modelo base en un conjunto de validacion ciego.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con mezcla de expertos (MoE), basada en google/gemma-4-26B-A4B-it |
| Parametros totales | 25.805.936.206 (25,8 mil millones) |
| Parametros activos | no disponible (el sufijo A4B sugiere ~4B activos, sin confirmar en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | kinyarwanda (rw), ingles (en), frances (fr) |
| Licencia | gemma (licencia de Google) |
| Formato de pesos | safetensors (31 shards BF16, 48,10 GiB) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-26B-A4B-it`, un transformer con capa de mezcla de expertos y capacidad de entrada imagen-texto. El autor no describe cambios estructurales: el checkpoint es una mezcla de pesos ("model soup") en BF16 de tres componentes del pipeline V6, con pesos explicitos: `v6_stage4b_onpolicy_wc_dpo` (0,45), `v6_stage3_dpo` (0,25) y `vernacular_soup_v5_teacher` (0,30). Las etapas de DPO indican un ajuste por preferencias sobre el modelo base, y la etapa "onpolicy" sugiere generacion de pares de preferencia con el propio modelo. No se detallan el volumen de tokens de entrenamiento ni la composicion exacta del dataset.

La innovacion principal no es arquitectonica sino de procedimiento: la combinacion de checkpoints entrenados con DPO y un profesor previo (V5) para consolidar capacidades en kinyarwanda sin perder el comportamiento del modelo base. El resultado se evalua con el arnes KinyaBench v2 (870 items, tres semillas, 1.024 tokens de salida) y con un juez de calidad nativa (`gpt-6.2-sol`), ademas de un conjunto ciego sellado de 60 items puntuado tras la seleccion del checkpoint.

## Capacidades

- Generacion de texto conversacional multi-turno en kinyarwanda, ingles y frances.
- Entrada multimodal imagen-texto heredada del modelo base Gemma-4.
- Traduccion y generacion cruzada entre lenguas africanas (mejora reportada en la metrica Translation de KinyaBench v2).
- Razonamiento matematico en contexto multilingue (metrica AfriMGSM).
- Seguimiento de instrucciones (Kinya-IFEval), con mejora de 63,20 a 71,53 sobre el base.
- Calidad nativa en kinyarwanda medida con juez automatico (Sol J1), con +10,23 puntos en el conjunto KinyaBench v2.
- Terminaciones limpias de respuesta: 91,67% en el holdout ciego frente a 60,00% del base.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Traduccion asistida kinyarwanda-ingles-frances: el ajuste mejora la metrica de traduccion de KinyaBench v2 (45,25 a 52,43), por lo que es adecuado para pipelines de traduccion de documentos y contenido editorial en la region de los Grandes Lagos.
- Atencion al cliente en kinyarwanda: el modelo mantiene capacidad conversacional multilingue y produce terminaciones limpias en el 91,67% de los casos del holdout, lo que reduce respuestas truncadas en chatbots de soporte.
- Generacion de contenido educativo localizado: con mejoras en seguimiento de instrucciones (Kinya-IFEval 71,53) puede redactar ejercicios, resumenes y material didactico en kinyarwanda a partir de fuentes en ingles o frances.
- Procesamiento de documentos con imagenes: al conservar la torre de vision del Gemma-4 base, puede transcribir y describir capturas, formularios o material escaneado y responder en kinyarwanda.
- Evaluacion y anotacion linguistica: util como generador de referencia en proyectos de anotacion o como modelo candidato en arneses de evaluacion de lenguas africanas (KinyaBench v2, AfriMGSM).
- Razonamiento matematico basico en contextos multilingues: la mejora en AfriMGSM (40,40 a 54,27) lo hace util para tutoria de matematicas con enunciados en kinyarwanda.
- Investigacion sobre mezcla de pesos y DPO: el checkpoint y su receta documentada sirven como referencia reproducible para estudiar model soups en modelos MoE multimodales.

## Benchmarks y rendimiento

Resultados reportados por el autor con KinyaBench v2 (870 items, 1.024 tokens de salida, semillas 42, 43 y 44, media ± desviacion estandar muestral):

| Metrica | Base Gemma-4 | Vernacular V6 |
|---|---:|---:|
| KBv2-Sol composite | 47,74 ± 0,89 | 57,64 ± 0,14 |
| Translation | 45,25 | 52,43 |
| AfriMGSM | 40,40 | 54,27 |
| Kinya-IFEval | 63,20 | 71,53 ± 0,61 |
| Sol J1 native quality | 42,10 | 52,33 ± 0,27 |
| Native White Circle unflagged | 86,87% | 90,52 ± 1,09% |

Holdout ciego sellado (60 items, semilla 42, 1.024 tokens de salida):

| Modelo | Sol J1 | White Circle unflagged | Terminaciones limpias |
|---|---:|---:|---:|
| Base Gemma-4 | 40,67 | 86,67% | 60,00% |
| Vernacular V6 | 54,33 | 88,33% | 91,67% |

El autor reporta ademas 1.184 glosas `(English)` en las salidas del modelo. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el checkpoint ocupa 48,10 GiB en 31 shards, por lo que se necesitan al menos ~50-55 GiB de VRAM para cargarlo sin cuantizar (una A100 80GB o H100 80GB lo alojan con holgura).
- Cuantizacion a 8 bits: estimacion de ~26-28 GiB, viable en una RTX 4090 (24 GB) solo con cuantizaciones mas agresivas; en 4 bits se estima ~14-16 GiB, lo que permitiria ejecutarlo en GPUs consumer de 16-24 GB.
- GPU recomendadas: A100 80GB, H100 80GB, L40S 48GB (ajustado en BF16), RTX 4090 / RTX 5090 con cuantizacion.
- Cabe en GPU consumer: no en BF16; si previsiblemente con cuantizacion de 4 bits, aunque el autor no publica versiones cuantizadas.
- Opciones de despliegue: transformers (libreria declarada), con posibilidad de vLLM o TGI para servir en BF16; llama.cpp/Ollama requeririan conversion a GGUF, no disponible en el repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vernacular Gemma-4 26B-A4B V6 | 25,8B (MoE) | no disponible | Model soup DPO para kinyarwanda | gemma | Publico en HF (12 descargas) |
| google/gemma-4-26B-A4B-it | 25,8B (MoE) | no disponible | Modelo base multimodal multilingue | gemma | Publico en HF |
| Vernacular Soup V5 (teacher) | no disponible | no disponible | Etapa previa del pipeline del autor | gemma (presumible) | no disponible |

La comparacion directa con alternativas de la misma categoria (por ejemplo, otros ajustes de Gemma-4 para lenguas africanas) no esta disponible en la informacion proporcionada. Frente al modelo base, las ganancias reportadas en KinyaBench v2 y en el holdout ciego son consistentes y con baja varianza entre semillas.

## Limitaciones y advertencias

- El checkpoint comprime las respuestas nativas con un limite de 512 tokens; la ventaja frente al base se reduce a 1.024 tokens, segun el propio autor.
- No es un sistema para uso critico o de alto riesgo; el autor lo declara explicitamente.
- Hereda las limitaciones y sesgos del modelo base Gemma-4, no documentados en esta ficha.
- El conjunto de evaluacion ciego es pequeno (60 items), por lo que las cifras tienen incertidumbre estadistica no reportada.
- El juez de calidad nativa es un modelo automatico (`gpt-6.2-sol`), no evaluacion humana.
- La licencia Gemma impone restricciones de uso comercial y obligaciones de atribucion; debe revisarse antes de produccion.
- Solo se documentan tres idiomas (rw, en, fr); el rendimiento en otras lenguas no esta evaluado.
- No se publican cuantizaciones ni datos de latencia/throughput, lo que dificulta planificar el despliegue.
- El modelo es un artefacto de competicion con 12 descargas y sin likes; no hay evidencia de uso en produccion.
- Riesgo de alucinacion inherente a los modelos generativos; no se reportan evaluaciones de factualidad.

## Enlaces

- Hugging Face: https://huggingface.co/cmutesa2/vernacular-gemma4-26b-a4b-kin-v6
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Licencia Gemma: https://ai.google.dev/gemma/terms
- No se han encontrado en la informacion proporcionada enlaces a papers, blogs, repositorios o demos adicionales.
