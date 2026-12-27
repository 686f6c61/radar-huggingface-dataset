# executionakata/Qwen4-35B-A3B-ja-kit

## Resumen

Qwen4-35B-A3B-ja-kit es un kit de artefactos ligeros publicados por el usuario executionakata para adaptar el modelo base Qwen/Qwen4-35B-A3B a japonés. No se trata de un conjunto completo de pesos del modelo, sino de una colección de cabezales de salida en formato GGUF (familia Strata), adaptadores LoRA, sondas calibradas en `.npz`, tablas de `logit_bias` en tiempo de ejecución y scripts de línea de comandos. La versión 0.6.0 se centra en eliminar fugas de chino (`no-zh-leak`) mediante la anulación de 53.510 filas del vocabulario (248K filas verificadas) y añade 18 palabras chinas adicionales respecto a versiones previas.

El modelo base es un MoE de la familia Qwen4 con 35B de parámetros totales y aproximadamente 3B activos, según la nomenclatura `35B-A3B`. El kit está pensado para usarse junto con los repositorios hermanos de GGUF completos (por ejemplo, `Qwen4-35B-A3B-JA-SelfCleanV2-u65-GGUF`), que contienen los pesos cuantizados en 9 niveles (`UD-Q4_K_S` a `UD-Q8_K_XL`) para `llama.cpp`, LM Studio y Ollama. La licencia declarada es Apache-2.0 y los idiomas soportados son japonés e inglés.

Su relevancia estriba en que aborda un problema conocido de los modelos Qwen en tareas en japonés: la contaminación del vocabulario de salida por token chinos. El kit proporciona cabezales de salida Q8_0 (515,32 MiB) para los perfiles `coding` y `novel`, tanto en versión estándar como en la variante sin censura `SC117`, con sondas de detección de bucle (`lp1` AUROC 0.999982 y 0.999991) y un script de fusión de LoRA sobre GGUF con redondeo estocástico `Q8_0`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (modelo base Qwen4-35B-A3B); el kit es un conjunto de artefactos sobre el base |
| Parametros totales | 35B (segun nomenclatura del base `Qwen4-35B-A3B`); tamaño exacto no disponible |
| Parametros activos | A3B, aproximadamente 3B activos (segun nomenclatura del base) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Cabezales en Q8_0 (515,32 MiB) y Q6_K (397,85 MiB); los GGUF hermanos cubren UD-Q4_K_S a UD-Q8_K_XL, IQ2_S a IQ3_S y Q4_K_S |
| Idiomas soportados | `ja`, `en` |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (cabezales y kits), `.npz` (sondas), LoRA F32 rank-1 compatible con `llama.cpp` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un mezcla de expertos (MoE) de 35B parámetros con unos 3B activos, de la familia Qwen4. El kit en sí no es un modelo entrenado de cero: se compone de cabezales de salida Strata (`output-head-*.gguf`) que sustituyen parcialmente el `lm_head` original para restringir la generación a japonés e inglés, un adaptador LoRA `F32` de rango 1 operable en `llama.cpp`, y sondas calibradas de detección de bucles en `.npz` (37 KiB). La versión 0.6.0 añade un CLI de fusión de LoRA sobre GGUF (`merge_lora_gguf.py`) que soporta reordenamiento de vectores GDN de Qwen4, redondeo estocástico `Q8_0` y guardas de colisión.

En el plano de entrenamiento, la model card no detalla el número de tokens del base ni la composición del dataset. El kit emplea técnicas sin entrenamiento (`v0.5.0`) y entrenadas (`v0.6.0`): la anulación de filas del vocabulario mediante una lista negra de 53.510 tokens (con 252 prefijos UTF-8 estáticos) verifica las 248K filas completas, y los cabezales incorporan `Allowlist` invertida para cerrar rutas alternativas de fuga hacia el chino. Se dispone de presets de `logit_bias` en tiempo de ejecución (`ja-strict`, `ja-zh-only`, `ja-novel`) con 53.510 términos.

