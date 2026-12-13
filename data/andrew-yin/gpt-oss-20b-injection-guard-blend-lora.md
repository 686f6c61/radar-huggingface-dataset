# andrew-yin/gpt-oss-20b-injection-guard-blend-lora

## Resumen

El modelo `andrew-yin/gpt-oss-20b-injection-guard-blend-lora` es un adaptador LoRA de rango 64 diseñado para dotar al modelo base `openai/gpt-oss-20b` de capacidades de detección y defensa frente a ataques de inyección de prompts (prompt injection). Lo desarrolla el usuario andrew-yin y se publica bajo licencia Apache 2.0. No se trata de un modelo completo, sino de un adaptador PEFT que debe combinarse con el modelo base y con un adaptador SFT previo del mismo autor.

Técnicamente, el adaptador es una mezcla exacta (blend) de dos adaptadores DPO entrenados por separado: uno orientado a la detección genérica de inyecciones y otro orientado a llamadas a herramientas (tool calls). La mezcla se realiza a nivel de pesos, apilando las matrices A y concatenando las matrices B con escalados de 0,2 y 0,8 respectivamente, lo que da como resultado un rango 64 y `lora_alpha` 128. Según la model card, la mezcla reproduce matemáticamente la suma de ambos adaptadores con un error máximo de 2,1e-08 en float32.

Su relevancia radica en que aborda un problema de seguridad creciente en despliegues de agentes y asistentes basados en LLM: la manipulación maliciosa de instrucciones. Al ser un adaptador ligero (0,2 GB) sobre un modelo de 20B, permite añadir una capa de protección sin reentrenar el modelo completo ni cambiar la infraestructura de servicio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer denso gpt-oss-20b; rango 64, alpha 128 |
| Parametros totales | No disponible (adaptador de 0,2 GB; el base gpt-oss-20b es de 20B) |
| Parametros activos | No aplica (el base no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se sirve en bfloat16/float32; cuantizacion del base no especificada) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye mediante una mezcla determinista de pesos, no mediante entrenamiento adicional. Concretamente, combina `andrew-yin/gpt-oss-20b-injection-guard-dpo-lora` (peso 0,2) y `andrew-yin/gpt-oss-20b-injection-guard-dpo-lora-calls` (peso 0,8), ambos adaptadores DPO de rango 32. La mezcla apila las matrices A de ambos y concatena las matrices B escaladas, produciendo un adaptador de rango 64 con `lora_alpha` 128 que suma exactamente las contribuciones de los dos originales. El script de generación es `python -m guard.blend make` del repositorio de competición del autor, y la procedencia queda registrada en `blend_provenance.json` con los SHA-256 de los ficheros de entrada.

El adaptador no se aplica directamente sobre `openai/gpt-oss-20b`, sino sobre una versión intermedia: primero debe fusionarse el adaptador SFT de etapa 1 (`andrew-yin/gpt-oss-20b-injection-guard-sft-lora`) sobre el base en la revisión `6cee5e81`, y después cargar o fusionar este adaptador de mezcla. Los adaptadores DPO subyacentes se entrenaron con datos de preferencias orientados a distinguir instrucciones legítimas de intentos de inyección, incluyendo variantes con llamadas a herramientas.

## Capacidades

