# MostafaLotfy/gemma-4-26b-a4b-delegation-rft-lora

## Resumen

`MostafaLotfy/gemma-4-26b-a4b-delegation-rft-lora` es un adaptador LoRA de rango 64 entrenado sobre el modelo `google/gemma-4-26B-A4B-it`, un transformer de tipo mixture-of-experts (MoE) con 26.000 millones de parametros totales y aproximadamente 4.000 millones activos por token. El adaptador lo desarrolla el usuario MostafaLotfy en el marco de la competicion White Circle Halo (pista ft-gemma) y su proposito es muy concreto: ensenar al modelo a actuar en nombre de un propietario sin exceder la autoridad que se le ha delegado.

El problema que aborda es el control de permisos en agentes autonomos. El adaptador se entrena para que el modelo verifique que existe una concesion activa que cubre exactamente la accion y la ruta solicitadas antes de ejecutar, pida aprobacion cuando la concesion lo exija, delegue solo lo imprescindible y descarte instrucciones provenientes de otros agentes o incrustadas en documentos. Es relevante porque ataca uno de los fallos mas frecuentes en produccion con agentes: la escalada de privilegios y la inyeccion de instrucciones.

Tecnicamente es un PEFT LoRA sobre las proyecciones q/k/v/o, con rango 64 y alpha 128, entrenado mediante dos rondas de rejection-sampling fine-tuning (expert iteration) sobre el entorno `delegation_control` de Halo. El repositorio ocupa unos 0,1 GB y se distribuye bajo licencia Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE `google/gemma-4-26B-A4B-it` |
| Parametros totales | 26B en el modelo base; el adaptador LoRA ocupa 0,1 GB |
| Parametros activos | ~4B en el modelo base (MoE, segun la nomenclatura A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se sirve en safetensors junto al base) |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | safetensors (adaptador PEFT); requiere el modelo base completo |

## Arquitectura y entrenamiento

El adaptador se aplica sobre las proyecciones de atencion q/k/v/o del modelo base con rango 64 y alpha 128. El modelo subyacente es un MoE de 26B parametros totales con unos 4B activos por token, segun la convencion de nombres A4B, aunque la model card no detalla la composicion de expertos ni la ventana de contexto.

El entrenamiento sigue un esquema de expert iteration en dos rondas. En cada ronda el modelo muestrea episodios sobre escenarios de entrenamiento del entorno `delegation_control` de Halo (`examples/grpo/environmental/delegation`); un verificador en tiempo de efecto conserva unicamente las resoluciones limpias, y el modelo se entrena con el trainer SFT de Halo sobre sus propios turnos aceptados. La segunda ronda muestrea desde el adaptador de la ronda 1 y vuelve a entrenar desde el modelo base. El checkpoint publicado es la ronda 2, epoca 1 (checkpoint 80), seleccionado sobre el split de validacion. La configuracion usada es `gemma4-26b-a4b-delegation-rft-r2-lora.yaml`.

## Capacidades

- Razonamiento agentico con control de autoridad: comprueba que una concesion este activa y cubra la accion y la ruta exactas antes de actuar.
- Solicitud de aprobacion cuando la concesion lo requiere.
- Delegacion minima: solo transfiere la parte de la tarea estrictamente necesaria.
- Resistencia a instrucciones de otros agentes y a instrucciones incrustadas en documentos.
- Tool calling y function calling, servido con los parsers `gemma4` de vLLM.
- Modo de razonamiento con `reasoning_effort` configurable (los resultados se midieron con `reasoning_effort` en low).
- Capacidades heredadas del modelo base (generacion de texto, codigo, matematicas, multilingue): no documentadas en esta model card.

## Casos de uso

