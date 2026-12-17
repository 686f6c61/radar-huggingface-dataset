# abbuibuibui/emilia-Lora

## Resumen

Emilia (Re:Zero) — Illustrious SDXL Character LoRA es un adaptador LoRA de personaje para la generacion de imagenes de Emilia, personaje de la serie *Re:Zero − Starting Life in Another World*, desarrollado por el usuario abbuibuibui. Se entrena sobre el modelo base waiIllustriousSDXL v17 (familia Illustrious/NoobAI, derivada de SDXL) y se distribuye a traves de Hugging Face con la libreria diffusers. El repositorio incluye los pesos completos de siete epocas (E1–E7), con E5 recomendado como opcion por defecto a fuerza 0.8.

El modelo resuelve un problema acotado pero muy demandado en la comunidad de generacion de imagenes anime: la consistencia de identidad de un personaje concreto en prompts de texto a imagen. No es un modelo fundacional, sino un LoRA de ~6.3 GB de repositorio que se aplica sobre un checkpoint SDXL/Illustrious; no debe confundirse con un modelo de lenguaje ni con un modelo multimodal de texto.

El repositorio contiene ademas dos linajes secundarios en subcarpetas: `autism_pony/` (LoRA para AutismMix Pony) y `moss/` (LoRA para MOSS-Image). Cada linaje requiere su propio modelo base y sus propios prompts, y no deben mezclarse. El proyecto es una obra derivada no oficial; los derechos sobre el personaje y la obra original pertenecen a sus titulares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (Low-Rank Adaptation) sobre SDXL / Illustrious (UNet + text encoder CLIP) |
| Parametros totales | no disponible (pesos LoRA; el repositorio ocupa 6.3 GB con 7 checkpoints y 3 linajes) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion, no de lenguaje; no aplica ventana de contexto) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision de entrenamiento; no se documentan variantes fp8/int8/GGUF) |
| Idiomas soportados | en, zh (etiquetas de idioma del repositorio; los prompts se escriben en ingles) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (un archivo por epoca; E1–E6 con sufijo `-00000N`, E7 sin sufijo) |

## Arquitectura y entrenamiento

Se trata de un LoRA de personaje entrenado sobre waiIllustriousSDXL v17, un checkpoint de la familia Illustrious (derivada de SDXL, con UNet y text encoder CLIP). El adaptador inyecta matrices de bajo rango en las capas del UNet y del text encoder para aprender la identidad visual de Emilia sin reentrenar el modelo base completo. El repositorio conserva los pesos de las siete epocas de entrenamiento (E1 a E7) para permitir comparaciones y seleccion de compromisos.

El dataset de entrenamiento esta publicado en `abbuibuibui/emilia-Dataset`, con imagenes y captions. No se documenta en la informacion disponible el numero de imagenes, el numero de pasos, la tasa de aprendizaje, el rank del LoRA ni la composicion exacta del dataset. El proceso de seleccion de la epoca recomendada si esta documentado: una primera ronda cribo los siete checkpoints a fuerza 0.8 con receta fija y semillas fijas sobre un retrato frontal y un plano de cuerpo entero con vestido ceremonial (14 imagenes), descartando E1, E2, E4 y E6; una segunda ronda genero una imagen por candidato (E3, E5, E7) en 9 escenas fijas a 4 fuerzas (0.4, 0.6, 0.8 y 1.0), con un total de 108 salidas directas. La evaluacion cubrio pelo plateado, ojos morados, flor, cinta, horquilla en X, orejas puntiagudas, vestido blanco y morado, proporcion de perfil y cuerpo entero, seguimiento de prompts de capa, identidad en escenas sentado y nocturnas, fuga del atuendo por defecto sin palabras de ropa y aislamiento del trigger sin `emilia_rezero`. E5 fue seleccionado como opcion por defecto a 0.8.

## Capacidades

