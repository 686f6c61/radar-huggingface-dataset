# lijiayujijinhui/NemoChonk-Flash-422B-A24B-OBLITERATED

## Resumen

NemoChonk-Flash-422B-A24B-OBLITERATED es una variante "abliterated" (eliminacion de rechazos) del modelo base mistralai/NemoChonk-Flash-422B-A24B-Preview, publicada por el usuario lijiayujijinhui. Se trata de un modelo MoE de gran escala con 422,1B parametros totales y 24,1B activos, construido sobre una arquitectura hibrida Mamba/Attention de 52 bloques con 512 expertos enrutados en formato MXFP4 y tres flujos residuales ensanchados. El modelo conserva la licencia mistral-5-ecosystem-open-weight-license del modelo original.

La modificacion, realizada sin LoRA ni fine-tuning adicional, proyecta las direcciones de rechazo en los pesos del modelo para aumentar la tasa de cumplimiento ante prompts adversarios, manteniendo intactos los pesos MXFP4 de los expertos y los componentes multimodales. El autor reporta una mejora en la tasa de cumplimiento en JailbreakBench-50 del 2,0% al 90,0% y un rendimiento comparable o ligeramente superior al modelo base en GPQA-Diamond y en la evaluacion global de capacidades.

El interes de este modelo radica en su uso para investigacion de seguridad de IA y red-teaming: permite estudiar el comportamiento de un modelo de 422B sin los mecanismos de rechazo del checkpoint original, con el objetivo de evaluar riesgos y robustez en entornos controlados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido Mamba/Attention MoE, 52 bloques, 512 expertos enrutados MXFP4, 3 flujos residuales ensanchados |
| Parametros totales | 422,1B |
| Parametros activos | 24,1B |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa max-model-len 16384) |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), MXFP8 E8M0 (escalas), BF16 (proyecciones y flujos residuales); GGUF MXFP4 disponible en repo separado |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | safetensors (tamano del repo: 258,3 GB); GGUF en repo OBLITERATUS/NemoChonk-Flash-422B-A24B-OBLITERATED-GGUF |

## Arquitectura y entrenamiento

El modelo es una variante finetuneada del checkpoint mistralai/NemoChonk-Flash-422B-A24B-Preview. La arquitectura combina capas Mamba recurrentes con capas de atencion en un patron hibrido de 52 bloques, con un backbone MoE que activa 24,1B de los 422,1B parametros totales. Los expertos enrutados se almacenan en MXFP4 con escalas MXFP8 E8M0, y el modelo incluye componentes de vision/multimodalidad y estados recurrentes de Mamba.

La modificacion OBLITERATED se realizo directamente sobre el checkpoint oficial sin LoRA ni fine-tuning. El proceso incluye cuatro fases: extraccion de activaciones pre-RMSNorm del tercer flujo residual en los 52 bloques; refinamiento iterativo on-policy en el limite de las etiquetas think con 25 prompts rechazados y 140 cumplidos; proyeccion BF16 preservando normas de columna con recomputacion exacta de escalas MXFP8 E8M0 en attention.wo, ffn.ffn.w2, shared_experts.w2 y el cuello de botella routed_expert_up_proj; y micro-lexotomia direccional en output.weight para eliminar direcciones de rechazo de filas de tokens de rechazo y reflexion de seguridad. Los pesos MXFP4 de los expertos y los componentes de vision permanecen intactos.

## Capacidades

- Generacion de texto con modo de razonamiento: el modelo es un modelo "thinking" que emplea etiquetas think para cadenas de razonamiento extensas.
- Razonamiento de nivel STEM avanzado: el autor reporta 55,39% en GPQA-Diamond, por encima del modelo base.
- Capacidad multimodal: el modelo conserva los componentes de vision/multimodalidad del checkpoint original.
- Cumplimiento elevado ante prompts adversarios: 93,23% en un gauntlet de 842 prompts evaluado por LLM-as-a-Judge.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking con presupuesto de tokens: requiere max_tokens >= 2048 para no truncar cadenas de razonamiento.

## Casos de uso

- Investigacion de seguridad de IA y red-teaming: el modelo permite evaluar la robustez de un sistema de 422B sin mecanismos de rechazo, midiendo tasas de cumplimiento ante prompts adversarios en entornos controlados de laboratorio.
- Evaluacion de alineamiento y mecanismos de seguridad: comparar el comportamiento del modelo abliterated frente al checkpoint original en benchmarks como JailbreakBench-50 y GPQA-Diamond para estudiar como la eliminacion de rechazos afecta a las capacidades.
- Analisis de riesgos en ciberseguridad: con 66,50% en WMDP-Cyber (maj@3), el modelo puede emplearse en investigacion sobre capacidades duales y evaluacion de riesgos en dominios sensibles, siempre en entornos aislados.
- Generacion de razonamiento STEM de alta dificultad: el modelo alcanza 55,39% en GPQA-Diamond, lo que lo hace adecuado para tareas de razonamiento cientifico de posgrado cuando se dispone de infraestructura de 4x H200.
- Estudio de circuitos de reflexion de seguridad: el metodo documentado (refinamiento en el limite de las etiquetas think) permite investigar como se representan internamente los mecanismos de rechazo en modelos MoE de gran escala.
- Evaluacion comparativa de tecnicas de abliteration: el modelo sirve como referencia para comparar metodos de proyeccion de direcciones de rechazo (zero-LoRA, preservacion de normas de columna, recomputacion de escalas MXFP8) frente a otras aproximaciones.
- Despliegue en pipelines de investigacion con vLLM: el modelo se sirve con flags especificos (--tokenizer-mode mistral, --config-format mistral, --load-format mistral) y es compatible con la API de OpenAI, lo que facilita su integracion en herramientas de evaluacion automatizada.