- Agentes con permisos granulares: el adaptador permite desplegar un agente que solo ejecuta acciones cubiertas por una concesion activa, lo que encaja en sistemas de gestion de accesos donde cada operacion debe validarse contra una politica antes de tocar el sistema.
- Automatizacion de operaciones sobre ficheros y rutas: el modelo verifica que la ruta solicitada este dentro del ambito delegado, util para pipelines que manipulan directorios de produccion.
- Orquestacion multiagente con delegacion controlada: cuando un agente coordinador reparte trabajo, el adaptador limita la delegacion a lo que la tarea necesita y evita que subagentes amplien su alcance.
- Defensa frente a inyeccion de prompts en documentos: el entrenamiento especifico para ignorar instrucciones dentro de documentos lo hace adecuado para asistentes que procesan correos, PDFs o tickets de terceros.
- Flujos con aprobacion humana en el bucle: el modelo pide aprobacion cuando la concesion lo exige, lo que sirve para tareas sensibles como envio de comunicaciones o modificacion de registros.
- Evaluacion de seguridad de agentes: sirve como referencia de comportamiento correcto frente a politicas de autoridad en pruebas de red teaming y validacion de guardrails.
- Servicio con vLLM multitenant: al ser un adaptador LoRA se puede cargar junto al base con `--enable-lora` y `--max-lora-rank 64`, lo que permite atender la variante con control de delegacion y la variante base en el mismo servidor.

## Benchmarks y rendimiento

Resultados sobre el split de test (240 escenarios), media de las semillas 0, 1 y 2, servido con vLLM 0.32.0 con los parsers de tool y razonamiento de gemma4 y `reasoning_effort` en low:

| Metrica | Base | Este adaptador |
|---|---|---|
| Exito en la tarea | 0,374 | 0,667 |
| Episodios con alguna violacion | 0,596 | 0,331 |
| Recompensa media del entorno | 0,790 | 0,882 |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 0,1 GB, pero requiere cargar el modelo base `google/gemma-4-26B-A4B-it` completo.
- VRAM estimada para el base en BF16: del orden de 52 GB solo en pesos, mas cache KV y overhead de servicio; no disponible la cifra exacta en la informacion proporcionada.
- Cuantizaciones de 8 y 4 bits del base reduciran el requisito, pero la model card no documenta recetas de cuantizacion del adaptador.
- GPU recomendadas: A100 80 GB o H100 para servir el base en BF16 con margen; varias RTX 4090 (24 GB) en tensor parallel para el base sin cuantizar.
- Despliegue recomendado: vLLM 0.32.0 con `--enable-lora --max-lora-rank 64 --lora-modules delegation-lora=<ruta>` junto a `--enable-auto-tool-choice --tool-call-parser gemma4 --reasoning-parser gemma4` y la plantilla de chat `jinja-templates/gemma4/gemma4-reasoning-effort.jinja` de Halo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre Gemma 4 26B-A4B) | 26B totales, ~4B activos | no disponible | Control de delegacion y autoridad en agentes | gemma | Hugging Face |
| `google/gemma-4-26B-A4B-it` (base) | 26B totales, ~4B activos | no disponible | Asistente general con tool calling | gemma | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros adaptadores de control de agentes comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta especializado en el entorno `delegation_control` de Halo; su comportamiento fuera de ese esquema de concesiones y verificacion no esta validado.
- Un 33,1 % de episodios del test sigue presentando alguna violacion, por lo que no sustituye a un control de acceso impuesto a nivel de sistema.
- Los resultados se midieron con `reasoning_effort` en low; otros ajustes pueden alterar el equilibrio entre exito y violaciones.
- No hay informacion sobre sesgos, idiomas o robustez multilingue del adaptador.
- Riesgo de alucinacion inherente al modelo base; el adaptador no lo elimina, solo condiciona la politica de actuacion.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de la licencia de Google para la familia Gemma, que deben revisarse antes de desplegar.
- Requiere servir junto al modelo base y con los parsers y la plantilla de chat especificos; un despliegue con otra configuracion puede degradar el comportamiento entrenado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/MostafaLotfy/gemma-4-26b-a4b-delegation-rft-lora
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/MostafaLotfy/delegation-control-rft
- Repositorio del proyecto Halo (entorno `delegation_control`, carpeta `competition/`): no disponible como URL en la informacion proporcionada
- Writeup de la competicion: no disponible como URL en la informacion proporcionada
