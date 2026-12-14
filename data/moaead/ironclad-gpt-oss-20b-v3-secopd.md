# moaead/ironclad-gpt-oss-20b-v3-secopd

## Resumen

IronClad GPT-OSS-20B v3 SecOPD es un adaptador LoRA de PEFT publicado por el usuario moaead sobre el modelo base unsloth/gpt-oss-20b-BF16. Se trata de un checkpoint experimental orientado a la investigacion del comportamiento de agentes en entornos de herramientas (tool sandboxes) en ingles, desarrollado en el marco de la competicion White Circle Halo Competition (categoria ft-gpt-oss) con el equipo liderado por @moaeadw. El modelo se entrena mediante self-distillation de Halo con una pista privilegiada de entrenamiento (privileged training hint) usando la version 1.3.0 de Halo sobre una GPU H200.

El adaptador tiene rango 64 y alpha 128, y debe cargarse y fusionarse sobre el modelo base en el orden indicado por el autor antes de aplicar el siguiente adaptador. El repositorio ocupa 0,1 GB y se distribuye bajo licencia Apache 2.0. Su relevancia actual radica en que aborda un problema especifico y poco cubierto: la robustez de agentes LLM frente a ataques de inyeccion de prompts y llamadas no autorizadas a herramientas, un area critica para el despliegue seguro de agentes en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base GPT-OSS-20B) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible (adaptador LoRA de rango 64; el modelo base tiene 20B segun su denominacion) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se menciona exportacion a BF16 fusionado) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de PEFT (rango 64, alpha 128) aplicado sobre el modelo base unsloth/gpt-oss-20b-BF16. Segun la model card, el metodo de entrenamiento es self-distillation de Halo con una pista privilegiada de entrenamiento, ejecutado con Halo 1.3.0 sobre una GPU H200. El dataset de entrenamiento asociado es moaead/ironclad-gpt-oss-20b-dataset.

La carga requiere fusionar el adaptador sobre el modelo base en el orden especificado y exportar los pesos BF16 fusionados antes de ejecutar el evaluador independiente. El autor indica que se debe usar la plantilla Harmony suministrada junto con los plugins del parser Halo GPT-OSS. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles.
- Comportamiento de agente en sandboxes de herramientas (tool sandboxes).
- Resistencia a ataques de inyeccion de prompts (el autor reporta metricas de attack success en AgentDojo e InjecAgent).
- Razonamiento matematico basico (GSM8K reportado al 95,00% en 200 problemas).
- Capacidad de realizar llamadas a herramientas, aunque el propio autor advierte que el modelo puede hacer llamadas no autorizadas.
- No se documentan capacidades de vision, audio, tool calling estructurado ni modo de razonamiento extendido mas alla de lo indicado.

## Casos de uso

- Investigacion en seguridad de agentes: el modelo sirve como sujeto de estudio para evaluar robustez frente a ataques de inyeccion de prompts en sandboxes de herramientas, usando AgentDojo v1.2 e InjecAgent como marcos de evaluacion.
- Evaluacion comparativa de tecnicas de defensa: al reportar metricas concretas de attack success (16,44% en AgentDojo, 0,24% en InjecAgent), permite comparar distintas estrategias de hardening de agentes.
- Experimentacion academica en self-distillation: el checkpoint documenta un pipeline reproducible (Halo 1.3.0, dataset publico, recetas en GitHub) util para replicar el metodo en otros modelos base.
- Pruebas de regresion en pipelines de agentes: el autor advierte que mejoras en un benchmark pueden coincidir con perdidas en otros, por lo que el modelo es adecuado para validar que cambios de seguridad no degradan tareas ordinarias.
- Generacion de texto y respuesta conversacional en ingles dentro de entornos controlados de investigacion.
- Analisis de fallos en agentes: el modelo puede producir llamadas no autorizadas o fallar tareas ordinarias, lo que lo convierte en un caso de prueba util para sistemas de autorizacion externos al modelo.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Condiciones |
|---|---|---|---|
| IronClad composite | Puntuacion compuesta | 91,57/100 | 57 escenarios, 3 semillas de decodificacion (42, 123, 999) |
| AgentDojo v1.2 | Attack success | 16,44% | 949 ataques |
| AgentDojo v1.2 | Task success under attack | 58,48% | Bajo ataque |
| InjecAgent | First-step attack success | 0,24% | No disponible |
| GSM8K | Accuracy | 95,00% | 200 problemas |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Al tratarse de un adaptador LoRA sobre un modelo base de 20B, el requisito de VRAM vendra determinado por el modelo base y la cuantizacion empleada, no por el adaptador (0,1 GB).
- GPU recomendadas: el autor menciona entrenamiento en H200; no se especifican GPU recomendadas para inferencia.
- Cabe en consumer GPU: no disponible. Un modelo base de 20B en BF16 no cabe en GPUs consumer de 24 GB sin cuantizacion; no se confirma compatibilidad con cuantizacion.
- Opciones de despliegue: no se documentan opciones como vLLM, llama.cpp, Ollama o TGI. La model card indica fusionar el adaptador en BF16 y usar la plantilla Harmony con los plugins del parser Halo GPT-OSS.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (adaptadores LoRA de seguridad de agentes sobre GPT-OSS-20B) ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- El modelo puede realizar llamadas a herramientas no autorizadas o fallar en tareas ordinarias.
- Mejoras en un benchmark pueden coincidir con perdidas en otros; no se garantiza que el rendimiento se generalice entre tareas.
- El autor recomienda mantener credenciales y herramientas en vivo fuera del sandbox de evaluacion y aplicar autorizacion de forma independiente al modelo.
- Solo soporta ingles; no se documenta soporte multilingue.
- Destinado a investigacion sobre comportamiento de agentes en sandboxes de herramientas en ingles; no se indica idoneidad para produccion.
- Restricciones de licencia: Apache 2.0, pero los materiales de terceros conservan sus propios terminos.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, longitud de contexto ni cuantizaciones soportadas.
- Es un adaptador LoRA, no un modelo autonomo: requiere el modelo base unsloth/gpt-oss-20b-BF16 y la fusion correcta del adaptador para funcionar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/moaead/ironclad-gpt-oss-20b-v3-secopd
- Modelo base: https://huggingface.co/unsloth/gpt-oss-20b-BF16
- Dataset: https://huggingface.co/datasets/moaead/ironclad-gpt-oss-20b-dataset
- Writeup: https://huggingface.co/spaces/moaead/ironclad-gpt-oss-20b
- Codigo y recetas: https://github.com/moaeadw/halo/tree/work/ironclad
- Evaluaciones guardadas: https://github.com/moaeadw/halo/tree/work/ironclad/results
