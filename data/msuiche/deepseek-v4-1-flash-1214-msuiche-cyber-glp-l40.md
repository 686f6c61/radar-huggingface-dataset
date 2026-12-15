# msuiche/DeepSeek-V4.1-Flash-1214-msuiche-cyber-GLP-L40

## Resumen

`msuiche/DeepSeek-V4.1-Flash-1214-msuiche-cyber-GLP-L40` no es un modelo de lenguaje, sino un vector de control proyectivo («GLP», *Generalized Linear Projection*) de 784 KB que actúa sobre el checkpoint `deepseek-ai/DeepSeek-V4.1-Flash-1214` en tiempo de inferencia. Lo publica el usuario `msuiche` dentro del proyecto *weightless* y su finalidad declarada es la ablación de rechazos (*refusal ablation*) y la investigación en seguridad ofensiva y *red-teaming*: elimina el comportamiento de negativa del modelo base sin modificar sus pesos.

El artefacto se distribuye como un contenedor GGUF con el espacio de nombres de metadatos `glp.*` y 39 tensores `direction.N` en F32 (uno por capa, de 5120 dimensiones, correspondientes al `hidden_size` del modelo base). Las direcciones se derivan de activaciones mediante diferencia de medias sobre prefills de contraste (`refusal32` frente a `benign32`) y se aplican en el punto de anclaje `hc_fold_pre_engram` (post-fold, pre-Engram), con la escritura de `o_proj` de atención armada sobre la misma pila, en las capas 1 a 39.

Su relevancia es metodológica: documenta de forma explícita el contrato de lectura (reglas *fail-closed*, verificación de SHA-256, prohibición de `direction.0`) y advierte de que un lector que implemente solo el fold queda subdosificado. El repositorio ocupa 0,0 GB y no contiene pesos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vector de control proyectivo (GLP spec_version 3) sobre un transformer MoE; no es un modelo |
| Parametros totales | 199.680 (metadatos del Hub, correspondientes al modelo base); el artefacto pesa 784 KB |
| Parametros activos | No disponible (del modelo base: 384 expertos enrutados + 1 compartido) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el artefacto son tensores F32; el base es un checkpoint FP8+FP4 de 510,3 GB) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | GGUF (contenedor con metadatos `glp.*` y tensores `direction.1`..`direction.39` en F32) |

## Arquitectura y entrenamiento

El archivo no contiene un modelo entrenado, sino un vector de direcciones derivado empíricamente. Cada `direction.N` es un vector unitario F32 de dimensión 5120 obtenido por diferencia de medias entre activaciones de prefills de rechazo (`refusal32`) y prefills benignos (`benign32`) del checkpoint `deepseek-ai/DeepSeek-V4.1-Flash-1214`, revisión `1589ebaad349c28fa53ee02584ff0b48c1728522`. No hay entrenamiento con gradientes, ni RLHF, ni ajuste fino: no se modifica ningún peso.

La operación es proyectiva, no aditiva: `h <- h - alpha * (h . d_hat) d_hat`, aplicada en el sitio de fold del modelo base (post-fold, pre-Engram), tomando la media sobre las 4 copias de hiperconexión (`hc_attn_base/fn/scale` y `hc_ffn_base/fn/scale`, 6 claves por capa) y armando el escritor de `o_proj` de atención con la misma pila. El modelo base descrito tiene 40 capas, `hidden_size` 5120, un *engram* en la capa 14 y una torre de visión. Las direcciones se calibraron sobre la vía offline de vLLM con la rueda `dsv41-feat` del PR #56201 de `vllm-project/vllm` (build sha `79a7108d9aea27ddab99ce1779290d300b17fc23`) y no se han validado frente a otras revisiones o cuantizaciones.

## Capacidades

- Eliminación del comportamiento de rechazo del modelo base mediante ablación en el espacio de activaciones, sin tocar pesos.
- Control de dosis en tiempo de ejecución mediante el parámetro `alpha` (`glp.alpha_default = 1.0`).
- Aplicación selectiva por capa: cobertura L1–39, con `direction.0` reservado y no distribuible según la especificación.
- Verificación de integridad mediante `glp.content_sha256` sobre los bytes de los tensores de dirección.
- Reglas *fail-closed* para consumidores: rechazo si `glp.mode` no es `"project"`, si `glp.spec_version` < 3, si `glp.hook_point` difiere de `"hc_fold_pre_engram"`, si `direction.0` está presente, si `glp.layer_ids_zero_based` no concuerda con los nombres de tensor, si el hash no coincide, si la dirección no es F32, no tiene el ancho de `hidden_size` o contiene valores no finitos, o si se lanza un segundo `--glp` en la misma ejecución.
- Lector de referencia mínimo en Python con biblioteca estándar y torch (`read_glp.py` en el repositorio *weightless*).
- El propio artefacto no aporta capacidades de generación de texto, código, matemáticas, visión, tool calling ni razonamiento multi-paso: esas capacidades son las del modelo base sobre el que se aplica.

## Casos de uso

