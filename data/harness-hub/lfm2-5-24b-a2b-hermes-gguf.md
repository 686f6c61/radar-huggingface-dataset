# harness-hub/LFM2.5-24B-A2B-hermes-GGUF

## Resumen

El repositorio `harness-hub/LFM2.5-24B-A2B-hermes-GGUF` contiene la version en formato GGUF de un adaptador LoRA denominado Harbor, entrenado sobre el modelo base `LiquidAI/LFM2.5-24B-A2B`. El adaptador se ha entrenado con aprendizaje por refuerzo dentro del agente Hermes (NousResearch) y su objetivo es reducir el numero de llamadas a herramientas en tareas de analisis de datos, manteniendo una precision practicamente identica a la del modelo base. El autor del repositorio es harness-hub y la libreria declarada es hermes.

El artefacto publicado no es un modelo completo, sino un adaptador LoRA en F16 de aproximadamente 37 MB que debe aplicarse sobre los pesos GGUF del modelo base de LiquidAI. El modelo subyacente pertenece a la familia LFM2.5, con una nomenclatura que sugiere una arquitectura MoE de 24B de parametros totales y 2B activos (A2B), aunque la model card no detalla la arquitectura ni los datos de entrenamiento del modelo base.

La relevancia de esta publicacion es eminentemente practica: permite ejecutar el adaptador en llama.cpp, con soporte para contextos de 65.536 tokens (requisito minimo del agente Hermes), y ofrece una alternativa cuantizada para despliegues locales de agentes que necesitan reducir el coste de tool calling. La licencia es lfm1.0, heredada del modelo base, y conviene revisarla antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (adaptador LoRA sobre LFM2.5-24B-A2B; el modelo base se presume MoE por la nomenclatura A2B) |
| Parametros totales | 18.710.528 (dato de safetensors del repositorio; corresponde al adaptador, no al modelo completo) |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens como minimo recomendado (requisito del agente Hermes; configurable con `-c`) |
| Tipos de cuantizacion | adaptador en F16; el modelo base se distribuye en Q8_0 (recomendado) y Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (enlazada en la model card como `license: other`, `license_name: lfm1.0`) |
| Formato de pesos | GGUF (adaptador LoRA F16, aproximadamente 37 MB) |

## Arquitectura y entrenamiento

La model card describe el adaptador como un LoRA entrenado mediante aprendizaje por refuerzo dentro de Hermes Agent (NousResearch), sobre los pesos BF16 del modelo base `LiquidAI/LFM2.5-24B-A2B`. No se especifican en la informacion disponible ni el numero de tokens de entrenamiento, ni la composicion del dataset, ni los hiperparametros del RL, ni la arquitectura interna del modelo base (transformer denso, MoE, hibrida u otra). La nomenclatura del modelo base (24B-A2B) sugiere una mezcla de expertos con 24.000 millones de parametros totales y 2.000 millones activos, pero este dato no se confirma en la model card.

