# atlas-institute/nexus-triage-rk3588

## Resumen
nexus-triage-rk3588 es un modelo de lenguaje especializado en enrutamiento y clasificación de peticiones, desarrollado por atlas-institute como parte del pipeline Code-Trainer / RTPI y del swarm Nexus. Se construye sobre el modelo base Qwen/Qwen3.5-0.8B (arquitectura Qwen3_5ForCausalLM, hidden size 1024) mediante un ajuste fino con un adaptador LoRA específico de la función triage, que se fusiona con el modelo base y posteriormente se convierte al formato RKLLM del toolkit de Rockchip.

El modelo está diseñado para ejecutarse en la NPU del SoC Rockchip RK3588 (por ejemplo, OrangePi 5 Plus, con unos 6 TOPS), cuantizado en w8a8 con target_platform=rk3588. Su función es actuar como una pasarela rápida de decisión: recibe una petición entrante y emite una decisión de enrutamiento estructurada (rol o modelo destino, categoría y confianza). No está pensado para generación extensa ni para bucles de agente largos, que se delegan a los roles orquestador y worker del swarm.

Su relevancia actual reside en que permite desplegar enrutamiento con tool calling en hardware de borde de bajo consumo, sin necesidad de GPU ni de infraestructura en la nube, integrando un modelo de menos de mil millones de parámetros en un flujo de agentes distribuido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3_5ForCausalLM), hidden size 1024 |
| Parametros totales | No disponible (modelo base de 0.8B segun su denominacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | w8a8 (RKLLM, target_platform=rk3588) |
| Idiomas soportados | No disponible |
| Licencia | other (hereda la licencia del modelo base Qwen/Qwen3.5-0.8B) |
| Formato de pesos | RKLLM (.rkllm), config.json, generation_config.json, tokenizer.json, tokenizer_config.json, chat_template.jinja |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-0.8B, un transformer causal con hidden size de 1024. Sobre esa base se aplica un adaptador LoRA de la función triage, entrenado con SFT sobre conjuntos de datos de enrutamiento y de casos límite de enrutamiento, empleando el prompt de identidad y sistema de triage de Nexus. El adaptador se fusiona en el modelo base y el resultado se convierte al formato RKLLM con el toolkit airockchip/rknn-llm (versión >= 1.3.0), generando un artefacto cuantizado w8a8 para la NPU del RK3588.

No se dispone de información sobre el número de tokens de entrenamiento, la composición detallada del dataset ni sobre el uso de técnicas de alineación como RLHF o DPO. La innovación principal del artefacto no es arquitectónica, sino de despliegue: empaquetar un modelo de enrutamiento con tool calling en un formato ejecutable sobre NPU de borde, dentro de la fase 5 del pipeline (src/phase5_triage_deployment/scripts/convert_to_rkllm.py).

## Capacidades
- Clasificación y enrutamiento de peticiones: emite decisiones estructuradas con rol o modelo destino, categoría y confianza.
- Tool calling / function calling, según las etiquetas del modelo.
- Integración en un swarm de agentes como nodo de decisión previo al orquestador y a los workers.
- Generación de texto y modo conversacional (pipeline text-generation, etiqueta conversational).
- Capacidad multilingüe: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.
- Visión, audio u otras modalidades: no disponibles.

## Casos de uso
- Enrutamiento de peticiones en un swarm de agentes: el modelo recibe cada solicitud entrante y decide a qué rol o modelo del swarm debe dirigirse, con categoría y nivel de confianza, actuando como primera capa de decisión antes del orquestador.
- Despliegue en dispositivos de borde: al ejecutarse en la NPU de un RK3588 (OrangePi 5 Plus), permite clasificar peticiones localmente sin conexión a la nube ni GPU, útil en entornos con conectividad limitada o requisitos de privacidad.
- Filtrado y clasificación previa de tickets o solicitudes: categoriza entradas de usuario en un formato estructurado para alimentar colas de trabajo o sistemas de gestión.
- Pasarela de bajo coste en pipelines de agentes: al ser un modelo de 0.8B cuantizado, reduce el coste computacional de la fase de triage frente a usar un modelo grande para cada petición.
- Prototipado de arquitecturas multi-agente: sirve como componente de referencia para validar flujos de enrutamiento y tool calling en hardware embebido.
- Clasificación de casos límite: el ajuste fino incluye slices de enrutamiento de casos límite, adecuado para decidir entre rutas ambiguas o solicitudes mal formadas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no aplica en el sentido habitual; el artefacto está cuantizado en w8a8 para NPU y el repositorio ocupa aproximadamente 1.3 GB.
- GPU recomendadas: no aplica; el destino es la NPU del Rockchip RK3588 (aproximadamente 6 TOPS), por ejemplo en OrangePi 5 Plus.
- Compatibilidad con GPU de consumo: no disponible; el formato .rkllm no se carga con transformers ni con llama.cpp.
- Opciones de despliegue: runtime RKLLM de Rockchip sobre dispositivos RK3588. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / destino | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nexus-triage-rk3588 | Base 0.8B (total no disponible) | No disponible | RKLLM w8a8 para NPU RK3588 | other (hereda Qwen3.5-0.8B) | Hugging Face, 8 descargas |
| Qwen/Qwen3.5-0.8B | 0.8B | No disponible | Pesos transformers (safetensors) | Licencia del modelo base | Hugging Face |
| Alternativas de enrutamiento en borde | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base, ya que no se dispone de información sobre otros modelos de enrutamiento cuantizados para RK3588 en la información proporcionada.

## Limitaciones y advertencias
- El modelo está deliberadamente especializado en enrutamiento y es frágil en generación de texto extensa; esa tarea debe delegarse a los roles orquestador y worker.
- El archivo .rkllm no es un GGUF ni un formato de llama.cpp: solo se carga con el runtime RKLLM en un dispositivo RK3588, no con transformers ni llama.cpp.
- Licencia "other" heredada de Qwen/Qwen3.5-0.8B: es obligatorio revisar los términos del modelo base antes de cualquier uso comercial.
- No se dispone de información sobre sesgos, riesgo de alucinación, idiomas soportados ni longitud de contexto, por lo que deben evaluarse empíricamente antes de usarlo en producción.
- El número de descargas (8) y likes (0) indica un artefacto reciente y poco validado por la comunidad.
- La cuantización w8a8 puede degradar la precisión de la clasificación en casos límite frente al modelo base en precisión completa.

## Enlaces
- Hugging Face: https://huggingface.co/atlas-institute/nexus-triage-rk3588
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Toolkit RKLLM: https://github.com/airockchip/rknn-llm
- Pipeline Code-Trainer / RTPI: https://github.com/cmndcntrlcyber/code-trainer-pipeline
