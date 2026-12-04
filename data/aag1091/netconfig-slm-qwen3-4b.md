# aag1091/netconfig-slm-qwen3-4b

## Resumen

NetConfig SLM Qwen3-4B es un modelo de lenguaje pequeno especializado en la generacion de configuraciones para dispositivos Cisco IOS XE a partir de intenciones expresadas en lenguaje natural. Lo desarrolla el autor independiente aag1091 dentro del proyecto NetConfig SLM, un trabajo construido en publico cuyo progreso se documenta en slm.aag1091.com. El modelo parte de Qwen/Qwen3-4B-Base, un transformer denso de 4.022 millones de parametros, y se ha ajustado a parametro completo (sin adaptadores LoRA) sobre un dataset propio de 5.000 pares intencion-configuracion.

El problema que aborda es concreto: traducir instrucciones como "crea la VLAN 100 llamada USERS y asigna GigabitEthernet1/0/1 como puerto de acceso" en bloques de configuracion IOS XE sintacticamente validos y semanticamente correctos. Es relevante porque demuestra que un modelo de 4B, entrenado con un presupuesto minimo (3,19 dolares en una A100-large de Hugging Face Jobs), puede alcanzar una validacion semantica del 98,8% con Batfish en un dominio acotado, lo que abre la puerta a automatizacion de red con modelos pequenos desplegables en local.

