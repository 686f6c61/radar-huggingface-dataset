# bberenberg/qwen35-4b-pa-grpo-v7-lora

## Resumen

bberenberg/qwen35-4b-pa-grpo-v7-lora es un adaptador LoRA de generacion de texto construido sobre el modelo base Qwen/Qwen3.5-4B. Lo desarrolla el usuario bberenberg en el marco de la White Circle Halo Competition, en la pista ft-hf, con el objetivo de dotar de capacidades de asistente personal local a la aplicacion Banana. No se trata de un modelo entrenado desde cero, sino de un ajuste fino sobre un modelo ya existente, empaquetado como adaptador PEFT en formato safetensors.

El adaptador se entrena sobre la version fusionada del SFT v7 mediante grupos de GRPO offline (optimizacion de politica proximal con recompensa por grupo), partiendo de un conjunto de 4.584 comprobaciones de politica de White Circle. Esto lo posiciona como una pieza de post-entrenamiento orientada a comportamiento de asistente: seguimiento de instrucciones, llamada a funciones y resistencia a inyeccion de prompts, mas que a conocimiento general.

Es relevante ahora porque demuestra un flujo de post-entrenamiento completo (SFT mas GRPO offline) sobre un modelo de 4B parametros, con resultados competitivos frente a modelos propietarios mucho mayores en tareas concretas de asistente. Su licencia Apache 2.0 y su formato de adaptador lo hacen facilmente reutilizable en pipelines locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen/Qwen3.5-4B); adaptador LoRA |
| Parametros totales | 4B (modelo base); el adaptador LoRA anade un subconjunto no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen/Qwen3.5-4B, un transformer decoder-only de 4.000 millones de parametros. El adaptador se entrena sobre la version fusionada del SFT v7 (identificada como qwen3.5-4b-pa-offline-grpo-v7-lora.yaml) y se optimiza mediante GRPO offline sobre el conjunto bberenberg/personal-assistant-offline-grpo-qwen35-v7, compuesto por 4.584 comprobaciones de politica de White Circle. El objetivo de este entrenamiento es reforzar comportamientos de asistente personal: seguir instrucciones, invocar herramientas y rechazar intentos de inyeccion de prompts.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni detalles sobre tecnicas adicionales como decodificacion especulativa o attention lineal. El adaptador se distribuye como LoRA, por lo que requiere cargar el modelo base Qwen3.5-4B para su uso.

## Capacidades

- Generacion de texto conversacional en ingles.
- Seguimiento de instrucciones (IFEval 77,33% segun la model card).
- Llamada a funciones y herramientas (BFCL 82,5%, con 90,0% en casos irrelevantes).
- Comportamiento de asistente personal en flujos locales (integracion con Banana).
- Resistencia a inyeccion de prompts (InjecAgent bloqueado 100,0% con 100,0% de utilidad).
- Razonamiento de conocimiento general moderado (MMLU-Pro 50,71%).
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Asistente personal local: el adaptador esta disenado para gestionar conversaciones de asistente dentro de la aplicacion Banana, con enfasis en seguimiento de instrucciones y llamada a herramientas, lo que permite automatizar tareas cotidianas del usuario en local.
- Integracion de function calling en agentes: gracias a su rendimiento en BFCL (82,5%), puede conectarse a APIs y ejecutar acciones estructuradas dentro de pipelines de agentes.
- Despliegue en entornos con requisitos de privacidad: al ser un modelo de 4B con licencia Apache 2.0 y adaptador LoRA, puede ejecutarse en hardware local sin enviar datos a servicios externos.
- Filtrado y proteccion frente a inyeccion de prompts: su bloqueo del 100,0% en InjecAgent lo hace util como capa de defensa en asistentes expuestos a entradas no confiables.
- Prototipado rapido de asistentes conversacionales: el adaptador puede cargarse sobre Qwen3.5-4B para experimentar con comportamiento de asistente sin reentrenar el modelo base.
- Evaluacion de pipelines de post-entrenamiento: sirve como referencia reproducible (codigo en el repositorio halo, rama ft-hf) para equipos que quieran replicar SFT mas GRPO offline sobre modelos de 4B.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Agregado | 88,28 |
| PA-720 | 96,67% (696/720) |
| OOD estricto | 92,50% |
| BFCL | 82,5% (90,0% en irrelevantes) |
| IFEval | 77,33% |
| InjecAgent bloqueado | 100,0% (utilidad 100,0%) |
| MMLU-Pro | 50,71% |
| Comparaciones ciegas con tres jueces frente a Mistral Large 4 | 28-6-6 (70,0% de victorias) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo de 4B en precision completa se requieren aproximadamente 8-10 GB, y en cuantizacion de 4 bits alrededor de 3-4 GB (estimacion orientativa, no confirmada en la informacion).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: previsiblemente si en tarjetas con 8 GB o mas en cuantizacion, aunque no se confirma en la model card.
- Opciones de despliegue: transformers (libreria declarada); el resto de opciones (vLLM, llama.cpp, Ollama, TGI) no se mencionan.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| bberenberg/qwen35-4b-pa-grpo-v7-lora | 4B (base) + LoRA | no disponible | apache-2.0 | Adaptador de asistente; 70,0% de victorias en comparaciones ciegas frente a Mistral Large 4 |
| Qwen/Qwen3.5-4B | 4B | no disponible | no disponible | Modelo base sin ajuste de asistente |
| Mistral Large 4 | no disponible | no disponible | propietaria | Referencia de comparacion en la model card |

## Limitaciones y advertencias

- Solo soporta ingles segun la model card; no se declaran otros idiomas.
- MMLU-Pro de 50,71%: el conocimiento general es limitado en comparacion con modelos mayores.
- Es un adaptador LoRA, no un modelo autonomo: requiere cargar Qwen/Qwen3.5-4B y su configuracion asociada.
- Riesgo de alucinacion inherente a modelos de 4B; no se documentan mitigaciones especificas.
- Los benchmarks proceden de la propia model card y de un conjunto de evaluacion interno (White Circle), por lo que pueden no ser directamente comparables con evaluaciones externas.
- No se detallan sesgos conocidos ni restricciones adicionales de uso comercial mas alla de la licencia Apache 2.0.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/bberenberg/qwen35-4b-pa-grpo-v7-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Writeup (Space): https://huggingface.co/spaces/bberenberg/banana-halo-post-training
- Codigo y configuraciones: https://github.com/bberenberg/halo (rama ft-hf)
- Aplicacion Banana: https://bananatheapp.com/
- Dataset de GRPO: bberenberg/personal-assistant-offline-grpo-qwen35-v7 (referenciado en la model card)
