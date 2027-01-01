# howlkied/securebound-v1-qwen2.5-7b

## Resumen

SecureBound v1 — Qwen2.5-7B-Instruct es una familia de 10 adaptadores LoRA entrenados sobre Qwen/Qwen2.5-7B-Instruct por el usuario howlkied. Su propósito es dotar de capacidad de interpretación local de alertas y resultados de escaneo de seguridad (Wazuh, Suricata, nmap, Nuclei, enum4linux-ng) a un electrodoméstico de IA on-premise que se ejecuta en una Raspberry Pi 5 de 16 GB sin depender de la nube. Cada adaptador resuelve una tarea concreta: triaje de alertas, explicación de firmas, inventario de activos, priorización de remediación, generación de reglas de detección, cumplimiento normativo o redacción de informes.

El modelo se distribuye en dos formatos por tarea: un LoRA PEFT en safetensors (r=16, α=32, ~160 MB) y un GGUF fusionado cuantizado en Q3_K_M (~3.8 GB), listo para llama.cpp, Ollama o LM Studio. Está pensado para presupuestos de 4–6 GB de RAM, no para máxima calidad. La familia está oficialmente superada por los adaptadores SecureBound para Qwen4-35B-A3B, que obtuvieron puntuaciones muy superiores en evaluación.

