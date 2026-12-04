# dduyueyang/Krea-2-Kaltsit-Esperanta-LoRA

## Resumen

Krea 2 - Kal'tsit Esperanta LoRA es un adaptador de bajo rango (LoRA) para generacion de imagenes a partir de texto, disenado para reproducir el personaje Kal'tsit Esperanta (凯尔希·思衡托) del videojuego Arknights. Lo publica el usuario dduyueyang bajo el identificador `dduyueyang/Krea-2-Kaltsit-Esperanta-LoRA` y se entrena sobre el modelo base `krea/Krea-2-Raw`, un modelo de difusion text-to-image de la empresa Krea.

El adaptador tiene un rango y alpha de 32 (`r32/a32`), se entreno con la herramienta `ai-toolkit` en precision `bf16` y se distribuye en formato `safetensors` con un tamano de repositorio de aproximadamente 0,5 GB. Incluye dos checkpoints: el recomendado en el paso 1600 y una alternativa en el paso 1400.

Su relevancia es acotada: no es un modelo generalista sino un LoRA de personaje para la comunidad de ComfyUI y aficionados a Arknights que quieran generar ilustraciones consistentes de este personaje sobre Krea 2. El modelo no registra descargas ni likes en el momento de la consulta, lo que indica un uso muy incipiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion text-to-image |
| Parametros totales | no disponible (adaptador LoRA, rango 32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en `bf16`/`safetensors`) |
| Idiomas soportados | no disponible (prompts en lenguaje natural, sin lista declarada) |
| Licencia | Krea 2 Community License Agreement (`krea-2-community-license`) |
| Formato de pesos | `safetensors` |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 32 entrenado sobre `krea/Krea-2-Raw` en precision `bf16` mediante `ai-toolkit`. No se especifican en la model card el numero de imagenes de entrenamiento, la composicion del dataset, el numero de pasos totales ni si se aplicaron tecnicas de regularizacion o captions automaticos. El checkpoint recomendado corresponde al paso 1600 y existe una alternativa en el paso 1400.

El modelo base Krea 2 Raw es un modelo de difusion text-to-image; la model card del LoRA no detalla su arquitectura interna (tipo de backbone, atencion, VAE o text encoder), por lo que esos datos deben consultarse en la ficha del modelo base. El LoRA esta pensado para cargarse junto al modelo base en ComfyUI y modula los pesos para sesgar la generacion hacia el personaje objetivo.

## Capacidades

- Generacion text-to-image del personaje Kal'tsit Esperanta de Arknights sobre Krea 2.
- Control de atuendo, pose, expresion e iluminacion mediante prompt de texto.
- Compatible con fine-tunes de anime de Krea 2 (probado en `krea2_anime_uwu_v2`).
- Palabra de activacion: `Kal'tsit Esperanta from Arknights`.
- Ajuste de intensidad del LoRA mediante peso entre 0,8 y 1,0 (recomendado empezar en 0,9 o 1,0).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales de entrada; es exclusivamente generacion de imagen.
- No se declaran capacidades multilingues mas alla del prompting en lenguaje natural.

## Casos de uso

- Ilustracion de fan art de Arknights: generar imagenes del personaje con prompts que describan vestuario y escena, usando el checkpoint del paso 1600 como referencia de calidad.
- Creacion de assets para mods o proyectos comunitarios: producir retratos y poses consistentes del personaje para fichas, banners o material promocional no comercial.
- Prototipado de personajes en pipelines de ComfyUI: integrar el LoRA en flujos de trabajo existentes de Krea 2 para iterar rapidamente sobre variaciones de diseno.
- Generacion de variaciones controladas: ajustar el peso del LoRA entre 0,8 y 1,0 para equilibrar fidelidad al personaje frente a la estetica del modelo base o de otros LoRAs de estilo.
- Experimentacion con fine-tunes de anime: combinarlo con `krea2_anime_uwu_v2` para obtener un estilo anime coherente con el personaje.
- Investigacion sobre LoRAs de personaje: usar el par de checkpoints (paso 1400 y 1600) como referencia para estudiar el efecto del numero de pasos en la fidelidad del personaje.
- Ilustracion editorial o de blog sobre videojuegos: generar imagenes de acompanamiento respetando los terminos de la licencia comunitaria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa aproximadamente 0,5 GB en `safetensors`; el requisito real de VRAM lo determina el modelo base Krea 2 Raw, cuyas especificaciones no se detallan en la informacion proporcionada.
- GPU recomendadas: no disponible para el modelo base; el LoRA en si puede cargarse en cualquier GPU que ejecute Krea 2 Raw.
- Compatibilidad con GPU de consumo: depende del modelo base; no se confirma en la informacion disponible.
- Despliegue: orientado a ComfyUI segun las etiquetas y la model card; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a difusion text-to-image en este contexto).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Krea 2 - Kal'tsit Esperanta LoRA (este) | LoRA de personaje sobre Krea 2 Raw | r32/a32, ~0,5 GB | no aplica | Krea 2 Community License | Hugging Face, 0 descargas |
| Krea 2 Character LoRAs (coleccion del mismo autor) | Coleccion de LoRAs de personaje | variable | no aplica | Krea 2 Community License | Hugging Face |
| Krea 2 Raw (modelo base) | Difusion text-to-image | no disponible | no aplica | Krea 2 Community License | Hugging Face |
| Otros LoRAs de personaje de Arknights | LoRAs sobre distintos bases | variable | no aplica | variable | Hugging Face / Civitai |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Es un LoRA de personaje, no un modelo generalista: fuera de su dominio de uso su rendimiento sera el del modelo base.
- Riesgo de deriva facial si se combina con LoRAs de estilo fuertes; la model card recomienda mantener estos por debajo de 0,2.
- No se documentan sesgos, pero al derivar de un modelo base de difusion puede heredar los sesgos de este, no evaluados en la informacion disponible.
- Riesgo de alucinacion visual: el modelo puede generar detalles incorrectos del personaje o del atuendo, especialmente con pesos bajos o prompts ambiguos.
- La licencia Krea 2 Community License impone restricciones que deben revisarse antes de cualquier uso comercial; el autor declara no estar afiliado ni respaldado por Krea.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia de validacion por parte de la comunidad.
- No se declaran idiomas soportados ni se detalla el dataset de entrenamiento, lo que limita la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/dduyueyang/Krea-2-Kaltsit-Esperanta-LoRA
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Coleccion de LoRAs de personaje del autor: https://huggingface.co/dduyueyang/Krea-2-Character-LoRAs
- Licencia Krea 2: https://krea.ai/krea-2-licensing
