# henryht11111/harborview-qwen35-9b-sft-v13-tooluse

## Resumen

Harborview-qwen35-9b-sft-v13-tooluse es un adaptador LoRA (PEFT) entrenado sobre el modelo base Qwen/Qwen3.5-9B por el usuario henryht11111. El adaptador está orientado al uso nativo de herramientas (tool calling) en un contexto empresarial muy concreto: la gestión de acceso basado en roles (RBAC) y la operación sobre documentos de trabajo reales (.xlsx, .docx) en un supuesto grupo dental anonimizado llamado Harborview Dental Group. Se presenta como un ejemplo de "modelo como software": un ajuste fino barato y rápido que compila reglas internas de una organización dentro de un modelo de 9B ejecutable en una sola máquina.

El checkpoint se entrenó con el framework propietario Halo 1.3.0 (variante SMPO/SFT) en unos 4 minutos y con un coste declarado de aproximadamente 0,30 dólares sobre una GPU RTX 6000 PRO. El autor reporta 4/4 pasadas end-to-end de tool calling nativo sobre ficheros de clínica reales, 0/24 de falsos rechazos y actualizaciones zero-shot de turnos de trabajo en Excel mediante la herramienta `update_shift_roster`.

La relevancia del modelo es fundamentalmente demostrativa: ilustra una metodología de ajuste ligero para inyectar políticas de acceso y flujos documentales en un LLM pequeño, con el aliciente de mantener los datos en local. No obstante, el repositorio tiene cero descargas y cero likes en el momento de la consulta, no publica la model card completa en el canal de Hugging Face y las cifras de rendimiento dependen de un benchmark propio del autor que no se puede verificar de forma independiente.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen/Qwen3.5-9B |
| Parametros totales | 9B en el modelo base; el adaptador LoRA ocupa 0,7 GB en disco (r=64, alpha=128) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-9B; no se especifica en la información proporcionada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT; requiere cargar el modelo base Qwen3.5-9B por separado) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 64 y alpha 128 aplicado sobre Qwen/Qwen3.5-9B, un transformer decoder-only de la familia Qwen 3.5. El entrenamiento se realizó con el framework Halo 1.3.0 en su variante SFT (supervised fine-tuning) y con la técnica que el autor denomina SMPO, sobre una GPU RTX 6000 PRO. El coste declarado es de aproximadamente 0,30 dólares y 4 minutos de cómputo, lo que sitúa el ajuste en la categoría de experimentos de bajo presupuesto.

El objetivo del entrenamiento es doble: por un lado, enseñar al modelo a emitir llamadas nativas de herramienta (etiquetas de tool call) sobre documentos ofimáticos reales; por otro, alinear el comportamiento con políticas de acceso basadas en roles (RBAC) y con un conjunto de seis políticas internas que el autor denomina "White Circle". No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron fases de RLHF o DPO posteriores al SFT. Tampoco se especifican innovaciones arquitectónicas propias más allá del uso del framework Halo.

## Capacidades

- Generación de texto y razonamiento general heredados del modelo base Qwen3.5-9B.
- Tool calling nativo: emisión de etiquetas de tool call con 4/4 pasadas end-to-end reportadas sobre ficheros .xlsx y .docx de clínica.
- Operación sobre documentos ofimáticos: actualización zero-shot de turnos de trabajo en Excel mediante la herramienta `update_shift_roster`.
- Aplicación de políticas RBAC: el adaptador está entrenado para respetar reglas de acceso por rol y evitar filtraciones en escenarios de RAG.
- Cumplimiento de políticas internas: el autor reporta 98,6% de cumplimiento en un conjunto de seis políticas ("White Circle").
- Reducción de falsos rechazos: 0/24 (0,0%) de falsos rechazos reportados en el checkpoint.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Automatización de atención interna en clínicas o franquicias: el adaptador puede gestionar consultas sobre turnos, documentación y políticas internas leyendo ficheros .xlsx y .docx, y actualizar el roster de turnos mediante tool calling sin intervención humana.
- Asistente RBAC para intranets corporativas: dado que el ajuste está orientado a reglas de acceso por rol, se puede desplegar como capa de control en un pipeline RAG para que el modelo filtre documentos según el rol del usuario antes de responder.
- Gestión documental ofimática: actualización y consulta de hojas de cálculo y documentos Word en flujos administrativos (turnos, inventarios, partes de trabajo) usando las herramientas nativas entrenadas.
- Prototipado rápido de asistentes verticales: el bajo coste de entrenamiento (4 minutos, ~0,30 dólares) permite crear variantes por departamento o por cliente sin reentrenar el modelo base.
- Despliegue on-premise con datos sensibles: al ser un adaptador sobre un modelo de 9B ejecutable en una sola GPU, encaja en escenarios donde los datos no pueden salir de la organización (sanidad, legal, RRHH).
- Evaluación de metodologías de ajuste ligero: sirve como referencia reproducible para equipos que quieran comparar SFT con LoRA frente a otras técnicas de alineación en tareas de tool use y cumplimiento de políticas.
- Demostración de "modelo como software": útil para formar a equipos internos en la idea de compilar reglas de negocio en un modelo privado de bajo coste.

