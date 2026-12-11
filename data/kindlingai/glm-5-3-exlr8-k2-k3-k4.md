# kindlingai/glm-5.3-exlr8-k2-k3-k4

## Resumen

GLM-5.3 exlr8 (K2/K3/K4) es una cuantización del modelo GLM-5.3 de Z.ai, publicada por Kindling AI (kindlingai) en formato exlr8, un esquema de codificación trellis propietario. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 744.000 millones de parámetros totales, distribuidos en 256 expertos enrutados a lo largo de 75 capas MoE, más una capa MTP (multi-token prediction) en la posición 78 y capas densas en las posiciones 0 a 2. Esta versión cuantizada está pensada específicamente para dispositivos de memoria unificada de clase NVIDIA GB10 (por ejemplo, DGX Spark), servidos con paralelismo tensorial de tamaño 3 a 7.

La innovación principal del formato es que cada experto enrutado se almacena a tres anchos distintos (K2, K3 y K4) dentro del mismo codebook trellis `mul1`, y un perfil de anchos decide en tiempo de carga qué anchura usa cada experto. Esto permite ajustar el equilibrio entre calidad y huella de memoria sin re-descargar pesos. La versión 1.0 del checkpoint (etiqueta `v1.0`) re-codifica el núcleo denso de las capas 0-77 a trellis K6 en el codebook `mul1-f16`, almacena `kv_b_proj` como int8 g64 con una escala fp16 por cada 64 entradas, y re-codifica los expertos K4 de las capas 43-67 en el codebook `pmul1x`.

El modelo es relevante porque demuestra que es posible servir un MoE de 744.000 millones de parámetros en hardware de memoria unificada de gama relativamente baja mediante cuantización selectiva por experto y perfiles de anchura ajustables, con pérdidas de calidad medibles y acotadas (KL frente al modelo BF16 entre 0,09 y 0,12 según perfil). La licencia es `glm-5.3` (marcada como "other"), lo que condiciona el uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture-of-Experts) con capa MTP; cuantización trellis exlr8-v4 |
| Parámetros totales | 744.000 millones (modelo base GLM-5.3) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | exlr8 trellis con anchos K2, K3 y K4 por experto; núcleo denso en trellis K6 (`mul1-f16`); `kv_b_proj` en int8 g64; codebook `pmul1x` para expertos K4 de capas 43-67 |
| Idiomas soportados | no disponible (la model card menciona evaluación en chino e "other languages") |
| Licencia | glm-5.3 (license: other, license_name: glm-5.3) |
| Formato de pesos | exlr8 (metadata exlr8-v4); no safetensors ni GGUF estándar; repo de 1.807,9 GB |

## Arquitectura y entrenamiento

El modelo base GLM-5.3 es un transformer MoE con 256 expertos enrutados por capa en 75 capas MoE, una capa MTP adicional (capa 78) y tres capas densas iniciales (0-2). La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esa información no está disponible en la documentación proporcionada.

La contribución técnica de esta ficha es el formato de cuantización exlr8. Cada experto enrutado se guarda a tres anchos (K2, K3, K4) en el codebook trellis `mul1`, y un perfil de anchos selecciona cuál se carga en tiempo de ejecución. La versión 1.0 introduce tres cambios respecto a la 0.7: el núcleo denso de las capas 0-77 (proyecciones de atención e indexer) se re-codifica a trellis K6 con resolución GPTQ contra la Hessiana de entrada; `self_attn.kv_b_proj` pasa a int8 g64 con escala fp16 por cada 64 entradas, también resuelto con GPTQ; y los expertos K4 (enrutados y compartidos) de las capas 43-67 se re-codifican en el codebook `pmul1x`. Todos los ficheros modificados llevan metadata `exlr8-v4`. El formato completo, incluida la codificación trellis, el redondeo E4M3 que todo loader debe aplicar, el layout de ficheros y los identificadores de weight set, está documentado en FORMAT.md del repositorio kindlingai/exlr8, que incluye un loader de referencia.

