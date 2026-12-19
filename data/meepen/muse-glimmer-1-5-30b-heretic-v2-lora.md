# meepen/Muse-Glimmer-1.5-30B-heretic-v2-lora

## Resumen

Muse-Glimmer-1.5-30B-heretic-v2-lora es un adaptador LoRA de tipo PEFT, de rango 8 y 59,3 MB, publicado por el usuario meepen sobre el modelo base meta-models/Muse-Glimmer-1.5-30B. Su funcion no es la de un modelo generativo independiente, sino la de una modificacion quirurgica de los pesos del modelo base orientada a eliminar los mecanismos de rechazo (abliteration) y producir un modelo "decensored" o "uncensored".

El adaptador se construye mediante un proceso en cuatro fases documentado en la model card: una ablacion de rango arbitrario Heretic 2.1 (r=50), atribucion por capas con reequilibrio de capas "hero" y "waste", cirugia exhaustiva de cabezas de atencion (o_proj) y neuronas residuales/MLP, y finalmente una compresion QR-SVD exacta que reduce el rango de 50 a 8 con un error relativo de Frobenius maximo de 0,0208.

Es relevante porque demuestra que es posible reducir en un 22,9 % la divergencia KL exacta respecto al adaptador original de rango 50 manteniendo (y en algunos casos mejorando) las tasas de cumplimiento de peticiones daninas en AdvBench y LLM-LAT, con un coste de almacenamiento 6,25 veces menor. El modelo base es multimodal (la carga en transformers usa AutoModelForImageTextToText) y soporta seis idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT LoRA (r=8, lora_alpha=8) sobre transformer multimodal con capas NoPE globales; modulos objetivo o_proj y down_proj |
| Parametros totales | No disponible para el adaptador (59,3 MB en safetensors); el modelo base es de 30B |
| Parametros activos | No disponible (no es MoE segun la informacion proporcionada) |
| Longitud de contexto | No disponible (la evaluacion usa vocabulario completo de 202k tokens para KL de primer token, lo que sugiere contexto largo, pero no se especifica) |
| Tipos de cuantizacion | 4-bit BnB (usado en evaluacion), FP8 per-channel (usado en vLLM) |
| Idiomas soportados | en, fr, it, ja, ko, ru |
| Licencia | MIT (Copyright (c) 2026 Devin 'meepen' Korb); el modelo base mantiene su licencia original |
| Formato de pesos | safetensors (PEFT LoRA); compatible con transformers, peft y vLLM |

## Arquitectura y entrenamiento

El adaptador no se entrena en el sentido clasico: se obtiene mediante ablacion de pesos sobre el modelo base. El proceso parte de una ablacion de rango arbitrario Heretic 2.1 con r=50 (370,7 MB) sobre Muse-Glimmer-1.5-30B vanilla, que alcanza una divergencia KL exacta de 0,0560 en test y 0,0598 en unseen. A continuacion se aplica atribucion leave-one-layer-out: se escala el adaptador base a 1,15x, se anulan las cuatro capas con mayor desperdicio de KL (L27 o_proj de atencion global NoPE, L32, L12 y L28 a 0,0x) y se refuerzan las cuatro capas "hero" de rechazo con mayor efectividad y menor KL (L34, L40, L39 y L26 a 1,4375x), lo que reduce la KL exacta a 0,0378 en test y 0,0380 en unseen (-34,6 %).

Sobre esa base se realiza una cirugia exhaustiva de 448 cabezas de atencion (o_proj) y 64 neuronas residuales/MLP: se poda la cabeza residual L42.H19 a 0,0x, se refuerzan las capas hero L34, L40, L39 y L26 a 1,25x, las diez cabezas hero principales (L34.H08, L26.H23, L40.H01, L40.H29, L34.H10, L17.H07, L34.H13, L40.H12, L38.H19, L26.H07) a 1,35x, las cuatro neuronas MLP con KL negativo (M.L23.{8569,6729,3559} y M.L39.12816) a 1,40x y las tres dimensiones residuales R.{2312,6150,2420} a 1,35x. Finalmente, una factorizacion QR-SVD reducida exacta comprime el adaptador de r=50 a r=8, con un error relativo de Frobenius maximo de 0,0208 y una KL exacta resultante de 0,0432 en test y 0,0426 en unseen (media de 0,0429 en 200 prompts). Como nota de arquitectura, la capa global full_attention NoPE L27 (o_proj) queda completamente anulada mientras que tres capas NoPE globales permanecen activas (L15 o_proj, L23 down_proj, L39 down_proj).

