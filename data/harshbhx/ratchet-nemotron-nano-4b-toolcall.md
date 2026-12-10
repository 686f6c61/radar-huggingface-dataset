# harshbhx/ratchet-nemotron-nano-4b-toolcall

## Resumen

Ratchet Nemotron Nano 4B Toolcall es un adaptador LoRA de rango 16 (40,5 MB) desarrollado por el usuario independiente harshbhx que se aplica sobre el modelo base NVIDIA Nemotron 3 Nano 4B en BF16. Su proposito es acotado y concreto: forzar al modelo a responder a una peticion de tool calling con un unico objeto JSON con la forma `{"name": ..., "arguments": {...}}`, o con `{"name": "none", "arguments": {}}` cuando ninguna herramienta del listado encaja. El adaptador se entrena por destilacion a partir de Nemotron 3 Ultra sobre 2.940 ejemplos sinteticos, cuyas peticiones redacta el modelo grande y cuyas etiquetas se construyen en codigo, conservandose solo los casos en los que una respuesta independiente de Ultra coincide.

El proyecto forma parte de Ratchet, una pasarela compatible con la API de OpenAI que permite que un modelo pequeno responda primero y escale a uno mayor cuando no esta seguro. Fue construido para el hackathon Nebius x NVIDIA Global AI Hackathon y comparte coleccion con un adaptador hermano orientado a text-to-SQL. La relevancia practica esta en el salto medido sobre el modelo base en una prueba dura de herramientas no vistas: 90,7 % frente a 62,7 % de acierto estricto, con cero respuestas correctas del base que el adaptador estropee.

Conviene subrayar que el repositorio contiene unicamente los pesos del adaptador, no el modelo base ni el tokenizador, que deben descargarse por separado de NVIDIA bajo su propia licencia. El modelo es exclusivamente en ingles, la licencia es la NVIDIA Nemotron Open Model License y el autor advierte explicitamente de que los resultados no constituyen una afirmacion general sobre la capacidad de tool calling del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only NVIDIA Nemotron 3 Nano 4B |
| Parametros totales | 4B en el modelo base; adaptador LoRA de rango 16 (40,5 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base en BF16) |
| Idiomas soportados | en (ingles) |
| Licencia | NVIDIA Nemotron Open Model License |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el base en BF16 |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 sobre el modelo NVIDIA Nemotron 3 Nano 4B, un transformer decoder-only de 4.000 millones de parametros. El entrenamiento sigue un esquema de destilacion: Nemotron 3 Ultra redacta las peticiones de los 2.940 ejemplos sinteticos y las etiquetas se generan en codigo, filtrandose por consenso con una respuesta independiente del propio Ultra. El conjunto de entrenamiento se publica como `harshbhx/ratchet-toolcall-train`, y las dos pruebas de evaluacion (`ratchet-toolcall-exam-hard` y `ratchet-toolcall-exam-bfcl`) no se usaron durante el entrenamiento.

La innovacion tecnica no esta en el adaptador en si, sino en el diseno del sistema Ratchet: una pasarela compatible con OpenAI en la que el modelo pequeno con el adaptador responde primero y escala al modelo grande cuando la confianza es baja. El adaptador se sirvio tambien desde un endpoint serverless de Nebius con una L40S spot, vLLM v0.18.0 y carga de LoRA en tiempo de ejecucion, con arranque en frio de aproximadamente 7,0 a 7,2 minutos hasta que el servidor responde y 7,6 a 7,9 minutos hasta la primera completion, y una latencia mediana de 1,2 s con 16 usuarios concurrentes (sin medicion de precision en esas pruebas).

## Capacidades

- Tool calling y function calling con salida estricta de un unico objeto JSON con las claves `name` y `arguments`.
- Senalizacion explicita de "ninguna herramienta aplicable" mediante `{"name": "none", "arguments": {}}`.
- Seleccion de herramienta y construccion de argumentos sobre herramientas no vistas en entrenamiento (evaluado en la prueba dura).
- Generacion de texto propia del modelo base Nemotron 3 Nano 4B.
- Integracion en pipelines compatibles con la API de OpenAI a traves de la pasarela Ratchet.
- Capacidades multilingues: no disponibles; el modelo declara solo ingles.
- Modo thinking, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Enrutado de llamadas a herramientas en agentes: el adaptador devuelve un unico JSON parseable con nombre y argumentos, lo que simplifica el parseo en orquestadores de agentes y reduce el postprocesado de texto libre.
- Pasarela con escalado a modelo mayor: integrado en Ratchet, el modelo pequeno atiende primero y solo escala a Nemotron 3 Ultra cuando la respuesta no es fiable, lo que abarata el coste por peticion en cargas de alto volumen.
- Atencion al cliente con funciones expuestas: el modelo puede elegir entre funciones como consultar pedido, abrir incidencia o cancelar suscripcion y rellenar los argumentos a partir del mensaje del usuario.
- Automatizacion de back office: invocacion de APIs internas (creacion de tickets, consulta de inventario, envio de correos) donde la salida debe ser un JSON estricto y no prosa.
- Clasificacion de intencion con herramienta asociada: el caso `"none"` permite descartar peticiones que no requieren ninguna funcion y derivarlas a otro flujo.
- Despliegue en hardware modesto: al ser un adaptador de 40,5 MB sobre un base de 4B, permite servir tool calling en una sola GPU consumer o en una L40S spot, como se valido en el endpoint de Nebius.
- Evaluacion y destilacion de modelos propios: el conjunto de datos y las dos pruebas publicadas sirven como referencia para medir adaptadores de tool calling en modelos abiertos.

