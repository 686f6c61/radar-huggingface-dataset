# gabrione/afriqueqwen3.5-4b-50langs-instruct-tools

## Resumen

AfriqueQwen3.5 4B 50Langs Instruct + tool calling (v8) es un ajuste fino del checkpoint McGill-NLP/AfriqueQwen3.5-4B-50Langs-Instruct-v1, publicado por el usuario gabrione. El modelo base parte de la familia Qwen3.5 y ha sido adaptado mediante preentrenamiento continuado para 50 lenguas africanas; este ajuste concreto le añade la capacidad de invocar herramientas (tool calling) mediante un LoRA de rango 16 fusionado en los pesos. El resultado es un transformer denso de aproximadamente 4.205 millones de parámetros que lee esquemas de herramientas arbitrarios y emite llamadas con argumentos correctos en diez lenguas africanas y en inglés.

El problema que resuelve es concreto: los checkpoints publicados de AfriqueQwen ven los esquemas de herramientas a través de la plantilla de chat de Qwen3.5, pero nunca llegan a invocarlas. Este LoRA enseña al modelo a llamarlas y, según el autor, generaliza a herramientas que no vio durante el entrenamiento (meteorología, cambio de divisas, recordatorios, reserva de mesas) y a flujos multi-paso en dominios no vistos.

