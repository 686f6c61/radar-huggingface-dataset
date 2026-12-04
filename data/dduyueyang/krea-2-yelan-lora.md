# dduyueyang/Krea-2-Yelan-LoRA

## Resumen

Krea 2 - Yelan LoRA es un adaptador LoRA de personaje para el modelo de difusion text-to-image Krea 2 Raw, desarrollado por el usuario dduyueyang. Su funcion es incorporar el aspecto del personaje Yelan, de Genshin Impact, a las generaciones del modelo base, de modo que el usuario pueda invocarlo mediante un prompt desencadenante y describir a continuacion indumentaria, pose, expresion e iluminacion. Se trata, por tanto, de un artefacto de personalizacion y no de un modelo fundacional autonomo: depende completamente de Krea 2 Raw o de fine-tunes derivados del mismo.

El adaptador se entrena con ai-toolkit sobre Krea 2 Raw en precision bf16 y con rango y alpha de 32 (r32/a32), y se distribuye en formato safetensors con un peso de repositorio de aproximadamente 0,5 GB. El autor recomienda el checkpoint del paso 1200 y ofrece como alternativa el del paso 800, ambos con el mismo rango. La model card indica que se ha probado sobre el fine-tune de estilo anime krea2_anime_uwu_v2, lo que situa su nicho de uso en la generacion de ilustracion anime dentro de ComfyUI.

Su relevancia es acotada pero practica: demuestra el flujo habitual de la comunidad para especializar modelos de difusion abiertos en personajes concretos, con instrucciones claras de peso (0,8 a 1,0), orden de prompt y gestion de interferencias con otros LoRA de estilo. La licencia no es abierta en sentido estricto: se rige por la Krea 2 Community License Agreement, que condiciona el uso comercial y la redistribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion text-to-image; no se especifica la arquitectura interna del modelo base |
| Parametros totales | no disponible (adaptador LoRA con r32/a32; no se indica el numero de parametros del adaptador) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo text-to-image; no se especifica la longitud maxima de prompt) |
| Tipos de cuantizacion | no disponible para el adaptador; el entrenamiento se realizo en bf16 |
| Idiomas soportados | no disponible; los prompts de la model card estan en ingles |
| Licencia | Krea 2 Community License Agreement (license: other) |
| Formato de pesos | safetensors |
| Modelo base | krea/Krea-2-Raw |
| Rank / alpha | r32 / a32 |
| Herramienta de entrenamiento | ai-toolkit |
| Checkpoints incluidos | paso 1200 (recomendado) y paso 800 (alternativo) |
| Peso del repositorio | 0,5 GB |
| Pipeline | text-to-image |

## Arquitectura y entrenamiento

El artefacto es un LoRA de bajo rango (r32/a32) entrenado con ai-toolkit sobre krea/Krea-2-Raw en bf16. La model card no detalla la composicion del dataset de entrenamiento, el numero de imagenes, el numero de pasos totales ni si se aplicaron tecnicas de regularizacion o captions automaticos; solo se especifican el rango, la herramienta y los checkpoints publicados. Tampoco se describe la arquitectura interna del modelo base, por lo que no es posible detallar si emplea atencion lineal, decodificacion especulativa u otras innovaciones.

La innovacion tecnica relevante es la propia naturaleza del adaptador: al ser un LoRA de rango 32, modifica un subconjunto acotado de pesos del modelo base y permite combinarse con otros adaptadores, aunque el autor advierte que los LoRA de estilo fuertes deben mantenerse en valores bajos (0,2 o menos) si el rostro del personaje se degrada. El entrenamiento se realizo sobre la version Raw del modelo, pensada como base para fine-tuning, y se valido sobre un fine-tune de anime.

## Capacidades

- Generacion de imagenes text-to-image del personaje Yelan (Genshin Impact) mediante el prompt desencadenante "Yelan from Genshin Impact".
- Control de indumentaria, pose, expresion e iluminacion mediante descripcion textual posterior al trigger.
- Integracion en flujos de ComfyUI, segun las etiquetas del repositorio.
- Compatibilidad con el modelo base Krea 2 Raw y con fine-tunes de anime derivados (probado en krea2_anime_uwu_v2).
- Ajuste de intensidad del efecto mediante el peso del LoRA (rango recomendado de 0,8 a 1,0).
- Coexistencia con otros LoRA de estilo, con la precaucion de mantener su peso bajo para evitar deriva facial.
- No dispone de tool calling, razonamiento multi-paso, modo thinking, vision de entrada ni audio: es un adaptador de generacion de imagen.

## Casos de uso