## Benchmarks y rendimiento

Resultados declarados por el autor (puntuacion estricta, una sola configuracion de decodificacion, pruebas no vistas en entrenamiento, con rango de confianza Wilson del 95 %):

| Prueba | Nano 4B sin adaptador | Nano 4B + adaptador | Nemotron 3 Ultra (profesor) |
|---|---|---|---|
| Hard (150 filas) | 94/150 = 62,7 % (54,7-70,0) | 136/150 = 90,7 % (84,9-94,4) | 137/150 = 91,3 % (85,7-94,9) |
| BFCL (300 filas) | 232/300 = 77,3 % (72,3-81,7) | 241/300 = 80,3 % (75,5-84,4) | 265/300 = 88,3 % (84,2-91,5) |

En la prueba dura, el adaptador corrige 42 respuestas que el base fallaba y no rompe ninguna que el base acertara (test de signos exacto, p = 4,55e-13). En la prueba BFCL la mejora no es concluyente: corrige 15 y rompe 6, y los rangos de confianza se solapan. Estos datos no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; un base de 4B en BF16 requiere del orden de 8 GB de pesos, y el adaptador anade unos 40,5 MB.
- GPU recomendadas: L40S validada por el autor en un endpoint serverless de Nebius; el base de 4B es apto para GPU consumer de gama media-alta, aunque no se detallan modelos concretos.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del base, pero no se aporta confirmacion en la informacion disponible.
- Opciones de despliegue: vLLM v0.18.0 con carga de LoRA en tiempo de ejecucion (validado), PEFT para carga directa del adaptador; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencia mediana de 1,2 s con 16 usuarios concurrentes en la L40S spot; arranque en frio de 7,0 a 7,2 minutos hasta respuesta del servidor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ratchet Nemotron Nano 4B Toolcall (este) | 4B + LoRA r16 | no disponible | 90,7 % hard / 80,3 % BFCL | NVIDIA Nemotron Open Model License | Adaptador en HF |
| NVIDIA Nemotron 3 Nano 4B (base) | 4B | no disponible | 62,7 % hard / 77,3 % BFCL | NVIDIA Nemotron Open Model License | Modelo en HF |
| NVIDIA Nemotron 3 Ultra (profesor) | no disponible | no disponible | 91,3 % hard / 88,3 % BFCL | no disponible | no disponible |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio contiene solo el adaptador; el modelo base y el tokenizador deben obtenerse de NVIDIA bajo su propia licencia.
- Modelo exclusivamente en ingles; no se declara soporte multilingue.
- Los resultados provienen de dos pruebas acotadas (150 y 300 filas), una sola configuracion de decodificacion y no han sido verificados de forma independiente; el autor advierte que no son una afirmacion general sobre tool calling.
- En la prueba BFCL la mejora sobre el base no es estadisticamente concluyente (los rangos de confianza se solapan).
- Riesgo de alucinacion en la seleccion de herramienta o en los argumentos no cuantificado en la informacion disponible; el caso `"none"` mitiga parcialmente las peticiones sin herramienta aplicable.
- La licencia NVIDIA Nemotron Open Model License impone condiciones propias; debe revisarse antes de cualquier uso comercial.
- El rendimiento medido en el endpoint de Nebius corresponde solo a velocidad, sin evaluacion de precision en esas pruebas.
- No se detallan sesgos conocidos ni limitaciones de longitud de contexto.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/harshbhx/ratchet-nemotron-nano-4b-toolcall
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Repositorio del proyecto Ratchet: https://github.com/harshbhx/ratchet
- Evidencia del endpoint en Nebius: https://github.com/harshbhx/ratchet/tree/main/evidence/student-endpoint-nebius
- Coleccion Ratchet: https://huggingface.co/collections/harshbhx/ratchet
- Adaptador hermano text-to-SQL: https://huggingface.co/harshbhx/ratchet-nemotron-nano-4b-text2sql
- Dataset de entrenamiento: https://huggingface.co/datasets/harshbhx/ratchet-toolcall-train
- Examen hard: https://huggingface.co/datasets/harshbhx/ratchet-toolcall-exam-hard
- Examen BFCL: https://huggingface.co/datasets/harshbhx/ratchet-toolcall-exam-bfcl
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