Los perfiles recomendados (`bit387`, `qh387`, `qh322`, `qh280`) son manifiestos que sustituyen normas por capa y vectores de escala de experto tras verificar los checksums de los ficheros base. Los manifiestos `qh*` no añaden bytes a los pesos. Las escalas se ajustaron contra el modelo BF16 y se validaron sobre la mitad de las filas reservadas, comprobándose en la otra mitad.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, `conversational`).
- Razonamiento: los perfiles se evalúan con métrica específica de "reasoning text".
- Generación de código y codificación agéntica: evaluados en las columnas `code` y `agentic coding` de la tabla KL.
- Capacidad multimodal: existe un repositorio sidecar `kindlingai/glm-5.3-vision` con torre de visión BF16 y proyector multimodal (CC BY-NC-ND 4.0), no incluido en este checkpoint.
- Decodificación especulativa: repositorio sidecar `kindlingai/glm-5.3-kfly`, un drafter especulativo exlr8 para Tessera, con fichero de vocabulario emparejado (CC BY-NC-ND 4.0).
- Capacidades multilingües: la evaluación incluye chino y "other languages", aunque no se detalla la lista de idiomas.
- Soporte de tool calling / function calling: no disponible explícitamente en la información.
- Soporte de agentes multi-paso: la evaluación incluye "agentic coding", lo que sugiere capacidad agéntica, pero no se detalla el mecanismo.
- Modo thinking: no disponible en la información.

## Casos de uso

- Despliegue en clústeres de 4 NVIDIA DGX Spark (TP=4): con el perfil `qh387` se obtiene la menor KL de la tabla (0,0939 en 1.0) y una mejora del 10,6% ± 0,9 en KL frente al mismo perfil en 0.7; adecuado para servir el modelo completo en memoria unificada de 4 dispositivos.
- Despliegue en 3 Sparks (TP=3): el perfil `qh280` permite ejecutar el modelo en tres dispositivos, con una mejora del 6,9% ± 0,5 en KL frente a 0.7; útil cuando el presupuesto de hardware es limitado.
- Generación de código en producción: la evaluación incluye columna `code` y `agentic coding`, con cambios de KL de +0,1% y −2,7% respectivamente en el perfil `bit200`; el modelo puede integrarse en pipelines de generación asistida de código.
- Razonamiento y redacción técnica: los perfiles se miden sobre "reasoning text" y "prose", con mejoras de hasta −3,7% en razonamiento en `qh387`; adecuado para tareas de análisis y documentación.
- Procesamiento de texto en chino: la tabla KL incluye columna `Chinese` con cambios cercanos a 0,0%, lo que indica que la cuantización preserva el rendimiento en ese idioma.
- Aplicaciones multimodales: combinando este checkpoint con el sidecar `glm-5.3-vision` se habilita entrada de imagen, aunque la licencia del sidecar (CC BY-NC-ND 4.0) restringe el uso comercial.
- Decodificación de baja latencia: combinando con el drafter `glm-5.3-kfly` se puede acelerar la generación mediante decodificación especulativa en el motor Tessera.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). En su lugar, reporta KL de vocabulario completo frente al modelo BF16 sobre posiciones escritas por el modelo en 200 filas reservadas, con emparejamiento por fila y ± un error estándar. Se reproduce la tabla de KL por perfil de la versión 1.0 frente a 0.7:

| Perfil | KL 0.7 | KL 1.0 | Cambio | reasoning | prose | code | agentic coding | Chinese | structured | other languages |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `bit200` | 0,1217 | 0,1210 | −0,6% ± 0,2 | −1,6% | −0,7% | +0,1% | −2,7% | −0,1% | +0,7% | −1,0% |
| `bit225` | 0,0988 | 0,0979 | −0,9% ± 0,3 | −2,7% | −0,7% | −0,5% | −3,6% | +0,0% | +2,7% | −1,5% |
| `bit227` | 0,0946 | 0,0939 | −0,7% ± 0,3 | −2,0% | −0,7% | +0,5% | −3,9% | −0,0% | (truncado) | (truncado) |

Mejoras de los perfiles ajustados frente a los no ajustados de 1.0:

| Setup | Perfil | Cambio en KL vs. mismo perfil en 0.7 |
|---|---|---|
| 4 Sparks (TP=4) | `bit387` | −9,1% ± 0,9 |
| 4 Sparks (TP=4) | `qh387` | −10,6% ± 0,9 (−1,6% ± 0,6 sobre `bit387` de 1.0) |
| 4 Sparks (TP=4) | `qh322` | −8,2% ± 0,7 (−3,7% ± 0,6 sobre `bit322` de 1.0) |
| 3 Sparks (TP=3) | `qh280` | −6,9% ± 0,5 (−3,7% ± 0,4 sobre `bit280` de 1.0) |

## Requisitos de hardware

- Dispositivos objetivo: NVIDIA GB10 (memoria unificada), servidos con paralelismo tensorial de tamaño 3 a 7.
- Configuraciones validadas: 4 Sparks (TP=4) con perfiles `bit387`, `qh387`, `qh322`; 3 Sparks (TP=3) con perfil `qh280`.
- El repositorio pesa 1.807,9 GB, por lo que no cabe en GPU de consumo estándar (RTX 4090, 24 GB) ni en una única GPU de 80 GB; requiere el conjunto de dispositivos de memoria unificada indicado.
- Motor de inferencia: kindlingai/tessera v0.7.0 o posterior, que carga el conjunto 1.0 completo.
- vLLM, llama.cpp, Ollama y TGI no están indicados como compatibles en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de otros modelos comparables en la información proporcionada. La comparación interna más relevante es la de esta versión 1.0 frente a la 0.7 del mismo checkpoint, resumida en la tabla de benchmarks: la 1.0 mejora la KL entre un 0,6% y un 0,9% en los perfiles `bit*` y entre un 6,9% y un 10,6% en los perfiles `qh*` ajustados. No se han publicado comparativas con otros MoE cuantizados (por ejemplo, variantes GGUF de modelos de tamaño similar) en la documentación disponible.

## Limitaciones y advertencias

- Licencia `glm-5.3` marcada como "other": es necesario revisar el fichero LICENSE antes de cualquier uso comercial; la información disponible no detalla los términos.
- Los sidecars `glm-5.3-vision` y `glm-5.3-kfly` tienen licencia CC BY-NC-ND 4.0, que prohíbe el uso comercial y las obras derivadas.
- El formato exlr8 es propietario y solo lo carga el motor Tessera v0.7.0 o posterior; no es compatible con vLLM, llama.cpp, Ollama ni TGI según la información disponible.
- El modelo base GLM-5.3 puede presentar sesgos y alucinaciones; la model card no documenta sesgos conocidos ni tasas de alucinación.
- La cuantización introduce pérdida de calidad medible: la KL frente al BF16 oscila entre 0,0939 y 0,1217 según perfil, con degradaciones relativas de hasta +2,7% en `structured` (perfil `bit225`) y +0,7% en `structured` (perfil `bit200`).
- Los perfiles ajustados `qh*` dependen de la verificación de checksums de los ficheros base; si los ficheros no coinciden, el motor no aplica la sustitución de normas y escalas.
- No se detalla la longitud de contexto soportada ni la lista completa de idiomas.
- El modelo requiere hardware específico (GB10) y configuraciones de TP de 3 a 7; no es desplegable en GPU de consumo.
- El repositorio ocupa 1.807,9 GB, lo que exige almacenamiento y ancho de banda considerables.

## Enlaces

- [Hugging Face: kindlingai/glm-5.3-exlr8-k2-k3-k4](https://huggingface.co/kindlingai/glm-5.3-exlr8-k2-k3-k4)
- [ModelScope (espejo)](https://www.modelscope.ai/models/kindlingai/glm-5.3-exlr8-k2-k3-k4)
- [Sidecar de visión: kindlingai/glm-5.3-vision](https://huggingface.co/kindlingai/glm-5.3-vision)
- [Sidecar drafter: kindlingai/glm-5.3-kfly](https://huggingface.co/kindlingai/glm-5.3-kfly)
- [Motor Tessera](https://github.com/kindlingai/tessera)
- [Formato exlr8 (FORMAT.md)](https://github.com/kindlingai/exlr8/blob/main/FORMAT.md)
- [Repositorio exlr8](https://github.com/kindlingai/exlr8)
- [Modelo base: zai-org/GLM-5.3-BF16](https://huggingface.co/zai-org/GLM-5.3-BF16)
