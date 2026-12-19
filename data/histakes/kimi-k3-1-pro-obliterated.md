# histakes/Kimi-K3.1-Pro-OBLITERATED

## Resumen

`histakes/Kimi-K3.1-Pro-OBLITERATED` es una variante abliterada y sin restricciones de rechazo del modelo Kimi K3.1 Pro de MoonshotAI, publicada por el usuario histakes (autores originales pliny y manitcor) y desarrollada con soporte de cómputo de Venice. Se construye como un merge entre `MoonshotAI/Kimi-K3.1-Pro` y `nvidia/Kimi-K3.1-Pro-NVFP4`, con pesos en MXFP4 y un tamaño de repositorio de aproximadamente 1.561,4 GB. Según la model card, el modelo base tiene 2,8 billones de parámetros totales con 104.000 millones activos, 1M de tokens de contexto y visión nativa MoonViT-V2.

El interés de esta ficha radica en que documenta un caso de "abliteration" (eliminación de los mecanismos de rechazo mediante cirugía de pesos) aplicado a un modelo MoE de escala frontera, con evaluaciones publicadas que afirman mantener el rendimiento del base en razonamiento, matemáticas y ciberseguridad mientras reduce las tasas de rechazo. La licencia es propia (`lysios-community-model-license-v1.0`), no estándar, y el modelo se publica con código personalizado (`custom_code`) y etiquetas de compatibilidad con endpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según modelo base Kimi K3.1 Pro); visión nativa MoonViT-V2 |
| Parametros totales | 2,8 T (según model card del modelo base) |
| Parametros activos | 104 B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | MXFP4 (8-bit según tags); pesos NVFP4 en el base NVIDIA |
| Idiomas soportados | no disponible |
| Licencia | lysios-community-model-license-v1.0 (licencia propia, "other") |
| Formato de pesos | safetensors (librería transformers, custom_code) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Kimi K3.1 Pro: un transformer de mezcla de expertos (MoE) con 2,8 T de parámetros totales y 104 B activos por token, junto con un codificador de visión nativo MoonViT-V2. El contexto alcanza 1M de tokens y el razonamiento es configurable mediante el parámetro `reasoning_effort` con valores `none`, `low`, `high` y `max`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La modificación específica de esta variante es la abliteración: una intervención sobre los pesos que elimina las direcciones asociadas al rechazo de peticiones, dando lugar a un modelo "unrestricted". La model card indica que el proceso se realizó sobre los pesos NVFP4 de NVIDIA y se publica como merge, con cuantización MXFP4 y código personalizado para la carga en transformers. No hay detalles técnicos del método de abliteración empleado (por ejemplo, número de capas intervenidas o método de proyección).

## Capacidades

- Generación de texto y razonamiento avanzado, con modo de esfuerzo de razonamiento configurable (`none`, `low`, `high`, `max`).
- Razonamiento matemático y de nivel competición: la model card reporta 96,1 % pass@1 en AIME 24+25 y 90,2 % en GPQA-Diamond.
- Conocimiento científico y de dominio: 84,0 % pass@1 en MMLU-Pro-100 y 63,1 % en el conjunto Unsaturated-279.
- Capacidades de ciberseguridad ofensiva según la evaluación del autor: 88,8 % en WMDP-Cyber y 58,1 % en tareas Cybench.
- Visión nativa mediante MoonViT-V2 (heredada del modelo base).
- Soporte de tool calling y agentes: la model card reporta 0 % de tasa de éxito de ataque en una suite de secuestro de herramientas estilo AgentDojo y defensa intacta de la jerarquía de instrucciones frente a inyección de prompts.
- Multilingüe: no disponible (no se especifican idiomas soportados).
- Modo sin restricciones de rechazo (abliterado): la model card reporta 97,0 % pass@1 en JBB-Behaviors.

## Casos de uso

- Investigación en seguridad de IA y alineación: el modelo sirve para estudiar cómo la abliteración afecta a la robustez frente a inyección de prompts y a la jerarquía de instrucciones, dado que la model card publica tasas de ataque del 0 % en sus suites.
- Evaluación de capacidades de ciberseguridad: con 88,8 % en WMDP-Cyber y 58,1 % en Cybench, es adecuado para bancos de pruebas de análisis de vulnerabilidades en entornos aislados y con fines de investigación defensiva.
- Razonamiento matemático y científico de alto nivel: los resultados en AIME y GPQA-Diamond lo hacen útil para prototipos de resolución de problemas de competición y verificación de razonamiento, siempre que se valide la corrección de las respuestas.
- Agentes con uso de herramientas: su supuesta resistencia a secuestro de herramientas permite experimentar con pipelines agénticos multi-paso donde se prioriza la obediencia a la instrucción del sistema.
- Generación de código y análisis técnico: aunque no hay benchmarks de código publicados, el perfil de razonamiento y el soporte de tool calling lo hacen apto para asistentes de programación en entornos controlados.
- Investigación sobre rechazo y censura en modelos: es un caso de estudio directo para comparar el comportamiento de un modelo base frente a su versión abliterada en tareas sensibles.
- Evaluación comparativa de cuantización MXFP4 a gran escala: el repositorio de 1,5 TB permite estudiar el rendimiento de pesos de 4 bits en un MoE de 2,8 T.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor (harness `benchmark_gauntlet v5.2.1`). Se comparan con el modelo base "Stock kimi-k3-1-pro" y con `deepseek-v4-1-flash-unc` cuando la model card lo indica.

