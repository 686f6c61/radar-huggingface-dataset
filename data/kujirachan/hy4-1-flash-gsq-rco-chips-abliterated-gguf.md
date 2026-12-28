# Kujirachan/Hy4.1-flash-GSQ-RCO-CHiPS-Abliterated-GGUF

## Resumen

Hy4.1-flash GSQ-RCO CHiPS-Abliterated (GGUF) es una modificación independiente de los pesos de Tencent Hy4.1-flash publicada por Kujirachan sobre las compilaciones cuantizadas GSQ-RCO de ISTA-DASLab. El modelo base es un Mixture of Experts (MoE) de 63.360.615.936 parámetros que resuelve generación de texto multilingüe (inglés, japonés y chino) con soporte nativo de tool calling y descodificación especulativa opcional en el repositorio de origen.

La edición CHiPS se aplica a 17 de las 1.379 tensiones del backbone para reducir el rechazo de peticiones (refusal); los pesos editados quedan integrados en los archivos, sin necesidad de adaptadores en tiempo de ejecución. Es relevante porque ofrece una variante de baja huella de memoria (desde 44,41 GB de backbone hasta 68,67 GB) para hardware modesto, aunque el archivo Engram compartido añade 126,72 GB.

El repositorio ocupa 352,8 GB y distribuye builds GGUF en cuatro niveles (IQ2_XXS, IQ2_S, Q2_K_XL y Q3_K_S) destinados a llama.cpp. La licencia es la Tencent Hy License 1.0, con restricciones de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) sobre transformer, con módulo Engram (PLE) obligatorio; etiqueta `moe` en el Hub |
| Parametros totales | 63.360.615.936 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ejemplo de arranque con `-c 2048`) |
| Tipos de cuantizacion | GGUF IQ2_XXS (2,25 bpw), IQ2_S (2,75 bpw), Q2_K_XL (3,00 bpw), Q3_K_S (3,50 bpw); Engram en BF16 |
| Idiomas soportados | inglés, japonés y chino (en, ja, zh) |
| Licencia | Tencent Hy License, Version 1.0 (`tencent-hy-license`, categoría `other`) |
| Formato de pesos | GGUF (safetensors no disponible en este repositorio) |

## Arquitectura y entrenamiento

El modelo es un MoE de aproximadamente 63,4 mil millones de parámetros con expertos enrutados a los que llama.cpp puede aplicar offload a CPU (`--cpu-moe --moe-cache-mib 12288`). La inferencia requiere dos archivos: un backbone cuantizado y el archivo compartido `Hy4.1-flash-Engram-BF16.gguf` (126,72 GB) que se carga con la opción `--ple`. El repositorio de origen también ofrece proyectores de visión y borradores DFly opcionales, aunque esta release solo cubre los backbones de texto y el Engram.

El repositorio no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. En cuanto a la modificación: se aplicó el delta CHiPS a los pesos BF16 originales de Tencent y, para los objetivos cuantizados, se recodificaron una sola vez con llama.cpp empleando la importance matrix de bartowski para Hy4.1-flash. Solo se re-encodearon las 17 tensiones objetivo, conservando su tipo de datos RCO y longitud en bytes; las 1.362 restantes (incluidos todos los pesos de expertos enrutados), los metadatos GGUF y el Engram compartido son idénticos byte a byte a la fuente fijada. La retención de edición declarada es de 99,61 % en mínimo y 99,91 % en mediana para los tres primeros builds, y 99,58 % / 99,97 % para Q3_K_S, medida como la fracción de cambio que sobrevive en la dirección original de edición frente a los pesos BF16 limpios.

## Capacidades

- Generación de texto en inglés, japonés y chino; las pruebas del autor cubren aritmética en inglés (17 × 23) y en chino (12 + 19) y una pregunta en japonés sobre la capital de Japón.
- Razonamiento aritmético básico en modo sin razonamiento explícito: las comprobaciones se ejecutaron con `reasoning_effort` fijado a `no_think` en `chat_template_kwargs`.
- Etiquetas think en la plantilla de chat, mediadas por `chat_template_kwargs` y `reasoning_effort`.
- Tool calling y function calling: el base Hy4.1-flash los soporta, pero el autor indica explícitamente que no se han probado en estas builds.
- Modo de visión: disponible en el repositorio de origen mediante proyectores opcionales, no incluido ni probado en esta release.
- Descodificación especulativa: borradores DFly disponibles en el origen, no probados aquí.
- La edición CHiPS busca reducir el rechazo de peticiones, pero no se han medido tasas de rechazo en estas cuantizaciones.

## Casos de uso

- Atención al cliente multilingüe en inglés, japonés y chino: el modelo puede gestionar conversaciones en los tres idiomas soportados; las pruebas del autor confirman respuestas correctas en cada uno de ellos, aunque no se han validado contextos largos.
- Generación de código en pipelines de CI/CD: al heredar el soporte de tool calling del base Hy4.1-flash, puede integrarse en flujos con function calling, siempre que se valide previamente el comportamiento de la variante editada.
- Investigación sobre estrategias de reducción de rechazos: la variante CHiPS permite comparar tramas de rechazo y utilidad frente al cuantizado GSQ-RCO sin editar, conservando el 99,58 %-99,97 % de la fuerza de edición.
- Despliegue en hardware económico con llama.cpp: el build IQ2_XXS ocupa 44,41 GB de backbone y 171,13 GB con Engram, y el ejemplo del autor usa offload de expertos enrutados a CPU (`--cpu-moe`), lo que permite ejecutarlo en máquinas con poca VRAM.
- Experimentación en entornos de investigación con GPU consumer: las builds de menor bpw (2,25 y 2,75) facilitan pruebas reproductibles en una sola máquina mediante `llama-server` con `--jinja`.
- Evaluación de cuantizaciones con importance matrix: al re-encodear solo 17 tensiones con la imatrix de bartowski, el repositorio sirve como caso de estudio de preservación de ediciones bajo cuantización y de verificación por SHA-256.
- Prototipado de asistentes con razonamiento controlado: el soporte de `reasoning_effort=no_think` permite desactivar el razonamiento explícito para obtener respuestas directas en aplicaciones interactivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor solo reporta tres comprobaciones cortas de carga y generación en una Colab A100 con el Engram BF16, decodificación greedy y `reasoning_effort` a `no_think`: aritmética 17 × 23 en inglés, 12 + 19 en chino y la capital de Japón en japonés. También advierte que las tasas de rechazo, la perplejidad y la longitud de razonamiento de la release anterior se midieron sobre una cuantización distinta y no se han reproducido en estas builds.

