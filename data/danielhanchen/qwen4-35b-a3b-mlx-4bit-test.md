# danielhanchen/Qwen4-35B-A3B-MLX-4bit-test

## Resumen

Qwen4-35B-A3B-MLX-4bit-test es un repositorio de prueba publicado por el usuario danielhanchen para validar la carga de un modelo de la familia Qwen4 con arquitectura MoE (Mezcla de Expertos) en el runtime MLX de Apple. No se trata de una version oficial de Qwen ni de un lanzamiento estable: la propia model card lo describe como un repositorio de test, sin garantias de calidad ni de soporte.

El modelo emplea la arquitectura qwen4_moe, con un total de 61.451.655.059 parametros segun los pesos en safetensors, aunque la nomenclatura del identificador (35B-A3B) sugiere 35.000 millones de parametros totales y 3.000 millones activos por token. Esta discrepancia probablemente se debe a que el conteo de safetensors incluye pesos adicionales (por ejemplo, del componente de vision o de capas no activas), y no se dispone de informacion oficial que lo aclare. El pipeline declarado es image-text-to-text, lo que indica capacidades multimodales de entrada imagen y texto.

La relevancia de este repositorio es fundamentalmente tecnica: sirve como banco de pruebas para la cuantizacion 4-bit en MLX y para validar la inferencia de un MoE multimodal en hardware Apple Silicon. Para produccion no es recomendable, ya que carece de documentacion, benchmarks y garantias de licencia mas alla de la declaracion apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4_moe (transformer con mezcla de expertos) |
| Parametros totales | 61.451.655.059 (segun safetensors); el identificador indica 35B |
| Parametros activos | 3B (deducido del sufijo A3B del identificador) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La arquitectura declarada en los metadatos es qwen4_moe, es decir, un transformer con capas de mezcla de expertos. El sufijo A3B del identificador apunta a 3.000 millones de parametros activos por token, un regimen habitual en modelos MoE de gran tamano que buscan reducir el coste de inferencia manteniendo capacidad. El pipeline image-text-to-text indica que el modelo incorpora un codificador visual y acepta entradas multimodales, aunque no se detalla la naturaleza de dicho codificador.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas concretas (atencion lineal, decodificacion especulativa, etc.). El repositorio es una conversion a MLX 4-bit de un modelo base no identificado con precision, y la model card no aporta detalles de entrenamiento.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el tag conversational.
- Entrada multimodal imagen-texto (pipeline image-text-to-text), aunque no se detalla el alcance de la comprension visual.
- Razonamiento y generacion de codigo: plausible por la familia Qwen4, pero no confirmado en la informacion disponible.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (no se listan idiomas).
- Modo thinking o etiquetas think: no disponible.

## Casos de uso

- Validacion de inferencia MLX en Apple Silicon: el repositorio sirve para comprobar que un MoE multimodal de gran tamano se carga y ejecuta correctamente en el runtime mlx-vlm, usando el comando de generacion incluido en la model card.
- Pruebas de cuantizacion 4-bit: util para medir la degradacion de calidad y el ahorro de memoria al pasar de pesos completos a 4-bit en MLX, comparando salidas frente al modelo original.
- Prototipado de asistentes multimodales en local: permite experimentar con entradas de imagen y texto en un Mac con Apple Silicon sin depender de servicios en la nube.
- Benchmarking de throughput en hardware Apple: sirve para estimar tokens por segundo de un MoE con 3B activos en chips M-series, informacion relevante para decidir despliegues locales.
- Desarrollo de pipelines de vision-lenguaje: aunque no hay garantias de calidad, el pipeline image-text-to-text permite probar integraciones de captioning o respuesta a preguntas sobre imagenes en entornos de investigacion.
- Evaluacion comparativa de runtimes: util para contrastar MLX frente a llama.cpp u Ollama en la misma maquina, midiendo latencia y consumo de memoria con el mismo modelo cuantizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo ocupa 34,9 GB en 4-bit, por lo que se necesita al menos esa cantidad de memoria unificada disponible; en la practica, un Mac con 48 GB o 64 GB de RAM unificada es el minimo razonable para dejar margen al contexto y al codificador visual.
- GPU recomendadas: Apple Silicon con memoria unificada amplia (M2 Max, M2 Ultra, M3 Max, M3 Ultra, M4 Max). No esta pensado para GPUs NVIDIA, ya que el formato es MLX.
- Cabe en GPU consumer: si, en equipos Apple con 48 GB o mas de memoria unificada; no cabe en GPUs de 24 GB o menos.
- Opciones de despliegue: mlx-vlm (el runtime indicado en la model card). No hay confirmacion de soporte en vLLM, llama.cpp, Ollama o TGI, dado el formato MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-MLX-4bit-test | 35B totales / 3B activos (segun identificador) | no disponible | apache-2.0 | Hugging Face, solo MLX 4-bit |
| Qwen2.5-VL-32B | 32B densos | 128K (segun documentacion publica de Qwen) | apache-2.0 | Hugging Face, multiples formatos |
| Mixtral 8x7B | 46,7B totales / 12,9B activos | 32K | apache-2.0 | Hugging Face, GGUF, MLX |
| Llama 3.2 90B Vision | 90B densos | 128K | licencia comunitaria Llama | Hugging Face, multiples formatos |

La comparativa es orientativa: no hay datos publicos de rendimiento para el modelo de prueba, y la equivalencia exacta con el Qwen4 base no esta confirmada.

## Limitaciones y advertencias

- Repositorio de prueba no oficial: la model card lo declara explicitamente como test, sin garantias de estabilidad ni de calidad.
- Discrepancia de parametros: los safetensors suman 61,45B frente a los 35B del identificador; conviene verificar el conteo real antes de dimensionar hardware.
- Sin benchmarks ni evaluaciones publicadas: no hay evidencia de rendimiento en tareas concretas.
- Idiomas no declarados: no se puede asumir soporte multilingue.
- Formato exclusivo MLX: no es portable a vLLM, TGI o llama.cpp sin reconversion.
- Riesgo de alucinacion y sesgos: inherente a los modelos de lenguaje; no hay documentacion especifica de mitigaciones.
- Licencia apache-2.0 declarada, pero al ser una conversion no oficial conviene revisar la licencia del modelo base original antes de un uso comercial.
- Sin soporte del autor ni mantenimiento garantizado.

## Enlaces

- Hugging Face: https://huggingface.co/danielhanchen/Qwen4-35B-A3B-MLX-4bit-test
- Runtime MLX-VLM: https://github.com/Blaizzy/mlx-vlm
- Repositorio MLX: https://github.com/ml-explore/mlx
