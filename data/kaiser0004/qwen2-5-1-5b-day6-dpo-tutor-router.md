# kaiser0004/qwen2.5-1.5b-day6-dpo-tutor-router

## Resumen

`kaiser0004/qwen2.5-1.5b-day6-dpo-tutor-router` es un adaptador LoRA de alineamiento por preferencias (DPO) construido sobre el modelo base `unsloth/Qwen2.5-1.5B-Instruct`. Lo desarrolla el usuario kaiser0004 y su proposito es doble: por un lado, actuar como tutor conciso de ciencias de la computacion (respuestas de 2-3 frases cerradas con una pregunta de comprobacion); por otro, funcionar como router de llamadas a herramientas devolviendo JSON plano sin texto adicional ni bloques de codigo.

Tecnicamente es un adaptador PEFT (r=16, lora_alpha=16, beta=0.1, longitud maxima de secuencia 768) entrenado con `DPOTrainer` mediante las utilidades de Unsloth, con cuantizacion QLoRA durante el entrenamiento. No es un modelo completo: requiere cargar el modelo base Qwen2.5-1.5B-Instruct y superponer el adaptador. El repositorio ocupa 0,5 GB y contiene pesos en formato safetensors.

Su relevancia es limitada pero concreta: demuestra un flujo de alineamiento por preferencias de bajo coste sobre un modelo de 1.500 millones de parametros, orientado a dos tareas de produccion muy acotadas (explicaciones didacticas breves y enrutado de herramientas). Es un artefacto experimental de un unico autor, con 8 descargas y sin licencia declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-1.5B-Instruct) con adaptador LoRA PEFT |
| Parametros totales | No disponible (adaptador LoRA r=16 sobre un modelo base de 1,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 768 tokens (MAX_SEQ_LEN de entrenamiento); el modelo base Qwen2.5-1.5B-Instruct soporta hasta 32.768 tokens |
| Tipos de cuantizacion | QLoRA en entrenamiento (load_in_4bit en el ejemplo de uso); cuantizaciones GGUF no publicadas en el repo |
| Idiomas soportados | No disponibles en la model card (el modelo base Qwen2.5 soporta multiples idiomas, incluido espanol) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft (entrenado con Unsloth y DPOTrainer) |
| Hiperparametros LoRA | r=16, lora_alpha=16, beta=0.1, MAX_SEQ_LEN=768 |
| Modelo base | unsloth/Qwen2.5-1.5B-Instruct |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parametros con atencion causal estandar y RoPE. El entrenamiento se realizo con `DPOTrainer` (Direct Preference Optimization) sobre pares de respuestas preferidas y rechazadas, con LoRA de rango 16 y alpha 16, usando QLoRA en 4 bits mediante Unsloth para reducir el consumo de memoria. La longitud maxima de secuencia durante el entrenamiento fue de 768 tokens y el parametro beta de DPO se fijo en 0.1.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset de preferencias, ni si hubo fases previas de SFT. El nombre del repositorio ("day6") sugiere un experimento dentro de una serie de entrenamientos diarios, y las etiquetas (`tool-calling`, `preference-alignment`) indican que el dataset de preferencias cubre dos comportamientos: estilo de tutor conciso y salida JSON limpia para enrutado de herramientas. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en estilo tutor: explicaciones de 2-3 frases sobre conceptos de ciencias de la computacion, cerradas con una pregunta de comprobacion terminada en "?".
- Enrutado de herramientas (tool router): genera JSON plano con las claves `name` y `arguments`, sin prosa ni bloques de codigo Markdown, segun el ejemplo de la model card (`{"name": "search_docs", "arguments": {"query": "rate limits", "limit": 5}}`).
- Razonamiento basico y codigo heredados del modelo base Qwen2.5-1.5B-Instruct (no verificados especificamente tras el DPO).
- Capacidades multilingues heredadas del modelo base (no documentadas en la model card del adaptador).
- No se documenta modo de razonamiento extendido, vision, audio ni soporte de agentes multi-paso mas alla del enrutado de una unica llamada.

## Casos de uso

- Tutoria automatizada de conceptos de programacion: el adaptador fuerza respuestas de 2-3 frases con pregunta de comprobacion final, adecuado para asistentes educativos que necesitan respuestas breves y verificables en lugar de explicaciones largas.
- Enrutado de herramientas en pipelines de agentes: al devolver JSON plano sin fences ni texto adicional, la salida se puede parsear directamente con `json.loads` sin limpieza previa, lo que simplifica la integracion en un orquestador de function calling.
- Clasificacion de intencion hacia herramientas concretas: el modelo puede mapear una consulta de usuario a un nombre de herramienta y argumentos tipados, util en asistentes de documentacion o busqueda interna.
- Prototipado de asistentes de bajo coste: al caber en GPU de consumo en 4 bits, sirve para validar flujos de tutoria o enrutado antes de escalar a modelos mayores.
- Generacion de preguntas de comprobacion en materiales didacticos: el sesgo inducido por DPO hacia terminar con "?" permite generar ejercicios de verificacion de comprension de forma consistente.
- Experimentacion en alineamiento por preferencias: como ejemplo reproducible de DPO con LoRA/QLoRA sobre un modelo de 1,5B, es util para investigar como el DPO modifica el estilo de salida sin reentrenar el modelo completo.
- Evaluacion de robustez de formato JSON: caso de prueba para medir la tasa de salidas parseables en un modelo pequeno alineado con preferencias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB en cuantizacion 4 bits (el ejemplo oficial usa `load_in_4bit=True`), y en torno a 3-4 GB en fp16/bf16 para el modelo base de 1,5B mas el adaptador.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el modelo base de 1,5B no requiere A100 ni H100. Una RTX 3060, RTX 4060 o superior es suficiente.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas (GTX 1650 4GB, RTX 3050, RTX 4060, etc.) usando 4 bits.
- Opciones de despliegue: el ejemplo oficial usa Unsloth (`FastLanguageModel.from_pretrained` con `load_in_4bit=True`). Al ser un adaptador PEFT sobre Qwen2.5-1.5B-Instruct, tambien es compatible con transformers + peft; para vLLM, llama.cpp u Ollama seria necesario fusionar el adaptador con el modelo base y convertir a GGUF, algo no documentado en el repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kaiser0004/qwen2.5-1.5b-day6-dpo-tutor-router | 1,5B (adaptador LoRA) | 768 tokens de entrenamiento (base: 32.768) | Adaptador DPO sobre Qwen2.5-1.5B-Instruct | No disponible | Hugging Face, 8 descargas |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens | Modelo completo SFT | Apache 2.0 (Qwen2.5, segun el modelo base) | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3B | 32.768 tokens | Modelo completo SFT | Apache 2.0 (Qwen2.5) | Hugging Face |
| SmolLM2-1.7B-Instruct | 1,7B | 8.192 tokens | Modelo completo SFT | Apache 2.0 | Hugging Face |

El adaptador no aporta parametros nuevos relevantes (LoRA r=16) y su ventaja frente al modelo base es el estilo inducido por DPO (concision y formato JSON), no una mejora de capacidades generales. Frente a Qwen2.5-3B-Instruct o SmolLM2-1.7B-Instruct, el modelo base de 1,5B es mas pequeno y rapido, pero el adaptador no ha sido evaluado con benchmarks publicos.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica la licencia del adaptador, lo que impide confirmar si el uso comercial es permisible; habria que verificar la licencia del modelo base (Qwen2.5-1.5B-Instruct) y consultar al autor.
- Artefacto experimental: 8 descargas y 0 likes, sin pipeline declarado ni documentacion de evaluacion; no hay evidencia publica de calidad en produccion.
- Contexto de entrenamiento limitado a 768 tokens: el adaptador puede degradar el comportamiento esperado (estilo tutor o JSON limpio) en prompts mas largos que esa ventana.
- Riesgo de alucinacion: como todo modelo de 1,5B, puede generar explicaciones tecnicas incorrectas o JSON con argumentos inventados; el formato limpio no garantiza correccion semantica.
- El comportamiento de "tutor conciso" y "router JSON" esta inducido por preferencias y puede no mantenerse fuera de la distribucion del dataset de DPO (por ejemplo, con instrucciones en otros idiomas o peticiones mixtas).
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- Al ser un adaptador PEFT, no se puede desplegar de forma autonoma: requiere el modelo base `unsloth/Qwen2.5-1.5B-Instruct` y fusion o carga conjunta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kaiser0004/qwen2.5-1.5b-day6-dpo-tutor-router
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct
- Modelo Qwen2.5-1.5B-Instruct original: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Unsloth (libreria de entrenamiento): https://github.com/unslothai/unsloth
- PEFT (libreria de adaptadores): https://github.com/huggingface/peft
