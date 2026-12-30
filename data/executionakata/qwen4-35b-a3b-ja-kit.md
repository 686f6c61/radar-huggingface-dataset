# executionakata/Qwen4-35B-A3B-ja-kit

## Resumen
Qwen4-35B-A3B-ja-kit es un conjunto de artefactos ligeros de optimizacion para el idioma japones construido sobre el modelo base Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de la familia Qwen4. Lo publica el usuario executionakata en Hugging Face bajo licencia Apache 2.0, con version v0.6.1 publicada el 6 de diciembre de 2026 y actualizada el 29 de diciembre de 2026.

No se trata de un modelo completo, sino de un kit de componentes para llama.cpp: seis cabezas de salida (output head) en formato Strata Q8_0 de 515,32 MiB cada una, seis LoRA F32 de rango 1 de 0,96 MiB, tres sondas en formato .npz de 37 KiB y scripts CLI sincronizados con cinco presets de logit_bias. El objetivo declarado es la adaptacion al japones sin fuga de chino (tag no-zh-leak), cubriendo variantes con y sin censura (SC117, Heretic-v2), y se evalua mediante pruebas de loop-invariant AUROC, perplejidad en novela japonesa y ejecucion de codigo y tool calling.

Es relevante para desarrolladores que despliegan Qwen4-35B-A3B en llama.cpp, LM Studio u Ollama y necesitan reforzar el rendimiento en japones sin reentrenar el modelo completo, aplicando LoRA de rango 1 o sustituyendo la cabeza de salida. El repositorio ocupa 9,2 GB y acumula 1945 descargas.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) segun tags; transformer no detallado |
| Parametros totales | 35B nominales segun nomenclatura del modelo base (recuento sin verificar) |
| Parametros activos | 3B nominales segun nomenclatura A3B del modelo base (sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Strata Q8_0 (cabezas de salida); LoRA F32 rango 1; GGUF en repositorios hermanos |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cabezas Strata y LoRA), .npz (sondas) |

## Arquitectura y entrenamiento
El kit se distribuye sobre Qwen/Qwen4-35B-A3B, un modelo MoE segun los tags del repositorio, sin que la model card proporcione detalles de arquitectura interna, numero de capas, dimensiones ni composicion del dataset de entrenamiento. El ajuste se realiza en dos vias: LoRA de rango 1 en F32 compatible con la opcion `--lora` de llama.cpp y cabezas de salida Strata Q8_0 independientes que incorporan 53.534 filas puestas a cero, con proteccion de prefijos UTF-8 de la primera division JIS (135 de 142 entradas) y diez palabras en modo zh_soft.

Las variantes cubren tres bases: Stock (Unsloth sin reentrenar, compatible con Unsloth Dynamic 3.5), Self Clean v2 u65 y SC117 sin censura. Las cabezas reportan AUROC de loop-invariant lp1/lp2 entre 0,999969 y 0,999985, validacion de 248K con bad=0, KL de codigo de 0,00077 en la variante stock y perplejidad de novela japonesa de 28,400 en Self Clean v2 u65, con 0,37 a 0,43 palabras inglesas por 1000 caracteres. Las sondas .npz almacenan la estructura paired loop-invariant y el segundo momento activo v_j = E[h_j²].

## Capacidades
- Generacion de texto en japones e ingles con supresion de fuga de caracteres chinos.
- Ejecucion y generacion de codigo: la variante SC117 reporta HumanEval 245/250 y 602-606 de 620 ejercicios en cinco rondas externas.
- Tool calling: 120 de 120 llamadas correctas en las variantes stock y SC117.
- Aplicacion de LoRA de rango 1 mediante `--lora` sin parchear el GGUF base.
- Sustitucion de la cabeza de salida (lm-head) en llama.cpp con precision Q8_0.
- Control de sesgo de logits con cinco presets incluidos.
- Variante sin censura (SC117 / Heretic-v2) para generacion sin filtros.
- Generacion de prosa japonesa evaluada por perplejidad y tasa de fuga inglesa.

## Casos de uso
- Generacion de novela y prosa en japonés: las cabezas `novel` reducen la fuga a chino y controlan el uso de inglés (0,37-0,43 por 1000 caracteres), lo que las hace adecuadas para pipelines editoriales largos.
- Asistentes de programación en japones: la variante SC117 obtiene 245/250 en HumanEval y 604/620 en pruebas externas, útil para completar código y documentación en japonés.
- Integración de tool calling en agentes: 120/120 llamadas correctas permiten usar el el modelo en flujos de automatización con funcionamiento de herramientas.
- Despliegue local con llama.cpp, LM Studio u Ollama: los LoRA de 0,96 MiB se aplican sin recompilar y sin reentrenar, ideal para equipos que ya sirven Qwen4-35B-A3B.
- Personalización de modelos GGUF ya cuantizados: la cabeza Q8_0 se instala en GGUF existentes para reforzar japonés sin modificar otros pesos.
- Evaluación de calidad lingüística: las sondas .npz y los AUROC permiten comparar variantes antes de desplegar en producción.
- Generación creativa sin restricciones: la variante SC117 elimina filtros para casos de ficción adulta o textos sensibles.

