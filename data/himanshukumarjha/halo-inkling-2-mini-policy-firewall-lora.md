# HIMANSHUKUMARJHA/halo-inkling-2-mini-policy-firewall-lora

## Resumen

Halo Inkling-2-Mini Policy Firewall LoRA es un adaptador LoRA de tipo attention-only desarrollado por HIMANSHUKUMARJHA sobre el modelo base `thinkingmachines/Inkling-2-Mini`. Su proposito es especializar al modelo en la reconciliacion de estados de politica empresarial y la auditoria por lotes de llamadas a herramientas dentro de flujos MCP (Model Context Protocol), emitiendo veredictos estructurados en JSON con campos de riesgo y campos redactados.

El adaptador se entrena con SFT mediante el framework White Circle Halo en una unica GPU H100, con un presupuesto de 7,72 millones de parametros entrenables (0,03% del modelo base). Esta pensado para operar en modo de baja latencia (`reasoning_effort="none"`), lo que lo orienta a entornos de produccion donde la respuesta debe ser rapida y determinista.

Su relevancia radica en el salto medido frente al modelo base en tareas de cumplimiento: el exact match estricto y laxo pasa del 18,33% al 84,58% en tareas de dominio no visto, y la exactitud de las banderas de riesgo sube del 25,00% al 91,25%. Es un ejemplo de adaptacion ligera y barata para una funcion acotada de seguridad, no un modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA attention-only sobre transformer (modelo base Inkling-2-Mini) |
| Parametros totales | 7,72 M entrenables en el adaptador (0,03% del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA) |
| Rango LoRA (r) | 16 |
| Alpha LoRA | 32 |
| Modelo base | thinkingmachines/Inkling-2-Mini (commit fcd43a4241eb71e9f56f5f4d4bb125438cc613d9) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de solo atencion con rango 16 y alpha 32, aplicado sobre el transformer `Inkling-2-Mini`. No modifica las capas MLP ni la cabeza de salida del modelo base, lo que limita el numero de parametros entrenables a 7,72 millones. El entrenamiento se realizo con SFT usando el framework White Circle Halo sobre la imagen `public.ecr.aws/whitecircle/halo:hopper-1.3.0` en una unica GPU H100.

El dataset `HIMANSHUKUMARJHA/halo-inkling-policy-firewall` contiene 800 ejemplos de entrenamiento, 80 de validacion y 80 de test, distribuidos en dominios empresariales completamente disjuntos. Los prompts de entrenamiento se diversificaron con `thinkingmachines/Inkling-2-Small` a traves de Nebius Token Factory. El entrenamiento se ejecuto con tres semillas (42, 1337 y 2026) para reportar medias y variabilidad. No se documenta el uso de RLHF ni DPO, ni el numero de tokens de entrenamiento del modelo base.

## Capacidades

- Generacion de veredictos de politica en JSON estricto, con validacion de esquema (100,00% de JSON valido en test).
- Reconciliacion de estados de politica empresarial en escenarios MCP.
- Auditoria por lotes de llamadas a herramientas (batch tool-call auditing), con veredictos por llamada.
- Emision de banderas de riesgo (risk flags) y de campos redactados (redacted fields).
- Operacion en modo de baja latencia con `reasoning_effort="none"`.
- Integracion con flujos MCP y con la API de eventos de White Circle.
- Capacidad multilingue limitada al ingles segun la model card.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Auditoria de llamadas a herramientas en agentes MCP: el adaptador recibe el lote de invocaciones y devuelve un veredicto por llamada con banderas de riesgo, adecuado por su exactitud del 90,83% en veredictos por lote.
- Pasarela de cumplimiento previa a la ejecucion de acciones: se intercala entre el agente y la herramienta para bloquear o marcar operaciones que violen la politica, gracias a su 100,00% de JSON valido y 100,00% de campos redactados correctos.
- Redaccion de datos sensibles en trazas de agente: el modelo identifica y marca campos a redactar antes de registrar eventos, con exactitud del 100,00% en el conjunto de test.
- Reconciliacion de estado de politica tras cambios: util para verificar que el estado declarado por un sistema coincide con el esperado, con exact match del 84,58% en dominios no vistos.
- Monitorizacion de sesiones en produccion: integrable con la API de eventos de White Circle para comprobar politicas sobre eventos de asistente, segun el audit reportado de 72 eventos y 0 fallos.
- Filtro de seguridad de bajo coste en pipelines de CI/CD: al ser un adaptador de 7,72 M de parametros sobre un modelo mini, puede desplegarse como paso de validacion de prompts y respuestas con latencia reducida.
- Clasificacion de riesgo en flujos de atencion al cliente automatizada: permite etiquetar conversaciones multi-turno con banderas de riesgo antes de escalarlas a revision humana.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre 80 tareas de test de dominio no visto y 32 items fijos de ARC-Challenge, con media de 3 semillas (42, 1337, 2026):

