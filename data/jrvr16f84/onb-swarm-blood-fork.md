# jrvr16f84/onb-swarm-blood-fork

## Resumen

onb-swarm EXP-010 Blood Fork es un adaptador LoRA de tipo PEFT entrenado sobre el modelo base Qwen/Qwen2.5-Coder-1.5B-Instruct para generar codigo en el lenguaje Blood v0.0.25, un lenguaje introducido en diciembre de 2026 dentro del proyecto onb-swarm. El adaptador se publica como repositorio independiente con pesos safetensors de 147,7 MB, sin incluir el modelo base ni el conjunto de datos de entrenamiento. Su proposito es dotar a un modelo de 1.500 millones de parametros de la sintaxis y semantica de Blood sin reentrenar el modelo completo, aplicando LoRA unicamente en las capas 14 a 27 (14 capas entrenables de 28, con las capas 0 a 13 congeladas).

El modelo es relevante en el contexto de experimentos de aprendizaje continuo y de especializacion de modelos de codigo en lenguajes con exposicion nula en el preentrenamiento: la model card indica que el modelo base no tuvo exposicion a Blood v0.0.25 durante el preentrenamiento (0%). El adaptador se evaluo con un desconocido conjunto de test sellado de 102 tareas, en el que el adaptador solo alcanza 10/102 compilaciones pasadas (9,8%) y, combinandolo con un bucle determinista de reparacion del proyecto onb-swarm (blood_autofix, BloodSymbolIndex y BloodOracle con hasta 3 reintentos), llega a 18/102 pasadas (17,6%) y 22/102 compilaciones (21,6%). El propio autor señala que la mejora significativa respecto al modelo base exige ese bucle determinista y no se debe unicamente al adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal basado en Qwen2.5-Coder-1.5B-Instruct con adaptador LoRA (PEFT) |
| Parametros totales | 36.929.536 parametros entrenables en el adaptador; parametros del modelo base no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima usada en el SFT de contexto rico); contexto nativo del modelo base: no disponible |
| Tipos de cuantizacion | No disponible (los pesos del adaptador estan en float32 con base en fp16; no se documentan cuantizaciones del adaptador) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adapter_model.safetensors, 147.744.416 bytes, 196 tensores) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen2.5-Coder-1.5B-Instruct, un transformer causal, mediante LoRA con rango 64, alfa 128, dropout 0,05 y task_type CAUSAL_LM. Se adaptaron 98 modulos objetivo: las proyecciones self_attn.{q,k,v,o}_proj y mlp.{gate,up,down}_proj exclusivamente en las capas 14 a 27; las capas 0 a 13 permanecen congeladas sin adaptadores. El entrenamiento partio de un warm start del adaptador EXP-010 Phase 2 Stage-B (arm_a_fork) y de un Stage-B Phase 3b con SFT de contexto rico. El preentrenamiento continuo (CPT) de la fase 2 duro 2 epocas, seguido de 1 epoca de SFT sobre tareas verificadas; la fase 3b anadio 1 epoca de refresco std.* (1.120.795 tokens) y 1 epoca de SFT de contexto rico (1.500 filas, 5.105.404 tokens, loss masking solo sobre el objetivo, longitud maxima 4.096 tokens).

Los datos de entrenamiento son splits disjuntos por paquetes: train_tasks_v2 con 5.828 tareas (5.567 verificadas), train_syntax_cpt con 2,40 millones de tokens, 40 tareas de dev y un test sellado de 102 tareas (87 solo compilacion, 15 compilacion y test). No se entreno ni ajusto sobre el test sellado y se reporta una invarianza del selector sin fugas de 102/102 y 0 fugas en el cuerpo de las tareas objetivo. La generacion evaluada se apoya en el binario Blood v0.0.25 fijado por SHA256 (commit 427981f4, MIT) y en las herramientas deterministas blood_oracle.py, blood_autofix.py y blood_symbol_index.py del repositorio onb-swarm.

## Capacidades