## Requisitos de hardware

- VRAM estimada: el backbone más pequeño (IQ2_XXS) requiere 44,41 GB y el mayor (Q3_K_S) 68,67 GB; con el Engram BF16 obligatorio de 126,72 GB el total va de 171,13 GB a 195,39 GB en decimal.
- GPU recomendadas: no hay datos específicos del autor; por tamaño, un despliegue completo requiere varias A100/H100 de 80 GB o un H200, y el ejemplo de arranque está pensado para offload parcial.
- GPU consumer: no cabe de forma completa, pero permite ejecución híbrida offloadando los expertos enrutados a CPU con `--cpu-moe` y caché MoE (`--moe-cache-mib 12288`); no se especifican qué modelos consumer concretos lo soportan.
- Opciones de despliegue: llama.cpp con soporte de Hy4.1-flash y `--ple` (commit 96585a55b40f7262bffabb0093e13ed3de24f4e7), usar `llama-server`; vLLM, Ollama y TGI no aparecen documentados para este repositorio.
- Parámetros de inferencia del ejemplo: `-ngl 99`, `-fa on`, `--jinja`, `-c 2048`, `-np 1`, `--no-warmup`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizaciones | Licencia | Notas |
|---|---|---|---|---|---|
| Kujirachan/Hy4.1-flash-GSQ-RCO-CHiPS-Abliterated-GGUF | 63,36 B (MoE) | no disponible | IQ2_XXS, IQ2_S, Q2_K_XL, Q3_K_S | Tencent Hy License 1.0 | Edición CHiPS en 17 tensiones; requiere Engram BF16 |
| ISTA-DASLab/Hy4.1-flash-GSQ-RCO-GGUF | 63,36 B (MoE) | no disponible | builds GSQ-RCO de origen | Tencent Hy License 1.0 | Fuente sin editar; misma cuantización base |
| Kujirachan/Hy4.1-flash-CHiPS-Abliterated-GGUF | 63,36 B (MoE) | no disponible | no disponible | Tencent Hy License 1.0 | Release anterior basada en AngelSlim; Engram distinto |
| tencent/Hy4.1-flash | no disponible | no disponible | BF16 (original) | Tencent Hy License 1.0 | Modelo base original de Tencent |

No se indica en la información disponible qué modelo original (AngelSlim frente a GSQ-RCO) ofrece mejor perplejidad, tasa de rechazo o longitud de razonamiento, por lo que la comparativa cuantitativa entre builds no está disponible.

## Limitaciones y advertencias

- Restricciones de licencia: Tencent Hy License 1.0, categoría `other`; el autor remite a la sección 10 de la licencia, sin detallar aquí las cláusulas de uso comercial.
- Modificación no oficial: Tencent e ISTA-DASLab no la hicieron ni la respaldan; se deslinda la responsabilidad en NOTICE y LICENSE.
- Sesgos y seguridad: el autor advierte que el modelo puede responder a peticiones que el original rechazaría y que los resultados pueden ser dañinos, ofensivos o inexactos; se recomienda aplicar salvaguardas en despliegues de usuario final.
- Riesgo de alucinación: no se han medido perplejidad ni benchmarks de precisión en estas builds.
- Cobertura de pruebas muy limitada: solo tres pruebas cortas de carga y generación, con greedy decoding; no se han probado visión, descodificación especulativa, tool calling ni contextos largos.
- Retención de edición: las cifras (99,58 %-99,97 %) miden la fuerza de la edición, no la precisión ni la tasa de rechazo.
- Dependencia de dos archivos: sin el Engram BF16 de 126,72 GB el modelo no arranca; no es intercambiable con el Engram de la release AngelSlim.
- Idiomas: solo inglés, japonés y chino; sin cobertura documentada de español.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta, sin validación de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Kujirachan/Hy4.1-flash-GSQ-RCO-CHiPS-Abliterated-GGUF
- Repositorio de origen (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Hy4.1-flash-GSQ-RCO-GGUF
- Modelo base de Tencent: https://huggingface.co/tencent/Hy4.1-flash
- Release anterior CHiPS Abliterated: https://huggingface.co/Kujirachan/Hy4.1-flash-CHiPS-Abliterated-GGUF
- Commit de llama.cpp con soporte Hy4.1-flash y `--ple`: https://github.com/ggml-org/llama.cpp/commit/96585a55b40f7262bffabb0093e13ed3de24f4e7
- Importance matrix de bartowski: https://huggingface.co/bartowski/Hy4.1-flash-GGUF/blob/4f4b40828727616c0a47fd9d5ae2ab2e5484c03b/Hy4.1-flash-imatrix.gguf
- Documentación de CHiPS: https://balaena01.github.io/chips-steering/
- Revisión fijada de la fuente: https://huggingface.co/ISTA-DASLab/Hy4.1-flash-GSQ-RCO-GGUF/tree/e19a28a9bebfb9e64c188b22f7bb35fc303815a8
