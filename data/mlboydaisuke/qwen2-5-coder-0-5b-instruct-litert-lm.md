# mlboydaisuke/Qwen2.5-Coder-0.5B-Instruct-LiteRT-LM

## Resumen

Qwen2.5-Coder-0.5B-Instruct-LiteRT-LM es una conversion del modelo Qwen2.5-Coder-0.5B-Instruct de Alibaba Qwen al formato LiteRT-LM (`.litertlm`), realizada por el usuario mlboydaisuke mediante la herramienta hf-to-litertlm. El modelo base es un transformer decoder-only de 0,5 mil millones de parametros especializado en generacion de codigo, y esta version concreta aplica una receta de cuantizacion int4 para su despliegue en dispositivos moviles mediante el runtime LiteRT-LM de Google.

Su relevancia radica en que demuestra la viabilidad de ejecutar un modelo de codigo de 0,5B en un telefono Android de forma local, sin conexion y con aceleracion por CPU. En las pruebas del autor en un Galaxy S26 (CPU) se alcanzan 290,93 tok/s en prefill y 63,04 tok/s en decode. El archivo ocupa 558.475.440 bytes (aproximadamente 0,56 GB) y se distribuye bajo licencia Apache-2.0.

Es una ficha de nicho: no es un modelo nuevo ni un entrenamiento adicional, sino un artefacto de cuantizacion y empaquetado para un runtime especifico, orientado a desarrolladores que quieran inferencia on-device en Android o Linux.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-Coder-0.5B-Instruct) |
| Parametros totales | 0,5B (modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (valor de `max_num_tokens` usado en los ejemplos del autor); el contexto nativo del modelo base no se detalla en la informacion disponible |
| Tipos de cuantizacion | int4 (receta `int4` de hf-to-litertlm) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); el modelo base esta en safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base Qwen2.5-Coder-0.5B-Instruct: un transformer decoder-only con atencion causal, entrenado por Alibaba Qwen para tareas de generacion de codigo y con ajuste de instrucciones posterior. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion de este artefacto no esta en la arquitectura sino en el pipeline de despliegue: se convierte el modelo original a un unico archivo `.litertlm` cuantizado a int4 mediante hf-to-litertlm, pensado para el runtime LiteRT-LM (v0.19.0 en Android, v0.21.0 en Python/Linux). El autor documenta un fenomeno de repeticion en respuestas largas cuando se usa decodificacion greedy (top-k 1): con un prompt de explicacion larga repetido cuatro veces, la respuesta se repite hasta alcanzar el limite de tokens (~3.910 tokens), mientras que el modelo original en PyTorch se detenia a los 1.074 tokens. Con muestreo (temperatura 0,7, top-p 0,8, top-k 20) las respuestas se mantienen por debajo de 1.100 tokens.

## Capacidades

- Generacion de texto y codigo en el modelo base Qwen2.5-Coder-0.5B-Instruct.
- Resolucion de tareas de programacion sencillas (el autor prueba seis tareas de programacion en Linux CPU).
- Aritmetica basica y preguntas cortas con respuesta conocida (7/8 correctas en Linux CPU, 8/8 en Galaxy S26 CPU).
- Inferencia on-device en Android (CPU y, parcialmente, GPU) y en Linux mediante el paquete Python `litert-lm-api`.
- Soporte de conversaciones multi-turno mediante `create_conversation` en la API Python de LiteRT-LM.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Asistente de codigo offline en movil: integrado en una app Android mediante LiteRT-LM, el modelo puede responder preguntas de programacion y generar fragmentos de codigo sin conexion, aprovechando los 63 tok/s de decode en CPU de un Galaxy S26.
- Autocompletado y snippets en editores moviles: con 0,5B de parametros y cuantizacion int4, el modelo cabe en memoria de un telefono y puede sugerir lineas o funciones cortas en tiempo real.
- Prototipado de pipelines on-device en Linux: usando `litert-lm-api==0.21.0` en Python, se puede validar el comportamiento del modelo antes de portarlo a Android, con control de muestreo (`SamplerConfig` con top-k, top-p y temperatura).
- Educacion y aprendizaje de programacion: el modelo puede explicar conceptos basicos y resolver ejercicios cortos en un dispositivo sin coste de API ni dependencia de red.
- Evaluacion de runtimes de inferencia: sirve como banco de pruebas para comparar LiteRT-LM frente a otros runtimes (llama.cpp, MLC) en terminos de velocidad y calidad con cuantizacion int4.
- Generacion de codigo en entornos con restricciones de privacidad: al ejecutarse localmente, evita enviar prompts con datos sensibles a servicios en la nube.
- Chat de soporte tecnico basico: con conversaciones multi-turno gestionadas por la API de LiteRT-LM, puede atender consultas cortas sobre sintaxis o errores comunes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor reporta unicamente comprobaciones propias:

