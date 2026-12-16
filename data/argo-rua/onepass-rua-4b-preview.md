# Argo-RUA/OnePass-RUA-4B-Preview

## Resumen

OnePass-RUA-4B-Preview es un modelo vision-language-action (VLA) para manipulacion de objetos sobre mesa, controlado mediante instrucciones de texto o voz. Lo desarrolla Argo-RUA sobre el backbone Qwen3.5-4B, al que se le ha fusionado un LoRA de OnePass y se le ha anadido una cabeza de accion independiente de 5,2 millones de parametros almacenada en `onepass_heads.pt`. El modelo completo ocupa 4.539.265.536 parametros en pesos bf16 y el repositorio en el Hub pesa 9,1 GB.

Su particularidad tecnica es que cada decision de accion se obtiene en un unico prefill sobre la instruccion y dos imagenes de camara (vista del agente y vista de muneca), sin decodificar ningun token. Segun el autor, una decision tarda aproximadamente 75 ms en una unica NVIDIA H20. Esto lo situa en un regimen de inferencia de baja latencia orientado a control roboto en bucle cerrado, no a generacion de texto autoregresiva.

Es relevante ahora porque propone una via practica para convertir un modelo de lenguaje-vision generalista en un politico de manipulacion mediante una cabeza ligera y una pasada de prefill, con licencia Apache-2.0 heredada del modelo base. No obstante, se trata de una version preview entrenada y evaluada solo en simulacion sobre la escena LIBERO-Goal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action sobre backbone Qwen3.5-4B (`Qwen3_5ForConditionalGeneration`) con cabeza de accion separada (mini-cabeza causal + puntero de mapa de calor 2D) |
| Parametros totales | 4.539.265.536 en el backbone; 5,2 M adicionales en la cabeza de accion |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | no disponible (la model card muestra una instruccion de ejemplo en chino) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16) para el backbone; `onepass_heads.pt` (PyTorch, cargable con `torch.load(..., weights_only=True)`) para la cabeza de accion |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B en su variante `Qwen3_5ForConditionalGeneration`, un backbone multimodal de tipo transformer que procesa texto e imagen. Sobre ese backbone se ha fusionado un LoRA denominado OnePass, de modo que los pesos publicados en safetensors ya incluyen la adaptacion y no requieren cargar un adaptador aparte. La parte de accion es una cabeza de 5,2 millones de parametros que combina una mini-cabeza causal y un puntero de mapa de calor 2D, lo que sugiere una prediccion de objetivos espaciales en la imagen junto con una salida de accion de bajo nivel.

El mecanismo de inferencia es el elemento mas distintivo: cada paso de control consume la instruccion y las dos imagenes de camara en un unico prefill y produce la accion directamente, sin generar tokens. Esto elimina el coste de decodificacion autoregresiva y reduce la latencia por decision a unos 75 ms en una H20 segun el autor. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO u otras fases de ajuste. El entrenamiento se realizo sobre la escena de simulacion LIBERO-Goal.

## Capacidades

- Control de manipulacion de objetos sobre mesa a partir de instrucciones en lenguaje natural, incluidas instrucciones habladas si se antepone un modelo ASR como Whisper-small.
- Entrada multimodal: instruccion textual y dos vistas de camara simultaneas (vista del agente y vista de muneca).
- Salida de accion en una sola pasada de prefill, sin decodificacion de tokens, con latencia aproximada de 75 ms por decision en NVIDIA H20.
- Cabeza de accion con mini-cabeza causal y puntero de mapa de calor 2D para localizacion espacial del objetivo.
- Integracion con el entorno de simulacion y demo del repositorio RUA-JEV mediante `onepass_demo.server`.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes conversacionales ni generacion de texto general en la informacion disponible.

## Casos de uso

