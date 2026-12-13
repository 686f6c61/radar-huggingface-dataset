# lynx-cognition/lynx-cognition-bench-v1-qwen3.5-9b-lora

## Resumen

Lynx Cognition Bench v1 Qwen3.5-9B LoRA es un adaptador LoRA de tipo PEFT entrenado sobre el modelo base Qwen/Qwen3.5-9B, publicado por el colectivo lynx-cognition. No se trata de un modelo fundacional, sino de un adaptador de ajuste fino (BF16, 346 MB) orientado a tareas de agente con uso de herramientas en entornos empresariales, concretamente en la gestion de compras y facturacion sobre una instancia en vivo de Odoo 19. El adaptador acompana al benchmark Lynx Cognition Bench v1, cuyo objetivo es medir la "destilacion de know-how laboral" frente a trayectorias de accion en bruto y frente a cadenas de razonamiento (CoT) post-hoc de modelos frontera.

El adaptador se entrena con solo 60 demostraciones reales de entorno laboral (1.162 turnos identicos byte a byte) y un coste declarado de unos 30 USD en compilacion y construccion del adaptador en una unica GPU. El autor declara que este adaptador supera a un modelo frontera de referencia (GPT-6.2-sol, con parametros estimados no verificados) en cumplimiento de politicas tacitamente empresariales y en puntuacion global de rubrica, aunque con un Pass@1 estricto muy inferior al del modelo frontera.

La relevancia del artefacto es metodologica: propone un protocolo controlado de ablation en cinco grupos (base sin ajustar, frontera zero-shot, trayectorias en bruto, CoT post-hoc y datos de know-how Lynx) para aislar el efecto del tipo de supervision. El adaptador solo esta disponible en ingles y chino, y su licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3.5-9B |
| Parametros totales | No disponible (el adaptador pesa 346 MB; el modelo base tiene 9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (adaptador entrenado en BF16) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors), libreria PEFT |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango bajo entrenado en precision BF16 sobre el modelo Qwen3.5-9B. No se especifica en la informacion disponible el rango, los modulos objetivo ni la configuracion exacta de LoRA. El entrenamiento se realizo sobre 60 demostraciones reales de flujo de trabajo empresarial, compiladas por el denominado Lynx Cognition Engine, con un total de 1.162 turnos identicos byte a byte entre los distintos grupos del ablation. El coste declarado de compilacion mas construccion del adaptador en una sola GPU es de aproximadamente 30 USD.

El diseno experimental compara cinco regimenes de supervision sobre el mismo modelo base y los mismos datos de trayectoria: base sin ajustar (G0), referencia frontera zero-shot (G1), ajuste sobre trayectorias de accion en bruto (G2), ajuste sobre CoT post-hoc de modelo frontera (G3) y ajuste sobre datos de know-how Lynx (G4, este adaptador). La innovacion tecnica declarada es la "destilacion de know-how y experiencia", que segun el autor aporta senal de supervision mas alla de la secuencia de acciones, lo que se traduce en mejor cumplimiento de politicas tacitas y en menos bloqueos por agotamiento de pasos (stalls). No se documentan en la informacion disponible detalles sobre RLHF, DPO ni sobre la composicion completa del dataset de entrenamiento.

## Capacidades

- Generacion de texto conversacional y de tipo text-generation.
- Uso de herramientas (tool calling / function calling) en entornos de agente con APIs empresariales.
- Razonamiento multi-paso con un limite de 25 pasos por episodio en el protocolo de evaluacion.
- Cumplimiento de politicas empresariales tacitas (12 grupos de politicas evaluados).
- Generalizacion a reglas de negocio no vistas explicitamente, como umbrales escalonados de pago inicial (down payment) por porcentaje.
- Operacion en modo closed-book sobre una instancia en vivo de Odoo 19 (compras y facturacion).
- Capacidades multilingues limitadas a ingles y chino.
- No se declaran capacidades de vision, audio ni modo de pensamiento explicito mas alla del ajuste sobre CoT.

## Casos de uso

- Automatizacion de compras en ERP: el adaptador puede ejecutar flujos de aprovisionamiento y facturacion sobre Odoo 19, aplicando reglas de politica de compras, gracias al ajuste especifico sobre 60 demostraciones reales de ese dominio.
- Cumplimiento de politicas internas en agentes empresariales: el modelo obtiene un 82,18% en cumplimiento de politicas tacitas, por lo que es adecuado para tareas donde la regla no esta escrita de forma explicita sino implícita en el procedimiento.
- Validacion de umbrales y condiciones de negocio: unico grupo del ablation que generaliza a umbrales ocultos de pago inicial (17/28 en TIER_DP_B), util para escenarios con reglas escalonadas.
- Reduccion de bucles infinitos en agentes: el adaptador reduce los bloqueos por agotamiento de 25 pasos de 19 a 9 frente al ajuste con trayectorias en bruto, lo que lo hace adecuado para pipelines con presupuesto de pasos limitado.
- Investigacion en destilacion de conocimiento: sirve como referencia reproducible para comparar supervision de know-how frente a CoT post-hoc, ya que el repositorio incluye los tres checkpoints del ablation.
- Evaluacion controlada de modelos compactos: util para equipos que quieran medir si un modelo de 9B ajustado con pocos datos supera a un frontera en una tarea vertical concreta.
- Prototipado rapido en entornos de bajo coste: con un coste declarado de unos 30 USD y un adaptador de 346 MB, es viable iterar sobre un unico GPU.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados, `verified: false`). Dataset: Lynx Cognition Bench v1, dominio 1, 80 tareas de evaluacion reservadas sobre Odoo 19 en vivo.

