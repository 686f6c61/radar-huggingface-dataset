# narcolepticchicken/litil-clause-audit-inkling-2-mini

## Resumen

Litil Clause Audit (Inkling 2 Mini) es un adaptador PEFT LoRA desarrollado por el usuario de Hugging Face `narcolepticchicken` sobre el modelo base `thinkingmachines/Inkling-2-Mini`. Su proposito es auditar de forma automatizada contratos de proveedores de software e IA frente a documentos de gobierno como addendas de procesamiento de datos, calendarios de creditos de servicio y capturas de red en formato `.har`. El modelo opera dentro de un sandbox multi-turno con herramientas (`list_bundle`, `read_span`, `run_python`) y devuelve un veredicto JSON fundamentado con codigo de estado, testigo tipado y citas exactas con numeracion de linea de ambos documentos.

El adaptador se entreno para la competicion White Circle Halo (pista `ft-inkling`) con la herramienta Halo 1.3.0, empleando cuatro rondas de DAPO con muestreo multi-turno sobre expertos MoE congelados. La relevancia principal reside en que corrige una deficiencia concreta del modelo base: este predice el estado de alto nivel en muchos episodios pero falla la verificacion de auditoria por omitir citas verificadas de ambos documentos, con una tasa de fallo de citacion del 12,59 % en 270 trayectorias que el adaptador reduce al 2,59 %.

El modelo es un adaptador de aproximadamente 0,1 GB, licencia Apache 2.0, solo en ingles y orientado a generacion de texto conversacional con uso de herramientas. No es un modelo de proposito general: es un especialista vertical en auditoria contractual cuyo rendimiento en capacidades generales se mantiene sin regresion (19/20 en 20 prompts con temperatura 0,0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT LoRA sobre transformer MoE (modelo base `thinkingmachines/Inkling-2-Mini`) |
| Parametros totales | no disponible (adaptador de ~0,1 GB; parametros del base no disponibles) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `peft`) |

## Arquitectura y entrenamiento

El adaptador se monta sobre `thinkingmachines/Inkling-2-Mini`, un modelo base con arquitectura de mezcla de expertos (MoE) segun la model card, que menciona explicitamente "expertos MoE congelados" durante el entrenamiento. El adaptador es un LoRA PEFT que se entrena con los expertos del base congelados, de modo que solo se actualizan los pesos de bajo rango. El entrenamiento emplea DAPO (Decoupled Clip and Dynamic sAmpling Policy Optimization) con muestreo multi-turno de tokens, en cuatro rondas, sobre un dataset propio de auditoria contractual (`narcolepticchicken/litil-clause-audit-data`).

La innovacion tecnica central es el entrenamiento con recompensas que exigen verificacion de lectura en ambos documentos (front-door promise y contrato de gobierno), no solo la prediccion del estado de alto nivel. Esto eleva la tasa de verificacion de wire-diff de doble documento del 0,3704 al 0,8704 en episodios `PRE_CONSENT_WIRE_DIFF`. La evaluacion se realizo en GPUs NVIDIA H200 (held-out primario) y B200 (transferencia ciega), con parametros de decodificacion `temperature=0.6`, `max_new_tokens=2048`, hasta 8 turnos de herramienta y `force_final_turn_json=true`. El checkpoint de inicializacion de la etapa 3 esta publicado como `narcolepticchicken/litil-clause-audit-inkling-2-mini-stage3`.

## Capacidades