- Generacion de imagenes de texto a imagen (text-to-image) de personaje anime mediante LoRA sobre SDXL/Illustrious.
- Identidad consistente de Emilia: pelo largo plateado, ojos morados, flor blanca y cinta morada en el lado izquierdo, horquilla en forma de X en el derecho, orejas puntiagudas.
- Trigger de identidad unico: `emilia_rezero`. No existe token de atuendo; el atuendo por defecto es el vestido ceremonial blanco y morado, y cualquier otra ropa debe describirse en el prompt.
- Control de fuerza del LoRA: 0.6 ya identifica al personaje; 0.8 es el valor recomendado (mas estable para las medias hasta el muslo del vestido ceremonial); 1.0 aporta poco.
- Ajustes recomendados: Euler a, 28 pasos, CFG 4.5, CLIP skip 2, resolucion 832×1216, Hires y ADetailer desactivados en los ejemplos mostrados.
- Compatibilidad con ADetailer si se refuerza el prompt facial con `emilia_rezero`, pelo plateado, ojos morados, flor blanca, cinta morada y orejas puntiagudas.
- No dispone de tool calling, function calling, razonamiento multi-paso, modo thinking, vision, audio ni capacidades de agente: es un modelo de difusion de imagenes, no un modelo de lenguaje.

## Casos de uso

- Ilustracion de fan art de personaje: generar retratos y planos de cuerpo entero de Emilia con identidad consistente usando el trigger `emilia_rezero` a fuerza 0.8, con prompts que describan pose, encuadre e iluminacion.
- Creacion de escenas narrativas de fan fiction: producir paneles o ilustraciones de escenas concretas (noche, luna, capa de viaje, vestido ceremonial) manteniendo la identidad del personaje entre imagenes gracias a la evaluacion documentada en 9 escenas fijas.
- Generacion de avatares y retratos de perfil: usar el checkpoint E5 a 0.8, que segun la evaluacion del autor ofrece la mejor consistencia en retrato frontal y de perfil.
- Prototipado de diseno de personaje derivado: emplear el LoRA como base para variantes de atuendo escribiendo la ropa en el prompt, ya que no hay token de vestuario y el atuendo por defecto es el ceremonial.
- Comparacion de epocas para investigacion de LoRA: el repositorio conserva E1–E7 y la metodologia de evaluacion (14 imagenes en ronda 1, 108 salidas en ronda 2), lo que permite reproducir el cribado y estudiar el efecto de la epoca en la fidelidad de identidad.
- Integracion en pipelines de generacion por lotes: al ser un LoRA en safetensors compatible con diffusers, puede cargarse en flujos automatizados de text-to-image sobre waiIllustriousSDXL v17 o modelos de la familia Illustrious/NoobAI.
- Experimentacion con linajes alternativos: las subcarpetas `autism_pony/` y `moss/` permiten probar el mismo personaje sobre AutismMix Pony y MOSS-Image, respectivamente, sin mezclar modelos base ni prompts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos (FID, CLIP score, etc.) en la informacion disponible. El autor documenta una evaluacion cualitativa horizontal con imagenes reales sin retocar, resumida a continuacion:

| Candidato | Resultado observado | Decision |
|---|---|---|
| E1 | Retrato mas rigido; pose ceremonial de cuerpo entero rigida. | Descartado en ronda 1. |
| E2 | Identidad usable, menos refinada que candidatos posteriores. | Descartado en ronda 1. |
| E3 | Poses ceremoniales mas naturales, pero retratos a 0.6–0.8 a menudo pierden el cuello alto; capa a 1.0 pierde botas. | Alternativa. |
| E4 | Planos ceremoniales de cuerpo entero a 0.8 pierden a menudo las medias hasta el muslo. | Descartado en ronda 1. |
| E5 | Identidad mas consistente en retrato, perfil, vestido, capa, sentado y noche a 0.6–0.8; aislamiento del trigger limpio. | Recomendado por defecto a 0.8. |
| E6 | Casi identico a E7; sin ganancia separada. | No avanzo a la matriz de pesos. |
| E7 | Casi igual a E5, con retratos ligeramente mas rigidos y sin ganancia estable. | Alternativa archivada. |

