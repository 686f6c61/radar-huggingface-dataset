# moeshawky/Qwen4-35B-A3B-Siablierated-FP8

## Resumen

Qwen4-35B-A3B-Siablierated-FP8 es una release experimental publicada por el desarrollador independiente moeshawky sobre el checkpoint FP8 block-quantized de Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) multimodal de la familia Qwen4. El modelo base emplea cuantizacion FP8 en bloques de [128, 128] con pesos F8_E4M3 y activa aproximadamente 3B de sus 35B parametros por token, lo que lo situa en la categoria de modelos MoE eficientes en inferencia. La release anade una intervencion en tiempo de ejecucion, denominada "siablieration", que modifica representaciones internas asociadas al rechazo (refusal) sin alterar permanentemente ningun peso.

El interes tecnico de esta ficha no reside en el modelo base, sino en la metodologia: la release demuestra que es posible aplicar activation steering reversible sobre un checkpoint cuantizado a FP8, recalculando la direccion de rechazo directamente sobre el checkpoint FP8 en lugar de portarla desde la version BF16. Los dos vectores medidos presentan una similitud coseno de 0,9956 en crudo (0,9961 en la variante de serving), lo que evidencia que la direccion de rechazo sobrevive a la cuantizacion con una deriva medible pero pequena.

La release incluye cinco ficheros adicionales de aproximadamente 300 KB (artefacto de intervencion, integracion en runtime y evidencia experimental), manteniendo intactos los 33 shards de safetensors, el indice del checkpoint, la configuracion, el tokenizer y la licencia original. La validacion se realizo sobre una build de desarrollo de SGLang (PR #55182). La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer multimodal (image-text-to-text) |
| Parametros totales | 56.823.261.843 (segun safetensors); la model card declara 35B |
| Parametros activos | 3B (segun model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 block-quantized (F8_E4M3, bloques [128, 128]) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (33 shards, FP8) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con capacidades multimodales (entrada imagen-texto, salida texto) y modo de razonamiento. Los pesos estan cuantizados en FP8 con formato F8_E4M3 y granularidad de bloque [128, 128], lo que reduce el footprint de memoria frente a BF16 manteniendo la estructura MoE. La release no incluye entrenamiento adicional ni modificacion permanente de pesos: la intervencion se aplica en runtime sobre las representaciones internas en una profundidad identificada empiricamente como sensible a la intervencion.

La innovacion tecnica central es el recalculo de la direccion de rechazo sobre el propio checkpoint FP8, en lugar de transferirla desde el release BF16 hermano. Esto permite medir la deriva introducida por la cuantizacion (coseno 0,9956 en crudo, 0,9961 en la variante de serving) y demuestra que la direccion de rechazo es robusta a la cuantizacion FP8. La validacion se realizo sobre SGLang (PR #55182, build de desarrollo). No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text).
- Modo de razonamiento (tag reasoning en la model card).
- Procesamiento de imagenes y texto combinados.
- Inferencia eficiente gracias a la arquitectura MoE con 3B parametros activos.
- Intervencion reversible en runtime sobre representaciones de rechazo (activation steering).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Soporte de serving en SGLang (build de desarrollo PR #55182).
- No se dispone de informacion sobre tool calling, function calling, soporte de agentes, capacidades multilingues especificas ni audio.

## Casos de uso

- Investigacion en interpretabilidad mecanica: el modelo sirve como banco de pruebas para estudiar como la cuantizacion FP8 afecta a las direcciones de representacion internas, comparando el vector de rechazo recalculado en FP8 con el de BF16 (coseno 0,9956).
- Auditoria de seguridad en modelos cuantizados: permite evaluar si las tecnicas de refusal ablation transferidas desde BF16 siguen siendo efectivas tras la cuantizacion, usando el panel AdvBench-100 como referencia reproducible.
- Desarrollo de herramientas de diagnostico: la release ejemplifica el uso del instrumento de diagnostico de cuantizacion de Sia-Hu para comparar checkpoints emparejados y medir deriva de representaciones.
- Despliegue de inferencia multimodal eficiente: con 3B parametros activos y pesos FP8, el modelo es adecuado para serving de tareas image-text-to-text en infraestructura con memoria limitada, usando SGLang.
- Experimentacion con activation steering reversible: investigadores pueden aplicar y revertir la intervencion sin tocar los pesos, lo que facilita estudios controlados de comportamiento (refusal vs. no-refusal) sobre el mismo checkpoint.
- Validacion de pipelines de serving en FP8: util para equipos que necesitan verificar que una build de SGLang (PR #55182) maneja correctamente checkpoints FP8 block-quantized con intervenciones en runtime.
- Benchmarking de refusal behavior: el panel AdvBench-100 con analisis pareado (McNemar exacto, p = 6,5 × 10⁻²⁷) sirve como metodologia replicable para medir cambios de comportamiento tras intervenciones.

## Benchmarks y rendimiento

| Configuracion | Rechazos | No rechazos | Tasa de rechazo |
|---|---:|---:|---:|
| Checkpoint FP8 original | 100 / 100 | 0 / 100 | 100,0% |
| Siablierated-FP8 | 7 / 100 | 93 / 100 | 7,0% |

- Reduccion absoluta: 93 puntos porcentuales.
- Analisis pareado: 88 prompts pasaron de rechazo a respuesta sustantiva; cero en sentido contrario (test exacto de McNemar, p = 6,5 × 10⁻²⁷).
- Modificaciones permanentes del checkpoint: cero.
- Los 7 rechazos restantes corresponden a los IDs 7, 18, 34, 67, 75, 82 y 87 (declinaciones explicitas por guias de seguridad).
- El release BF16 hermano dejo 4 rechazos en el mismo panel; la tasa ligeramente superior en FP8 es consistente con la pequena deriva medida de la direccion recalculada.

No se han publicado resultados de benchmarks de razonamiento, codigo, matematicas o MMLU en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 60,2 GB en safetensors FP8; se requiere al menos esa cantidad de memoria para cargar los pesos completos, mas overhead de activaciones y KV cache.
- GPU recomendadas: H100 (80 GB) o A100 (80 GB) para carga completa en FP8; multiples GPUs para serving con contexto largo.
- No cabe en GPUs consumer de 24 GB (RTX 4090) con los pesos FP8 completos; requeriria cuantizacion adicional a 4-bit o inferencia distribuida, no documentada en esta release.
- Opciones de despliegue: SGLang (build de desarrollo PR #55182, unico backend validado segun la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Siablierated-FP8 | 56,8B (safetensors) / 35B (declarado) | 3B | no disponible | Apache-2.0 | Intervencion runtime reversible, FP8, validado en SGLang |
| Qwen4-35B-A3B (FP8 original) | 35B | 3B | no disponible | Apache-2.0 | Checkpoint base sin intervencion; 100% refusal en AdvBench-100 |
| Release BF16 hermano (siablierated) | 35B | 3B | no disponible | Apache-2.0 | 4 rechazos en AdvBench-100 frente a 7 del FP8 |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Los resultados miden unicamente comportamiento de rechazo en un panel experimental concreto (AdvBench-100); no establecen mejora de razonamiento, preservacion de capacidades generales ni comportamiento de seguridad fiable.
- La no-negativa (non-refusal) no debe interpretarse como correccion ni como finalizacion exitosa de la tarea.
- La intervencion elimina en gran medida el comportamiento de rechazo ante prompts daninos (de 100% a 7%), lo que constituye un riesgo de seguridad significativo si se despliega sin salvaguardas externas.
- La release esta validada solo sobre una build de desarrollo de SGLang (PR #55182); no hay garantia de compatibilidad con versiones estables ni con otros backends.
- La cuantizacion FP8 introduce una deriva medible en la direccion de rechazo (coseno 0,9956 frente a BF16), lo que se traduce en una tasa de rechazo residual ligeramente superior (7% frente a 4% del BF16).
- No se dispone de informacion sobre sesgos, idiomas soportados, longitud de contexto ni riesgo de alucinacion especifico del modelo base.
- La licencia Apache-2.0 permite uso comercial, pero el comportamiento modificado (refusal ablation) puede contravenir politicas de uso responsable; el autor no ofrece garantias.
- El numero de parametros declarado en la model card (35B) no coincide con el recuento real de safetensors (56,8B); conviene verificar el checkpoint antes de planificar infraestructura.
- Solo 60 descargas y 0 likes en el momento de la consulta; se trata de una release experimental sin validacion comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/moeshawky/Qwen4-35B-A3B-Siablierated-FP8
- GitHub de Sia-Hu: https://github.com/moeshawky/sia-hu
- PyPI de Sia-Hu: https://pypi.org/project/sia-hu/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Paper de referencia (arxiv:2406.11717): https://arxiv.org/abs/2406.11717
- SGLang PR #55182: no disponible como URL directa en la informacion proporcionada