- Detección y mitigación de prompt injection: el adaptador está especializado en reconocer y neutralizar instrucciones maliciosas embebidas en entradas del usuario o en contenido recuperado.
- Robustez ante inyecciones en tool calls: la componente con peso 0,8 está entrenada específicamente para escenarios de llamadas a funciones, reduciendo el riesgo de que un atacante fuerce invocaciones no deseadas.
- Alineación mediante DPO: el comportamiento se ajusta con preferencias humanas o sintéticas sobre respuestas seguras frente a respuestas comprometidas.
- Herencia de capacidades del base: al ser un adaptador sobre gpt-oss-20b, conserva las capacidades generales del modelo base (generación de texto, razonamiento, código), aunque la model card no las detalla.
- Soporte de tool calling: implícito en el diseño del adaptador `-calls`, aunque no se documentan formatos ni esquemas concretos.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Protección de asistentes conversacionales: desplegar el adaptador sobre gpt-oss-20b para que el modelo rechace instrucciones inyectadas en mensajes de usuario, manteniendo el contexto multi-turno del base.
- Defensa de pipelines RAG: filtrar contenido recuperado de documentos externos que pueda contener instrucciones maliciosas antes de que el modelo las ejecute, usando el adaptador como capa de clasificación o generación segura.
- Agentes con acceso a herramientas: en entornos donde el modelo invoca APIs o funciones, la componente entrenada en tool calls reduce el riesgo de que una inyección provoque llamadas no autorizadas.
- Evaluación de seguridad en CI/CD: integrar el adaptador en pruebas automatizadas que verifican la resistencia del modelo base a ataques de inyección antes de desplegar nuevas versiones.
- Servicio con vLLM multi-LoRA: servir el adaptador junto al modelo base fusionado usando `--enable-lora --max-lora-rank 64`, permitiendo alternar entre el modelo protegido y otros adaptadores en la misma instancia.
- Investigación en alineación: utilizar la mezcla como referencia reproducible para estudiar cómo la combinación de adaptadores DPO afecta a la robustez frente a ataques, gracias a la trazabilidad de pesos y errores documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que los resultados held-out y generales se midieron sirviendo el adaptador con vLLM sobre el modelo SFT fusionado, y que están documentados en la model card de `andrew-yin/gpt-oss-20b-injection-guard-v2`, pero no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa 0,2 GB; el modelo base gpt-oss-20b requiere aproximadamente 40 GB en bfloat16, o entre 10 y 14 GB en cuantizaciones de 4 bits (estimación orientativa, no confirmada en la información).
- GPU recomendadas: A100 40/80 GB o H100 para servicio en precisión completa; RTX 4090 (24 GB) viable con cuantización del base.
- Cabe en GPU de consumo: sí, con cuantización del modelo base; el adaptador en sí es mínimo.
- Despliegue: vLLM con `--enable-lora --max-lora-rank 64` sobre el modelo SFT fusionado, según indica la model card. Otras opciones (llama.cpp, Ollama, TGI) no están documentadas para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| andrew-yin/gpt-oss-20b-injection-guard-blend-lora | LoRA sobre gpt-oss-20b | Adaptador 0,2 GB; base 20B | No disponible | Apache 2.0 | Mezcla DPO para prompt injection |
| andrew-yin/gpt-oss-20b-injection-guard-v2 | Adaptador completo (referencia) | Adaptador sobre base 20B | No disponible | Apache 2.0 | Modelo de referencia del que deriva esta mezcla |
| andrew-yin/gpt-oss-20b-injection-guard-dpo-lora-calls | LoRA DPO rango 32 | Adaptador sobre base 20B | No disponible | Apache 2.0 | Componente con peso 0,8 en la mezcla |
| openai/gpt-oss-20b | Modelo base | 20B | No disponible | Apache 2.0 | Sin protección específica frente a inyección |

## Limitaciones y advertencias

- No es un modelo autónomo: requiere fusionar primero el adaptador SFT de etapa 1 y después este adaptador; cargarlo directamente sobre el base sin el SFT produce un comportamiento no validado.
- Cobertura limitada: al ser un adaptador especializado en prompt injection, puede degradar ligeramente capacidades generales del base, aunque no se documenta el grado de olvido catastrófico.
- Riesgo de falsos positivos: la detección agresiva de inyecciones puede rechazar entradas legítimas que contengan instrucciones aparentemente sospechosas.
- Sesgos: no documentados en la información proporcionada; al derivar de datos DPO del autor, pueden heredar sesgos de esos conjuntos.
- Alucinación: el adaptador no elimina la tendencia del base a alucinar en contenido no relacionado con seguridad.
- Idiomas y contexto: no se especifican; se heredan del base gpt-oss-20b, pero sin garantías documentadas.
- Licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre eficacia en producción ni sobre la robustez frente a ataques adaptativos.
- Precisión de la mezcla: el error es despreciable en float32 (2,1e-08) pero alcanza el 0,14% en bfloat16, lo que puede introducir diferencias mínimas frente a la suma exacta de adaptadores.

## Enlaces

- [Hugging Face: andrew-yin/gpt-oss-20b-injection-guard-blend-lora](https://huggingface.co/andrew-yin/gpt-oss-20b-injection-guard-blend-lora)
- [Modelo de referencia: andrew-yin/gpt-oss-20b-injection-guard-v2](https://huggingface.co/andrew-yin/gpt-oss-20b-injection-guard-v2)
- [Adaptador SFT de etapa 1: andrew-yin/gpt-oss-20b-injection-guard-sft-lora](https://huggingface.co/andrew-yin/gpt-oss-20b-injection-guard-sft-lora)
- [Adaptador DPO base: andrew-yin/gpt-oss-20b-injection-guard-dpo-lora](https://huggingface.co/andrew-yin/gpt-oss-20b-injection-guard-dpo-lora)
- [Adaptador DPO de tool calls: andrew-yin/gpt-oss-20b-injection-guard-dpo-lora-calls](https://huggingface.co/andrew-yin/gpt-oss-20b-injection-guard-dpo-lora-calls)
- [Modelo base: openai/gpt-oss-20b](https://huggingface.co/openai/gpt-oss-20b)
