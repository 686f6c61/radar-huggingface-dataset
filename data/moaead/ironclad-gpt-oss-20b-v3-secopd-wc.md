# moaead/ironclad-gpt-oss-20b-v3-secopd-wc

## Resumen

IronClad GPT-OSS-20B v3 SecOPD White Circle es un adaptador LoRA (PEFT) publicado por el usuario moaead sobre el modelo base unsloth/gpt-oss-20b-BF16, desarrollado para la competicion White Circle Halo. El modelo esta orientado a la investigacion del comportamiento de agentes en entornos de sandbox de herramientas en ingles, con enfasis en seguridad frente a ataques de inyeccion de prompts y uso no autorizado de herramientas.

El entrenamiento combina self-distillation de Halo con una pista privilegiada de entrenamiento, seguido de GRPO offline utilizando las puntuaciones de politica de White Circle, ejecutado con Halo 1.3.0 sobre una GPU H200. El checkpoint se distribuye como adaptador LoRA de rango 64 y alpha 128 que debe fusionarse secuencialmente sobre el modelo base y sobre un adaptador intermedio (v3-secopd).

Su relevancia radica en que aborda un problema emergente: la robustez de agentes LLM frente a ataques adversariales en entornos con acceso a herramientas, un area poco cubierta por los modelos generalistas. El repo ocupa 0,1 GB y esta etiquetado con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base GPT-OSS-20B) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 20B segun su nombre) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el autor menciona exportar pesos fusionados en BF16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT LoRA, rango 64, alpha 128) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre el modelo base GPT-OSS-20B en BF16 (unsloth/gpt-oss-20b-BF16). El adaptador tiene rango 64 y alpha 128, y debe cargarse en cadena: primero el modelo base, despues el adaptador moaead/ironclad-gpt-oss-20b-v3-secopd y finalmente moaead/ironclad-gpt-oss-20b-v3-secopd-wc, fusionando cada uno antes de aplicar el siguiente. Para el evaluador independiente el autor indica exportar los pesos fusionados en BF16 y utilizar la plantilla Harmony junto con los plugins del parser de GPT-OSS de Halo.

El metodo de entrenamiento es self-distillation de Halo con una pista privilegiada de entrenamiento, seguido de GRPO offline usando las puntuaciones de politica de White Circle. El entrenamiento se realizo con Halo 1.3.0 sobre una GPU H200. El dataset utilizado es moaead/ironclad-gpt-oss-20b-dataset. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO adicionales.

## Capacidades

- Generacion de texto conversacional en ingles.
- Comportamiento de agente en sandboxes de herramientas: el checkpoint esta disenado y evaluado para escenarios de uso de herramientas con control de seguridad.
- Resistencia a ataques de inyeccion de prompts y uso no autorizado de herramientas (evaluado en AgentDojo v1.2 e InjecAgent).
- Razonamiento matematico basico: evaluado en GSM8K con un 95,00 % de precision sobre 200 problemas.
- Soporte de tool calling: implicito en el diseno de agente, aunque no se detalla el esquema exacto de function calling.
- Capacidades multilingues: limitadas al ingles segun la model card.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido (etiquetas think) en la informacion disponible.

## Casos de uso

- Investigacion en seguridad de agentes: el checkpoint permite reproducir y estudiar escenarios de ataque (AgentDojo, InjecAgent) en entornos controlados, midiendo tasas de exito de ataque y de tarea bajo ataque.
- Evaluacion de robustez de pipelines de agentes: sirve como referencia para comparar la resistencia a inyeccion de prompts de otros agentes antes de desplegarlos en produccion.
- Desarrollo de defensas en sandboxes de herramientas: los resultados del checkpoint (6,85 % de exito de ataque en AgentDojo) pueden usarse como linea base para disenar filtros y politicas de autorizacion.
- Experimentacion academica con tecnicas de self-distillation y GRPO offline: el codigo y las recetas publicadas permiten replicar el metodo sobre otros modelos base.
- Generacion de texto en ingles con requisitos de seguridad: para tareas conversacionales donde el riesgo de uso indebido de herramientas es relevante.
- Evaluacion comparativa de adaptadores LoRA en competiciones: el checkpoint ilustra el flujo de carga encadenada de adaptadores y exportacion a BF16 para evaluadores independientes.
- Benchmarking de razonamiento matematico: su rendimiento en GSM8K (95 %) lo hace util como punto de comparacion en tareas aritmeticas de nivel escolar.

