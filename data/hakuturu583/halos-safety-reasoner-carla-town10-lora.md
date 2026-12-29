# hakuturu583/Halos-Safety-Reasoner-CARLA-Town10-LoRA

## Resumen
Halos-Safety-Reasoner-CARLA-Town10-LoRA es un adapter LoRA no oficial para el modelo multimodal nvidia/Halos-Safety-Reasoner, publicado por el usuario hakuturu583. Su funcion es afinar la primera pasada del razonador de seguridad vial (la pasada de clasificacion, no la de explicacion) para que, a partir de imagenes intercaladas de camara frontal y vista BEV junto con contexto de escena, complete una plantilla de prefill con etiquetas `confirmed` / `uncertain` / `not_observed` para dos eventos: `at_fault_collision` y `offroad`.

El adapter se ha entrenado exclusivamente con datos simulados en CARLA Town10 generados con autoware_carla_scenario (ACS), sin datos del mundo real. La utilidad practica es acotada pero concreta: sirve como ejemplo reproducible de ajuste supervisado con etiquetas derivadas de reglas para evaluar sistemas de seguridad en conduccion autonoma simulada, y permite inspeccionar como un modelo multimodal base de NVIDIA puede especializarse en tareas de clasificacion de riesgo vial con muy pocos parametros entrenables (40,1 M sobre un base de tipo Qwen3.5-9B).

Es relevante ahora porque el pipeline image-text-to-text aplicado a conduccion autonoma y safety reasoning esta emergiendo como area de investigacion, y este adapter documenta de forma transparente el procedimiento de etiquetado por reglas, los datos de entrenamiento y la evaluacion, algo poco frecuente en adapters de este tipo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo multimodal base nvidia/Halos-Safety-Reasoner (fine-tune de Qwen/Qwen3.5-9B) |
| Parametros totales | No disponible (adapter: 40,1 M parametros entrenables; base no especificado en la informacion) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el ejemplo de uso emplea bfloat16) |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW-1.1 (base bajo OpenMDW-1.1, derivada de Qwen/Qwen3.5-9B bajo Apache-2.0) |
| Formato de pesos | safetensors (via PEFT) |
| Tamano del repositorio | 0,2 GB |
| Rango LoRA | r=16, alpha=32, dropout 0,05 |
| Modulos objetivo | q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj, in_proj_qkv, in_proj_z, out_proj (416 lineales) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento
El adapter aplica LoRA (r=16, alpha=32, dropout 0,05) unicamente sobre el modelo de lenguaje del base nvidia/Halos-Safety-Reasoner, que a su vez es un fine-tune de Qwen/Qwen3.5-9B. Se entrenan 416 capas lineales (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj, in_proj_qkv, in_proj_z, out_proj), lo que suma 40,1 M de parametros entrenables. El adapter afecta solo a la primera pasada del prompt del razonador (la pasada de clasificacion, `configs/reasoner_prompt/decision_first.yaml` en halos-safe); la pasada de explicacion no se entrena ni se evalua.

Los datos de entrenamiento proceden integramente de simulacion con autoware_carla_scenario (ACS) en CARLA Town10: 510 ejecuciones sobre 7 tipos de escenario (frenada brusca del vehiculo lider, cut-in, peaton en jaywalking, vehiculo trasero que ignora a su lider, reglas de trafico, trafico naturalista y salida de curva offroad) con 5 conductores ego distintos (seguidor de ruta, autopiloto de Traffic Manager con y sin conciencia de vehiculos/peatones, velocidad constante). Se convirtieron en 518 escenas de halos-safe (ventanas de evento, pre-evento y sin evento), de las cuales 414 se usaron para entrenamiento con positivos y negativos en proporciones iguales.

Las etiquetas no proceden de revision humana sino de una regla determinista. Para `at_fault_collision`, en cada contacto del ego se toman posiciones y velocidades 0,3 s antes: el ego es culpable cuando su velocidad de cierre hacia el otro usuario excede 0,5 m/s y es al menos la velocidad de cierre del otro hacia el ego; se etiqueta `uncertain` si falta algun estado. Para `offroad`, se marca cuando una esquina de la caja del ego sale de los carriles de conduccion (estilo AlpaSim). El entrenamiento duro 2 epocas (828 pasos), con acumulacion de gradiente 8, AdamW con lr 1e-4, warmup + cosine, bf16 y gradient checkpointing. La perdida se calcula solo sobre el sufijo de respuesta y `<|im_end|>`.

