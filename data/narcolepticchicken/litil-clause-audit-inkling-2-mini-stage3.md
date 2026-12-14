# narcolepticchicken/litil-clause-audit-inkling-2-mini-stage3

## Resumen

Litil Clause Audit Inkling 2 Mini Stage 3 es un adaptador LoRA de tipo PEFT construido sobre el modelo base `thinkingmachines/Inkling-2-Mini`, un transformer con arquitectura MoE (mezcla de expertos) que integra capacidad de vision y texto. El adaptador lo publica el usuario `narcolepticchicken` como parte de su participacion en la White Circle Halo Competition, dentro del track `ft-inkling`, y esta especializado en auditoria de clausulas contractuales mediante agentes multi-turno.

El modelo resuelve un problema concreto: detectar y razonar sobre clausulas abusivas o problematicas en contratos, incluyendo pruebas contrafactuales (variaciones controladas de una misma clausula) y categorias especificas como `PRE_CONSENT_WIRE_DIFF` y `EXIT_AND_RENEWAL_LOCK`. El entrenamiento combina tres rondas de curriculum con DAPO (un algoritmo de RL para agentes) en modalidad "zero-SFT" y "offline GRPO", lo que significa que no se parte de un ajuste supervisado previo, sino que el aprendizaje se construye directamente con refuerzo sobre trayectorias multi-turno.

Este checkpoint concreto es la inicializacion de la Stage 3 (`r=64, lora_alpha=128`), pensada para reproducir el entrenamiento limpio de la ronda 4 dentro de un presupuesto de 159 minutos en una sola GPU B200. El checkpoint final de la submission es la Stage 4 (`r=80, lora_alpha=160`). La relevancia actual radica en que documenta una receta reproducible de RL para agentes legales con datos de evaluacion publicos y una mejora medible frente al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE multimodal `thinkingmachines/Inkling-2-Mini` |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 3.072 expertos MoE congelados) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `thinkingmachines/Inkling-2-Mini`, un modelo base con arquitectura MoE de 3.072 expertos, todos ellos congelados durante el entrenamiento. Los modulos adaptados son las proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `relative_position_bias` y `o_proj`) en las 24 capas de texto, con rango `r=64` y `lora_alpha=128`. El checkpoint se genero con Halo 1.3.0 desde el commit base `71fadc48426797d70e9f69a90944587dd86d839a` y se carga mediante `AutoModelForImageTextToText` junto con la utilidad `finalize_loaded_model` de Halo.

El entrenamiento sigue un curriculum de cuatro rondas: la ronda 1 con `r=32`, la ronda 2 con `r=16`, la ronda 3 con `r=16` (configuracion `offline_grpo_inkling2_mini_v21_round3_lora.yaml`, semilla 2042) y la ronda 4, que inicializa desde este checkpoint Stage 3 y compone el delta escalado hasta el `r=80, lora_alpha=160` final. El metodo es "zero-SFT multi-turn reinforce DAPO" sobre el split `train.jsonl` del dataset `narcolepticchicken/litil-clause-audit-data`. La innovacion destacable es la reproducibilidad del pipeline: `reproduce_train.sh` permite reconstruir las rondas 1 a 4 desde el modelo base original con la opcion `--from-scratch`, y el entrenamiento completo cabe en un presupuesto de 159 minutos en una GPU B200.

## Capacidades

