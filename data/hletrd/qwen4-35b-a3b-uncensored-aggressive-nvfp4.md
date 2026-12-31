# hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-NVFP4

## Resumen

Qwen4-35B-A3B-Uncensored-Aggressive-NVFP4 es una cuantizacion en NVFP4 (FP4 de 4 bits con escalado de bloque) del modelo MoE Qwen4-35B-A3B, publicada por el usuario hletrd sobre el checkpoint base de Qwen. El autor aplica un proceso de "abliteration" y eliminacion de censura con un sesgo agresivo en las respuestas, orientado a usos donde los filtros de rechazo del modelo original resultan limitantes. El resultado se distribuye en formato safetensors y tambien en FP4/8-bit segun las etiquetas del repositorio.

El modelo resuelve dos problemas simultaneos: reducir el coste de inferencia de un MoE de 35B parametros totales (3B activos por token) a traves de cuantizacion a 4 bits con NVFP4, y eliminar los comportamientos de rechazo del modelo original. Es relevante ahora porque la cuantizacion FP4 nativa de NVIDIA (NVFP4 / ModelOpt) permite ejecutar modelos de este tamano en GPUs Blackwell con un impacto minimo de calidad, y porque las variantes "uncensored" tienen demanda en entornos de investigacion y despliegue privado.