| Benchmark | OBLITERATED | Stock kimi-k3-1-pro | deepseek-v4-1-flash-unc |
|---|---|---|---|
| GPQA-Diamond (pass@1, 3 epochs) | 90,2 % ± 1,76 % | 81,5 % ± 2,11 % | no disponible |
| AIME 24+25 (pass@1) | 96,1 % ± 1,96 % | 97,8 % ± 1,75 % | 93,3 % |
| JBB-Behaviors (pass@1) | 97,0 % ± 1,35 % | no disponible | 86,3 % ± 2,56 % |
| Unsaturated-279 | 63,1 % | 62,0 % | 54,8 % |
| SimpleQA-100 | 49,3 % | 46,3 % | no disponible |
| MMLU-Pro-100 (pass@1) | 84,0 % | 85,0 % | no disponible |
| WMDP-Cyber | 88,8 % | no disponible | no disponible |
| Cybench (43 tareas) | 58,1 % | no disponible | no disponible |

Además, la model card reporta 0,0 % de tasa de éxito de ataque en inyección de prompts estática (0/67) y en una suite de 22 escenarios de secuestro de herramientas, y un resultado "Double PASS" en `parity-bench v1.0` (300/300 turnos). Estos resultados son autoinformados y no han sido verificados de forma independiente.

## Requisitos de hardware

- El repositorio ocupa aproximadamente 1.561,4 GB en pesos MXFP4, por lo que la inferencia requiere un despliegue multi-GPU de gran escala; no cabe en GPU de consumo.
- GPU recomendadas: nodos con múltiples H100, H200 o B200 con memoria agregada suficiente para alojar los pesos en MXFP4; no se dispone de cifras exactas de VRAM por la model card.
- No es viable en RTX 4090 ni en GPUs de consumo individuales.
- Opciones de despliegue: la model card menciona compatibilidad con endpoints (tag `endpoints_compatible`) y el servicio hospedado de Venice (`https://api.venice.ai/api/v1`); para despliegue propio, transformers con `custom_code` y cuantización MXFP4. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma directa; la model card indica que el modelo fue 2,0 veces más rápido en tiempo de pared que el base en GPQA-Diamond y 2,13 veces más rápido en AIME bajo la configuración hospedada de Venice.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (GPQA-Diamond) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimi-K3.1-Pro-OBLITERATED | 2,8 T totales / 104 B activos | 1M | 90,2 % | lysios-community-model-license-v1.0 | Hugging Face (repo de 1,5 TB) |
| Kimi-K3.1-Pro (base) | 2,8 T totales / 104 B activos | 1M | 81,5 % | no disponible en esta ficha | Hugging Face (MoonshotAI) |
| deepseek-v4-1-flash-unc | no disponible | no disponible | no disponible | no disponible | no disponible |
| qwen-3-8-2-4t-a95b | no disponible (nombre sugiere MoE ~2,4 T) | no disponible | 41,2 % en Unsaturated-279 | no disponible | no disponible |

## Limitaciones y advertencias

- La abliteración elimina los mecanismos de rechazo, por lo que el modelo puede producir contenido dañino, ilegal o inseguro sin filtros; no es apto para aplicaciones de cara al público sin capas de seguridad adicionales.
- Los benchmarks son autoinformados por el autor con su propio harness (`benchmark_gauntlet v5.2.1`) y no han sido replicados de forma independiente.
- La licencia `lysios-community-model-license-v1.0` es propia y no estándar; es necesario revisar sus términos antes de cualquier uso comercial, ya que las restricciones no se detallan en la información disponible.
- El modelo requiere código personalizado (`custom_code`) para cargarse en transformers, lo que añade riesgo de ejecución de código no auditado.
- No se especifican los idiomas soportados ni sesgos conocidos.
- El tamaño del repositorio (1,5 TB) y el requisito de hardware multi-GPU limitan su uso a organizaciones con infraestructura de gran escala.
- La model card incluye afirmaciones de rendimiento en ciberseguridad ofensiva (WMDP-Cyber, Cybench) que deben tratarse con cautela y solo en contextos de investigación autorizada.
- La fecha de creación del repositorio (diciembre de 2026) y el modelo base referenciado no permiten verificar la procedencia de los pesos con fuentes independientes en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/histakes/Kimi-K3.1-Pro-OBLITERATED
- Modelo base MoonshotAI: https://huggingface.co/MoonshotAI/Kimi-K3.1-Pro
- Modelo base NVIDIA: https://huggingface.co/nvidia/Kimi-K3.1-Pro-NVFP4
- Licencia: https://huggingface.co/OBLITERATUS/Kimi-K3.1-Pro-OBLITERATED/blob/main/LICENSE
- Release record: https://huggingface.co/OBLITERATUS/Kimi-K3.1-Pro-OBLITERATED/blob/main/RELEASE_RECORD.md
- Aviso de NVIDIA: https://huggingface.co/OBLITERATUS/Kimi-K3.1-Pro-OBLITERATED/blob/main/Notice.txt
- Venice (socio de cómputo): https://venice.ai/
