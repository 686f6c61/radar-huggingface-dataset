# harness-hub/Inkling-2-Mini-pi-adapted-preview-GGUF

## Resumen

Inkling 2 Mini pi adapter GGUF es la conversión al formato GGUF de un adaptador LoRA entrenado sobre el modelo base thinkingmachines/Inkling-2-Mini. Lo publica el usuario harness-hub y su propósito es permitir cargar el adaptador sobre una cuantización GGUF del modelo base mediante llama.cpp, de modo que el modelo resultante pueda usarse como backend de agente dentro del harness pi (earendil-works/pi). No se trata de un modelo completo, sino de un artefacto de pesos delta que requiere el modelo base para funcionar.

El adaptador corresponde al step 200 del entrenamiento y está pensado para desplegarse con llama-server, activando `--jinja` para habilitar el tool calling y fijando `reasoning_effort` a `none`, que es la configuración con la que fue entrenado y evaluado. El repositorio incluye un único fichero, `Inkling-2-Mini-pi-lora-F16.gguf`, generado con `convert_lora_to_gguf.py` de llama.cpp en el commit `33aeb17f85869279e3821f746bc645357139bc2c`.

La relevancia de esta ficha es acotada: el autor advierte explícitamente de que la versión GGUF no ha sido reevaluada tras la conversión, por lo que los resultados publicados del adaptador original no son necesariamente trasladables. La información disponible sobre arquitectura, contexto, idiomas y benchmarks del modelo base es muy limitada en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (adaptador LoRA sobre thinkingmachines/Inkling-2-Mini) |
| Parametros totales | 13.369.344 (dato de safetensors del adaptador; el modelo base no se especifica) |
| Parametros activos | no disponible |
| Longitud de contexto | 131072 tokens (configuración de ejemplo en llama-server; no confirmado como máximo del modelo base) |
| Tipos de cuantizacion | LoRA en F16; el modelo base se distribuye en GGUF (ejemplo con Q8_0) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (adaptador LoRA en F16) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura del modelo base thinkingmachines/Inkling-2-Mini (transformer, MoE, híbrida u otra). Lo que sí se documenta es el artefacto publicado: un adaptador LoRA entrenado hasta el step 200 sobre dicho modelo base, con el objetivo de adaptarlo al harness de agentes pi. El adaptador se distribuye en F16 y se ha convertido a GGUF con la herramienta oficial de llama.cpp, lo que implica que se aplica en tiempo de carga sobre una cuantización GGUF del modelo base.

No se especifican en la documentación proporcionada el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o ajuste por preferencias. Tampoco se detalla ninguna innovación técnica más allá del propio flujo de adaptación al harness pi y de la configuración de inferencia recomendada (`reasoning_effort: none` con plantilla Jinja para tool calling). El autor remite a la model card del adaptador original para resultados, detalles de entrenamiento y limitaciones.

## Capacidades

- Generación de texto y razonamiento: heredadas del modelo base Inkling-2-Mini, sin detalle específico en la información disponible.
- Tool calling / function calling: soportado mediante `--jinja` en llama-server, requisito explícito del autor para que funcione el uso de herramientas.
- Uso como agente: el adaptador está entrenado específicamente para el harness pi, que se conecta al endpoint OpenAI-compatible en `http://localhost:8080/v1` con `"api": "openai-completions"`.
- Modo de razonamiento configurable: la configuración recomendada es `reasoning_effort: none`, que es la empleada en entrenamiento y evaluación.
- Capacidades multilingües: no disponible.
- Visión, audio u otras modalidades: no disponible.
- Razonamiento multi-paso: no documentado de forma explícita; el uso previsto como agente en pi sugiere bucles de herramientas, pero no hay evaluación publicada.

## Casos de uso

- Despliegue de un agente local con pi: cargar el modelo base en GGUF Q8_0 junto con el LoRA F16 en llama-server y apuntar el harness pi al endpoint local, lo que permite ejecutar un agente con tool calling sin depender de APIs externas.
- Automatización de tareas de desarrollo en local: al integrarse con pi mediante una API compatible con OpenAI, el adaptador puede emplearse en flujos de edición de código y ejecución de comandos orquestados por el harness.
- Prototipado de agentes con llama.cpp: sirve para validar pipelines de agentes sobre una pila totalmente open source (llama.cpp + pi) antes de escalar a infraestructura mayor.
- Evaluación de adaptadores LoRA en producción: útil para comparar el comportamiento del adaptador frente al modelo base sin adaptador en tareas de agente, manteniendo el mismo backend de inferencia.
- Experimentación con plantillas de chat y tool calling: el requisito de `--jinja` y de `chat-template-kwargs` permite probar cómo afecta la configuración de razonamiento al comportamiento del agente.
- Reproducción de entornos de investigación: al estar publicados el commit exacto de conversión y los comandos de descarga y arranque, facilita la reproducibilidad de experimentos con adaptadores sobre modelos GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica que la versión GGUF no ha sido reevaluada y remite a la model card del adaptador original para los resultados, que no se incluyen en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada: no disponible para el modelo base; el adaptador LoRA en F16 ocupa muy poco (el repositorio figura con 0.0 GB de tamaño reportado, y los pesos del adaptador suman unos 13,4 millones de parámetros).
- GPU recomendadas: no disponible. El ejemplo del autor usa llama-server, que puede ejecutarse en CPU o GPU según la compilación de llama.cpp.
- Compatibilidad con GPU de consumo: no confirmada; depende del tamaño y la cuantización del modelo base Inkling-2-Mini, que no se detalla.
- Opciones de despliegue: llama.cpp (llama-server) con `--lora` y `--jinja`; el ecosistema GGUF permite también otras herramientas compatibles, aunque no se documentan en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-pi-adapted-preview-GGUF (este) | Adaptador de 13,4 M; base no especificado | 131072 en el ejemplo de despliegue | apache-2.0 | GGUF (LoRA F16) | Requiere el GGUF del modelo base; no reevaluado tras conversión |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | no disponible | no disponible | Modelo base sobre el que se aplica el adaptador |
| harness-hub/Inkling-2-Mini-pi-adapted-preview | Adaptador de 13,4 M | no disponible | apache-2.0 | safetensors (adaptador) | Versión original del adaptador, con resultados y limitaciones documentados |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de información sobre modelos comparables en la documentación proporcionada |

## Limitaciones y advertencias

- No es un modelo autónomo: requiere descargar y cargar el GGUF del modelo base thinkingmachines/Inkling-2-Mini; sin él, el adaptador no es utilizable.
- La versión GGUF no ha sido reevaluada: los resultados del adaptador original no garantizan el mismo comportamiento tras la conversión.
- El tool calling depende de `--jinja`; sin esa opción, el uso como agente en pi no funcionará correctamente.
- La configuración de razonamiento debe fijarse en `reasoning_effort: none`, que es la empleada en entrenamiento y evaluación; otros valores no están validados.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; aplicable el del modelo base, sin datos específicos.
- Idiomas soportados: no disponibles, lo que impide garantizar calidad multilingüe.
- Licencia apache-2.0 para el adaptador, pero conviene verificar la licencia del modelo base antes de un uso comercial en producción.
- El repositorio figura con 0.0 GB de tamaño reportado y 870 descargas; la información técnica publicada es mínima y remite a otras fuentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted-preview-GGUF
- Adaptador original: https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted-preview
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF del modelo base: https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF
- Harness pi: https://github.com/earendil-works/pi
