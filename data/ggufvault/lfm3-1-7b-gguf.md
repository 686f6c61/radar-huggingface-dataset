# ggufvault/LFM3-1.7B-GGUF

## Resumen

LFM3-1.7B-GGUF es la distribucion cuantizada en formato GGUF del modelo LiquidAI/LFM3-1.7B, publicada por el usuario ggufvault. El modelo original pertenece a Liquid AI y emplea la arquitectura Lfm3ForCausalLM, con 1.728.801.600 parametros de pesos completos y una ventana de contexto maxima declarada de 262.144 tokens, lo que lo situa en la categoria de modelos pequenos orientados a despliegue en el borde (edge) y ejecucion local.

La relevancia de esta publicacion radica en que traduce el modelo base a un formato ejecutable con llama.cpp, Ollama y LM Studio, con cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M). Esto permite ejecutar un modelo conversacional de 1,73 B de parametros con soporte multilingue en ocho idiomas (ingles, arabe, chino, frances, aleman, italiano, japones y coreano) sobre hardware de consumo, sin depender de infraestructura en la nube.

El repositorio ocupa 1,8 GB, declara la libreria transformers con codigo personalizado (custom_code) y se publica bajo licencia "other", por lo que las condiciones exactas de uso deben consultarse en el modelo base original antes de un despliegue comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm3ForCausalLM (transformer causal; detalles internos no disponibles) |
| Parametros totales | 1.728.801.600 (1,73 B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estaticas via llama.cpp) |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko |
| Licencia | other |
| Formato de pesos | GGUF (cuantizado); libreria declarada: transformers |

## Arquitectura y entrenamiento

El modelo base es LiquidAI/LFM3-1.7B, con linaje upstream LiquidAI/LFM3-1.7B-Base, y su identificador de arquitectura en el Hub es Lfm3ForCausalLM. Se trata de un modelo de lenguaje causal de 1,73 B de parametros con una ventana de contexto de 262.144 tokens. La model card no detalla la composicion interna de las capas (atencion completa frente a atencion lineal o hibrida), el numero de tokens de entrenamiento, la composicion del corpus ni si hubo fases de RLHF o DPO; esos datos figuran como no disponibles en la informacion proporcionada.

La contribucion de este repositorio concreto es la conversion a GGUF mediante llama.cpp con cuantizaciones K-Quant estaticas. Incluye la plantilla de chat Jinja2 copiada del modelo original, con formato ChatML (etiquetado en la card como Qwen / Thinking-Ready), tokens de parada `<|im_start|>` y `<|im_end|>`, y soporte de tool calling mediante bloques `<tool_call>` con argumentos en formato `<function=...>` y `<parameter=...>`. La plantilla habilita un modo de razonamiento controlable mediante el parametro `enable_thinking` (activado por defecto) y `preserve_thinking`, y contempla marcadores de vision (`<|vision_start|>`, `<|image|>`, `<|video|>`), aunque la card no declara capacidades multimodales para este checkpoint. Los valores de muestreo por defecto del `generation_config.json` son temperature=0.1, top_k=50 y repetition_penalty=1.1.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML y tokens de parada definidos.
- Modo de razonamiento activable o desactivable mediante plantilla (`enable_thinking`, `preserve_thinking`), con etiquetas think.
- Soporte de tool calling / function calling mediante la plantilla Jinja2 incluida y bloques `<tool_call>`.
- Capacidad potencial de agentes y razonamiento en varios pasos, derivada del soporte de herramientas y del modo de razonamiento; no se documentan evaluaciones especificas.
- Multilingue: ocho idiomas declarados (ingles, arabe, chino, frances, aleman, italiano, japones y coreano).
- Ventana de contexto de 262.144 tokens, adecuada para documentos largos y conversaciones extensas.
- La plantilla admite marcadores de imagen y video, pero la card no declara el modelo como multimodal.
- Capacidades especiales adicionales (audio, vision efectiva): no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con hasta 262.144 tokens de contexto, lo que permite incluir historial extenso e informacion de cuenta sin truncar, y ejecutarse en servidores modestos gracias a sus 1,73 B de parametros.
- Asistente local en estaciones de trabajo sin GPU dedicada: con la cuantizacion Q4_K_M puede desplegarse via Ollama o LM Studio para tareas de resumen, clasificacion y redaccion con baja latencia.
- Agentes con uso de herramientas en entornos controlados: la plantilla ChatML incorpora un formato explicito de tool calling, adecuado para orquestar llamadas a APIs internas en automatizaciones de back office.
- Procesamiento de documentos largos en el borde: la ventana de 256K tokens permite resumir informes extensos o contratos en un unico pase sobre hardware de consumo, cuando la cuantizacion Q4_K_M reduce la huella de memoria.
- Traduccion y atencion multilingue en ocho idiomas: util para soporte en mercados con mezcla de ingles, aleman, frances, italiano, arabe, chino, japones y coreano, aunque la calidad por idioma no esta documentada.
- Generacion de codigo y asistencia de desarrollo local: integrable en editores que consumen un endpoint compatible con OpenAI (la card incluye el tag endpoints_compatible) para autocompletado y explicacion de codigo.
- Inferencia privada en entornos con requisitos de soberania del dato: al ejecutarse con llama.cpp de forma local, evita el envio de datos a servicios externos.
- Prototipado rapido de pipelines de razonamiento: el modo `enable_thinking` permite comparar respuestas con y sin razonamiento explicito en aplicaciones de evaluacion interna.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio GGUF no incluye MMLU, HumanEval, GSM8K ni evaluaciones comparativas del modelo cuantizado.