## Capacidades

- Generación de texto y conversación en japonés e inglés sobre el modelo base.
- Ajuste fino ligero mediante adaptador LoRA F32 de rango 1 y fusión directa sobre GGUF con `merge_lora_gguf.py`.
- Cabezales especializados por perfil: `coding` (generación de código) y `novel` (prosa y ficción).
- Reducción de fugas al chino (`no-zh-leak`) mediante anulación de filas y `logit_bias` en tiempo de ejecución.
- Detección de bucles mediante sondas calibradas (Paired Loop-Invariant, AUROC reportado).
- Compatibilidad con `llama.cpp`, LM Studio y Ollama mediante los repositorios hermanos de GGUF completos.
- Variante sin censura `SC117` y `CHiPS-Abliterated` para casos que requieren replicar texto sin rechazos del modelo base.
- Soporte de cuantización amplio gracias a los GGUF hermanos (de `IQ2_S` a `UD-Q8_K_XL`).

## Casos de uso

- Aplicaciones japonesas con garantía de no contaminación por chino: sustituir el `lm_head` con el cabezal `Self Clean v2 u65` y aplicar `logit_bias` de `ja-strict` para forzar que las respuestas eviten vocabulario chino.
- Asistentes de código en japonés: usar la variante `coding` con `UD-Q4_K_S` o superior para completado de código con instrucciones en japonés, reduciendo el riesgo de salida en idioma incorrecto.
- Generación literaria y prosa en japonés: perfil `novel` con cabezal específico y la lista `ja-novel` para permitir ciertas palabras chinas solo cuando la tarea lo exija.
- Investigación reproducible sobre mitigación de fuga lingüística: las sondas `probe_v060_*.npz` y los scripts permiten replicar la evaluación de bucles y la composición del vocabulario anulado.
- Fine-tuning ligero sobre `llama.cpp`: aplicar el LoRA rank-1 F32 a pesos GGUF cuantizados para adaptar el modelo a un dominio concreto sin servidor GPU.
- Despliegue local en estación de trabajo con Ollama o LM Studio: los GGUF hermanos `UD-Q4_K_S` y `UD-Q4_K_XL` permiten inferencia sin API externa para prototipos y notebooks locales.
- Experimentación con modelos sin censura: variante `SC117` para tareas de filtrado de contenido o análisis que requieren que el modelo no rehúse producir texto marcado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para el modelo base ni para los cabezales del kit en la model card. Sí se reportan métricas internas de las sondas:

| Métrica | Valor reportado |
|---|---|
| Paired Loop-Invariant `lp1` AUROC (Coding, estándar) | 0.999982 |
| Paired Loop-Invariant `lp1` AUROC (Coding, SC117) | 0.999991 |
| `code_in_ja` p95 (SC117 Coding) | 0.4194 |
| Filas del vocabulario anuladas | 53.510 (de 248K verificadas) |
| Prefijos UTF-8 estáticos | 252 |
| Palabras chinas añadidas en v0.6.0 | 18 |

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada para los cabezales del kit. Como referencia aproximada para el modelo base de 35B totales y 3B activos, la VRAM depende del GGUF seleccionado (desde `IQ2_S` hasta `UD-Q8_K_XL`); la model card no incluye cifras.
- GPU recomendadas: no disponible. Para un MoE de 35B totales suele requerirse GPU con al menos 24 GB para cuantizaciones bajas y 48-80 GB para cuantizaciones altas, pero es una estimación no verificada con datos del autor.
- Compatibilidad con consumer GPU: los repositorios hermanos incluyen `UD-Q4_K_S` e `IQ2_S`, lo que permitiría en principio cargar en GPUs tipo RTX 4090 (24 GB) o superiores; no disponible con confirmación del autor.
- Opciones de despliegue: `llama.cpp`, LM Studio y Ollama (según la model card para el repositorio completo); el kit en sí se integra con `llama.cpp` y los scripts `merge_lora_gguf.py`, `generate_ban_list.py`, `build_conditional_head.py`, `extract_probe.py` y `patch_lm_head_ja.py`.
- Latencia y throughput: no disponibles. Las sondas reportan AUROC y un p95 de 0.4194 para `code_in_ja`, pero no hay datos de tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / ~3B activos | No disponible | Apache-2.0 | HF | Modelo base sin ajuste japonés ni control de fuga al chino |
| Qwen4-35B-A3B-ja-kit | Artefactos sobre el base | No disponible | Apache-2.0 | HF y GitHub | Kit de cabezales, LoRA, sondas y `logit_bias` |
| Qwen4-35B-A3B-JA-SelfCleanV2-u65-GGUF | 35B / ~3B activos | No disponible | Apache-2.0 (heredada) | HF | GGUF completos en 9 cuantizaciones para LM Studio/Ollama |
| Qwen4-35B-A3B-ja-coding-GGUF (v0.5.0) | 35B / ~3B activos | No disponible | Apache-2.0 | HF | Variante sin entrenamiento con foco en código |

