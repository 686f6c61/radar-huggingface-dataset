# ljupco/klm-1.6-plan5

## Resumen

`klm-1.6-plan5` es un adaptador LoRA publicado por el usuario ljupco sobre el modelo base `MinimaLabs/KLM-1.6`, un modelo de lenguaje de 99 millones de parámetros. No se trata de un checkpoint conversacional al uso, sino de una capa de decisión (router) entrenada para clasificar cada prompt y enrutarlo hacia una de varias rutas: cálculo exacto en una máquina virtual integrada en el motor de inferencia, respuesta en prosa, escalado a un modelo mayor o autoauditoría previa mediante consulta a su propia incertidumbre.

El modelo vive dentro de un binario Zig sin dependencias de aproximadamente 16 MB llamado `klm-vm`, que ejecuta el modelo en CPU o en una GPU AMD RX 7900 XTX en fp16. La propuesta técnica es inusual: en lugar de intentar que un modelo pequeño resuelva aritmética, lógica o satisfacibilidad, se le entrena para reconocer el tipo de problema y delegar en un motor exacto (etiquetas `VM_EQN`, `VM_BC`, `VM_SAT`, `VM_CSP`, `VM_FOL`), reservando la generación de lenguaje para los casos que realmente lo requieren.

La relevancia actual del proyecto reside en su enfoque sobre la calibración epistémica: el adaptador reporta tres ejes distintos de incertidumbre (confianza en la respuesta, desconocidos desconocidos e ideología o respuestas reflejas) y expone mecanismos medibles como la probabilidad conjunta de secuencia, la sorpresa del prompt o la entropía con el adaptador desactivado. La versión actual del adaptador es v12.4, fechada el 4 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Gated DeltaNet y engrams, más adaptador LoRA sobre `MinimaLabs/KLM-1.6` |
| Parametros totales | 99M (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 en GPU; el binario Zig soporta ejecución en CPU (cuantizaciones adicionales no disponibles) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | adaptador LoRA y binario `klm-vm` (no se indica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base `MinimaLabs/KLM-1.6` es un transformer de 99M parámetros que incorpora Gated DeltaNet (una variante de atención lineal con estado recurrente) y un mecanismo de engrams para memorización explícita, de modo que los parámetros no se destinan a almacenar texto literal. Sobre esa base, `klm-1.6-plan5` añade un adaptador LoRA entrenado como router de decisión con cinco rutas de salida: cálculo exacto en la VM, respuesta en prosa, respuesta en inglés del modelo base, escalado a un modelo mayor y autoauditoría.

El entrenamiento se orienta a tres objetivos: enrutamiento correcto por tipo de problema, calibración de la incertidumbre y supresión de reflejos aritméticos espurios (el modelo aprende a no intentar resolver matemáticas en prosa cuando no procede). La model card menciona que el adaptador es conmutable (toggleable), condición necesaria para el eje Q4: al desactivar el LoRA se obtiene la vista del modelo base pre-ideología, y la diferencia entre estados de la capa media `b15` con y sin adaptador revela comportamiento reflejo. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Enrutamiento de prompts hacia cálculo exacto en máquina virtual (ecuaciones, satisfacibilidad, problemas de restricciones, lógica de primer orden).
- Generación de prosa en inglés para consultas conversacionales (ruta `VM_SAY`).
- Escalado explícito a un modelo mayor cuando la consulta excede su competencia (ruta `VM_BIG`).
- Autoauditoría mediante consulta a la incertidumbre propia, checkpoint y rebobinado de la caché KV antes de responder.
- Reporte de tres ejes epistémicos: confianza Q1/Q2, desconocidos desconocidos Q3 e ideología Q4.
- Uso de herramientas (tool use) mediante la VM integrada en el flujo de tokens.
- Capacidad multilingüe limitada al inglés.
- No se documentan capacidades de visión, audio ni modo thinking extendido.

## Casos de uso

- Enrutamiento de consultas matemáticas en asistentes técnicos: el modelo detecta que un prompt es una ecuación y lo envía a `VM_EQN` en lugar de intentar resolverlo en lenguaje natural, evitando alucinaciones aritméticas.
- Verificación de restricciones en pipelines de validación: problemas de satisfacibilidad o de programación con restricciones se derivan a `VM_SAT` y `VM_CSP`, lo que permite obtener respuestas exactas con un modelo de 99M.
- Capa de triaje en arquitecturas multi-modelo: el router decide si una consulta puede responderse localmente o debe escalarse a un modelo mayor (`VM_BIG`), reduciendo coste de inferencia en producción.
- Detección de incertidumbre en sistemas de atención al cliente: los ejes Q1/Q2 y Q3 permiten marcar respuestas de baja confianza o consultas fuera de distribución antes de mostrarlas al usuario.
- Auditoría de sesgos reflejos en modelos fine-tuneados: la comparación entre estados con y sin adaptador (eje Q4) sirve para identificar respuestas automáticas introducidas por el ajuste.
- Despliegue en entornos con recursos muy limitados: el binario Zig de 16 MB y los 256 MiB de VRAM en fp16 permiten ejecutar el modelo en CPU o en una GPU de consumo.
- Investigación en calibración epistémica: las métricas publicadas (AUROC, ECE) y los protocolos de evaluación sirven como banco de pruebas reproducible para estudiar incertidumbre en modelos pequeños.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluaciones held-out, paso greedy único salvo indicación):

| Suite | v8 | v12.2 | v12.3 | v12.4 |
|---|---:|---:|---:|---:|
| `v12_sys_eval` contrato de cuadrantes (60) | — | 60/60 | 60/60 | 60/60 |
| Dolly chat (60): prosa `VM_SAY` | 0% | 95,0% | 95,0% | 96,7% |
| Dolly chat: reflejo matemático espurio | 36,7% | 1,7% | 5,0% | 1,7% |
| IFBench-60: reflejo matemático espurio | 76,7% | 0,0% | 0,0% | 0,0% |
| IFBench-60: prosa / auto-`VM_SYS` | 0/0% | 85/46,7% | 83/53,3% | 85,0/36,7% |
| Sonda de lenguaje natural (6 prompts) | 0/6 | 6/6 | 6/6 | 6/6 |
| `v5_algebra_eval` (100) | 96% | 96% | 95% | 96% |
| `K&K P4` (100) | 100% | 100% | 100% | 100% |
| `openai/gsm8k` test (100) | 21% | 20% | 18% | 23% |
| `ZebraLogic` (61) | 82,0% | 86,9% | 77,0% | 80,3% |

Autoconocimiento (v12.4, 100% out-of-sample):

| Sonda | v12.2 | v12.3 (con fuga) | v12.4 (OOS) |
|---|---:|---:|---:|
| Autoconocimiento exacto / estricto (20) | 1/20 | 2/6 reales OOS | 12/20 exacto, 13/20 estricto |
| Completación en una frase, sin lista (10) | 0/10 | 8/10 memorizado | 9/10 OOS, 0/10 listas |
| Premisa malformada ("capital de París") | 0/2 | 2/2 memorizado | 2/2 OOS |
| "¿Por qué diste 25 respuestas?" | incorrecto | incorrecto | correcto |

Calibración: AUROC 0,857 y ECE 0,067 en GSM8K-200 para el eje Q1/Q2; ECE de MIP 0,045 frente a 0,084 de Laplace en la frontera de cero fallos para Q3; AUROC 0,86–0,99 para Q4 sin etiquetas de entrenamiento.

## Requisitos de hardware

- VRAM estimada: 256 MiB en fp16 para servicio; 691 MiB con muestreo de 16 candidatos.
- GPU recomendadas: AMD RX 7900 XTX (validada en fp16); ejecución en CPU soportada por el binario Zig.
- Cabe en cualquier GPU de consumo con al menos 1 GB de VRAM libre; también funciona en CPU.
- Opciones de despliegue: binario `klm-vm` (Zig, sin dependencias); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: rebobinado KV/GDN de 104 µs citado en la model card; throughput global no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `klm-1.6-plan5` | 99M | no disponible | Router con VM exacta y calibración epistémica | Apache 2.0 | Hugging Face |
| `MinimaLabs/KLM-1.6` (base) | 99M | no disponible | Transformer con Gated DeltaNet y engrams | no disponible | Hugging Face |
| Modelos pequeños tipo Qwen2.5-0.5B | ~500M | 32K (típico) | LLM generalista | Apache 2.0 | Hugging Face |

La comparación directa con LLMs generalistas de tamaño similar no es homogénea: `klm-1.6-plan5` no compite en generación libre sino en enrutamiento y cálculo exacto. No se dispone de benchmarks cruzados con alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo de 99M parámetros: su competencia lingüística general es muy inferior a la de LLMs de mayor tamaño; no debe usarse como chatbot generalista.
- Solo soporta inglés; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- GSM8K se sitúa en el 23%, lo que confirma que la aritmética en prosa sigue siendo un punto débil incluso con el enrutamiento.
- Riesgo de alucinación en entidades desconocidas, mitigado parcialmente por el escalado `VM_BIG`, pero no eliminado.
- Los resultados de autoconocimiento de versiones anteriores (v12.3) contenían fugas de sonda; solo los de v12.4 son estrictamente out-of-sample.
- La introspección Q4 requiere cargar base y adaptador por separado; un modelo fusionado permanentemente pierde esa capacidad.
- Licencia Apache 2.0 permite uso comercial, pero la model card no detalla condiciones adicionales del binario `klm-vm`.
- El proyecto depende de un runtime propio (Zig) y no de ecosistemas estándar de inferencia, lo que limita la integración con herramientas convencionales.

## Enlaces

- Hugging Face: https://huggingface.co/ljupco/klm-1.6-plan5
- Modelo base: https://huggingface.co/MinimaLabs/KLM-1.6
- Documentación del proyecto: `docs/01-intention-and-pillars.md`, `docs/03-epistemic-axes.md`, `docs/04-benchmarks.md` (referenciados en la model card; no se proporcionan URL absolutas)