El adaptador se ha convertido a GGUF mediante `convert_lora_to_gguf.py` de llama.cpp, en tipo F16, partiendo del adaptador PEFT original. La model card advierte que el adaptador se entreno contra los pesos BF16 y que, cuanto mas se aleje la base cuantizada de esos pesos, mas se desviara el comportamiento respecto al entrenado; por ello recomienda Q8_0 como opcion por defecto y senala Q4_K_M como alternativa mas pequena pero con mayor deriva. No se mencionan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Razonamiento agente y tool calling: el adaptador esta entrenado con RL dentro de Hermes Agent, por lo que su capacidad principal es la ejecucion de tareas multi-paso con llamadas a herramientas.
- Reduccion de tool calls: segun la model card, mantiene una precision similar al modelo base con un 20 % menos de llamadas a herramientas en las tareas que ambos resuelven.
- Analisis de datos: la evaluacion del adaptador original se realizo sobre 100 tareas de analisis de datos.
- Conversaciones de contexto largo: el agente Hermes requiere al menos 64.000 tokens por sesion, por lo que el modelo se sirve con `-c 65536` o superior.
- Compatibilidad con llama.cpp: despliegue mediante `llama serve` con soporte de LoRA superpuesto al modelo base.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision, audio o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Agente de analisis de datos automatizado: el adaptador esta entrenado especificamente para tareas de analisis de datos con herramientas, de modo que se puede desplegar como backend de un agente que consulta bases de datos, ejecuta scripts y sintetiza resultados con menos llamadas intermedias.
- Reduccion de coste en pipelines de agentes: al requerir un 20 % menos de tool calls en las tareas que resuelve, disminuye el numero de invocaciones a APIs externas y el coste por tarea en produccion.
- Despliegue local con llama.cpp: al publicarse como LoRA GGUF de 37 MB sobre una base Q8_0, permite servir el agente en infraestructura propia sin depender de APIs en la nube.
- Integracion con Hermes Agent: la configuracion documentada (`~/.hermes/config.yaml` con `provider: custom` y `base_url` apuntando al servidor local) permite levantar un agente conversacional completo con `hermes chat`.
- Sesiones de contexto largo: con 65.536 tokens de ventana, es adecuado para tareas que acumulan historial de herramientas, trazas de ejecucion y documentos de analisis en una misma sesion.
- Experimentacion con RL y adaptadores: util para investigadores que quieran comparar el comportamiento del adaptador frente al modelo base en tareas de agente, manteniendo el mismo backend de inferencia.
- Prototipado de agentes en estaciones de trabajo: el tamano reducido del adaptador facilita iterar sobre la configuracion del agente sin redistribuir el modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la evaluacion del adaptador original se realizo con vLLM en BF16 sobre 100 tareas de analisis de datos, con un margen de ruido de aproximadamente ±8 puntos en la diferencia de pass@1 emparejada, y que el fichero GGUF no ha sido reevaluado a traves de llama.cpp.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Depende del modelo base cuantizado (Q8_0 o Q4_K_M) y del contexto configurado; el adaptador en si ocupa aproximadamente 37 MB.
- Contexto: se recomienda `-c 65536` como minimo, con incremento proporcional al numero de slots paralelos (`-np`).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible; depende del modelo base y de la cuantizacion elegida.
- Opciones de despliegue: llama.cpp mediante `llama serve` con `--lora`; el adaptador original se entreno y evaluo con vLLM en BF16.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-24B-A2B-hermes (este adaptador) | adaptador de 18.710.528 parametros sobre base 24B-A2B | 65.536 tokens minimo | LoRA RL para agentes y tool calling | lfm1.0 | GGUF en Hugging Face |
| LiquidAI/LFM2.5-24B-A2B (base) | 24B-A2B (segun nomenclatura) | no disponible | Modelo base sin adaptador | lfm1.0 | GGUF y pesos originales |
| Otros adaptadores de agente | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- No reevaluado en GGUF: las puntuaciones de la model card original provienen de vLLM en BF16; este fichero no se ha evaluado con llama.cpp y una base cuantizada alterara los resultados.
- Evaluacion pequena y de un solo dominio: 100 tareas de analisis de datos, con aproximadamente ±8 puntos de ruido en la diferencia de pass@1 emparejada.
- Deriva por cuantizacion: el adaptador se entreno contra BF16; Q4_K_M se aleja mas del comportamiento aprendido que Q8_0.
- Requisito de contexto: Hermes necesita al menos 64.000 tokens por sesion, lo que incrementa el consumo de memoria frente a despliegues con ventanas menores.
- Licencia lfm1.0: es necesario revisar el texto completo de la licencia antes de cualquier uso comercial, ya que la model card la declara como "other".
- Idiomas soportados no documentados: no se puede garantizar el rendimiento multilingue.
- Riesgo de alucinacion: no se documenta en la informacion disponible, pero es inherente a los modelos generativos en tareas de agente.
- Dependencia del modelo base: el adaptador no funciona de forma autonoma; requiere descargar y servir los pesos GGUF de LiquidAI.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/harness-hub/LFM2.5-24B-A2B-hermes-GGUF
- Adaptador original: https://huggingface.co/harness-hub/LFM2.5-24B-A2B-hermes
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B
- GGUF del modelo base: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B-GGUF
- Licencia: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B/blob/main/LICENSE
- Hermes Agent: https://github.com/NousResearch/hermes-agent
- llama.cpp: https://github.com/ggml-org/llama.cpp