## Limitaciones y advertencias

- El kit no contiene los pesos completos del modelo: requiere emparejarlo con los GGUF hermanos (`*-SelfCleanV2-u65-GGUF` y similares) y con los perfiles adecuados (`coding` o `novel`).
- El recuento de parámetros indicado por Hugging Face está sin verificar; las cifras de 35B y 3B provienen de la nomenclatura del modelo base, no de una medición explícita.
- No hay datos publicados de benchmarks estándar (MMLU, HumanEval, GSM8K) ni de latencia o throughput.
- La anulación de 53.510 filas del vocabulario puede eliminar tokens legítimos para contextos técnicos o nombres propios en japonés; conviene revisar las listas de bloqueo.
- Las variantes `SC117` y `CHiPS-Abliterated` eliminan censura: su uso conlleva responsabilidad legal y ética del operador.
- El modelo base puede presentar sesgos y alucinaciones; el kit no reporta evaluación específica de sesgo ni de seguridad.
- El soporte lingüístico declarado se limita a `ja` y `en`; no hay garantías para otros idiomas.
- La documentación original está en japonés y en inglés; el kit no incluye documentación en castellano.
- Licencia Apache-2.0 permite uso comercial del kit, pero las condiciones reales dependen además de la licencia del modelo base `Qwen/Qwen4-35B-A3B`, no detallada en la información proporcionada.

## Enlaces

- Hugging Face del kit: https://huggingface.co/executionakata/Qwen4-35B-A3B-ja-kit
- GitHub del proyecto: https://github.com/executionakata/Qwen4-35B-A3B-ja-kit
- GGUF hermano estándar: https://huggingface.co/executionakata/Qwen4-35B-A3B-JA-SelfCleanV2-u65-GGUF
- GGUF hermano sin censura SC117: https://huggingface.co/executionakata/Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-GGUF
- GGUF GSQ-RCO estándar: https://huggingface.co/executionakata/Qwen4-35B-A3B-JA-SelfCleanV2-u65-GSQ-RCO-GGUF
- GGUF GSQ-RCO sin censura: https://huggingface.co/executionakata/Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-GSQ-RCO-GGUF
- Strata estándar: https://huggingface.co/executionakata/Qwen4-35B-A3B-JA-SelfCleanV2-u65-Strata
- Strata sin censura: https://huggingface.co/executionakata/Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-Strata
- CHiPS-Abliterated: https://huggingface.co/executionakata/Qwen4-35B-A3B-CHiPS-JA-SelfCleanV2-u65-GGUF
- Track A coding v0.5.0: https://huggingface.co/executionakata/Qwen4-35B-A3B-ja-coding-GGUF
- Track B Heretic v0.5.0: https://huggingface.co/executionakata/Qwen4-35B-A3B-Heretic-v2-ja-chat-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