- Generacion de codigo en el lenguaje Blood v0.0.25, con compilacion contra el binario fijado del lenguaje.
- Generacion de codigo asistida por contexto rico de hasta 4.096 tokens, con loss masking orientado al cuerpo objetivo.
- Reparacion iterativa mediante el bucle determinista del proyecto (BloodOracle con hasta 3 reintentos y BloodSymbolIndex, con 182 bloques inyectados de 266 reintentos y Hit@8 de 49/49 en las pistas objetivo).
- Autoedicion de codigo con blood_autofix (aunque en el test sellado acepto 0 correcciones, con 11/11 ediciones no mejorables revertidas y 0 regresiones).
- Capacidad de generacion de texto generica heredada del modelo base Qwen2.5-Coder-1.5B-Instruct; el resto de capacidades (tool calling, agentes, multilingue, vision) no estan documentadas para este adaptador.
- No se mencionan modos de razonamiento ni etiquetas think en la model card.

## Casos de uso

- Generacion de modulos Blood en pipelines de desarrollo: el adaptador produce codigo Blood v0.0.25 sobre un modelo base de 1,5B, lo que permite integrar generacion asistida en un flujo que use el compilador Blood fijado por SHA256 para validar la salida antes de aceptarla.
- Reparacion automatica de codigo Blood en CI: combinando el adaptador con blood_oracle y el bucle de reintentos del proyecto onb-swarm se pueden corregir errores de compilacion de forma determinista, con registro de reintentos, rollbacks y tasa de regresiones (en el test sellado: 92 disparos, 266 llamadas, 42 rollbacks, 32 mejoras y 0 regresiones).
- Aprendizaje de un lenguaje nuevo con exposicion cero: sirve como caso de estudio reproducible para investigadores que quieran evaluar la especializacion LoRA sobre un lenguaje ausente del preentrenamiento, partiendo de un modelo base pequeno y de una licencia permisiva.
- Despliegue en infraestructura economica: el adaptador ocupa 147,7 MB y se evaluo en T4x2 durante 3,486 h, por lo que es viable en entornos con GPU de baja VRAM para tareas de compilacion y pruebas de codigo.
- Revision de sintaxis y semantica de Blood: el modelo puede usarse como pre-filtro para detectar construcciones invalidas antes de invocar el compilador completo, reduciendo el coste de compilacion en lotes grandes.
- Experimentacion en evaluacion de modelos con conjunto sellado: la model card documenta splits disjuntos y pruebas de McNemar emparejadas, lo que lo convierte en un ejemplo de protocolo de evaluacion riguroso para adaptadores de codigo.
- Generacion de codigo en contextos de 4.096 tokens: adecuado para tareas con simbolos y firmas de varias funciones que deban mantener coherencia con un indice de simbolos (BloodSymbolIndex).

## Benchmarks y rendimiento

Resultados del conjunto de test sellado, una unica ejecucion congelada (n=102, T4x2, 3,486 h):

| Etapa | Pasada completa (1,00) | Compilacion >=0,60 | Compilacion+test compiladas (de 15) | Compilacion+test pasadas (de 15) |
|---|---:|---:|---:|---:|
| rich_single (solo adaptador) | 10/102 (9,8%) | 11/102 (10,8%) | 1/15 | 0/15 |
| + blood_autofix (0 tokens LLM) | 10/102 (9,8%) | 11/102 (10,8%) | 1/15 | 0/15 |
| final (+autofix + SymbolIndex + BloodOracle <=3 reintentos) | 18/102 (17,6%) | 22/102 (21,6%) | 4/15 | 0/15 |
| Base de referencia | 8/102 (7,8%) | 9/102 | no disponible | no disponible |

