# kaiye21/qwen38-27b-sft-ours-178-adaptive-no-subagent-fulltrain-10ep-iter50

## Resumen

Qwen3.8-27B SFT (checkpoint intermedio, paso 50 de 110) es un modelo de generacion de texto resultado de un ajuste fino supervisado (SFT) de parametros completos sobre el backbone de texto Qwen3.8-27B. Lo publica el usuario `kaiye21` en Hugging Face bajo licencia Apache 2.0, con la libreria `transformers` y pesos en `safetensors`.

El entrenamiento se realizo sobre 178 trayectorias seleccionadas sin subagente, con una asignacion adaptativa de cuotas en el pool de rollouts basada en escasez observada y cobertura de clusters de cambios de codigo. Se trata de un checkpoint intermedio dentro de la epoca 5 de una ejecucion planificada de 10 epocas, con contexto de 262.144 tokens y precision BF16.

Su relevancia es la de un artefacto de investigacion reproducible: documenta una receta concreta de SFT a gran contexto sobre un modelo de 27B, con hiperparametros detallados (AdamW, LR pico 5e-6, decaimiento coseno, 15 pasos de warmup) y conserva los 15 tensores MTP (multi-token prediction) sin modificar del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de texto (familia Qwen, tipo `qwen3_5_text`), con cabezales MTP |
| Parametros totales | No disponible (el nombre del modelo indica "27B", dato no verificado en la model card) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (entrenamiento con empaquetado offline) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte del backbone de texto Qwen3.8-27B y conserva los 15 tensores MTP (multi-token prediction) originales sin cambios, lo que sugiere que la arquitectura base incorpora cabezales de prediccion multi-token para decodificacion especulativa o entrenamiento auxiliar. No se detalla en la informacion disponible si la arquitectura es densa o MoE, ni el numero exacto de capas o dimensiones.

El ajuste fino es un SFT de parametros completos en BF16 sobre 178 trayectorias seleccionadas sin subagente, agrupadas en 41 paquetes por epoca. La seleccion reasigno cuotas en el pool de rollouts retenido en funcion de la escasez observada y de la cobertura marginal de clusters de cambios de codigo. La ejecucion emplea 8 GPU con paralelismo TP 2, CP 4, PP 1 y DP 1, batch global 4 con micro-batch 1, AdamW con weight decay 0,01 y clipping 3,0, LR pico 5e-6 con minimo 5e-7, decaimiento coseno y 15 pasos de warmup. El checkpoint corresponde al paso de optimizador 50 de 110 (epoca 5 de 10, con 11 pasos planificados por epoca); la perdida de entrenamiento en el paso 50 fue 0,685206 y el LR en ese paso 3,65381e-06. La validacion esta desactivada.

## Capacidades

- Generacion de texto conversacional en formato de chat (`pipeline_tag: text-generation`, etiqueta `conversational`).
- Ajuste orientado a tareas de codigo y cambios de codigo, segun la descripcion de la seleccion de datos (cobertura de clusters de cambios de codigo).
- Contexto largo de hasta 262.144 tokens, adecuado para repositorios y conversaciones extensas.
- Soporte de prediccion multi-token (MTP) heredado del modelo base mediante los 15 tensores conservados.
- Compatibilidad con endpoints (`endpoints_compatible` en las etiquetas).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades de vision o audio: no disponibles (modelo de texto).

## Casos de uso

- Asistencia de programacion en contextos de repositorio completo: el modelo admite 262.144 tokens de contexto, lo que permite cargar multiples ficheros y mantener conversaciones largas sobre ellos en un unico prompt.
- Revision de cambios de codigo (code review): el entrenamiento se centro en trayectorias con clusters de cambios de codigo, por lo que el modelo puede usarse para analizar diffs y proponer mejoras en pipelines de integracion continua.
- Evaluacion de recetas de SFT: al documentar hiperparametros y datos de forma detallada, sirve como referencia reproducible para investigar asignacion adaptativa de cuotas en datos de ajuste.
- Experimentacion con decodificacion especulativa: los tensores MTP conservados permiten probar tecnicas de prediccion multi-token en inferencia con `transformers`.
- Generacion conversacional de texto en tareas tecnicas: la etiqueta `conversational` y el pipeline de generacion de texto lo habilitan para asistentes de documentacion tecnica.
- Base para ajustes posteriores: al ser un checkpoint intermedio con licencia Apache 2.0, puede emplearse como punto de partida para continuar el entrenamiento o aplicar DPO/RLHF adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El tamano del repositorio es de 54,7 GB en safetensors (precisamente BF16), lo que orienta a un modelo de aproximadamente 27.000 millones de parametros; en BF16 la inferencia requeriria del orden de 54 GB de VRAM mas overhead de KV cache, y en cuantizacion de 8 bits o 4 bits se reduciria aproximadamente a la mitad o a un cuarto, respectivamente. Estos valores son estimaciones a partir del tamano del repo y no datos confirmados por el autor.
- GPU recomendadas: no especificadas por el autor. Por tamano, un despliegue en BF16 encajaria en A100 80 GB, H100 80 GB o configuraciones multi-GPU; en cuantizacion 4 bits podria caber en una RTX 4090 de 24 GB, aunque no hay confirmacion.
- Cabe en GPU de consumo: no confirmado; probablemente solo con cuantizacion agresiva.
- Opciones de despliegue: `transformers` (libreria declarada), con posible compatibilidad con vLLM, TGI o llama.cpp si se generan pesos GGUF, no documentado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparativas con otros modelos ni datos de rendimiento que permitan contrastar con alternativas de la misma categoria.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 50 de 110, epoca 5 de 10): no representa el modelo final entrenado y su calidad puede ser inferior a la del checkpoint completo.
- La validacion esta desactivada durante el entrenamiento, por lo que no hay metricas de generalizacion publicadas.
- El conjunto de datos es muy pequeno (178 trayectorias), lo que aumenta el riesgo de sobreajuste y de sesgos derivados de esa seleccion concreta.
- No se especifican idiomas soportados ni evaluaciones multilingues.
- Riesgo de alucinacion no cuantificado; no hay benchmarks publicados.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.8-27B del que deriva.
- No se documentan requisitos de hardware ni recetas de cuantizacion, lo que complica su despliegue en produccion.
- El nombre del modelo indica "27B", pero el recuento de parametros no esta verificado en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/kaiye21/qwen38-27b-sft-ours-178-adaptive-no-subagent-fulltrain-10ep-iter50
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
