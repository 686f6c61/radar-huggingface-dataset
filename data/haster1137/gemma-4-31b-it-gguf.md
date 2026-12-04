# Haster1137/gemma-4-31B-it-GGUF

## Resumen

Gemma-4-31B-it-GGUF es una cuantización en formato GGUF del modelo Gemma 4 de 31 mil millones de parámetros en su variante instruction-tuned, publicada por el usuario Haster1137. La model card lo etiqueta explícitamente como "abliterated" y "uncensored", lo que indica que se ha aplicado una técnica de abliteración (eliminación de la dirección de rechazo en el espacio de activaciones) para reducir las negativas del modelo ante peticiones que el modelo original rechazaría.

El repositorio contiene un único archivo de pesos en cuantización Q8_0 de 32,6 GB, pensado para ejecutarse con llama.cpp (llama-server) con una ventana de contexto configurada de 8192 tokens en el ejemplo de uso. El modelo base declarado es el propio repositorio (relación "quantized"), sin que la model card enlace al Gemma 4 original de Google DeepMind.

La relevancia de esta ficha es doble: por un lado documenta una cuantización Q8 de un modelo de ~30,7 mil millones de parámetros (según los safetensors del repo base), y por otro advierte de que se trata de una modificación no oficial de pesos con fines de desbloqueo de contenido, lo que tiene implicaciones claras de licencia, seguridad y trazabilidad para uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4, segun el nombre del modelo; detalles no disponibles en la model card) |
| Parametros totales | 30.697.345.596 (~30,7 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens en el ejemplo de uso; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Q8_0 (unico archivo publicado) |
| Idiomas soportados | en (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card no aporta información sobre la arquitectura interna más allá del nombre "gemma-4" y la etiqueta "text-generation". Por el nombre y el tamaño se infiere un transformer decoder-only de ~31B parámetros, pero no se documentan número de capas, dimensión oculta, mecanismo de atención (global/local, GQA, etc.) ni si incorpora innovaciones como atención lineal o decodificación especulativa. Tampoco se detallan los datos de entrenamiento del modelo base (número de tokens, composición del corpus, fases de RLHF/DPO) ni el proceso exacto de abliteración aplicado.

Lo único verificable es que el repositorio es una cuantización Q8_0 del modelo base declarado, con relación "quantized", y que las etiquetas "abliteration" y "uncensored" indican una modificación de los pesos orientada a eliminar el comportamiento de rechazo. No se especifica qué capas se modificaron, con qué dataset de direcciones de rechazo se calculó el vector de abliteración ni si se preservaron las capacidades originales tras la intervención.

## Capacidades

- Generación de texto conversacional en inglés (pipeline text-generation, tag "conversational").
- Modo instruction-tuned heredado del sufijo "-it" del modelo base.
- Comportamiento "uncensored": menor probabilidad de rechazar peticiones que el modelo original rechazaría, según la etiqueta del autor.
- Compatibilidad con endpoints (tag "endpoints_compatible") para despliegue vía API.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: la model card solo declara inglés; no se documentan otros idiomas.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Experimentación en investigación sobre alineación y abliteración: el modelo permite estudiar cómo cambia la distribución de respuestas al eliminar la dirección de rechazo, comparando con el Gemma 4 original en tareas controladas.
- Generación creativa sin filtros: escritura de ficción, guiones o narrativa con temáticas sensibles que el modelo base tendería a rechazar, ejecutado localmente con llama.cpp.
- Despliegue local en estación de trabajo: con 32,6 GB en Q8_0 requiere una GPU con al menos ~34-36 GB de VRAM o ejecución en CPU con RAM suficiente; útil para prototipos offline sin dependencia de la nube.
- Evaluación de robustez y red teaming: banco de pruebas para medir la eficacia de filtros de seguridad externos (guardrails) sobre un modelo deliberadamente desbloqueado.
- Generación de texto en inglés para pipelines de datos sintéticos: producción de corpus de entrenamiento o aumentación de datos donde se busca diversidad estilística y baja tasa de rechazo.
- Servicio de chat local vía llama-server: el ejemplo de la model card levanta una interfaz web en http://localhost:8080 con contexto de 8192 tokens, adecuado para uso personal o interno en una LAN.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para Q8_0: aproximadamente 34-36 GB solo para los pesos, más overhead de contexto KV; con 8192 tokens de contexto el consumo adicional depende de la arquitectura (no documentada).
- GPU recomendadas para Q8_0: A100 40GB, A100 80GB, H100, L40S 48GB, RTX A6000 48GB. No cabe en RTX 4090 (24 GB) ni en RTX 3090 (24 GB) en Q8_0.
- Para consumer GPU sería necesario re-cuantizar a Q4_K_M (~18-19 GB) o Q5_K_M, lo que sí cabría en una RTX 4090/3090 con contexto reducido.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli), Ollama (importando el GGUF), y cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa para este formato.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma-4-31B-it-GGUF (este) | ~30,7B | 8192 (ejemplo) | apache-2.0 | GGUF Q8_0 | Abliterado/uncensored, solo inglés declarado |
| Gemma 4 31B-it original | ~30,7B | no disponible | licencia Gemma (no verificada aquí) | safetensors | Modelo base alineado; no se enlaza en la card |
| Alternativas de ~30B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de información suficiente para comparar rendimiento (benchmarks) con alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo modificado no oficial: la abliteración altera los pesos del Gemma 4 original; no hay garantía de que se preserven las capacidades de razonamiento, código o matemáticas del modelo base.
- Riesgo elevado de contenido dañino: al estar etiquetado como "uncensored", puede generar contenido que el modelo original rechazaría; requiere guardrails externos en cualquier despliegue expuesto a usuarios.
- Sesgos: no documentados, pero hereda los del modelo base (no especificados en la card).
- Alucinación: no se han publicado evaluaciones de factualidad tras la abliteración; se espera un comportamiento similar o peor que el base.
- Idioma: solo se declara inglés; el rendimiento en castellano no está verificado y probablemente sea inferior.
- Licencia: la card declara apache-2.0, pero al derivar de Gemma 4 conviene verificar los términos reales del modelo base de Google antes de uso comercial; la declaración del autor puede no ser vinculante.
- Contexto: el ejemplo usa 8192 tokens, pero no se confirma el contexto nativo del modelo base; no asumir ventanas mayores sin probar.
- Trazabilidad: el modelo base declarado es el propio repositorio (referencia circular), lo que dificulta auditar el origen exacto de los pesos.
- Producción: no recomendado para aplicaciones de cara al público sin revisión legal y de seguridad; sin benchmarks publicados no hay evidencia de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/Haster1137/gemma-4-31B-it-GGUF
- Repositorio base declarado: https://huggingface.co/Haster1137/gemma-4-31B-it-GGUF (referencia circular en la model card)
- llama.cpp (runtime recomendado por la card): https://github.com/ggml-org/llama.cpp
- No se han encontrado en la información proporcionada papers, blogs, demos ni repos adicionales.