- Manipulacion de mesa en simulacion LIBERO-Goal: es el escenario para el que fue entrenado y evaluado, y el unico documentado por el autor. Se usaria como politico de control que recibe la instruccion y las dos imagenes y devuelve la accion en cada paso.
- Investigacion en VLA con backbone de lenguaje-vision: sirve como referencia reproducible de como adaptar un modelo Qwen3.5-4B a control roboto mediante LoRA fusionado y una cabeza ligera de 5,2 M de parametros.
- Control por voz en entornos simulados: la demo oficial combina el modelo con `openai/whisper-small` para aceptar instrucciones habladas y ejecutarlas en el simulador, lo que permite prototipar interfaces de voz para robotica.
- Evaluacion de latencia en bucle cerrado: al no decodificar tokens y resolver cada decision en un prefill, es adecuado para medir el impacto de la latencia de inferencia en tareas de manipulacion con requisitos de tiempo real.
- Banco de pruebas para tecnicas de fusion de LoRA: el repositorio publica el backbone ya fusionado junto con checksums SHA256, lo que facilita validar pipelines de exportacion y verificacion de pesos.
- Base para experimentos de generalizacion de escena: al ser un preview limitado a LIBERO-Goal, puede emplearse como punto de partida para estudiar transferencia a otras escenas o a robot real, aunque el autor advierte de que no se ha probado en hardware fisico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta una cifra de latencia: aproximadamente 75 ms por decision en una unica NVIDIA H20. No hay datos de tasa de exito en LIBERO-Goal ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 4.539.265.536 parametros en bf16, los pesos del backbone ocupan aproximadamente 9,1 GB, a lo que hay que sumar la cabeza de accion (5,2 M de parametros) y las activaciones del prefill con dos imagenes.
- GPU recomendadas: el autor reporta 75 ms por decision en una NVIDIA H20. No se documentan mediciones en otras GPU.
- Cabeza de accion: `onepass_heads.pt` se carga con `torch.load(..., weights_only=True)`.
- Opciones de despliegue: la demo oficial usa `python -m onepass_demo.server` del repositorio RUA-JEV, con el modelo servido via `transformers>=5.12` (probado con 5.12.1). No se documentan soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 75 ms por decision en NVIDIA H20 segun el autor; no se reporta throughput agregado ni latencia en otras configuraciones.
- Modelo auxiliar: Whisper-small no esta incluido en el repositorio y se descarga de `openai/whisper-small` si se usa entrada de voz.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones publicadas en la informacion proporcionada, por lo que no es posible establecer una comparativa numerica con alternativas VLA de la misma categoria. Como referencia estructural, el modelo se apoya en Qwen3.5-4B como backbone, pero no se documentan metricas frente a otros VLA como OpenVLA, Octo o pi0 en el material disponible.

## Limitaciones y advertencias

- Es una version preview, segun el propio autor.
- Entrenado y probado unicamente en la escena de simulacion LIBERO-Goal; no hay evidencia de generalizacion a otras escenas, objetos o tareas.
- No ha sido evaluado a gran escala.
- No se ha probado en un robot real.
- No se documentan sesgos conocidos, pero al derivar de Qwen3.5-4B puede heredar los sesgos del modelo base.
- Riesgo de alucinacion en la interpretacion de instrucciones no cubiertas por el entrenamiento; al no haber evaluacion publica, no puede cuantificarse.
- Longitud de contexto e idiomas soportados no disponibles; la unica instruccion de ejemplo de la model card esta en chino.
- Licencia Apache-2.0 heredada de Qwen3.5-4B, con el fichero LICENSE del modelo base incluido en el repositorio; no se documentan restricciones adicionales para uso comercial.
- Requiere `transformers>=5.12`, lo que puede limitar la integracion en entornos con versiones anteriores.
- El repositorio no incluye Whisper-small; la funcionalidad de voz depende de una descarga externa del Hub.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Argo-RUA/OnePass-RUA-4B-Preview
- Repositorio de codigo y demo: https://github.com/Argo-RUA/RUA-JEV
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo ASR usado en la demo: https://huggingface.co/openai/whisper-small