## Benchmarks y rendimiento

Los únicos datos disponibles son los reportados por el autor en la model card. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Metrica | Resultado reportado | Contexto |
|---|---|---|
| Fugas RAG no autorizadas | 0/63 (0,0%) | 3 semillas independientes, grupo dental anonimizado de 14 ubicaciones |
| Cumplimiento de políticas "White Circle" | 98,6% | En vivo, 6 políticas |
| Latencia | 1,34 s | 7,0x más rápido que GPT-6.2 según el autor |
| Pasadas end-to-end de tool call nativo | 4/4 | Sobre ficheros .xlsx/.docx reales |
| Falsos rechazos | 0/24 (0,0%) | Checkpoint v13 |
| Coste de entrenamiento | ~0,30 USD / 4 min | Halo 1.3.0 SFT, 1x RTX 6000 PRO |

Las comparaciones con GPT-6.2, GPT-4.1, DeepSeek-V4-Pro y Claude Opus 5.5 provienen exclusivamente del autor y no se han verificado de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo de 9B en precisión completa se requieren del orden de 18-20 GB, y en cuantización de 4 bits alrededor de 6-8 GB (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: el entrenamiento se realizó en una RTX 6000 PRO; para inferencia se puede usar A100, H100, L40S o RTX 4090.
- ¿Cabe en GPU de consumo? Con cuantización de 4 bits es plausible en RTX 4090 (24 GB) y RTX 3090 (24 GB); en 8 bits requeriría GPUs de 24 GB o superiores.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar el modelo base Qwen3.5-9B y fusionar o aplicar el adaptador. Opciones habituales: vLLM, TGI, llama.cpp (previa conversión a GGUF) y Ollama (previa conversión). El repositorio no incluye pesos en GGUF.
- Latencia y throughput: el autor reporta 1,34 s de latencia en su entorno de demostración; no se especifican tokens por segundo ni throughput.

## Comparativa con modelos similares

No se dispone de datos verificables de modelos comparables en la misma categoría (adaptadores LoRA de tool use sobre modelos de 9B) dentro de la información proporcionada. La comparación que ofrece el autor frente a GPT-6.2, GPT-4.1, DeepSeek-V4-Pro y Claude Opus 5.5 no incluye parámetros, contexto ni detalles de licencia de esos modelos, y proviene de un benchmark propio no auditado.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| harborview-qwen35-9b-sft-v13-tooluse | 9B (base) + LoRA | no disponible | apache-2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | no disponible en esta ficha | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio no incluye una model card completa en Hugging Face; la información disponible proviene de un extracto y de enlaces externos del autor.
- Cero descargas y cero likes: no hay evidencia de uso independiente ni de validación por terceros.
- Los benchmarks son propios del autor, sobre un dataset anonimizado no público, y no se pueden reproducir ni auditar.
- El adaptador está entrenado para un dominio muy específico (gestión dental, RBAC, políticas "White Circle"); su generalización a otros dominios no está demostrada.
- Riesgo de alucinación en tool calling: aunque el autor reporta 0 falsos rechazos, no se documentan tasas de llamadas erróneas o argumentos incorrectos en herramientas.
- No se especifican los idiomas soportados ni el contexto efectivo; conviene verificar ambos contra el modelo base antes de usarlo en producción.
- Licencia apache-2.0 declarada, pero el modelo base Qwen3.5-9B puede tener condiciones adicionales que deben revisarse por separado.
- El framework Halo 1.3.0 y la técnica SMPO son propietarios del autor; la reproducibilidad del entrenamiento depende de su código en GitHub.
- El uso en producción requiere fusionar el adaptador con el modelo base y validar el comportamiento RBAC con pruebas propias; no se debe asumir que las políticas internas se cumplen sin verificación.

## Enlaces

- Hugging Face: https://huggingface.co/henryht11111/harborview-qwen35-9b-sft-v13-tooluse
- Ensayo en X: https://x.com/iamhenryyuan/status/2132113786538537225
- Demo interactiva: https://henryht11111-harborview-rbac-demo.hf.space/
- Writeup técnico y benchmarks: https://henryht11111-harborview-rbac-demo.hf.space/writeup
- Código y configuraciones Halo 1.3.0: https://github.com/onehumanbeing/halo/tree/work
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