La version publicada es la v0 del proyecto: cubre seis familias de configuracion (VLAN/L2, trunks y SVI, routing estatico, OSPF de area unica, BGP eBGP basico e interfaces y gestion) exclusivamente sobre IOS XE, con licencia Apache-2.0 y pesos disponibles en safetensors y GGUF Q4_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3), ajuste a parametro completo sobre Qwen/Qwen3-4B-Base |
| Parametros totales | 4.022.468.096 (4,02B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento uso max length 1536 |
| Tipos de cuantizacion | GGUF Q4_K_M incluido en el repo; safetensors en bf16 como pesos originales |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y GGUF (netconfig-slm-qwen3-4b-q4_k_m.gguf) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Qwen3 con 4.022 millones de parametros, tomado como base en su variante Base (sin ajuste instructivo previo). Sobre esa base se realizo un fine-tune a parametro completo en bf16, sin adaptadores, con learning rate 1e-5, schedule coseno, 2 epocas, batch efectivo de 16 y longitud maxima de 1536 tokens. El entrenamiento se ejecuto en Hugging Face Jobs sobre una A100-large con un coste total de 3,19 dolares y una perdida final de entrenamiento de 0,0254.

Los datos proceden del dataset aag1091/netconfig-slm-dataset v1.0, compuesto por 5.000 pares intencion-configuracion repartidos en seis familias: VLAN y switching L2, puertos trunk y SVI, routing estatico, OSPF de area unica, BGP eBGP basico e interfaces y gestion. Los splits son 4.496 de entrenamiento, 252 de validacion y 252 de test, estratificados con semilla 42. Cada completion de entrenamiento termina con la linea `end` de Cisco antes del token EOS, y el formato de prompt es ChatML con el identificador `<|im_start|>`. El `generation_config.json` del modelo ya incluye los EOS ids [151645, 151643].

## Capacidades

- Generacion de configuraciones Cisco IOS XE a partir de intenciones en lenguaje natural, en las seis familias cubiertas por el entrenamiento.
- Produccion de bloques de configuracion completos y cerrados con la linea `end`, lo que facilita el parseo automatico posterior.
- Generacion de configuracion L2: creacion de VLAN, asignacion de puertos de acceso, definicion de trunks y SVIs.
- Generacion de routing estatico, OSPF de area unica y BGP eBGP basico.
- Configuracion de interfaces y parametros de gestion del dispositivo.
- Formato conversacional ChatML compatible con endpoints de Hugging Face (tag endpoints_compatible).
- No dispone de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento extendido (etiquetas think) segun la informacion disponible.
- Capacidad multilingue limitada al ingles; no se documenta soporte de castellano ni de otros idiomas.

## Casos de uso

- Aprovisionamiento automatizado de switches: un pipeline recibe la intencion del ingeniero de red en texto y el modelo genera la configuracion IOS XE lista para revisar y aplicar, reduciendo el trabajo manual en tareas repetitivas de VLAN y puertos de acceso.
- Generacion de configuracion L2 en laboratorio: util para construir topologias de prueba con VLANs, trunks y SVIs de forma rapida antes de replicarlas en produccion.
- Asistente de documentacion de red: dado un cambio descrito en lenguaje natural, el modelo produce el bloque de configuracion que se incorpora al runbook o al cambio planificado, con validacion previa mediante Batfish.
- Formacion y onboarding de ingenieros junior: el modelo sirve como referencia interactiva que traduce intenciones a sintaxis IOS XE concreta en las seis familias cubiertas.
- Automatizacion de routing basico: generacion de configuraciones de routing estatico, OSPF de area unica y eBGP para despliegues de laboratorio o entornos de sucursal sencillos.
- Integracion en pipelines de CI/CD de red: al producir configuraciones cerradas con `end` y parseables por ciscoconfparse2, el modelo encaja en un flujo que valida cada cambio con Batfish antes de aplicarlo.
- Despliegue en local con llama.cpp u Ollama: al incluir un GGUF Q4_K_M y caber en GPU de consumo, permite prototipar asistentes de configuracion sin dependencia de APIs externas.

## Benchmarks y rendimiento

Evaluacion sobre el split de test reservado de 252 filas, con generaciones crudas sin truncar y decodificacion greedy, usando la escalera de validacion del proyecto (ciscoconfparse2, Batfish y comprobacion de intencion):

| Comprobacion | Resultado |
|---|---|
| Parse con ciscoconfparse2 | 100% (252/252) |
| Validacion semantica con Batfish | 98,8% (249/252) |
| Coincidencia de intencion (checker crudo) | 86,9% (219/252) |
| Coincidencia de intencion (triada) | 92,5% (233/252) |
| Tasa de parada limpia (clean-stop) | 94,8% (239/252) |

Desglose por familia en Batfish: BGP 100%, interfaces y gestion 100%, OSPF 100%, trunk y SVI 100%, routing estatico 97,6%, VLAN/L2 95,2%. En la revision triada, 14 de las 26 senalaciones fueron artefactos del checker y 12 fueron discrepancias reales. No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en bf16, aproximadamente 8 GB solo para pesos, mas overhead de contexto y activaciones; en GGUF Q4_K_M, alrededor de 2,5-3 GB de pesos, lo que permite ejecucion holgada en GPU de consumo.
- GPU recomendadas: A100 o H100 para el fine-tune o inferencia en bf16 a maxima velocidad; RTX 4090, RTX 3090 o RTX 4080 para inferencia en bf16 o cuantizada.
- Cabe en GPU de consumo: si, con la cuantizacion Q4_K_M incluida en el repo; el notebook de Colab del autor carga el GGUF con offload total a GPU (`n_gpu_layers=-1`).
- Opciones de despliegue: llama.cpp y llama-cpp-python (usados en el notebook oficial), Ollama (formato GGUF), y endpoints compatibles de Hugging Face; vLLM o TGI serian viables con los pesos safetensors, aunque no se documentan en la model card.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| NetConfig SLM Qwen3-4B | 4,02B | no disponible | Apache-2.0 | Generacion de config IOS XE, 6 familias | Hugging Face (safetensors + GGUF) |
| Qwen3-4B-Base | 4,02B | no disponible | Apache-2.0 | Modelo generalista base | Hugging Face |
| Qwen3-4B (instruct) | 4,02B | no disponible | Apache-2.0 | Modelo generalista conversacional | Hugging Face |

La comparacion con alternativas especializadas en automatizacion de red no esta disponible en la informacion proporcionada. Frente a su modelo base, NetConfig SLM intercambia capacidad generalista por precision en el dominio IOS XE, con un entrenamiento de coste minimo y validacion semantica documentada.

## Limitaciones y advertencias

- Validacion exclusivamente en simulador: la correccion se establecio con Batfish, no sobre hardware fisico ni emulador; el alcance v0 no cubre pruebas en dispositivos reales.
- Truncamiento en listas largas de puertos de acceso: 12 de las 13 generaciones sin parada limpia fueron truncamientos a mitad de configuracion, principalmente en listas largas de puertos VLAN/L2.
- Errores ocasionales de hostname: 6 de las 252 generaciones de test emitieron un hostname incorrecto aunque el resto de la configuracion coincidia con la intencion.
- Alcance limitado a seis familias de configuracion y exclusivamente a Cisco IOS XE; no cubre otros fabricantes ni areas funcionales.
- Idioma: solo ingles; no se documenta soporte de castellano.
- Riesgo de alucinacion en configuraciones fuera del dominio de entrenamiento; no debe aplicarse directamente en produccion sin validacion previa (parseo y Batfish) y revision humana.
- La model card no documenta sesgos especificos ni evaluaciones de robustez frente a prompts adversarios.
- Licencia Apache-2.0 permisiva para uso comercial, tanto del modelo como de la base Qwen3-4B-Base; no obstante, la ausencia de validacion en hardware real traslada al usuario la responsabilidad de verificar cada configuracion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aag1091/netconfig-slm-qwen3-4b
- Dataset de entrenamiento: https://huggingface.co/datasets/aag1091/netconfig-slm-dataset
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Blog y registro de progreso del proyecto: https://slm.aag1091.com
- Notebook de demostracion en Colab: https://colab.research.google.com/notebook#fileId=https%3A%2F%2Fhuggingface.co%2Faag1091%2Fnetconfig-slm-qwen3-4b%2Fresolve%2Fmain%2Fnetconfig-slm-qwen3-4b.ipynb