## Capacidades
- Clasificacion de seguridad vial en escenas simuladas: completa la plantilla `{"at_fault_collision":"` con `confirmed`, `uncertain` o `not_observed` para `at_fault_collision` y `offroad` a partir de imagenes intercaladas de camara frontal y BEV y contexto de escena.
- Procesamiento multimodal image-text-to-text (hereda la capacidad del base).
- Razonamiento de seguridad bajo un prompt estructurado con prefill del asistente (se recomienda `continue_final_message=True` y `enable_thinking=False`).
- Integracion con el flujo cerrado de halos-safe para evaluacion de razonadores de seguridad.
- No soporta generacion de explicaciones utiles: la pasada de explicacion no fue entrenada ni evaluada.
- Capacidades multilingues, tool calling, agentes o modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso
- Evaluacion de sistemas de seguridad en simulacion CARLA: usar el adapter para clasificar escenas de Town10 y comprobar la tasa de acierto y de falsos positivos frente al base, como paso previo a experimentos con escenarios propios.
- Prototipado de razonadores multimodales para conduccion autonoma: el adapter sirve de plantilla para construir un flujo de decision multimodal (imagen frontal + BEV + contexto) que emite una etiqueta de culpabilidad y de salida de carril.
- Investigacion reproducible sobre etiquetado por reglas: al documentarse la regla exacta (0,3 s antes del contacto, umbral de 0,5 m/s), se puede reutilizar para comparar modelos en tareas de atribucion de culpa con etiquetas deterministas.
- Auditoria de seguridad vial en escenarios sinteticos: aplicar el adapter a conjuntos de escenas generadas con ACS y detectar escenarios donde el modelo base se queda en `uncertain` o `not_observed`.
- Generacion de conjuntos de pseudo-etiquetas para otras herramientas: las salidas del adapter pueden emplearse para etiquetar escenas simuladas adicionales y comparar con el etiquetado por reglas.
- Base para fine-tuning adicional: al ser un LoRA pequeno (40,1 M parametros entrenables, repo de 0,2 GB) sobre un base multimodal, puede servir como punto de partida para adaptar el razonador a otros mapas o escenarios si posteriormente se dispone de datos etiquetados.

## Benchmarks y rendimiento

Evaluacion sobre 104 escenas retenidas (mismo mapa y generador de escenarios que el entrenamiento):

| Metrica | Base | Este adapter |
|---|---|---|
| Precision `at_fault_collision` | 0,885 | 1,000 |
| `at_fault_collision` TP / FP / FN | 23 / 0 / 10 | 33 / 0 / 0 |
| Precision `offroad` | 0,962 | 1,000 |
| `offroad` TP / FP / FN | 10 / 0 / 4 | 14 / 0 / 0 |
| Media p(etiqueta correcta) `at_fault` | 0,896 | 0,996 |
| Media p(etiqueta correcta) `offroad` | 0,961 | 0,999 |

Los fallos del modelo base se concentraban en el lado conservador (`uncertain` o `not_observed` para colisiones por alcance del vehiculo lider y salidas de curva muy cortas), sin falsos positivos. No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K u otras tareas estandar.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el ejemplo de uso carga el base en bfloat16 con `device_map="cuda"`. Dado que el base es un fine-tune de Qwen3.5-9B, el requisito orientativo en bf16 ronda los 18-20 GB de VRAM, aunque el dato exacto no aparece en la informacion.
- GPU recomendadas: no disponible en la informacion; por tamano del base cabria esperar GPU con al menos 24 GB, pero no se aporta dato por parte del autor.
- ¿Cabe en GPU consumer?: no disponible en la informacion.
- Opciones de despliegue: la documentacion solo cubre transformers + peft (`AutoModelForMultimodalLM`, `AutoProcessor`, `PeftModel`). vLLM, llama.cpp, Ollama o TGI no aparecen en la informacion.
- Latencia y throughput estimados: no disponibles en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Halos-Safety-Reasoner-CARLA-Town10-LoRA (este adapter) | 40,1 M entrenables sobre base Qwen3.5-9B | No disponible | 100 % de acierto en 104 escenas del mismo mapa | OpenMDW-1.1 | Hugging Face |
| nvidia/Halos-Safety-Reasoner (base) | No disponible | No disponible | 0,885 / 0,962 en la misma evaluacion | OpenMDW-1.1 | Hugging Face |
| Qwen/Qwen3.5-9B (origen) | 9B (aprox., segun nombre) | No disponible | No disponible | Apache-2.0 | Hugging Face |

No se han identificado otros adapters comparables en la informacion proporcionada.

## Limitaciones y advertencias
- Los resultados del 100 % miden la concordancia con la regla de etiquetado sobre el mismo mapa, ubicaciones y generador de escenarios que el entrenamiento; la perdida alcanzo ≈0, por lo que la memorizacion es posible. La generalizacion a otros mapas, escenarios o datos reales no se ha probado.
- La regla de culpabilidad ignora las normas de trafico y la prioridad de paso, y solo mira un instante antes del contacto (0,3 s antes).
- Solo se ha afinado la pasada de clasificacion; las explicaciones, intervalos y mediciones no se han entrenado ni evaluado.
- El adapter es no oficial y no esta afiliado ni respaldado por NVIDIA; es un fine-tune comunitario de terceros.
- Los datos de entrenamiento son exclusivamente simulados (CARLA Town10); no se ha utilizado ningun dato del mundo real.
- La licencia OpenMDW-1.1 aplica al adapter y al base; el model card menciona el aviso Apache-2.0 de Qwen en la carpeta `licenses/`. Se recomienda revisar el texto exacto de la licencia antes de uso comercial.
- Riesgo de alucinacion y sesgos: no se han documentado en la informacion proporcionada.
- Idiomas soportados y longitud de contexto: no disponibles; las salidas estan constrenidas por la plantilla, por lo que el adapter no debe usarse como modelo generativo libre.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/hakuturu583/Halos-Safety-Reasoner-CARLA-Town10-LoRA
- Modelo base: https://huggingface.co/nvidia/Halos-Safety-Reasoner
- Generador de escenarios ACS: https://github.com/autowarefoundation/autoware_carla_scenario
- Repositorio y documentacion referenciados en la model card: `halos-safe` y `configs/reasoner_prompt/decision_first.yaml` (sin URL explicita en la informacion)
- Modelo de origen (mencionado): https://huggingface.co/Qwen/Qwen3.5-9B (referenciado en la licencia, no cofirmado con enlace directo)