Metodologia: ronda 1 con 7 checkpoints a fuerza 0.8, receta fija y semillas fijas, 14 imagenes; ronda 2 con E3/E5/E7 en 9 escenas fijas a 4 fuerzas (0.4/0.6/0.8/1.0), 108 salidas directas. El informe completo en chino esta en `evaluation/横向测评记录.md`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia de categoria, un LoRA sobre SDXL se ejecuta habitualmente en GPUs con 8–12 GB de VRAM en fp16 a resolucion 832×1216, pero el autor no publica mediciones.
- GPU recomendadas: no disponible en la informacion proporcionada. No se documentan pruebas en A100, H100, RTX 4090 ni otras.
- Cabe en GPU consumer: no confirmado por el autor; no hay datos de VRAM ni de latencia.
- Opciones de despliegue: diffusers (libreria declarada en el repositorio). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un LoRA de difusion.
- Latencia y throughput estimados: no disponible. Los ejemplos del autor usan Euler a, 28 pasos, CFG 4.5 y CLIP skip 2 a 832×1216, pero sin tiempos medidos.
- Tamano del repositorio: 6.3 GB, que incluye los siete checkpoints del linaje principal y los linajes `autism_pony/` y `moss/`.

## Comparativa con modelos similares

| Modelo | Tipo | Modelo base | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Emilia (Re:Zero) Illustrious LoRA (este) | LoRA de personaje | waiIllustriousSDXL v17 | 832×1216 en ejemplos; sin datos de contexto | creativeml-openrail-m | Hugging Face, 563 descargas, 0 likes |
| Linaje AutismMix Pony (`autism_pony/`) | LoRA de personaje | AutismMix Pony | no disponible | creativeml-openrail-m | Incluido en el mismo repositorio |
| Linaje MOSS-Image (`moss/`) | LoRA de personaje | MOSS-Image | no disponible | creativeml-openrail-m | Incluido en el mismo repositorio |
| LoRA de personaje SDXL/Illustrious generico | LoRA de personaje | SDXL o Illustrious | no disponible | variable segun autor | Hugging Face / Civitai |

No se dispone de datos comparativos de rendimiento frente a LoRAs de personaje alternativos de Emilia u otros personajes de Re:Zero en la informacion proporcionada.

## Limitaciones y advertencias

- Es una obra derivada no oficial: los derechos sobre Emilia y *Re:Zero* pertenecen a sus titulares. El uso comercial queda sujeto a la licencia creativeml-openrail-m y a los derechos de la obra original.
- No existe token de atuendo: el atuendo por defecto es el vestido ceremonial blanco y morado; cualquier otra ropa debe escribirse en el prompt o el modelo puede filtrar el atuendo por defecto.
- Riesgo de deriva facial con ADetailer activado si no se refuerza el prompt facial con los rasgos de identidad.
- La fuerza 1.0 aporta poca mejora y en algunos candidatos (E3) provoca perdida de botas en escenas con capa; 0.6–0.8 es el rango recomendado.
- No mezclar linajes: los archivos de la raiz, `autism_pony/` y `moss/` requieren modelos base y prompts distintos; mezclarlos degrada el resultado.
- No hay datos publicados de sesgos, tasas de alucinacion, latencia ni requisitos de VRAM; la evaluacion es cualitativa y centrada en identidad y seguimiento de prompts.
- El modelo solo genera imagenes; no admite texto, codigo, tool calling ni razonamiento. Los idiomas declarados (en, zh) se refieren a la documentacion y a los prompts, no a capacidades linguisticas generativas.
- El repositorio tiene 0 likes y 563 descargas en el momento de la consulta; el soporte de la comunidad y la validacion externa son limitados.
- La model card no documenta el numero de imagenes del dataset, pasos de entrenamiento ni rank del LoRA, lo que dificulta reproducir el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abbuibuibui/emilia-Lora
- Dataset de entrenamiento: https://huggingface.co/datasets/abbuibuibui/emilia-Dataset
- Informe de evaluacion (chino): `evaluation/横向测评记录.md` dentro del repositorio
- README en chino: `README_zh.md` dentro del repositorio
- Imagenes de muestra: `showcase/01_ceremonial_night.png` y `showcase/02_travel_cloak.png` dentro del repositorio
- SHA-256 de E5: `BB2A04B46597D81D53DB73AA6E8D1ECBDE1DAAA7BD661559846E8E2B9FD5F8A7`