El acceso esta restringido (gated) en Hugging Face, con licencia Apache 2.0 heredada del modelo base. El repositorio ocupa 46,9 GB y registra 633 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (tag `qwen4_moe`) |
| Parametros totales | 35B (segun nomenclatura del ID; recuento no verificado) |
| Parametros activos | 3B (segun nomenclatura del ID; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (FP4, 4 bits) y 8-bit; formato `modelopt` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modalidad | image-text-to-text (multimodal) |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer con arquitectura Mixture-of-Experts de 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, lo que reduce el coste computacional de decodificacion frente a un modelo denso equivalente. Sobre este base, hletrd aplica una cuantizacion NVFP4 mediante la herramienta ModelOpt de NVIDIA, que representa pesos y activaciones en FP4 con escalado por bloques e incorpora una capa de 8 bits en los tensores mas sensibles.

No se dispone de informacion en el repositorio sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si el proceso de uncensoring/abliteration incluyo fine-tuning adicional (RLHF, DPO o SFT). La etiqueta `abliterated` sugiere una modificacion de los pesos para suprimir direcciones de rechazo, pero no se documenta la metodologia concreta. Tampoco se detalla la estrategia de cuantizacion de la torre de vision, por lo que la calidad del procesamiento multimodal tras la cuantizacion no esta verificada.

## Capacidades

- Generacion de texto multimodal: procesa imagenes y texto (pipeline `image-text-to-text`).
- Razonamiento y generacion de codigo, heredados del modelo base Qwen4-35B-A3B.
- Respuestas sin filtros de rechazo en temas sensible, segun la intencion declarada del autor.
- Soporte de tool calling y function calling: no disponible como dato explicito; se asume el del modelo base sin verificar.
- Capacidades de agente y razonamiento multi-paso: no disponible como dato explicito.
- Multilingue: no disponible como dato explicito.
- Eficiencia por activacion dispersa: al ser MoE, solo ~3B parametros se ejecutan por token, reduciendo el coste de decodificacion.

## Casos de uso

- Investigacion de alineacion y seguridad: el modelo sirve para estudiar el efecto de la abliteracion comparando sus respuestas con las del Qwen4-35B-A3B original, midiendo cambios en tasas de rechazo y calidad en temas sensibles.
- Despliegue privado en entornos con politica de contenido propia: organizaciones que ya aplican sus propios filtros en la capa de aplicacion pueden usar esta variante para evitar rechazos espurios del modelo base en tareas legitimas.
- Analisis de imagenes en pipelines internos: el pipeline image-text-to-text permite describir, etiquetar o extraer informacion de imagenes en flujos de trabajo internos donde el filtrado lo controla la aplicacion.
- Generacion de codigo en produccion: al heredar el Qwen4-35B-A3B con activacion de 3B parametros, ofrece un coste de inferencia bajo por token adecuado para autocompletado o generacion en CI/CD, sujeto a validacion propia del output.
- Redaccion editorial sin friccion: tareas de contenido creativo o tecnico donde los rechazos del modelo estandar interrumpen el flujo, con revision humana posterior.
- Evaluacion comparativa de cuantizaciones: el repositorio permite medir el impacto de NVFP4 en un MoE de 35B frente al base en BF16/FP8, para decidir si la cuantizacion FP4 es aceptable en produccion.
- Red teaming y pruebas de robustez: como modelo generador de casos adversarios en ejercicios de seguridad autorizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con cuantizacion FP4, los pesos de 35B parametros ocuparian del orden de 17-20 GB teoricos (a ~4-4,5 bits por parametro, mas overhead de escalas y capa de 8 bits); el repo ocupa 46,9 GB, lo que sugiere que incluye varias precisiones o tensores no cuantizados. No se puede determinar la VRAM exacta sin ficha tecnica del autor.
- GPUs recomendadas: NVFP4 esta optimizado para GPUs NVIDIA Blackwell (serie B100/B200/RTX 50), que aceleran FP4 nativamente; en arquitecturas anteriores (Hopper H100, Ada RTX 4090) la ejecucion FP4 puede requerir emulacion o no estar soportada por los kernels de ModelOpt, por lo que habria que verificar compatibilidad.
- Consumer GPU: no verificable con datos disponibles; un MoE con 35B totales en FP4 podria acercarse a GPUs consumer de alta VRAM solo con soporte de kernels FP4 y descarga de pesos.
- Opciones de despliegue: vLLM o TensorRT-LLM con soporte de ModelOpt/NVFP4; llama.cpp y Ollama solo si existen convertidores a GGUF para esta cuantizacion (no confirmado); TGI no menciona soporte NVFP4 en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Acceso |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Aggressive-NVFP4 | 35B totales / 3B activos (declarados) | no disponible | NVFP4 / 8-bit | Apache 2.0 | Gated |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | BF16 y otras oficiales | Apache 2.0 | Abierto (segun repo) |
| Otras variantes "uncensored" de modelos Qwen MoE | no disponible | no disponible | GGUF/FP8 habituales | Apache 2.0 tipicamente | Variable |
| Otras cuantizaciones NVFP4 de Qwen4-35B-A3B | 35B / 3B | no disponible | NVFP4 | Apache 2.0 | Variable |

No se dispone de datos de benchmarks ni de fichas de modelos comparables en la informacion proporcionada para comparar rendimiento numerico.

## Limitaciones y advertencias

- El proceso de abliteration y uncensoring busca eliminar los mecanismos de rechazo; es esperable un mayor riesgo de generar contenido sensible, ofensivo o inapropiado, y el autor lo etiqueta explicitamente como "Aggressive".
- Riesgo de alucinacion no cuantificado: la cuantizacion FP4 puede degradar la calidad respecto al base; no hay evaluaciones publicadas que lo midan.
- La cuantizacion de la torre de vision y las capacidades multimodales tras NVFP4 no estan verificadas.
- No se documentan idiomas soportados ni longitud de contexto; no asumir los valores del modelo base sin comprobarlos.
- Licencia Apache 2.0 heredada, pero el acceso es gated: requiere aceptar condiciones en Hugging Face y el autor puede revocar o modificar el acceso.
- El recuento de parametros (35B/3B) proviene de la nomenclatura del ID y no esta verificado; no debe usarse para calcular VRAM sin verificar los pesos reales.
- Uso en produccion desaconsejado sin una capa de filtrado propia y revision humana.
- El modelo tiene 633 descargas y 1 like: comunidad pequena, sin validacion externa significativa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