Es relevante ahora porque cubre un hueco práctico en el despliegue de agentes de voz y asistentes telefónicos en lenguas africanas de bajos recursos: forma parte del perfil hybrid-african de mynah-s2s, una pila de voz a voz que combina ASR (Omni CTC v2), este modelo como LLM y TTS (AfricaTTS o Pocket TTS con fonemas). El modelo se distribuye como pesos completos en bf16 (unos 8 GB) bajo licencia CC BY 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5), LoRA rango 16 fusionado en todas las proyecciones de atencion y MLP (q/k/v/o/gate/up/down_proj) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | sw, sn, lg, zu, xh, ha, ig, yo, rw, am, en (diez lenguas africanas e ingles); el modelo base cubre 50 lenguas africanas |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors (modelo completo fusionado, bf16, aproximadamente 8 GB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso de la familia Qwen3.5 con 4.205 millones de parámetros. Sobre el checkpoint Instruct v1 se aplicó un LoRA de rango 16 en todas las proyecciones de atención y MLP, entrenado en bf16 durante 700 pasos con learning rate 1e-4 y plantilla de chat de Qwen3.5 con el modo de razonamiento desactivado. El adaptador se fusionó posteriormente en los pesos, de modo que el repositorio contiene el modelo completo y no requiere `peft` para su uso. El script de entrenamiento (`scripts/train_africa_tools_lora.py`) se incluye en el repositorio.

Los datos de entrenamiento (`--data v8`) combinan dos fuentes: 84 casos sintéticos de diálogos de una pequeña tienda de muebles en suajili, shona y luganda (cinco herramientas: `search_catalog`, `find_customer`, `prepare_return`, `commit_return`, `escalate_to_human`), y 116 flujos de reserva multi-paso en cinco dominios (con el restaurante reservado como conjunto de evaluación), traducidos a inglés y a las diez lenguas con AfriqueQwen3.5 9B Instruct y filtrados por coincidencia de retrotraducción. En total, 200 ejemplos de entrenamiento y 72 reservados. Los datos fueron escritos por los mantenedores y no revisados por hablantes nativos.

Como innovación destacable, el autor documenta un experimento negativo con "chat vectors" (aritmética de pesos entre Qwen3.5-4B y Qwen3.5-4B-Base): el delta de post-entrenamiento de Qwen está repartido por todos los módulos (5-7 % de cada tensor) y el preentrenamiento continuado africano movió los pesos unas cuatro veces más en una dirección casi ortogonal, por lo que la aritmética de pesos recupera el tool calling en inglés (9 de 9) pero solo parcialmente en lenguas africanas (0,48 en herramientas no vistas). El LoRA resulta mucho más eficaz (1,0 en ambas métricas).

## Capacidades

- Generación de texto instructivo en diez lenguas africanas (suajili, shona, luganda, zulú, xhosa, hausa, igbo, yoruba, kinyarwanda, amárico) y en inglés.
- Tool calling y function calling: lee esquemas de herramientas arbitrarios pasados por el argumento `tools=` de la plantilla de chat y emite llamadas con argumentos explícitos (ciudad, importes, códigos de divisa, hora, número de personas).
- Generalización a herramientas no vistas durante el entrenamiento (meteorología, cambio de divisas, recordatorios, reserva de mesas).
- Flujos multi-paso de reserva: comprobar disponibilidad, pedir el nombre, confirmar, reservar y entregar el código.
- Decisión de no invocar herramienta cuando la petición no la requiere.
- Integración en pipelines de agentes de voz a voz (perfil hybrid-african de mynah-s2s).
- Modo de razonamiento desactivado por defecto en el entrenamiento y uso recomendado (etiquetas think desactivadas).

## Casos de uso

- Agente telefónico de atención al cliente en lenguas africanas: el modelo gestiona diálogos multi-turno con llamadas a herramientas de backend (consulta de catálogo, búsqueda de cliente, preparación y confirmación de devoluciones) en suajili, shona y luganda, integrado en la pila mynah-s2s con ASR y TTS.
- Reserva de mesas o citas por voz: ejecuta el flujo completo de comprobar disponibilidad, pedir el nombre, confirmar y emitir el código de reserva, generalizando a dominios no vistos en el entrenamiento.
- Asistente de comercio electrónico con function calling: conecta el modelo a APIs de catálogo y pedidos pasando los esquemas por la plantilla de chat, sin reentrenamiento por cada nueva herramienta.
- Automatización de recordatorios y cambio de divisas: el modelo selecciona la herramienta correcta y extrae los argumentos explícitos (hora, importe, códigos de divisa) en las diez lenguas medidas.
- Escalado a humano en soporte: usa la herramienta `escalate_to_human` cuando la petición queda fuera de alcance, manteniendo la conversación en el idioma del usuario.
- Investigación en IA multilingüe de bajos recursos: sirve como punto de partida para estudiar transferencia de tool calling a lenguas africanas, con el script de entrenamiento y los datos sintéticos publicados en el repositorio.
- Despliegue en entornos con recursos limitados: al ser un modelo de 4B en bf16 (unos 8 GB), puede servirse en una sola GPU de consumo o cuantizarse para inferencia local.

## Benchmarks y rendimiento

Herramientas no vistas (12 peticiones en inglés traducidas a diez lenguas africanas, 129 casos, prompt de sistema neutro):

| Modelo | Eleccion de herramienta | Argumentos exactos | Sin herramienta cuando no hace falta |
|---|---|---|---|
| base Instruct v1 (sin LoRA) | 0 | 0 | 1,0 |
| Qwen3.5 4B | 0,92 | 0,91 | 1,0 |
| v5 | 1,0 | 1,0 | 0,97 |
| este modelo (v8) | 1,0 | 1,0 | 0,97 |

Herramientas de la tienda, conjunto reservado (72 casos, con el prompt de sistema de la tienda):

| Modelo | Eleccion de herramienta | Argumentos exactos | Turnos sin herramienta | F1 final | Final en el idioma de la sesion |
|---|---|---|---|---|---|
| base Instruct v1 (sin LoRA) | 0 | 0 | 1,0 | no disponible | no disponible |
| v5 | 1,0 | 0,67 | 0,98 | 0,89 | 0,98 |
| este modelo (v8) | 1,0 | 0,78 | 1,0 | 0,89 | 0,98 |

Evaluación de extremo a extremo en mynah-s2s (llamada de tres líneas, voz sintetizada con AfricaTTS, ASR Omni CTC v2 3B): 37 de 40 llamadas superadas en cuatro ejecuciones de las diez lenguas, aunque esas ejecuciones usaron v5. El autor advierte que las muestras son pequeñas y deben leerse como comparaciones, no como puntuaciones de benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 8-9 GB en bf16 para los pesos completos; aproximadamente 2,5-3 GB con cuantización de 4 bits (estimación orientativa, no publicada por el autor).
- GPU recomendadas: A100, H100 o L40S para servicio en bf16 con concurrencia; RTX 4090, RTX 3090 o RTX 4080 para inferencia en bf16 de un solo usuario.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en bf16 y en tarjetas de 8 GB con cuantización de 4 bits.
- Opciones de despliegue: vLLM o TGI para servicio en bf16; llama.cpp u Ollama previa conversión a GGUF (no publicada en el repositorio); transformers con la plantilla de chat de Qwen3.5 y el argumento `tools=`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling en lenguas africanas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| este modelo (v8) | 4,2B | no disponible | 1,0 en eleccion de herramienta en diez lenguas | cc-by-4.0 | Hugging Face, pesos completos |
| Qwen3.5 4B | 4B | no disponible | 0,92 en eleccion, 0,91 en argumentos (herramientas no vistas) | no disponible | Hugging Face |
| AfriqueQwen3.5-4B-50Langs-Instruct-v1 | 4,2B | no disponible | 0 (no invoca herramientas) | no disponible | Hugging Face |
| v5 (version anterior del mismo autor) | 4,2B | no disponible | 1,0 en herramientas no vistas; 0,67 en argumentos de la tienda | cc-by-4.0 | Hugging Face (etiqueta v5) |

## Limitaciones y advertencias

- Los datos de entrenamiento son sintéticos y escritos por los mantenedores, sin revisión de hablantes nativos; pueden contener traducciones imperfectas o sesgos de dominio.
- Las evaluaciones usan muestras pequeñas (129 y 72 casos) y el propio autor pide leerlas como comparaciones, no como puntuaciones de benchmark.
- Riesgo de alucinación en argumentos no explícitos en la petición: la evaluación solo comprueba los argumentos que aparecen literalmente.
- La generalización se ha medido en diez lenguas africanas; el resto de las 50 lenguas del modelo base no está evaluado para tool calling.
- El adaptador LoRA por separado (decenas de MB) no está publicado todavía, solo el modelo fusionado.
- La licencia CC BY 4.0 permite uso comercial con atribución, pero conviene verificar las condiciones del modelo base McGill-NLP.
- El modo de razonamiento debe permanecer desactivado para el uso previsto; el modelo se entrenó con la plantilla de chat de Qwen3.5 sin etiquetas think.
- La evaluación de extremo a extremo se realizó con la versión v5, no con v8.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gabrione/afriqueqwen3.5-4b-50langs-instruct-tools
- Modelo base: https://huggingface.co/McGill-NLP/AfriqueQwen3.5-4B-50Langs-Instruct-v1
- Repositorio mynah-s2s: https://github.com/mynah-org/mynah-s2s
- TTS con fonemas: https://huggingface.co/gabrione/pocket-tts-phonemes-africa