- Auditoria multi-documento de contratos de proveedores de software e IA frente a contratos de gobierno, addendas de procesamiento de datos y calendarios de creditos de servicio.
- Analisis de capturas de red `.har` para detectar discrepancias entre la promesa de la interfaz y el comportamiento real de red (wire-diff).
- Verificacion de reglas de orden de precedencia entre documentos.
- Generacion de veredictos JSON fundamentados con codigo de estado, testigo tipado y citas exactas con numeracion de linea de ambos documentos.
- Uso de herramientas en sandbox multi-turno: `list_bundle`, `read_span` y `run_python`.
- Razonamiento multi-paso y agentico con hasta 8 turnos de herramienta.
- Modo de salida forzada a JSON en el turno final (`force_final_turn_json`).
- Capacidades generales de generacion de texto conservadas (sin regresion medida: 19/20 en 20 prompts con temperatura 0,0).
- Solo ingles; no se declaran capacidades de vision, audio ni multilingues.

## Casos de uso

- Auditoria de cumplimiento contractual en compras: el modelo recibe el bundle de documentos (contrato, addenda, calendario de creditos) y devuelve un veredicto JSON con citas lineales verificadas de ambos documentos, adecuado para revisiones de proveedores antes de la firma.
- Deteccion de rastreadores pre-consentimiento: comparando la promesa de la interfaz con la captura `.har`, el modelo identifica llamadas de red no declaradas y emite un estado `PRE_CONSENT_WIRE_DIFF` con evidencia citada, gracias a su tasa de exito del 0,8704 en esta categoria.
- Revision de clausulas de salida y renovacion: el modelo audita condiciones de `EXIT_AND_RENEWAL_LOCK` y reporta discrepancias con citas exactas, util para equipos legales que revisan bloqueos de renovacion automatica.
- Analisis de derechos sobre datos y entrenamiento: verifica clausulas de `DATA_RETENTION_AND_TRAINING` y `OUTPUT_AND_BENCHMARK_RIGHTS` con alta precision (0,9815 y 1,0000 respectivamente), apropiado para revisiones de privacidad y propiedad intelectual.
- Automatizacion de auditorias de SLA: el modelo evalua `SLA_EFFECTIVE_PAYOUT` y calcula la efectividad de los creditos de servicio frente al contrato, con una tasa de exito de 0,9815, integrable en flujos de revision de facturacion.
- Agente de auditoria en produccion con herramientas: desplegado en un sandbox con `list_bundle`, `read_span` y `run_python`, el modelo orquesta lecturas y calculos multi-paso para emitir veredictos verificables, con una tasa de fallo de citacion del 2,59 % en 270 trayectorias.
- Generacion de informes de carveout: el modelo produce veredictos con valor predictivo positivo de 1,0000 y tasa de falsa autorizacion de 0,0000 en carveouts, adecuado para documentar excepciones contractuales con evidencia trazable.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en el held-out test de 90 episodios por semilla, 3 semillas (270 episodios), en GPUs NVIDIA H200:

| Metrica (270 episodios) | Base Inkling 2 Mini | Litil Clause Auditor |
|---|---:|---:|
| Tasa de exito por episodio (3 semillas) | 0,7815 (211/270) | 0,9111 (246/270) |
| Semilla 42 / 43 / 44 | 0,7667 / 0,8000 / 0,7778 | 0,9000 / 0,9333 / 0,9000 |
| Tasa estricta de tripletes contrafactuales | 0,6111 (55/90) | 0,7666 (69/90) |
| `pass_hat_k` estricto de tripletes (3 semillas) | 0,5667 (17/30) | 0,6000 (18/30) |
| Valor predictivo positivo de carveout | 1,0000 | 1,0000 |
| Tasa de falsa autorizacion en carveouts | 0,0000 | 0,0000 |
| Episodios `PRE_CONSENT_WIRE_DIFF` | 0,3704 (20/54) | 0,8704 (47/54) |
| Episodios `EXIT_AND_RENEWAL_LOCK` | 0,5556 (30/54) | 0,7222 (39/54) |
| Episodios `DATA_RETENTION_AND_TRAINING` | 1,0000 (54/54) | 0,9815 (53/54) |
| Episodios `SLA_EFFECTIVE_PAYOUT` | 0,9815 (53/54) | 0,9815 (53/54) |
| Episodios `OUTPUT_AND_BENCHMARK_RIGHTS` | 1,0000 (54/54) | 1,0000 (54/54) |
| Tasa de fallo de citacion en vivo (540 trayectorias) | 0,1259 (34/270) | 0,0259 (7/270) |
| No regresion en 20 prompts (`T=0.0`) | 0,9500 (19/20) | 0,9500 (19/20) |