- Generacion de texto conversacional orientada a analisis de contratos y clausulas legales.
- Razonamiento multi-turno: el modelo opera en episodios de hasta 8 turnos (`max_new_tokens=2048`).
- Deteccion de clausulas problematicas mediante pruebas contrafactuales (tripletas de variaciones controladas).
- Razonamiento sobre categorias especificas de riesgo contractual: `PRE_CONSENT_WIRE_DIFF` y `EXIT_AND_RENEWAL_LOCK`.
- Capacidad multimodal heredada del modelo base, cargado mediante `AutoModelForImageTextToText` (vision y texto).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo de razonamiento explicito (thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Auditoria automatizada de contratos de adhesion: el modelo revisa clausulas de consentimiento previo y renovacion, categorias donde el checkpoint Stage 3 eleva la tasa de exito del 37,04 % al 85,19 %, lo que lo hace adecuado para triaje masivo de contratos antes de revision humana.
- Deteccion de clausulas abusivas en contratos de proveedores: con 8 turnos de conversacion y 2.048 tokens por respuesta, el agente puede solicitar aclaraciones y contrastar variantes de una misma clausula para reducir falsos positivos.
- Generacion de informes de riesgo contractual: el modelo produce analisis estructurados multi-turno que un equipo legal puede usar como borrador de memo interno.
- Pruebas de robustez contrafactual: los tripletes contrafactuales (30 tripletes sobre 10 familias de proveedores no vistas) permiten validar que el modelo no aprueba por coincidencia superficial, util para construir suites de evaluacion internas.
- Asistencia en negociacion de renovaciones: la categoria `EXIT_AND_RENEWAL_LOCK` cubre bloqueos de salida y renovacion automatica, escenario frecuente en contratos SaaS y de servicios recurrentes.
- Investigacion en RL para agentes: la receta zero-SFT con DAPO y el script de reproduccion sirven como base para experimentar con refuerzo multi-turno en dominios de nicho sin datos supervisados.
- Red-teaming defensivo: la model card indica que el adaptador se entrena con fixtures de red-teaming defensivo y canarios, lo que permite usarlo para probar la robustez de sistemas de revision contractual frente a entradas adversarias.

## Benchmarks y rendimiento

Evaluacion sobre 270 episodios (`test.jsonl`, 30 tripletes contrafactuales en 10 familias de proveedores no vistas, semillas 42, 43 y 44, `temperature=0.6`, `max_new_tokens=2048`, 8 turnos):

| Metrica | Inkling 2 Mini base | Stage 3 Init (`r=64`) | Stage 4 final (`r=80`) |
|---|---:|---:|---:|
| Tasa de exito por episodio (3 semillas) | 0,7815 (211/270) | 0,9000 (243/270) | 0,9111 (246/270) |
| Tasa de exito estricta en tripletes contrafactuales | 0,6111 (55/90) | 0,7555 (68/90) | 0,7666 (69/90) |
| `PRE_CONSENT_WIRE_DIFF` por episodio | 0,3704 (20/54) | 0,8519 (46/54) | 0,8704 (47/54) |
| `EXIT_AND_RENEWAL_LOCK` por episodio | 0,5556 (30/54) | 0,6852 (37/54) | 0,7222 (39/54) |
| Capacidad general (20 prompts, `T=0.0`) | 0,9500 (19/20) | 0,9500 (19/20) | 0,9500 (19/20) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base `Inkling-2-Mini` (3.072 expertos MoE), no del adaptador (0,1 GB de repositorio).
- GPU recomendadas: el entrenamiento se ejecuta en una sola GPU B200 con un presupuesto de 159 minutos; para inferencia no se especifican GPU concretas.
- Cabe en GPU de consumo: no disponible; el tamano del modelo base condiciona la viabilidad y no se detalla.
- Opciones de despliegue: carga mediante `transformers` (`AutoModelForImageTextToText`), `peft` (`PeftModel.from_pretrained` con `merge_and_unload`) y la utilidad `finalize_loaded_model` de Halo. Soporte de vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Litil Clause Audit Stage 3 (este) | LoRA `r=64` sobre Inkling-2-Mini | no disponible | 0,9000 exito por episodio; 0,7555 tripletes | apache-2.0 | Hugging Face (4 descargas) |
| Litil Clause Audit Stage 4 (`r=80`) | LoRA `r=80` sobre Inkling-2-Mini | no disponible | 0,9111 exito por episodio; 0,7666 tripletes | apache-2.0 | Hugging Face |
| Inkling-2-Mini base | MoE con 3.072 expertos | no disponible | 0,7815 exito por episodio; 0,6111 tripletes | no disponible | Hugging Face (`thinkingmachines`) |
| Alternativas genericas de auditoria contractual | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El adaptador solo declara soporte de ingles; no se garantiza calidad en castellano ni en otros idiomas.
- La model card advierte explicitamente de que el modelo no constituye asesoramiento legal ("not legal advice"); cualquier uso en produccion debe incluir revision humana.
- Riesgo de alucinacion: no se documentan tasas de alucinacion especificas; en tareas legales el riesgo de afirmaciones incorrectas sobre clausulas es relevante y no esta cuantificado.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- La evaluacion se limita a 270 episodios y 10 familias de proveedores no vistas; la generalizacion a otros dominios contractuales no esta validada.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base `Inkling-2-Mini` puede tener condiciones propias que no se detallan en la informacion disponible.
- Es un checkpoint intermedio (Stage 3) pensado para inicializar la ronda 4; para uso directo se referencia la submission final Stage 4.
- El entrenamiento se realizo con fixtures de red-teaming defensivo y canarios bajo la clausula "Official FAQ 96"; conviene revisar esa clausula antes de reutilizar los datos.
- El modelo tiene solo 4 descargas y 0 likes en Hugging Face, por lo que su validacion por la comunidad es practicamente nula.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/narcolepticchicken/litil-clause-audit-inkling-2-mini-stage3
- Modelo principal de la submission (Stage 4): https://huggingface.co/narcolepticchicken/litil-clause-audit-inkling-2-mini
- Writeup tecnico: https://narcolepticchicken-litil-halo-writeups.static.hf.space/ft-inkling.html
- Dataset de benchmark: https://huggingface.co/datasets/narcolepticchicken/litil-clause-audit-data
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio de Halo: https://github.com/whitecircle/halo
