# dduyueyang/Krea-2-Vodyanitsa-LoRA

## Resumen

Krea 2 - Vodyanitsa es un LoRA de personaje para el modelo de generacion de imagenes Krea-2-Raw, desarrollado por el usuario dduyueyang. Su funcion es introducir en el modelo base el conocimiento visual de Vodyanitsa (沃雅妮莎), un personaje del videojuego Genshin Impact, de modo que el modelo pueda generar imagenes coherentes de dicho personaje a partir de texto descriptivo. Se trata de un adaptador de bajo rango, no de un modelo autonomo: requiere cargar Krea-2-Raw (o un fine-tune derivado del mismo) para funcionar.

El adaptador se entreno con ai-toolkit sobre Krea-2-Raw en precision bf16, con configuracion de rango 32 y alpha 16 (r32/a16). El repositorio ocupa 0,5 GB e incluye dos checkpoints intermedios, de los cuales el autor recomienda el paso 1200. La publicacion es muy reciente (30 de noviembre de 2026) y no registra descargas ni valoraciones en el momento de redactar esta ficha.

Su relevancia es acotada: interesa a quienes ya trabajan con el ecosistema Krea 2 y necesitan consistencia de personaje en flujos de generacion de imagenes, especialmente en ComfyUI y en pipelines de ilustracion estilo anime. No aporta capacidades nuevas al modelo base, sino que especializa su distribucion de salida hacia un sujeto concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre Krea-2-Raw; rango 32, alpha 16 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; el adaptador se distribuye en safetensors y el autor indica que el entrenamiento se hizo en bf16 |
| Idiomas soportados | no disponible (modelo text-to-image; los prompts se infieren en ingles por los ejemplos de la model card) |
| Licencia | Krea 2 Community License Agreement |
| Formato de pesos | safetensors (dos checkpoints: paso 1200 y paso 800) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 con alpha 16, entrenado con ai-toolkit sobre el modelo base krea/Krea-2-Raw en bf16. La model card no detalla la arquitectura interna del modelo base (tipo de difusion, variante de transformer o VAE), el numero de pasos totales de entrenamiento ni la composicion del dataset de imagenes de Vodyanitsa empleado. Tampoco se documenta el uso de tecnicas adicionales como regularizacion por captions, dropout de texto o aumentacion.

El autor publica dos checkpoints intermedios del mismo entrenamiento (pasos 800 y 1200) y recomienda el de 1200 como opcion principal, con el de 800 como alternativa. La unica indicacion tecnica adicional es que el adaptador se ha probado sobre Krea 2 Raw y sobre el fine-tune de anime krea2_anime_uwu_v2, y que conviene mantener los LoRA de estilo con peso bajo (0,2 o menos) si se produce deriva facial.

## Capacidades

- Generacion de imagenes de Vodyanitsa (Genshin Impact) a partir de prompts de texto, mediante la palabra de activacion "Vodyanitsa from Genshin Impact".
- Control de atuendo, pose, expresion e iluminacion mediante descripcion textual, segun las recomendaciones de prompting del autor.
- Composicion con LoRA de estilo: funciona junto a adaptadores esteticos siempre que se mantengan en pesos bajos.
- Integracion en ComfyUI, segun las etiquetas del repositorio.
- No dispone de tool calling, capacidades de agente, vision ni audio: es exclusivamente un adaptador text-to-image.
- No se documentan capacidades multilingues especificas.

## Casos de uso

- Ilustracion de personaje consistente: usar el trigger al inicio del prompt y describir a continuacion el vestuario y la pose para obtener variaciones coherentes de Vodyanitsa en una serie de imagenes.
- Fan art y contenido para comunidades de Genshin Impact: el adaptador permite generar escenas del personaje sin reentrenar el modelo base, con un peso recomendado de 0,9 a 1,0.
- Prototipado de guiones visuales: generar bocetos de escenas con el personaje para validar encuadres e iluminacion antes de producir arte final.
- Composicion con estilos en ComfyUI: encadenar el LoRA de personaje con LoRA de estilo a peso bajo (0,2 o inferior) para mantener la identidad facial mientras se aplica una estetica concreta.
- Pruebas de prompting y evaluacion de checkpoints: comparar los pasos 800 y 1200 para medir la fidelidad al personaje frente a la flexibilidad de pose.
- Base para nuevos derivados: al estar entrenado sobre Krea-2-Raw, sirve como referencia para quienes quieran construir adaptadores similares de otros personajes con la misma configuracion r32/a16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente incluye imagenes de muestra y no aporta metricas cuantitativas de fidelidad, CLIP score ni comparaciones con otros LoRA de personaje.

## Requisitos de hardware

- El adaptador pesa 0,5 GB, por lo que el requisito real lo determina el modelo base Krea-2-Raw, no el LoRA.
- VRAM estimada para inferencia: no disponible; depende de la precision y del backend empleado con Krea-2-Raw.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el autor solo menciona ComfyUI como entorno de uso.
- Opciones de despliegue: ComfyUI (mencionado explicitamente); otros backends no documentados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros LoRA de personaje comparables ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Dependencia total del modelo base: el adaptador no funciona de forma autonoma y requiere Krea-2-Raw o un fine-tune compatible.
- Deriva facial: el propio autor advierte que la identidad del personaje puede degradarse si se combinan LoRA de estilo con pesos altos; recomienda mantenerlos en 0,2 o menos.
- Sensibilidad al peso: el rango recomendado es estrecho (0,8 a 1,0) y no se documenta el comportamiento fuera de ese intervalo.
- Licencia restrictiva: se distribuye bajo la Krea 2 Community License Agreement, con terminos propios que deben revisarse antes de cualquier uso comercial; no es una licencia de codigo abierto permisiva.
- Falta de afiliacion: es un derivado comunitario independiente, no afiliado ni respaldado por Krea.
- Ausencia de validacion externa: cero descargas y cero valoraciones, sin benchmarks ni evaluaciones de terceros.
- Cobertura limitada: especializado en un unico personaje; no aporta mejoras generales de calidad ni de comprension de prompts.
- Idiomas: no se documenta el comportamiento con prompts en castellano; los ejemplos de la model card estan en ingles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dduyueyang/Krea-2-Vodyanitsa-LoRA
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Indice de la coleccion de LoRA de personajes: https://huggingface.co/dduyueyang/Krea-2-Character-LoRAs
- Licencia Krea 2: https://krea.ai/krea-2-licensing
