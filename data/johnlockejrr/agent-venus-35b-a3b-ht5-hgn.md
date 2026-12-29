# johnlockejrr/Agent-Venus-35B-A3B-ht5-HGN

## Resumen

Agent-Venus-35B-A3B-ht5-HGN es una cuantizacion de 5 bits en formato halogen (ht5 con empaquetado pk16) de Agent-Venus-35B-A3B, un modelo de lenguaje de tipo Mixture-of-Experts orientado a uso como agente. La publica el usuario johnlockejrr sobre el modelo base inclusionAI/Agent-Venus-35BA3B, derivado a su vez de Qwen/Qwen4-35B-A3B. El objetivo del repositorio es ofrecer una version reducida del modelo para inferencia local en hardware AMD Radeon con arquitectura gfx1151 (Strix Halo, Ryzen AI), usando ROCm.

El modelo resuelve el problema de ejecutar un MoE de 35.000 millones de parametros totales con capacidades de razonamiento, tool calling, function calling y computer use sobre equipos sin GPUs de centro de datos. Al empaquetar los pesos en 5 bits y un formato orientado a la familia AMD, el repo ocupa 45,6 GB y puede cargarse con la libreria halogen.

Es relevante ahora porque combina tres lineas activas en IA abierta: modelos agente con control de GUI, cuantizacion agresiva de MoE y soporte nativo para aceleradores AMD de consumo. El acceso esta restringido y exige aceptar las condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (Qwen4 MoE, familia halogen) |
| Parametros totales | 35B (derivado de Agent-Venus-35B-A3B) |
| Parametros activos | 3B (segun denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 5 bits (ht5, empaquetado pk16) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | halogen (ht5/pk16); safetensors no disponible |

## Arquitectura y entrenamiento

La arquitectura base es un transformer de tipo Mixture-of-Experts de la familia Qwen4, con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, segun los identificadores de nombre del modelo base. La cuantizacion aplicada es ht5 con empaquetado pk16 dentro de la libreria halogen, orientada a cargar el modelo en GPUs AMD Radeon con gfx1151 (Strix Halo) mediante ROCm.

No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO. Las etiquetas indican que el modelo base incluye fases de razonamiento, uso como agente, function calling y computer use sobre GUI, pero no se especifican los detalles tecnicos del proceso.

## Capacidades

- Generacion de texto y razonamiento en ingles y chino.
- Tool calling y function calling.
- Uso como agente con razonamiento en varios pasos (multi-step reasoning).
- Computer use y automatizacion de interfaces graficas (GUI).
- Capacidades multimodales declaradas en las etiquetas del repo.
- Modo de razonamiento opcional segun etiquetas del modelo base (no se detalla mecanismo).
- Orientado a despliegue local en AMD Ryzen AI / Radeon gfx1151 con ROCm.

## Casos de uso

- Automatizacion de tareas de escritorio: el modelo puede controlar aplicaciones mediante computer use y ejecutar flujos repetitivos de clicks y formularios, un escenario directamente soportado por el tag gui del repositorio.
- Agentes de investigacion con tool calling: enrutar consultas a APIs externas (busqueda, calculo, bases de datos) y encadenar varias llamadas hasta obtener una respuesta final.
- Asistentes de codigo locales: ejecucion de tareas de generacion y edicion de codigo sobre estaciones de trabajo AMD sin GPU dedicada de centro de datos.
- Agentes de automatizacion en entornos controlados: pipelines que requieren razonamiento multi-paso y memoria de la tarea dentro de un flujo defensivo o de pruebas.
- Chat bilingue ingles-chino en local: atencion a usuarios en ambos idiomas gracias a los idiomas declarados (en, zh).
- Evaluacion de seguridad y robustez de agentes: por las etiquetas safety y regi…, el modelo es adecuado para prototipos de simulacion de interacciones agente-usuario antes de llevarlos a produccion.
- Prototipado en Strix Halo: validacion de aplicaciones agente sobre un Ryzen AI Max con ROCm antes de mover cargas a un cluster mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 45,6 GB en su formato ht5; la inferencia con overhead de KV cache y buffers tipicamente necesita algo mas, en torno a 50-55 GB segun contexto.
- GPU objetivo: AMD Radeon con arquitectura gfx1151 (Strix Halo), con ROCm. Es la configuracion explicitamente declarada en las etiquetas.
- Otras GPUs: no se indica soporte official para NVIDIA ni Apple; el formato halogen esta orientado a la familia AMD.
- En consumer GPU: cabe en configuraciones Strix Halo con memoria unificada de 64 GB o superior. En GPUs consumer con 24 GB (RTX 4090, RX 7900 XTX) no entra por tamano sin cuantizacion adicional no documentada.
- Opciones de despliegue: libreria halogen sobre ROCm. No se cita compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato principal | Soporte AMD gfx1151 |
|---|---|---|---|---|---|
| Agent-Venus-35B-A3B-ht5-HGN | 35B totales / 3B activos | no disponible | apache-2.0 | halogen ht5/pk16 | Si (objetivo) |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | safetensors | no disponible |
| inclusionAI/Agent-Venus-35BA3B | 35B totales / 3B activos | no disponible | no disponible | safetensors | no disponible |

La ventaja diferencial del modelo es el empaquetado 5-bit para Strix Halo; los modelos base son la referencia directa para calidad y contexto, aunque los datos de contexto y benchmark no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 5 bits reduce precision numerica; el comportamiento en tareas sensibles como function calling complejo puede degradarse respecto al modelo en fp16/bf16.
- Solo ingles y chino; no hay soporte declarado para castellano ni otros idiomas.
- No se han publicado benchmarks especificos del checkpoint cuantizado, por lo que no hay evidencia empirica de su rendimiento frente al modelo base.
- Acceso restringido en Hugging Face: requiere aceptar condiciones y posible revision manual antes de descargar.
- Licencia apache-2.0 del repo, pero la licencia aplicable al modelo base (inclusionAI/Agent-Venus-35BA3B y Qwen/Qwen4-35B-A3B) debe verificarse antes de uso comercial.
- Las capacidades de computer use implican riesgos de automatizacion no supervisada; se recomienda sandbox para agentes que manejen GUI.
- Dependencia estricta del ecosistema halogen y ROCm: no hay rutas documentadas para CUDA ni Metal.
- Descargas y likes en cero en el momento de redactar esta ficha; no hay validacion de la comunidad sobre el checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/johnlockejrr/Agent-Venus-35B-A3B-ht5-HGN
- Modelo base Agent-Venus-35BA3B (inclusionAI): https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Modelo base Qwen4-35B-A3B (Qwen): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper asociado (arxiv:2612.39625): https://arxiv.org/abs/2612.39625