## Requisitos de hardware

- Huella de memoria estimada: alrededor de 1,8 GB para Q8_0 (el repositorio completo ocupa 1,8 GB); aproximadamente 1,3-1,5 GB para Q5_K_M y 1,0-1,2 GB para Q4_K_M, considerando los 1,73 B de parametros mas la sobrecarga de la ventana KV.
- Cabe en GPU de consumo: cualquier GPU con 4 GB o mas de VRAM puede alojar la cuantizacion Q4_K_M con contexto moderado; las cuantizaciones Q6_K y Q8_0 requieren unos 2-3 GB de VRAM para el modelo.
- GPU recomendadas: RTX 4060, RTX 3060 de 12 GB, RTX 4070 o superiores para ambitos de contexto muy largos. A100 u H100 no son necesarias salvo para contextos de 262.144 tokens, que requieren memoria KV considerable.
- Ejecucion en CPU: viable con llama.cpp, Ollama o LM Studio; la cuantizacion Q4_K_M es la opcion razonable en equipos sin GPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI segun la model card; tambien carga en transformers con custom_code para el formato original.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Restriccion practica: aunque la ventana declarada es de 262.144 tokens, el uso de contextos de ese tamano requiere memoria KV muy elevada y no es viable en GPU de consumo sin tecnicas adicionales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad | Notas |
|---|---|---|---|---|---|
| ggufvault/LFM3-1.7B-GGUF | 1,73 B | 262.144 tokens | other | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Cuantizacion de LFM3-1.7B, 415 descargas |
| LiquidAI/LFM3-1.7B | 1,73 B | 262.144 tokens | other | Pesos originales (transformers, custom_code) | Modelo base de esta distribucion |
| LiquidAI/LFM3-1.7B-Base | 1,73 B | No disponible | other | Pesos originales | Checkpoint base upstream |
| Alternativas de biblioteca general (por ejemplo, modelos tipo Llama o Qwen de ~1,5-2 B) | ~1,5-2 B | Variable segun modelo | Variable | GGUF y pesos originales | No se dispone de evaluaciones comparativas en la informacion proporcionada |

Los datos de rendimiento comparativo entre estos modelos no estan disponibles en la informacion proporcionada, por lo que no es posible ordenarlos por calidad de respuesta.

## Limitaciones y advertencias

- Licencia "other": las condiciones de uso comercial y redistribucion dependen de los terminos del modelo base LiquidAI/LFM3-1.7B y deben revisarse antes de produccion.
- No hay benchmarks publicados para esta cuantizacion ni para el modelo base en la informacion disponible; la calidad real de Q8_0 frente a Q4_K_M no esta cuantificada.
- Riesgo de alucinacion inherente a un modelo de 1,73 B de parametros; la temperatura recomendada de 0,1 reduce la diversidad pero no elimina las confabulaciones.
- El modo de razonamiento (`enable_thinking`) esta activado por defecto en la plantilla, lo que incrementa el numero de tokens generados y la latencia si no se controla.
- La plantilla tiene 12.128 caracteres y requiere `--jinja` en llama.cpp; los clientes que no soporten plantillas Jinja complejas pueden formatear mal el prompt y degradar las respuestas.
- La ventana de 262.144 tokens exige recursos memoria KV considerables; en GPU de consumo se usaran contextos efectivos mucho menores.
- La capacidad multimodal no esta declarada: los marcadores de imagen y video existen en la plantilla pero no hay evidencia en la informacion proporcionada de que el checkpoint procese entradas visuales.
- El autor es un publicador de terceros (ggufvault) y no Liquid AI; conviene verificar integridad de los ficheros GGUF frente al repositorio original.
- El rendimiento por idioma no esta documentado para los ocho idiomas declarados; el ingles es el idioma principal de referencia.
- Sesgos conocidos del modelo base: no disponibles en la informacion proporcionada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/LFM3-1.7B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Modelo base upstream: https://huggingface.co/LiquidAI/LFM3-1.7B-Base
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Activos de marca de ggufvault: https://huggingface.co/datasets/ggufvault/brand-assets/resolve/main/ggufvault_logo.png
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