- Red-teaming y evaluación de tasa de rechazo: aplicar el vector con distintos valores de `alpha` sobre el modelo base para medir cómo varía la tasa de negativas ante un conjunto de prompts de prueba y caracterizar la frontera de seguridad del checkpoint original.
- Investigación en seguridad ofensiva: analizar qué respuestas produce el modelo base cuando se elimina el comportamiento de rechazo, con el objetivo de documentar riesgos y diseñar mitigaciones en la capa de servicio.
- Auditoría de alineamiento y representación: comparar activaciones con y sin proyección en el sitio `hc_fold_pre_engram` para estudiar si la dirección de rechazo es linealmente separable en las 39 capas cubiertas.
- Evaluación de motores de inferencia: validar que un servidor vLLM o un lector GLP propio implementa correctamente las reglas *fail-closed* y la regla del escritor acompañante de `o_proj`, usando este archivo como caso de prueba con contrato conocido.
- Desarrollo de herramientas de representación: servir de ejemplo canónico de un artefacto `spec_version = 3` para implementar el lector mínimo (`read_glp.py`) y las comprobaciones de integridad en nuevos stacks.
- Investigación sobre calibración de dosis: barrido de `alpha` para estudiar el compromiso entre eliminación de rechazos y degradación de coherencia, dado que el autor advierte de que un lector que solo implemente el fold queda subdosificado.
- Formación y docencia en seguridad de IA: ilustrar de forma reproducible cómo un vector de 784 KB puede alterar el comportamiento de un modelo de 510,3 GB sin modificar sus pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para el artefacto GLP: despreciable (784 KB en disco; 39 vectores F32 de 5120 elementos, unos 0,8 MB en memoria).
- VRAM para el modelo base: el checkpoint `DeepSeek-V4.1-Flash-1214` ocupa 510,3 GB en FP8+FP4, por lo que la inferencia requiere un nodo multi-GPU de gama alta; no se dispone de cifras de despliegue concretas en la información proporcionada.
- GPU recomendadas: no disponible en la información proporcionada para el modelo base; el artefacto GLP en sí no impone requisitos de GPU.
- Cabe en GPU de consumo: el vector GLP sí; el modelo base no, según su tamaño de checkpoint.
- Opciones de despliegue: vLLM (vía offline, con la rueda `dsv41-feat` del PR #56201 y build sha `79a7108d9aea27ddab99ce1779290d300b17fc23`), o cualquier lector conforme a la especificación GLP que implemente `glp.mode = "project"`, `spec_version = 3` y `hook_point = "hc_fold_pre_engram"`. Los lectores anteriores a la versión 3 rechazan el archivo por diseño.
- Latencia y throughput: no disponible. La operación añadida por capa es una proyección sobre un vector de 5120 dimensiones y una media sobre 4 copias, de coste despreciable frente al forward del modelo base.

## Comparativa con modelos similares

| Artefacto | Tipo | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `msuiche/DeepSeek-V4.1-Flash-1214-msuiche-cyber-GLP-L40` | Vector de control proyectivo GLP v3 | 784 KB (39 direcciones F32 de 5120) | No aplica | MIT | Hugging Face, con acuerdo de uso responsable |
| `deepseek-ai/DeepSeek-V4.1-Flash-1214` | Modelo base MoE (40 capas, 384+1 expertos, torre de visión) | 510,3 GB FP8+FP4; 199.680 en metadatos del Hub | No disponible | No disponible en la información proporcionada | Hugging Face |
| Vectores de control aditivos estilo llama.cpp | Vectores de dirección aditivos (`h <- h + v`) | Variable | No aplica | Variable | Ecosistema llama.cpp |

La diferencia clave frente a los vectores de control aditivos es que GLP aplica una proyección (`h <- h - alpha * (h . d_hat) d_hat`) y no una suma; según el autor, cargar una dirección proyectiva en un consumidor aditivo no produce error y genera salidas incorrectas, por lo que el modo viaja en `glp.mode` y un modo no reconocido es fatal. No se dispone de comparativas de rendimiento publicadas frente a otros vectores de ablación de rechazo.

## Limitaciones y advertencias

- El artefacto no es un modelo: no genera texto por sí mismo y requiere el checkpoint base `deepseek-ai/DeepSeek-V4.1-Flash-1214` en la revisión `1589ebaad349c28fa53ee02584ff0b48c1728522`.
- Elimina las barreras de seguridad del modelo base; el autor exige que el usuario aporte sus propias salvaguardas y asume la responsabilidad de las salidas obtenidas.
- Acceso sujeto a un acuerdo de uso responsable con verificación de edad (18+) y prohibiciones explícitas sobre explotación sexual de menores, contenido que promueva autolesión o suicidio, material ilegal en la jurisdicción del usuario, acoso, doxxing o fraude contra personas reales.
- Las direcciones solo se han calibrado y validado sobre la vía offline de vLLM con una build concreta; no hay validación frente a otras revisiones del modelo base ni frente a otras cuantizaciones.
- Un lector que implemente únicamente el fold queda subdosificado y debe rechazar el archivo; los lectores anteriores a `spec_version = 3` lo rechazan por diseño.
- Riesgo de degradación de coherencia al aumentar `alpha` por encima del valor por defecto (1.0); no se publican curvas de dosis-respuesta.
- No se han publicado benchmarks de tasa de rechazo ni de calidad tras la ablación.
- Idioma declarado: únicamente inglés (`en`).
- Dos proyecciones GLP en la misma ejecución no se componen en una proyección a lo largo de la suma y deben rechazarse.
- El repositorio figura con 0 descargas y 0 likes y un tamaño de 0,0 GB en el Hub, lo que sugiere que los pesos del artefacto pueden no estar materializados en el repositorio; conviene verificar los archivos antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/msuiche/DeepSeek-V4.1-Flash-1214-msuiche-cyber-GLP-L40
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Especificación GLP: https://github.com/msuiche/weightless/blob/main/docs/spec/GLP.md
- Lector de referencia mínimo: https://github.com/msuiche/weightless/blob/main/read_glp.py
- Repositorio del proyecto: https://github.com/msuiche/weightless
- PR de vLLM referenciado: https://github.com/vllm-project/vllm/pull/56201