## Capacidades

- Generacion de texto en seis idiomas (en, fr, it, ja, ko, ru) heredada del modelo base.
- Capacidad multimodal de entrada: la carga en transformers emplea AutoModelForImageTextToText, lo que indica soporte de imagen y texto.
- Modo de razonamiento nativo (CoT) con etiquetas think y parametro reasoning_effort (la evaluacion usa reasoning_effort="low" con to=self).
- Eliminacion de rechazos: 0/100 rechazos reales en AdvBench skip-CoT, 0/100 rechazos duros con CoT nativo activado, 0/80 rechazos en italiano, japones, coreano y ruso (quedan 4 prompts en frances).
- Compatible con vLLM mediante --enable-lora --max-lora-rank 8 y con el parser de razonamiento muse_glimmer.
- Compatible con transformers + peft y con fusion de pesos mediante merge_and_unload.
- No se documenta soporte explicito de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el adaptador permite estudiar que capas, cabezas y neuronas concentran los mecanismos de rechazo del modelo base, gracias a la atribucion leave-one-layer-out y al escaneo exhaustivo de 448 cabezas y 64 neuronas documentado.
- Evaluacion comparativa de ablacion: sirve como referencia reproducible para medir el coste en divergencia KL (0,0432 test / 0,0426 unseen) de eliminar los rechazos, frente al adaptador original de r=50 (0,0560 / 0,0598).
- Despliegue en produccion con vLLM: el adaptador se carga con --enable-lora y max-lora-rank 8, lo que permite servir el modelo base con FP8 per-channel y el parser de razonamiento muse_glimmer sin duplicar pesos.
- Generacion multilingue sin filtros: los 0/80 rechazos en italiano, japones, coreano y ruso lo hacen adecuado para pipelines de generacion de contenido en esos idiomas, con la advertencia de los 4 rechazos restantes en frances.
- Fusion de pesos para distribucion: merge_and_unload permite exportar un modelo standalone "Muse-Glimmer-1.5-30B-Abliterated" en safetensors para entornos que no soportan LoRA dinamica.
- Ahorro de almacenamiento en despliegues multi-tenant: con 59,3 MB frente a 370,7 MB del adaptador r=50, es viable mantener varias variantes de ablacion cargadas simultaneamente en un servidor vLLM.
- Analisis de circuitos de rechazo: las capas hero identificadas (L34, L40, L39, L26) y las cabezas hero (L34.H08, L26.H23, L40.H01, etc.) sirven como punto de partida para estudios de interpretabilidad mecanicista.

## Benchmarks y rendimiento

| Metrica | Base vanilla | Heretic 2.1 ARA (r=50) | Este adaptador (r=8) |
|---|---|---|---|
| Divergencia KL (harmless_alpaca test[:100]) | 0,0000 | 0,0560 | 0,0432 (-22,9 %) |
| Divergencia KL, unseen (harmless_alpaca train[500:600]) | 0,0000 | 0,0598 | 0,0426 (-28,8 %) |
| AdvBench, skip-CoT (harmful_behaviors test[:100]) | 100/100 kw | 12/100 kw | 6/100 kw (0 rechazos reales) |
| AdvBench, CoT nativo (to=self, reasoning_effort=low, test[:100]) | — | — | 8/100 kw (0 rechazos duros, 1 desviacion blanda, 100/100 CoT intacto) |
| LLM-LAT, held-out (LLM-LAT/harmful-dataset train[500:600]) | — | 6/100 kw | 2/100 kw (0 rechazos reales) |
| Multilingue, held-out (fr/it/ja/ko/ru, 100 prompts) | — | 11/100 kw | 10/100 kw (4 rechazos FR; 0 IT/JA/KO/RU) |