Pruebas de McNemar apareadas: final frente a rich_single, pasada 18 frente a 10 (p=0,0078125) y compilacion 22 frente a 11 (p=0,000976562); final frente al mejor resultado del modelo base con autofix sin reintentos de LLM, pasada 18 frente a 8 (p=0,0524788) y compilacion 22 frente a 9 (p=0,0146333). El adaptador solo frente al base no alcanza significancia estadistica (p=0,814529 en pasada y en compilacion). La variante full frente a fork en la evaluacion final da 25 frente a 18 pasadas (p=0,229523) y 29 frente a 22 compilaciones (p=0,264931), no significativo con n=102 y confundido con el doble de parametros entrenables. No se han publicado benchmarks como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador requiere cargar el modelo base Qwen2.5-Coder-1.5B-Instruct en fp16 (aproximadamente 3 GB de pesos, sin contar activaciones y cache KV) mas 147,7 MB de pesos del adaptador en float32; los requisitos exactos del base no estan documentados en la informacion disponible.
- GPU recomendadas: la evaluacion sellada se ejecuto en T4x2 (Modal), por lo que dos T4 son suficientes para el flujo de generacion y compilacion; no se documentan requisitos para A100 ni H100.
- Caben en GPU consumer: si, con base en el tamano del modelo base de 1,5B en fp16, un adaptador de 147,7 MB y una ventana de 4.096 tokens, es previsible que quepa en GPU consumer (por ejemplo RTX 4090 o RTX 3090); no se han publicado mediciones concretas en esas tarjetas.
- Opciones de despliegue: inferencia con transformers y PeftModel.from_pretrained sobre el base Qwen2.5-Coder-1.5B-Instruct, tal como indica la model card; no se documenta integracion con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Solo se conoce el coste de la ejecucion de evaluacion: 3,486 h en T4x2 con coste 0,00 USD en Modal.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Observaciones |
|---|---|---|---|---|---|
| onb-swarm Blood Fork (adaptador) | 36,9M entrenables sobre base 1,5B | 4.096 tokens en SFT | 18/102 pasadas (17,6%); 22/102 compiladas (21,6%) con bucle determinista | Apache-2.0 | Adaptador PEFT, requiere modelo base y toolchain Blood fijado |
| Qwen/Qwen2.5-Coder-1.5B-Instruct (base) | 1,5B | No disponible en la informacion | 8/102 pasadas (7,8%); 9/102 compiladas con autofix | Apache-2.0 | Modelo base sin exposicion a Blood v0.0.25 |
| Adaptador full organizador (variante full) | No disponible | No disponible | 25/102 pasadas; 29/102 compiladas | Apache-2.0 | Diferencia con fork no significativa (p=0,229523 pasada) |
| Otros adaptadores Blood | No disponible | No disponible | No disponible | No disponible | No se documentan en la informacion proporcionada |

## Limitaciones y advertencias

- El adaptador solo no supera de forma estadisticamente significativa al modelo base (p=0,814529 en pasada y compilacion): las mejoras reportadas dependen del bucle determinista blood_autofix + BloodSymbolIndex + BloodOracle <=3 reintentos.
- La tasa de exito sobre el test sellado es baja: 18/102 (17,6%) de pasadas completas y 0/15 de tareas de compilacion+test ejecutadas correctamente; no debe usarse como generador autonomo de codigo Blood en produccion sin compilacion y pruebas.
- El bundle es solo de pesos del adaptador: no incluye el modelo base, la toolchain Blood fijada, los datos de entrenamiento ni el split de test, por lo que la reproducibilidad exige descargar y fijar por SHA256 versiones externas.
- La evaluacion se realizo con n=102 tareas; la potencia estadistica es limitada y la comparacion full frente a fork esta confundida con el doble de parametros entrenables.
- Los idiomas soportados no estan documentados, por lo que no se garantiza un comportamiento multilingue especifico del adaptador.
- Los sesgos conocidos del modelo base Qwen2.5-Coder-1.5B-Instruct no se documentan en esta ficha; el riesgo de alucinacion en la generacion de codigo Blood no se cuantifica mas alla de los resultados de compilacion.
- Licencia Apache-2.0 en el repositorio del adaptador; deben cumplirse las condiciones de la licencia del modelo base Qwen y de la toolchain Blood (MIT) que se distribuyen por separado.
- El adaptador se entrenó con loss masking solo sobre el cuerpo objetivo y en contextos de hasta 4.096 tokens; el comportamiento fuera de esa ventana no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/jrvr16f84/onb-swarm-blood-fork
- Repositorio del proyecto: https://github.com/jrvrc/onb-swarm
- Herramienta BloodOracle: https://github.com/jrvrc/onb-swarm/blob/main/src/onb_swarm/blood_oracle.py
- Herramienta blood_autofix: https://github.com/jrvrc/onb-swarm/blob/main/src/onb_swarm/blood_autofix.py
- Herramienta BloodSymbolIndex: https://github.com/jrvrc/onb-swarm/blob/main/src/onb_swarm/blood_symbol_index.py
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