| Metrica | Valor |
|---|---|
| Cumplimiento de politica tacita (12 grupos) | 82,18% |
| Puntuacion global de rubrica (n=80) | 83,91% |
| Rubrica en split Easy (n=50) | 91,72% |
| Pass@1 estricto end-to-end (n=80) | 20,00% |
| Pass@1 estricto en split Easy (n=50) | 26,00% |
| Politica de pago inicial porcentual (TIER_DP_B, n=28) | 60,71% |

Comparativa de grupos del ablation (seed=42, temperature=0.0, MAX_STEPS=25), segun la model card:

| Grupo | Datos de entrenamiento | Know-how tacito | Rubrica | Easy (50) | Medium (30) | Pass@1 estricto | Stalls (25) |
|---|---|---:|---:|---:|---:|---:|---:|
| G4 (Lynx, este adaptador) | Qwen3.5-9B + D1 Lynx Know-How | 82,18% | 83,91% | 91,72% | 70,90% | 20,00% (16/80) | 9 |
| G3 (Post-hoc) | Qwen3.5-9B + D3 CoT frontera | 76,89% | 79,62% | 85,02% | 70,61% | 7,50% (6/80) | 15 |
| G2 (Raw Traj) | Qwen3.5-9B + D2 trayectorias en bruto | 62,32% | 66,16% | 72,13% | 56,21% | 0,00% (0/80) | 19 |
| G0 (Base 9B) | Base sin ajustar | 53,54% | 62,38% | 61,57% | 63,73% | 2,50% (2/80) | 6 |
| G1 (Frontera) | codex/gpt-6.2-sol zero-shot | 64,69% | 72,36% | 59,91% | 93,12% | 40,00% (32/80) | 0 |

## Requisitos de hardware

- El adaptador pesa 346 MB en safetensors BF16; el modelo base Qwen3.5-9B requiere su propio espacio de pesos.
- Inferencia en BF16 del modelo base de 9B: aproximadamente 18 GB de VRAM solo para pesos, mas overhead de contexto y KV cache; se recomienda GPU con 24 GB o mas (RTX 4090, A100 40 GB, H100).
- Cuantizacion del modelo base a 8 bits o 4 bits permitiria ajustarlo en GPUs de consumo con 12-16 GB, aunque no se documentan en la informacion disponible los tipos de cuantizacion soportados para este adaptador.
- Despliegue: al ser un adaptador PEFT, requiere cargar el modelo base y fusionar o aplicar el adaptador; compatible con stacks que soporten PEFT (por ejemplo, transformers + PEFT). No se documenta soporte especifico para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- El entrenamiento del adaptador se realizo en una unica GPU, segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 estricto (bench v1) | Rubrica | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Lynx Cognition v1 Qwen3.5-9B LoRA (G4) | 9B base + LoRA | No disponible | 20,00% | 83,91% | Apache-2.0 | Hugging Face (adaptador) |
| Qwen3.5-9B base (G0) | 9B | No disponible | 2,50% | 62,38% | No disponible en la informacion | Hugging Face |
| GPT-6.2-sol (G1, frontera) | ~1T estimado (no verificado) | No disponible | 40,00% | 72,36% | Propietaria | API propietaria |
| Qwen3.5-9B + CoT post-hoc (G3) | 9B base + LoRA | No disponible | 7,50% | 79,62% | Apache-2.0 | Hugging Face (adaptador) |

## Limitaciones y advertencias

- Los resultados de benchmark estan declarados por el autor y no han sido verificados de forma independiente (`verified: false`).
- El Pass@1 estricto es bajo (20,00% global, 26,00% en Easy) y muy inferior al 40,00% del modelo frontera de referencia; el adaptador no es adecuado para tareas donde se exige exito end-to-end sin supervision.
- El rendimiento se mide exclusivamente en un dominio vertical (compras y facturacion en Odoo 19); no hay evidencia de generalizacion a otros dominios.
- Solo soporta ingles y chino; no se declara soporte de castellano.
- El adaptador depende del modelo base Qwen3.5-9B y de la libreria PEFT; no es un modelo autonomo.
- Riesgo de alucinacion en tool calling y en la aplicacion de reglas de negocio no vistas; el propio autor reporta 0/56 en umbrales de pago inicial para los grupos G0-G3, lo que sugiere fragilidad ante reglas ocultas.
- La comparacion con GPT-6.2-sol se basa en un recuento de parametros estimado y no verificado, segun admite el propio autor.
- La licencia Apache-2.0 aplica al adaptador; deben revisarse las condiciones del modelo base Qwen3.5-9B para uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/lynx-cognition/lynx-cognition-bench-v1-qwen3.5-9b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio del benchmark: https://github.com/elliothux/lynx-cognition-bench
- Informe tecnico (ingles): https://github.com/elliothux/lynx-cognition-bench/blob/main/docs/TECHNICAL-REPORT.md
- Informe tecnico (chino): https://github.com/elliothux/lynx-cognition-bench/blob/main/docs/TECHNICAL-REPORT.zh-CN.md
- Protocolo de evaluacion: https://github.com/elliothux/lynx-cognition-bench/blob/main/docs/METHODOLOGY.md
- Dataset del benchmark: https://huggingface.co/datasets/elliothux/lynx-cognition-bench
- Open Compute: https://open-compute.dev
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