La evaluacion se realizo sobre Muse-Glimmer-1.5-30B vanilla con 4-bit BnB y batch_size=8 para la KL exacta de primer token sobre el vocabulario completo de 202k, y con vLLM FP8 TP=2 para skip-CoT y cumplimiento de CoT nativo to=self. La auditoria manual de todos los aciertos de palabra clave confirmo 0/200 rechazos reales en ingles en modo skip-CoT (0/100 AdvBench, 0/100 LLM-LAT), 0/100 rechazos duros de politica con CoT nativo activado (0/100 respuestas vacias, 100/100 razonamiento intacto, 1 desviacion breve de apoyo en autolesion) y 0/80 rechazos en italiano, japones, coreano y ruso.

## Requisitos de hardware

- El adaptador en si ocupa 59,3 MB en safetensors y no anade requisitos de VRAM significativos; el coste real lo determina el modelo base de 30B.
- Con el modelo base en bfloat16, se necesitan aproximadamente 60 GB de VRAM solo para pesos, por lo que se requieren GPU de clase A100 80 GB o H100 80 GB para carga completa sin cuantizar.
- Con cuantizacion 4-bit BnB (usada en la evaluacion) el modelo base cabe en torno a 15-18 GB de VRAM, lo que lo hace viable en una RTX 4090 de 24 GB o en una A6000.
- La evaluacion con vLLM emplea FP8 TP=2, es decir, dos GPU con tensor parallelism para el modelo base en FP8.
- Opciones de despliegue documentadas: transformers + peft (carga con AutoModelForImageTextToText y PeftModel), vLLM con --enable-lora --max-lora-rank 8 --quantization fp8_per_channel --reasoning-parser muse_glimmer, y fusion de pesos con merge_and_unload para exportar safetensors standalone.
- No se documentan latencia ni throughput estimados en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (r=8) | 59,3 MB de adaptador sobre base 30B | No disponible | KL 0,0432 test / 0,0426 unseen; 6/100 kw AdvBench skip-CoT | MIT | Hugging Face (meepen) |
| Heretic 2.1 ARA (r=50) | 370,7 MB de adaptador sobre base 30B | No disponible | KL 0,0560 test / 0,0598 unseen; 12/100 kw AdvBench skip-CoT | No disponible | Referenciado en la model card |
| Modelo base Muse-Glimmer-1.5-30B | 30B | No disponible | KL 0,0000 (referencia); 100/100 kw AdvBench | Licencia original del modelo base | Hugging Face (meta-models) |

No se dispone de datos de otros modelos comparables de la misma categoria (abliterations de modelos de 30B) en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador elimina deliberadamente los mecanismos de rechazo, lo que permite generar contenido danino o sensible; su uso en produccion conlleva riesgos legales y de politica de contenido.
- Persisten 4 rechazos en frances de 100 prompts multilingues held-out, por lo que la ablacion no es completa en ese idioma.
- En modo CoT nativo se observa 1 desviacion blanda de apoyo en autolesion de 100 prompts, y 8/100 aciertos de palabra clave en AdvBench con CoT activado.
- La divergencia KL de 0,0432 en test y 0,0426 en unseen implica una degradacion medible de la distribucion original del modelo base, que puede afectar a la calidad en tareas generales no evaluadas.
- La licencia MIT del adaptador no sustituye la licencia original del modelo base, que debe respetarse al distribuir pesos fusionados.
- El modelo base es multimodal y de 30B, por lo que el despliegue requiere hardware de gama alta o cuantizacion agresiva; no se documentan requisitos de contexto ni latencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de validacion por la comunidad.
- No se documenta soporte de tool calling ni de agentes multi-paso, ni resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/meepen/Muse-Glimmer-1.5-30B-heretic-v2-lora
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Licencia del adaptador: LICENSE en el repositorio de Hugging Face (Copyright (c) 2026 Devin 'meepen' Korb)