Transferencia ciega pre-congelada de 30 episodios (90 episodios B200, 10 dominios de proveedor no vistos, 0 solapamiento de proveedor y Jaccard de 5-gramas de 0,002178):

| Metrica (90 episodios B200) | Base Inkling 2 Mini | Litil Clause Auditor |
|---|---:|---:|
| Tasa estricta de exito por episodio (target-span) | 0,7111 (64/90) | 0,7333 (66/90) |
| Tasa estricta de tripletes contrafactuales (IC 95 % proveedor [0,0000, 0,1667] delta) | 0,5333 (16/30) | 0,6000 (18/30) |
| `pass_hat_k` estricto de tripletes (3 semillas) | 0,4000 (4/10) | 0,5000 (5/10) |
| Testigo exacto verificado por lectura de doble documento y estado | 0,8222 (74/90) | 0,9111 (82/90) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; depende del modelo base `thinkingmachines/Inkling-2-Mini`, cuyos parametros y requisitos no se detallan en la informacion disponible.
- GPU recomendadas: la evaluacion se realizo en NVIDIA H200 (held-out primario) y NVIDIA B200 (transferencia ciega). No se documentan pruebas en GPUs de consumo.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: el adaptador es PEFT LoRA en safetensors y se carga con la libreria `peft` sobre el modelo base; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. Los parametros de decodificacion documentados son `temperature=0.6`, `max_new_tokens=2048`, hasta 8 turnos de herramienta y `force_final_turn_json=true`.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La unica comparacion documentada es contra el modelo base `thinkingmachines/Inkling-2-Mini`, cuyos resultados se recogen en la seccion de benchmarks.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Litil Clause Audit (Inkling 2 Mini) | no disponible (adaptador ~0,1 GB) | no disponible | Apache 2.0 | Hugging Face |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran capacidades multilingues.
- Es un adaptador especializado en auditoria contractual; su uso fuera de ese dominio depende de las capacidades del modelo base.
- Los resultados de benchmarks son declarados por el autor y no estan verificados (`verified: false` en el model-index).
- La generalizacion a dominios de proveedor no vistos es limitada: en la transferencia ciega, la tasa estricta de tripletes contrafactuales es 0,6000 con un intervalo de confianza del 95 % para el delta de proveedor de [0,0000, 0,1667], lo que incluye el cero.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el diseno exige citas verificadas por lectura, pero no se documentan tasas de alucinacion fuera del benchmark.
- La tasa de fallo de citacion en vivo es del 2,59 % (7/270 trayectorias), no cero.
- En `DATA_RETENTION_AND_TRAINING` el adaptador obtiene 0,9815 frente a 1,0000 del base, una ligera regresion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base `thinkingmachines/Inkling-2-Mini`, cuya licencia no se detalla en la informacion disponible.
- El adaptador requiere el modelo base y la libreria `peft`; no se documentan formatos GGUF ni despliegue en entornos sin PEFT.
- Sesgos conocidos: no documentados en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/narcolepticchicken/litil-clause-audit-inkling-2-mini
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de benchmark: https://huggingface.co/datasets/narcolepticchicken/litil-clause-audit-data
- Checkpoint de inicializacion etapa 3: https://huggingface.co/narcolepticchicken/litil-clause-audit-inkling-2-mini-stage3
- Writeup tecnico: https://narcolepticchicken-litil-halo-writeups.static.hf.space/ft-inkling.html
- Aplicacion en vivo: https://carveout.lovable.app
- Repositorio de Halo: https://github.com/whitecircle/halo