Es relevante ahora como ejemplo de despliegue de IA de seguridad totalmente local en hardware de bajo consumo, con licencia Apache-2.0 y sin datos de cliente en el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-7B-Instruct) con adaptadores LoRA (r=16, α=32) sobre 7 módulos de proyección |
| Parametros totales | 7B (modelo base; recuento de parámetros del repo sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (longitud de secuencia usada en entrenamiento) |
| Tipos de cuantizacion | Q3_K_M (GGUF fusionado, ~3.8 GB); LoRA en safetensors PEFT (~160 MB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (LoRA PEFT) y GGUF (Q3_K_M fusionado) |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-7B-Instruct, un transformer decoder-only de 7B parámetros. Sobre él se entrenaron 10 adaptadores LoRA independientes (uno por tarea) con QLoRA usando Unsloth sobre `unsloth/Qwen2.5-7B-Instruct-unsloth-bnb-4bit`. Hiperparámetros: r=16, α=32, dropout 0, 7 módulos objetivo (`q`, `k`, `v`, `o`, `gate`, `up`, `down`), 3 épocas, secuencia de 2048 tokens, learning rate 2e-4 y batch efectivo de 16. El entrenamiento se realizó en 2× RTX 3060 de 12 GB (un adaptador por GPU, ~25–30 minutos cada uno), con fusión posterior a 16 bits y cuantización a Q3_K_M.

Los datos de entrenamiento son sintéticos, generados por un modelo profesor: alertas, salidas de escáneres e informes para redes domésticas y de pequeña oficina, con ~350 ejemplos por tarea y 1500 para el adaptador `security`. No se usaron datos de clientes. En la card no se mencionan fases de RLHF ni DPO posteriores al ajuste supervisado.

## Capacidades

- Triaje de alertas de Wazuh: JSON de alerta a JSON de triaje con veredicto, severidad, táctica MITRE, explicación y acción recomendada (`wazuh`).
- Interpretación de firmas de Suricata: explicación del significado de la firma, probabilidad de falso positivo y consejos de ajuste (`suricata`).
- Inventario de activos: salida de nmap o escaneos de red a registro estructurado con clase de dispositivo, fabricante, rol, puertos y riesgo (`asset`).
- Análisis de hallazgos de seguridad: salida de Nuclei, nmap o enum4linux-ng a lista estructurada de hallazgos (`security`).
- Evaluación de parches: software y versión en un host a CVEs conocidos, riesgo, acción de parche y urgencia (`patch`).
- Priorización de remediación: lista de hosts con software y roles a orden de remediación razonado (`prioritize`).
- Generación de detecciones: petición a regla XML de Wazuh o firma de Suricata con justificación (`detection`).
- Cumplimiento: hallazgos de Wazuh SCA / CIS a JSON de cumplimiento con estado, riesgo, motivo y acción (`compliance`).
- Redacción de informes: viñetas de hechos semanales a prosa por secciones (resumen ejecutivo, evaluación de riesgo, hallazgos, plan de remediación) (`report`).
- Chat sobre datos del appliance: preguntas en lenguaje natural sobre datos del dispositivo a respuestas fundamentadas (`askme`).
- Soporte conversacional (etiqueta `conversational` del repo) y compatibilidad con endpoints.
- No se documentan capacidades de visión, audio, tool calling ni de modo de razonamiento extendido.
- Cada adaptador es especializado: la card advierte explícitamente de que no debe esperarse que un único archivo haga bien las diez tareas.

## Casos de uso

- Triaje automático de alertas en un SOC doméstico o de pequeña oficina: el adaptador `wazuh` convierte cada alerta de Wazuh en un JSON con severidad, táctica MITRE y acción, reduciendo la revisión manual en un entorno sin conexión a la nube.
- Explicación de alertas de IDS para operadores no expertos: con el adaptador `suricata`, el appliance traduce un evento de `eve.json` a una explicación legible, estima la probabilidad de falso positivo y sugiere ajustes de firma.
- Inventario de activos en red local: el adaptador `asset` procesa salidas de nmap y produce registros estructurados con clase de dispositivo, fabricante, rol, puertos y riesgo, útil para mantener una CMDB ligera en una Pi 5.
- Auditoría de vulnerabilidades en hosts pequeños: el adaptador `patch` cruza software y versión con CVEs conocidos y prioriza la acción de parche por urgencia, integrable en un flujo de mantenimiento periódico.
- Generación de reglas de detección: el adaptador `detection` produce XML de reglas de Wazuh o firmas de Suricata a partir de una petición en lenguaje natural, con justificación, acelerando el ciclo de creación de detecciones.
- Cumplimiento CIS sin conexión: el adaptador `compliance` transforma hallazgos de Wazuh SCA en JSON con estado, riesgo y acción, adecuado para informes de cumplimiento en redes aisladas.
- Redacción de informes semanales: el adaptador `report` convierte viñetas de hechos en secciones de informe (resumen ejecutivo, evaluación de riesgo, hallazgos, plan de remediación), reduciendo el trabajo manual del analista.
- Chat de consulta sobre datos del appliance: el adaptador `askme` permite preguntas en lenguaje natural sobre los datos recogidos, con respuestas fundamentadas en el contexto local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La card solo indica cualitativamente que los adaptadores sucesores (Qwen4-35B-A3B) obtuvieron puntuaciones muy superiores en evaluación.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ~4 GB con GGUF Q3_K_M (~3.8 GB de pesos); presupuesto objetivo de la familia de 4–6 GB de RAM.
- GPU recomendadas: no se especifican; el diseño apunta a Raspberry Pi 5 (16 GB), mini PC o portátil, no a GPU de datacenter.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB y superiores (usadas para entrenamiento); el despliegue objetivo es CPU en Pi 5.
- Opciones de despliegue: llama.cpp (`llama-server -m <task>-7b-q3km.gguf -c 2048 --port 8080`), Ollama, LM Studio; los LoRA PEFT se cargan sobre el base con PEFT.
- Latencia y throughput: no disponibles.
- Nota: el aparato original usaba un enrutador determinista para seleccionar el adaptador según la tarea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SecureBound v1 Qwen2.5-7B | 7B + 10 LoRA | 2048 | Seguridad on-premise en Pi 5 | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen2.5-7B-Instruct | 7B | No disponible en la información | Modelo general conversacional | Apache-2.0 | Hugging Face |
| SecureBound Qwen4-35B-A3B adapters | 35B-A3B | No disponible en la información | Sucesor de esta familia | No disponible en la información | Hugging Face (enlace en la card) |

No se dispone de datos de benchmarks para comparar rendimiento entre estas opciones.

## Limitaciones y advertencias

- Modelo de clase 7B cuantizado a Q3_K_M: la propia card indica que está diseñado para un presupuesto de 4–6 GB de RAM, no para máxima calidad.
- Datos de entrenamiento sintéticos: la card recomienda validar en la propia red antes de confiar en las salidas.
- Familia superada por los adaptadores SecureBound para Qwen4-35B-A3B, con puntuaciones muy superiores en evaluación.
- Especialización por tarea: no debe usarse un único archivo para las diez tareas; se requiere el adaptador correspondiente.
- Riesgo de alucinación en salidas estructuradas (CVEs, severidades, reglas) sin datos de evaluación publicados que lo cuantifiquen.
- Idiomas soportados no disponibles; el entrenamiento y las tareas están en inglés según la card.
- Contexto de entrenamiento limitado a 2048 tokens.
- Sesgos conocidos: no disponibles.
- Licencia Apache-2.0 permite uso comercial; no obstante, el modelo base Qwen2.5-7B-Instruct impone sus propios términos.
- Repo de 39.7 GB y recuento de parámetros sin verificar; no inferir tamaño de pesos ni VRAM del recuento.

## Enlaces

- Hugging Face: https://huggingface.co/howlkied/securebound-v1-qwen2.5-7b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Sucesor (adaptadores Qwen4-35B-A3B): https://huggingface.co/howlkied/securebound-qwen4-35b-a3b-adapters
- Versión base usada en entrenamiento (Unsloth): `unsloth/Qwen2.5-7B-Instruct-unsloth-bnb-4bit` (referenciada en la card; URL no proporcionada)
