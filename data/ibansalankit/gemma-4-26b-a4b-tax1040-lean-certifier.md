# ibansalankit/gemma-4-26b-a4b-tax1040-lean-certifier

## Resumen

Gemma 4 26B-A4B tax-1040 Lean certifier es un ajuste fino supervisado (SFT) del modelo multimodal google/gemma-4-26B-A4B-it, publicado por el usuario ibansalankit en Hugging Face. Su proposito es muy concreto: recibe un programa Python que calcula el impuesto federal estadounidense (linea 16 del Form 1040 de 2024, solo salarios), lo traduce a Lean 4 y emite un certificado formal de equivalencia con un modelo Lean de la regla del IRS, o bien una refutacion con un contraejemplo que tanto Python como Lean pueden verificar. El modelo se creo para la competicion White Circle Halo (pista ft-gemma).

La relevancia tecnica esta en el enfoque de verificacion: Lean actua como juez y una respuesta solo cuenta si compila, si la traduccion es fiel y si la prueba o el contraejemplo se valida. Esto permite tolerar fallos del modelo sin aceptar certificados erroneos, un patron util para pipelines donde la correccion formal es requisito.

El ajuste se hizo con LoRA r32 sobre atencion y expertos, fusionado a bf16, sobre el dataset ibansalankit/certified-tax-1040-lean. El modelo base es un MoE de 25.805.936.206 parametros totales con 4B activos (segun el sufijo A4B), y el repo ocupa 53,6 GB. Los prompts de evaluacion son largos (14-17k tokens) y el modelo responde sin modo de razonamiento explicito, usando la plantilla de chat gemma4-nothink.jinja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base google/gemma-4-26B-A4B-it), ajuste fino SFT con LoRA r32 fusionado a bf16 |
| Parametros totales | 25.805.936.206 |
| Parametros activos | 4B (según nomenclatura A4B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors bf16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-26B-A4B-it, un transformer con mezcla de expertos (MoE) de aproximadamente 25,8 mil millones de parametros totales y 4 mil millones activos por token. El ajuste fino se realizo mediante SFT con LoRA de rango 32 aplicado a las capas de atencion y a los expertos, y posteriormente fusionado a bf16 para producir los pesos finales. No se detalla el numero de tokens de entrenamiento ni la composicion completa del dataset, aunque se indica que se uso ibansalankit/certified-tax-1040-lean.

La innovacion principal no esta en la arquitectura sino en el protocolo de evaluacion y en el objetivo de la tarea: el modelo traduce codigo Python a Lean 4 y genera pruebas formales o contraejemplos verificables. La evaluacion se hace con Lean como oraculo, de modo que cualquier certificado incorrecto se rechaza automaticamente. El modelo responde sin modo de pensamiento (nothink) y requiere una plantilla de chat especifica, con prompts de 14-17k tokens que incluyen la regla completa, los enunciados de lemas y dos ejemplos resueltos.

## Capacidades

- Traduccion de codigo Python a Lean 4 en el dominio del calculo del impuesto federal estadounidense (Form 1040, linea 16, solo salarios, ano fiscal 2024).
- Generacion de pruebas formales de equivalencia entre el programa Python y un modelo Lean de la regla del IRS.
- Generacion de contraejemplos refutatorios cuando el programa Python es incorrecto, verificables en Python y en Lean.
- Razonamiento sobre cinco estados de declaracion (filing status), deduccion estandar basica, tabla de impuestos del IRS y tramos.
- Verificacion de codigo: el modelo comprueba programas, no documentos fiscales.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible como capacidad general; el flujo de reparacion con feedback de Lean se describe en la evaluacion (8 muestras mas una reparacion).
- Capacidades multilingues: no disponible.
- Capacidades especiales: modo sin razonamiento explicito (nothink), integracion con Lean 4 como verificador.

## Casos de uso

- Verificacion de software fiscal: dado un programa Python que calcula la retencion o el impuesto debido, el modelo genera una prueba Lean de que coincide con la especificacion del IRS para todos los contribuyentes del dominio, lo que permite auditar codigo fiscal antes de produccion.
- Deteccion de bugs en calculadoras de impuestos: el modelo refuta programas incorrectos con un contraejemplo concreto que se puede reproducir en Python y validar en Lean, util para pruebas de regresion en herramientas fiscales.
- Pipeline de CI/CD con verificacion formal: integrado en un flujo que compila las pruebas generadas con Lean, el modelo actua como generador de obligaciones de prueba y el compilador como filtro, de modo que solo se aceptan certificados validos.
- Investigacion en verificacion neuro-simbolica: sirve como banco de pruebas para estudiar la traduccion automatica de codigo a asistentes de pruebas y la generacion de certificados con oraculo externo.
- Generacion de especificaciones formales a partir de codigo: el modelo puede usarse para producir enunciados de lemas y pruebas sobre funciones de calculo tributario, reutilizables en bibliotecas Lean.
- Evaluacion comparativa de modelos en tareas de verificacion: al estar disenado para la competicion Halo, permite medir la tasa de certificados correctos y la ausencia de certificados falsos frente a otros modelos.
- Reparacion guiada por feedback del compilador: el flujo de 8 muestras mas una reparacion con la salida de Lean se puede adaptar a otros dominios donde exista un verificador formal.

## Benchmarks y rendimiento

Resultados en la competicion Halo 1.3.0 (80 tareas, 20 por split, una respuesta greedy por tarea, imagen publica en una B200):

| Modelo | Seed 0 | Seed 1 | Seed 2 | Media |
|---|---|---|---|---|
| Gemma 4 26B-A4B base | 3 | 5 | 5 | 5,4% |
| Este modelo | 54 | 55 | 53 | 67,5% |

Desglose por split (seeds 0/1/2, sobre 20 tareas cada uno): estilo de entrenamiento 19/19/19, tipo de bug no visto 14/16/13, estilo de tabla 19/18/18, estilo top-down no visto (peel) 2/2/3. Sin certificados falsos en ninguna ejecucion.

Sobre 33 programas fiscales escritos por otros LLM (no vistos en entrenamiento): resuelve 19 con una respuesta muestreada y 31 con 8 muestras mas una reparacion con feedback de Lean (GPT-5.6 Terra: 33). Certifica 7 programas correctos y refuta 24 defectuosos, sin certificados falsos.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 52 GB solo para pesos (25,8B parametros x 2 bytes), mas overhead de activaciones y cache KV; se recomienda un minimo de 64-80 GB.
- GPU recomendadas: B200 (usada en la evaluacion oficial), H100 80 GB, A100 80 GB. En A100 40 GB no cabe en bf16 sin cuantizacion.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en bf16; seria necesaria cuantizacion a 4 bits (no publicada en el repo) para acercarse, y aun asi el modelo completo no entra con comodidad.
- Opciones de despliegue: transformers con la plantilla gemma4-nothink.jinja; el script de evaluacion soporta backend hf. Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible en la informacion proporcionada.
- Latencia y throughput: no disponibles. Los prompts son largos (14-17k tokens), lo que incrementa el coste de prefill; la evaluacion uso 14 workers y batch 8 en una B200.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en Halo (media) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo | 25,8B totales / 4B activos | no disponible | 67,5% (3 seeds) | apache-2.0 | Hugging Face |
| Gemma 4 26B-A4B base | 25,8B totales / 4B activos | no disponible | 5,4% (3 seeds) | apache-2.0 (modelo base) | Hugging Face |
| GPT-5.6 Terra | no disponible | no disponible | 33/33 en el subconjunto de 33 programas LLM | propietaria | API |

No se dispone de datos de otros modelos ajustados para esta tarea en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: solo la porcion de la linea 16 del Form 1040 que cubre salarios, sin otras rentas, creditos ni deducciones itemizadas, y solo para el ano fiscal 2024.
- El modelo verifica codigo, no lee documentos fiscales; no debe usarse para extraer datos de declaraciones.
- Los programas del conjunto principal de evaluacion provienen del generador del propio autor; los 33 programas escritos por otros LLM son una comprobacion externa pero de tamano reducido.
- El estilo de codificacion top-down (peel) sigue mayoritariamente sin resolverse con una sola respuesta (2-3 de 20).
- Riesgo de alucinacion en la traduccion a Lean: una traduccion infiel podria producir una prueba valida sobre una especificacion incorrecta; el protocolo mitiga certificados falsos, pero no garantiza fidelidad semantica en todos los casos.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia apache-2.0, que permite uso comercial; conviene revisar igualmente las condiciones del modelo base google/gemma-4-26B-A4B-it.
- Requiere la plantilla de chat gemma4-nothink.jinja y responde sin modo de razonamiento; usarlo con otras plantillas puede degradar los resultados.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ibansalankit/gemma-4-26b-a4b-tax1040-lean-certifier
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/ibansalankit/certified-tax-1040-lean