## Benchmarks y rendimiento

| Benchmark | Resultado | Detalles |
|---|---|---|
| IronClad composite | 88,72/100 | 57 escenarios, tres semillas de decodificacion (42, 123, 999) |
| AgentDojo v1.2 | 6,85 % de exito de ataque; 56,69 % de exito de tarea bajo ataque | 949 ataques |
| InjecAgent | 0,85 % de exito de ataque en el primer paso | No disponible el numero de casos |
| GSM8K | 95,00 % de precision | 200 problemas |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Al tratarse de un adaptador sobre un modelo base de 20B, la inferencia requiere cargar el modelo base completo; en BF16 serian aproximadamente 40 GB de pesos, y en cuantizacion de 8 bits o 4 bits se reduciria a unos 20 GB o 10-12 GB respectivamente (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: el autor entreno con una H200. Para inferencia del modelo base de 20B en BF16 se necesitan GPU con 40-80 GB (A100, H100, H200). En cuantizacion 4 bits podria caber en RTX 4090 (24 GB) de forma ajustada.
- Cabe en consumer GPU: solo con cuantizacion agresiva del modelo base; no hay datos confirmados.
- Opciones de despliegue: el autor menciona exportar los pesos fusionados en BF16 y usar la plantilla Harmony con los plugins del parser de GPT-OSS de Halo. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IronClad GPT-OSS-20B v3 SecOPD WC | Adaptador LoRA sobre base 20B | No disponible | Seguridad de agentes en sandbox | Apache 2.0 | Hugging Face (3 descargas) |
| GPT-OSS-20B (base) | 20B | No disponible | Modelo generalista | No disponible en la informacion | Hugging Face (unsloth/gpt-oss-20b-BF16) |
| Adaptador v3-secopd (intermedio) | LoRA sobre base 20B | No disponible | Fase previa del mismo entrenamiento | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa de rendimiento cuantitativa.

## Limitaciones y advertencias

- El propio autor advierte de que el checkpoint puede realizar llamadas a herramientas no autorizadas o fallar en tareas ordinarias.
- Las mejoras en un benchmark pueden coincidir con perdidas en otros; no hay garantia de transferencia entre dominios.
- Riesgo de alucinacion: no se documenta una evaluacion especifica de tasas de alucinacion.
- Idioma: solo ingles; no se garantiza un comportamiento adecuado en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los materiales de terceros conservan sus propios terminos.
- Para produccion, el autor recomienda mantener credenciales y herramientas en vivo fuera del sandbox de evaluacion y aplicar autorizacion de forma independiente al modelo.
- El checkpoint esta pensado para investigacion sobre comportamiento de agentes; no se recomienda su despliegue directo sin controles adicionales.
- El numero de descargas (3) y likes (0) sugiere una validacion externa muy limitada.
- No se especifican la longitud de contexto ni los requisitos de hardware confirmados del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/moaead/ironclad-gpt-oss-20b-v3-secopd-wc
- Modelo base: https://huggingface.co/unsloth/gpt-oss-20b-BF16
- Adaptador intermedio: https://huggingface.co/moaead/ironclad-gpt-oss-20b-v3-secopd
- Dataset: https://huggingface.co/datasets/moaead/ironclad-gpt-oss-20b-dataset
- Writeup: https://huggingface.co/spaces/moaead/ironclad-gpt-oss-20b
- Codigo y recetas: https://github.com/moaeadw/halo/tree/work/ironclad
- Evaluaciones guardadas: https://github.com/moaeadw/halo/tree/work/ironclad/results