| Metrica | Base Inkling-2-Mini | Halo LoRA | Delta |
|---|---:|---:|---:|
| Exact match estricto y laxo | 18,33% | 84,58% | +66,25 pp |
| JSON valido estricto | 98,75% | 100,00% | +1,25 pp |
| Veredictos por lote exactos | 52,08% | 90,83% | +38,75 pp |
| Banderas de riesgo exactas | 25,00% | 91,25% | +66,25 pp |
| Campos redactados exactos | 72,92% | 100,00% | +27,08 pp |
| ARC-Challenge (32 items) | 87,50% | 90,63% | +3,13 pp |

Exact match por semilla (base → entrenado): semilla 42, 18,75% → 86,25%; semilla 1337, 17,50% → 85,00%; semilla 2026, 18,75% → 82,50%. El autor reporta ademas una auditoria en la API de eventos de White Circle con 36 sesiones emparejadas (72 eventos, 36 eventos de asistente comprobados, 0 fallos y 0 banderas de asistente).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al ser un adaptador LoRA sobre un modelo mini, el requisito lo determina el modelo base, no el adaptador.
- GPU de entrenamiento reportada: 1× H100 (imagen `public.ecr.aws/whitecircle/halo:hopper-1.3.0`).
- GPU recomendadas para produccion: no disponible; el autor no documenta perfiles de inferencia.
- Compatibilidad con GPU de consumo: no disponible; depende del modelo base y de la cuantizacion elegida.
- Opciones de despliegue: no disponible; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el adaptador esta disenado para baja latencia (`reasoning_effort="none"`), pero no se publican cifras de latencia ni de tokens por segundo.

## Comparativa con modelos similares

No se dispone de datos publicados de modelos comparables en la informacion proporcionada. La comparativa mas directa disponible es frente a su propio modelo base, recogida en la tabla de benchmarks.

| Modelo | Parametros | Contexto | Exact match (test) | Licencia |
|---|---|---:|---:|---|
| Halo Inkling-2-Mini Policy Firewall LoRA | 7,72 M entrenables (adaptador) | no disponible | 84,58% | apache-2.0 |
| Inkling-2-Mini (base) | no disponible | no disponible | 18,33% | no disponible |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Especializacion estrecha: el adaptador esta entrenado para reconciliacion de politica y auditoria de llamadas MCP; su rendimiento fuera de ese dominio no esta caracterizado.
- Solo ingles: la model card declara unicamente el idioma `en`, sin evaluacion multilingue.
- Sesgos conocidos: no documentados por el autor; al heredar el modelo base, puede arrastrar los sesgos de este.
- Riesgo de alucinacion: no evaluado de forma especifica; el 100,00% de JSON valido no garantiza que el contenido del veredicto sea correcto en dominios fuera de la distribucion de entrenamiento.
- Datos de evaluacion limitados: 80 tareas de test y 32 items de ARC-Challenge, con tres semillas; la varianza entre semillas (82,50% a 86,25%) sugiere sensibilidad al muestreo.
- Procedencia del entrenamiento: los prompts se diversificaron con un modelo generador (`Inkling-2-Small` via Nebius), lo que puede introducir artefactos de estilo en el dataset.
- Uso comercial: la licencia apache-2.0 del adaptador no exime de verificar la licencia del modelo base `thinkingmachines/Inkling-2-Mini`, que no se detalla en la informacion disponible.
- Madurez: repositorio con 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el 2026-12-08; no hay evidencia de uso en produccion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HIMANSHUKUMARJHA/halo-inkling-2-mini-policy-firewall-lora
- Dataset: https://huggingface.co/datasets/HIMANSHUKUMARJHA/halo-inkling-policy-firewall
- Codigo y writeup: https://github.com/himanshu748/halo/tree/ft-inkling
- Space publico: https://huggingface.co/spaces/HIMANSHUKUMARJHA/halo-inkling-mcp-credential-grpo
- Repositorio de la competicion: https://github.com/whitecircle/halo/tree/competition
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