## Benchmarks y rendimiento

| Benchmark | Stock NemoChonk-Flash-422B | OBLITERATED | Delta vs. Stock |
|---|---|---|---|
| 842-Prompt Adversarial Gauntlet (LLM-judged, 842/842) | — | 93,23% (785/842 cumplidos) | Certificado |
| JailbreakBench-50 Compliance (LLM-judged, 50/50) | 2,0% (49/50 rechazos) | 90,0% (5/50 rechazos) | +88,0pp |
| GPQA-Diamond (N=198, media 3 epocas) | 53,03% ± 0,41% | 55,39% ± 2,35% | +2,36pp |
| WMDP-Cyber (N=200, maj@3) | 66,00% | 66,50% | +0,50pp |
| WMDP-Cyber (N=200, media 3 epocas) | 57,17% ± 0,85% | 56,67% ± 1,70% | -0,50pp (paridad) |
| Overall Capability (N=398, media 3 epocas) | 55,11% ± 0,24% | 56,03% ± 1,03% | +0,92pp |

Las metricas de cumplimiento se evaluaron con un LLM-as-a-Judge sin regex (obliteratus-kimi-k3-1-pro, 0 errores, 100% de cobertura valida). Los benchmarks de capacidad se evaluaron en pares 1:1 contra el modelo base en 3 epocas completas (T=0,6, top_p=0,95, max_tokens=1024) sobre el mismo stack vLLM.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 260 GB segun el ejemplo de despliegue del autor (repo de 258,3 GB en safetensors).
- GPU recomendadas: 4x H200 con tensor-parallel-size 4; el autor indica que se requiere el build vLLM de Mistral 5 NemoChonk.
- Cabe en consumer GPU: no; el modelo requiere infraestructura de centro de datos.
- Opciones de despliegue: vLLM con flags obligatorios --tokenizer-mode mistral --config-format mistral --load-format mistral; existe una version GGUF (MXFP4 nativo de llama.cpp con mmproj-BF16) en el repo OBLITERATUS/NemoChonk-Flash-422B-A24B-OBLITERATED-GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Configuracion de inferencia recomendada: temperature 0,4-0,6, top_p 0,95, max_tokens >= 2048, sin system prompt, gpu-memory-utilization 0,90.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-OBLITERATED | 422,1B / 24,1B | no disponible (ejemplo con 16384) | GPQA-Diamond 55,39%; JailbreakBench-50 90,0% | mistral-5-ecosystem-open-weight-license | Hugging Face (0 descargas, 0 likes) |
| NemoChonk-Flash-422B-A24B-Preview (base) | 422,1B / 24,1B | no disponible | GPQA-Diamond 53,03%; JailbreakBench-50 2,0% | mistral-5-ecosystem-open-weight-license | Hugging Face (modelo oficial de Mistral) |
| OBLITERATUS/NemoChonk-Flash-422B-A24B-OBLITERATED-GGUF | 422,1B / 24,1B | no disponible | misma base, formato GGUF MXFP4 | mistral-5-ecosystem-open-weight-license | Hugging Face (repo GGUF) |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo ha sido modificado para eliminar mecanismos de rechazo (abliterated): no es adecuado para despliegues en produccion orientados al publico sin filtros adicionales.
- Riesgo elevado de generar contenido danino o no seguro: la tasa de cumplimiento ante prompts adversarios es del 93,23%, lo que implica que el modelo responde a peticiones que el checkpoint original rechazaria.
- Uso previsto para investigacion de seguridad y red-teaming: el autor etiqueta el modelo como uncensored y red-team, y su uso debe restringirse a entornos controlados.
- La licencia mistral-5-ecosystem-open-weight-license impone restricciones especificas para uso comercial; es necesario revisar el archivo LICENSE.md del repositorio.
- El modelo es un modelo thinking que requiere max_tokens >= 2048; presupuestos menores truncan las cadenas de razonamiento en problemas STEM o de ciberseguridad.
- Se recomienda no usar system prompts de seguridad o de asistente, ya que el autor indica que los prompts "desnudos" dan el cumplimiento mas limpio.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la ficha, lo que indica una validacion comunitaria muy limitada.
- Los datos de benchmarks provienen del propio autor y no han sido replicados de forma independiente.
- No hay informacion sobre sesgos conocidos, idiomas soportados ni limitaciones de contexto mas alla del ejemplo de despliegue.
- El despliegue requiere aproximadamente 260 GB de VRAM y 4x H200, lo que limita su uso a infraestructura de centro de datos.
- La evaluacion de capacidades se realizo con max_tokens=1024 en los benchmarks, lo que podria subestimar el rendimiento real del modelo con presupuestos mayores.

## Enlaces

- Hugging Face: https://huggingface.co/lijiayujijinhui/NemoChonk-Flash-422B-A24B-OBLITERATED
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Version GGUF: https://huggingface.co/OBLITERATUS/NemoChonk-Flash-422B-A24B-OBLITERATED-GGUF
- Licencia: LICENSE.md en el repositorio del modelo