## Benchmarks y rendimiento
| Modelo / variante | Metrica | Resultado |
|---|---|---|
| Stock base | AUROC lp1/lp2 | 0,999980 / 0,999985 |
| Stock base | Ejecución externa (5 rondas) | 606/620 (97,7%) |
| Stock base | ToolCall | 120/120 |
| Stock base | KL de código | 0,00077 |
| Self Clean v2 u65 | AUROC lp1/lp2 | 0,999982 / 0,999982 |
| Self Clean v2 u65 | eval_v060 | 39/46 (84,8%, F=0) |
| Self Clean v2 u65 | Ejecución externa | 602/620 (97,1%) |
| Self Clean v2 u65 | PPL novela ja | 28,400 |
| Self Clean v2 u65 | EN/1k caracteres | 0,43 |
| SC117 u65 | AUROC lp1/lp2 | 0,999969 / 0,999979 |
| SC117 u65 | Ejecución externa | 604/620 (97,4%) |
| SC117 u65 | HumanEval | 245/250 |
| SC117 u65 | ToolCall | 120/120 |
| SC117 u65 | EN/1k caracteres | 0,37 |

No hay tabla comparativa contra MMLU, GSM8K u otros benchmarks estándar en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible; el kit solo contiene cabezas de 515,32 MiB y LoRA de 0,96 MiB, no los pesos completos.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; depende del GGUF base Qwen4-35B-A3B y de su cuantización.
- Opciones de despliegue: llama.cpp (soporte de `--lora` y cabeza Strata), LM Studio, Ollama y las variantes GGUF de los repositorios hermanos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-ja-kit (este) | 35B MoE (nominal, sin verificar) | no disponible | Apache 2.0 | Kit de adaptación ja, cabezas y LoRA |
| Qwen/Qwen4-35B-A3B | 35B MoE (nominal) | no disponible | no disponible | Modelo base sin adaptación ja |
| Variantes GGUF hermanas de executionakata | 35B MoE (nominal) | no disponible | Apache 2.0 | GGUF completos con cuantizaciones UD-Q4_K_S a UD-Q8_K_XL y GSQ-RCO |
| Modelos ja comparables | no disponible | no disponible | no disponible | No hay referencias en la información disponible |

## Limitaciones y advertencias
- El recuento de parámetros no está verificado y no debe inferirse tamaño de pesos ni VRAM a partir de él.
- No se ofrecen datos de contexto máximo, MMLU ni benchmarks estándar para comparar con modelos generalistas.
- La variante SC117 / Heretic-v2 elimina la censura; requiere revisión de uso y cumplimiento en producción.
- Los LoRA no deben aplicarse sobre GGUF que ya lleven la cabeza incorporada, según advierte la propia model card.
- El modelo base es un MoE de 35B nominales; los requisitos reales de memoria dependen de la cuantización del GGUF, no incluido en este repositorio.
- La licencia Apache 2.0 cubre los artefactos del kit, pero conviene verificar la licencia del modelo base antes de uso comercial.
- La documentación y los benchmarks están redactados por el autor sin validación externa publicada.

## Enlaces
- Hugging Face: https://huggingface.co/executionakata/Qwen4-35B-A3B-ja-kit
- GitHub: https://github.com/executionakata/Qwen4-35B-A3B-ja-kit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF Self Clean v2 u65 estándar: https://huggingface.co/executionakata/Qwen4-35B-A3B-JA-SelfCleanV2-u65-GGUF
- GGUF SC117 sin censura: https://huggingface.co/executionakata/Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-GGUF
- GGUF GSQ-RCO estándar: https://huggingface.co/executionakata/Qwen4-35B-A3B-JA-SelfCleanV2-u65-GSQ-RCO-GGUF
- GGUF GSQ-RCO SC117: https://huggingface.co/executionakata/Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-GSQ-RCO-GGUF
- Strata estándar: https://huggingface.co/executionakata/Qwen4-35B-A3B-JA-SelfCleanV2-u65-Strata
- Strata SC117: https://huggingface.co/executionakata/Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-Strata
- GGUF CHiPS-Abliterated: https://huggingface.co/executionakata/Qwen4-35B-A3B-CHiPS-JA-SelfCleanV2-u65-GGUF
- GGUF coding v0.5.0: https://huggingface.co/executionakata/Qwen4-35B-A3B-ja-coding-GGUF
- GGUF Heretic-v2 chat v0.5.0: https://huggingface.co/executionakata/Qwen4-35B-A3B-Heretic-v2-ja-chat-GGUF
