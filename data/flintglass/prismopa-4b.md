# flintglass/PrismOPA-4B

## Resumen

PrismOPA-4B es un adaptador LoRA (PEFT) especializado en la generacion de politicas Open Policy Agent (OPA) en Rego v1, desarrollado por flintglass sobre el modelo base Qwen/Qwen3.5-4B. Su proposito es resolver un problema muy concreto: los modelos de proposito general rinden de forma muy pobre cuando se les pide escribir Rego valido y ejecutable, con tasas de exito en torno al 0,2 % para el modelo base en la evaluacion del autor.

El adaptador se entrena exclusivamente sobre el corpus sintetico flintglass/PrismOPA-Hard-Corpus (100 % Apache-2.0) y se evalua con ejecucion real mediante opa check --strict y opa eval contra 12 payloads JSON (4 visibles y 8 casos limite ocultos). Los resultados publicados por el autor muestran una mejora de 0,20 % a 83,20 % en Pass@1 en la suite completa, y de 1,40 % a 97,40 % en conformidad estricta con Rego v1.

Es relevante porque demuestra que un adaptador ligero de ~0,2 GB sobre un modelo de 4B puede superar en una tarea de dominio estrecho a modelos frontera de 27B a 120B en modo zero-shot, con una reduccion del 37,4 % en tokens de salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3.5-4B |
| Parametros totales | No disponible (adaptador de ~0,2 GB; el modelo base es de 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en el repositorio PEFT; existe una version GGUF separada (flintglass/PrismOPA-4B-GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); GGUF en el repositorio hermano |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre Qwen/Qwen3.5-4B, un transformer de 4.000 millones de parametros. El repositorio PEFT ocupa 0,2 GB, lo que confirma que solo se distribuyen los pesos del adaptador y no el modelo base completo; para usarlo hay que cargar Qwen/Qwen3.5-4B y aplicar el adaptador.

El entrenamiento se realizo integramente sobre flintglass/PrismOPA-Hard-Corpus, un corpus sintetico con licencia Apache-2.0 generado por profesores tambien Apache-2.0. El autor declara que la seleccion de checkpoint se hizo unicamente sobre el split de validacion y que el split de test (hard_test) contiene dominios de seguridad empresarial no vistos. No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacable no esta en la arquitectura sino en el protocolo de evaluacion: cada prediccion se valida con opa check --strict y se ejecuta en vivo con opa eval contra 12 payloads JSON, a temperatura 0,0 y con un solo ejemplo (1-shot) sin retroalimentacion.

## Capacidades

- Generacion de politicas Rego v1 conformes con Open Policy Agent v1.0.1.
- Cumplimiento estricto de la sintaxis y las reglas de Rego v1 (opa check --strict).
- Produccion de politicas ejecutables contra payloads JSON reales, no solo texto plausible.
- Razonamiento de dominio en seguridad y policy-as-code (control de acceso, autorizacion, validacion de configuracion).
- Generacion mas concisa que el modelo base: 217,4 tokens de media frente a 347,5.
- Capacidad multilingue limitada al ingles.
- No se documenta soporte de tool calling, function calling, modo thinking, vision ni audio.
- No se documenta comportamiento agentico multi-paso.

## Casos de uso

- Generacion de politicas de autorizacion en pipelines de CI/CD: el adaptador produce Rego que pasa opa check --strict en el 97,40 % de los casos, por lo que puede insertarse como paso de generacion previo a la validacion automatica en un repositorio de infraestructura.
- Migracion de reglas heredadas a Rego v1: dado que el modelo base falla casi por completo (1,40 % de conformidad estricta) y el adaptador alcanza el 97,40 %, es adecuado para reescribir politicas antiguas o mal formadas a la sintaxis v1.
- Revision de seguridad de configuraciones: el modelo genera politicas que se ejecutan contra payloads JSON, lo que permite construir checks de cumplimiento (por ejemplo, restricciones de despliegue o de red) validados con opa eval antes de aplicarlos.
- Asistente interno para equipos de plataforma: con 4B de parametros y un adaptador de 0,2 GB, puede desplegarse en una GPU de consumo para dar sugerencias de Rego en un IDE o en un chat interno, sin enviar politicas a servicios externos.
- Generacion de tests de politicas: el modelo puede producir politicas acompanadas de payloads de prueba, utiles para cubrir casos limite en bundles OPA antes de produccion.
- Prototipado rapido de policy-as-code en entornos de desarrollo: la reduccion del 37,4 % en tokens de salida abarata la inferencia y acelera la iteracion cuando se generan muchas politicas en lote.
- Evaluacion comparativa de modelos en tareas de dominio: sirve como referencia para medir cuanto mejora un adaptador especializado frente a modelos frontera zero-shot en una tarea de codigo restringida.

## Benchmarks y rendimiento

Resultados publicados por el autor en el benchmark oficial CNCF OPA v1.0.1 (hard_test, n = 500 politicas / 6.000 evaluaciones JSON en vivo):

| Modelo | All-12 Pass@1 | Rego v1 estricto | Visible 4/4 | Oculto 8/8 | Tokens medios |
|---|---:|---:|---:|---:|---:|
| PrismOPA-4B (adaptador) | 83,20 % | 97,40 % | 93,80 % | 84,00 % | 217,4 |
| Base Qwen/Qwen3.5-4B | 0,20 % | 1,40 % | 0,40 % | 0,20 % | 347,5 |
| Gemma-4-31B-IT (zero-shot) | 50,60 % | 58,80 % | 56,80 % | 50,80 % | 388,2 |
| DeepSeek-V3.2 (zero-shot) | 34,60 % | 47,20 % | 41,60 % | 35,80 % | 240,4 |
| Qwen3.8-27B (zero-shot) | 15,20 % | 18,80 % | 16,20 % | 15,20 % | 253,1 |
| Qwen3.6-35B-A3B (zero-shot) | 14,40 % | 35,80 % | 20,60 % | 14,80 % | 380,1 |
| GPT-OSS-120B (zero-shot) | 1,40 % | 2,80 % | 1,80 % | 1,60 % | 438,0 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia, un modelo base de 4B en precision completa (FP16/BF16) requiere del orden de 8-10 GB de VRAM, y en cuantizacion de 4 bits del orden de 3-4 GB; el adaptador anade ~0,2 GB.
- GPU recomendadas: no disponibles en la documentacion. Por tamano del modelo base, son razonables GPU de consumo con 8-16 GB (por ejemplo RTX 4070/4080/4090) y GPU de datacenter (A100, H100) para despliegues con concurrencia.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 8 GB o mas en cuantizacion de 4 bits, aunque el autor no publica mediciones.
- Opciones de despliegue: el repositorio es PEFT, por lo que se carga con la libreria peft sobre Qwen/Qwen3.5-4B; existe una version GGUF en flintglass/PrismOPA-4B-GGUF para Ollama, llama.cpp y LM Studio. No se documenta compatibilidad con vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-12 Pass@1 | Rego v1 estricto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PrismOPA-4B | 4B (base) + LoRA | No disponible | 83,20 % | 97,40 % | Apache-2.0 | PEFT en HF y GGUF |
| Base Qwen/Qwen3.5-4B | 4B | No disponible | 0,20 % | 1,40 % | No disponible en la informacion | HF |
| Gemma-4-31B-IT | 31B | No disponible | 50,60 % | 58,80 % | No disponible en la informacion | Zero-shot |
| DeepSeek-V3.2 | No disponible | No disponible | 34,60 % | 47,20 % | No disponible en la informacion | Zero-shot |
| GPT-OSS-120B | 120B | No disponible | 1,40 % | 2,80 % | No disponible en la informacion | Zero-shot |

La comparativa se limita a los datos del benchmark del autor; no hay comparaciones con otros adaptadores especializados en Rego.

## Limitaciones y advertencias

- El autor advierte de que hard_test, aunque usa dominios no vistos y payloads adversariales ocultos, comparte el formato de prompt de PrismOPA-Hard-Corpus; recomienda validar sobre bundles OPA propios antes de desplegar en produccion.
- El modelo solo soporta ingles; no hay datos sobre otros idiomas.
- Riesgo de alucinacion en Rego fuera de la distribucion del corpus de entrenamiento: la tasa de exito del 83,20 % implica que aproximadamente una de cada seis evaluaciones falla, por lo que la validacion con opa check y opa eval sigue siendo obligatoria.
- El adaptador no es autonomo: requiere cargar Qwen/Qwen3.5-4B, lo que anade requisitos de licencia y hardware del modelo base.
- No se documentan sesgos conocidos ni evaluaciones de seguridad fuera del dominio de policy-as-code.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen/Qwen3.5-4B, no incluida en la informacion proporcionada.
- No hay datos de longitud de contexto, cuantizacion soportada en el repositorio PEFT ni rendimiento en despliegues concurrentes.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion independiente de la comunidad.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/flintglass/PrismOPA-4B
- Version GGUF: https://huggingface.co/flintglass/PrismOPA-4B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismOPA-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