- Ilustracion de fan art: generar imagenes de Yelan con poses y vestuario personalizados usando el trigger seguido de una descripcion detallada, aprovechando el checkpoint del paso 1200 como opcion recomendada.
- Creacion de assets para proyectos de anime: producir variaciones de expresion y encuadre del personaje para prototipos de videojuego, novela visual o comic, trabajando en ComfyUI con el LoRA a peso 0,9.
- Pruebas de concepto de personaje en produccion audiovisual: explorar combinaciones de iluminacion y composicion antes de encargar arte final, dado el bajo coste de iteracion del adaptador.
- Integracion en pipelines de generacion por lotes: cargar el safetensors en ComfyUI y encadenar prompts con el trigger fijo para producir series coherentes de imagenes del personaje.
- Comparacion de fine-tunes de anime: evaluar el comportamiento del LoRA sobre Krea 2 Raw frente a krea2_anime_uwu_v2 para decidir la base mas adecuada al estilo del proyecto.
- Mezcla controlada con LoRA de estilo: aplicar el adaptador de personaje a peso alto y un LoRA estetico a peso de 0,2 o inferior para conservar la identidad facial, un escenario tipico en flujos de la comunidad.
- Documentacion y catalogacion: usar el indice de la coleccion Krea-2-Character-LoRAs para localizar adaptadores de personaje compatibles con la misma base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas objetivas (FID, CLIP score, similitud facial) ni comparaciones cuantitativas con otros adaptadores de personaje.

## Requisitos de hardware

- El adaptador en si ocupa aproximadamente 0,5 GB en safetensors; el requisito real de VRAM lo determina el modelo base Krea 2 Raw, cuyas especificaciones no se detallan en la informacion disponible.
- No se dispone de datos sobre VRAM minima o recomendada para inferencia del modelo base ni para el adaptador.
- No se dispone de datos sobre GPU recomendadas (A100, H100, RTX 4090 u otras) para este flujo.
- No se dispone de datos sobre si el conjunto cabe en GPU de consumo; el peso del adaptador es reducido, pero el modelo base condiciona el requisito.
- Opciones de despliegue: ComfyUI, segun las etiquetas del repositorio. No se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI, que ademas no aplican a un modelo de difusion de imagen.
- No se dispone de datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Krea 2 - Yelan LoRA (dduyueyang) | LoRA de personaje sobre Krea 2 Raw, r32/a32 | no disponible | no aplica | Krea 2 Community License | Hugging Face |
| Krea-2-Character-LoRAs (coleccion del mismo autor) | Coleccion de LoRA de personaje sobre Krea 2 Raw | no disponible | no aplica | Krea 2 Community License | Hugging Face |
| krea2_anime_uwu_v2 | Fine-tune de anime de Krea 2 | no disponible | no aplica | no disponible en la informacion | Mencionado como base de prueba |
| Krea 2 Raw | Modelo base text-to-image | no disponible | no aplica | Krea 2 Community License | Hugging Face (krea/Krea-2-Raw) |

No se dispone de datos de rendimiento comparado entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia total del modelo base: el adaptador no funciona de forma autonoma y requiere Krea 2 Raw o un fine-tune compatible.
- Deriva facial: el autor advierte que el rostro puede degradarse al combinar el LoRA con LoRA de estilo de peso alto; recomienda mantener estos ultimos en 0,2 o menos.
- Sensibilidad al peso: fuera del rango recomendado de 0,8 a 1,0 el efecto del personaje puede ser debil o excesivo; no se documenta el comportamiento fuera de ese intervalo.
- Sin datos de sesgos: la model card no documenta sesgos conocidos ni evaluaciones de equidad.
- Riesgo de alucinacion visual: como todo modelo generativo de imagen, puede producir detalles inconsistentes del personaje, especialmente en manos, accesorios o elementos del vestuario.
- Idioma: no se declaran idiomas soportados; los ejemplos de prompt estan en ingles, por lo que el rendimiento con prompts en castellano no esta verificado.
- Restricciones de licencia: se rige por la Krea 2 Community License Agreement, que puede limitar el uso comercial y la redistribucion; es imprescindible revisar LICENSE, NOTICE.txt y https://krea.ai/krea-2-licensing antes de un uso en produccion.
- Falta de afiliacion: el autor declara que es un derivado comunitario independiente, no afiliado ni respaldado por Krea.
- Madurez: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.
- Ausencia de datos de entrenamiento: no se documentan composicion del dataset, numero de imagenes ni metodos de captioning, lo que dificulta reproducir o auditar el adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dduyueyang/Krea-2-Yelan-LoRA
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Coleccion de LoRA de personaje del autor: https://huggingface.co/dduyueyang/Krea-2-Character-LoRAs
- Licencia Krea 2: https://krea.ai/krea-2-licensing