| Prueba | Resultado |
|---|---|
| 8 preguntas cortas con respuesta conocida, Linux CPU, tras la conversion | 7/8 correctas (umbral 6) |
| Las mismas 8 preguntas, Galaxy S26 CPU | 8/8 correctas (umbral 6) |
| Velocidad en Galaxy S26 CPU | prefill 290,93 tok/s (186 tokens); decode 63,04 tok/s (3.910 tokens) |
| Respuestas largas con top-k 1 | repeticion hasta ~3.910 tokens en el prompt de explicacion larga |
| Respuestas con temperatura 0,7, top-p 0,8, top-k 20 | todas por debajo de 1.100 tokens |

## Requisitos de hardware

- VRAM/memoria: el archivo `.litertlm` ocupa 558.475.440 bytes (~0,56 GB); la memoria de trabajo en inferencia sera algo superior, pero no se especifica en la informacion disponible.
- GPU recomendadas: no se documentan GPU de escritorio; el autor solo prueba CPU de Galaxy S26 y CPU de Linux. En GPU (`--backend=gpu`) el archivo carga y responde correctamente a una de las 8 preguntas, pero la velocidad aun se esta ajustando.
- Cabe en movil consumer: si, probado en Galaxy S26 (CPU). No hay datos de otros telefonos.
- Opciones de despliegue: LiteRT-LM v0.19.0 en Android (binario `litert_lm_main` arm64) y LiteRT-LM v0.21.0 en Linux via `pip install litert-lm-api==0.21.0`.
- Latencia y throughput: prefill 290,93 tok/s y decode 63,04 tok/s en Galaxy S26 CPU; no hay datos de latencia en Linux CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Runtime |
|---|---|---|---|---|---|
| Qwen2.5-Coder-0.5B-Instruct-LiteRT-LM (este) | 0,5B | 4096 (configurado) | int4 | Apache-2.0 | LiteRT-LM |
| Qwen/Qwen2.5-Coder-0.5B-Instruct (base) | 0,5B | no disponible en la informacion | safetensors (original) | Apache-2.0 | PyTorch, llama.cpp, vLLM |
| Otros modelos de codigo de ~0,5B (p. ej. variantes de Qwen2.5-Coder) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que la informacion proporcionada no incluye datos de otros modelos comparables.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; hereda los del modelo base Qwen2.5-Coder-0.5B-Instruct.
- Riesgo de alucinacion: el autor documenta repeticion patologica en respuestas largas con decodificacion greedy (top-k 1), llegando a ~3.910 tokens de texto repetido; se recomienda usar muestreo (temperatura 0,7, top-p 0,8, top-k 20) para evitarlo.
- Limitaciones de contexto: con `max_num_tokens=4096`, los mensajes que no caben fallan; el autor advierte que en versiones de LiteRT-LM 0.18.1 a 0.19.2 los mensajes siguientes en la misma conversacion tambien fallaban, aunque no se probo con este archivo.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar el texto completo en `LICENSE` del repositorio.
- Caveats para produccion: solo se ha probado en un telefono (Galaxy S26) y en Linux CPU; el soporte GPU esta en ajuste; la calidad del modelo base de 0,5B es limitada para tareas complejas de codigo; el repo tiene 17 descargas y 0 likes, lo que indica una validacion comunitaria muy escasa.
- El modelo no es un entrenamiento nuevo ni un fine-tuning: es una conversion cuantizada, por lo que su calidad depende integramente del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlboydaisuke/Qwen2.5-Coder-0.5B-Instruct-LiteRT-LM
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct
- Herramienta de conversion hf-to-litertlm: https://github.com/john-rocky/hf-to-litertlm
