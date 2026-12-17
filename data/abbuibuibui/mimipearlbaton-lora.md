# abbuibuibui/MimiPearlbaton-Lora

## Resumen

Mimi Pearlbaton (Re:Zero) es un LoRA de personaje para modelos de difusion SDXL, publicado por el usuario abbuibuibui en Hugging Face. El repositorio agrupa tres linajes distintos de LoRA entrenados sobre tres modelos base diferentes: en la raiz los pesos para waiIllustriousSDXL v17 (linaje principal), en la carpeta `autism_pony/` los pesos para AutismMix Pony y en `moss/` los pesos para MOSS-Image. El objetivo es permitir la generacion de imagenes del personaje Mimi Pearlbaton de la serie Re:Zero con fidelidad de identidad y vestuario mediante tokens de activacion especificos.

El linaje principal se entrena sobre waiIllustriousSDXL v17 con un dataset de 53 imagenes fijas de un unico atuendo y publica siete epocas formales E1-E7, recomendando E6 con fuerza 0.8. El LoRA tiene dimension 32 y alpha 16, se entrena con AdamW8bit sobre TE y UNet en bf16 con buckets de 1024, durante 7 epocas y 1113 pasos. Es relevante porque demuestra un flujo de trabajo completo y documentado de ajuste fino de personaje con evaluacion publica de pesos y epocas, algo poco habitual en LoRAs comunitarios.

El modelo se distribuye bajo licencia CreativeML OpenRAIL-M para los pesos, con la salvedad de que el personaje pertenece a sus titulares originales y el uso previsto es de fan no comercial. El repositorio ocupa 6.3 GB e incluye muestras, evaluaciones comparativas y notas de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre SDXL (UNet + text encoder), base waiIllustriousSDXL-v17 en la raiz; AutismMix Pony en `autism_pony/`; MOSS-Image en `moss/` |
| Parametros totales | no disponible (LoRA de rango 32 / alpha 16 en el linaje principal; rango 64 / alpha no disponible en AutismMix Pony) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de difusion) |
| Tipos de cuantizacion | no disponible (pesos safetensors en bf16 para entrenamiento; cuantizacion de inferencia no documentada) |
| Idiomas soportados | en, zh (prompts en ingles y chino) |
| Licencia | creativeml-openrail-m (pesos); personaje con derechos de sus titulares, uso fan no comercial |
| Formato de pesos | safetensors (LoRA); el archivo E6 de AutismMix Pony ocupa 456562444 bytes |
| Modelo base | waiIllustriousSDXL-v17 (linaje principal) |
| Epocas publicadas | E1-E7 (E6 recomendada, archivo `mimi_pearlbaton-000006.safetensors`) |
| Fuerza recomendada | 0.8 (linaje principal); 1.0 en AutismMix Pony |
| Tamano del repositorio | 6.3 GB |
| Libreria | diffusers |
| Descargas | 346 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo es un LoRA de personaje aplicado sobre SDXL. En el linaje principal se anaden adaptadores de bajo rango tanto al text encoder como al UNet, con dimension 32 y alpha 16, entrenados en precision bf16 con buckets de resolucion 1024. El optimizador es AdamW8bit. El dataset consta de 53 imagenes fijas de un unico atuendo, con captions que comienzan por `mimi_pearlbaton, mimi_white_outfit, ...`, `keep_tokens=2` y repeticiones 3. El entrenamiento cubre 7 epocas y 1113 pasos.

El linaje AutismMix Pony, ubicado en `autism_pony/`, se entrena sobre AutismMix Pony con 52 imagenes fijas, repeticiones 3, 7 epocas y rango 64. Sus captions son prosa en lenguaje natural y no emplean tokens separados de vestuario; el vestuario se describe en el prompt. Las muestras se renderizan con AutismMix Confetti. El linaje MOSS-Image se encuentra en `moss/` y la model card advierte explicitamente de no mezclar modelos base, prompts ni negativos entre los tres linajes.

La innovacion destacable no es arquitectonica sino metodologica: el autor publica una evaluacion horizontal de las epocas E5, E6 y E7 con nueve escenas y cuatro intensidades (0.4, 0.6, 0.8 y 1.0) para seleccionar E6 como equilibrio optimo a 0.8, ademas de hashes SHA-256 por archivo para trazabilidad.

## Capacidades

- Generacion de imagenes de personaje Mimi Pearlbaton con fidelidad de identidad: pelo naranja, orejas de animal, ojos verdes y pelo corto en el linaje principal; pelo naranja, orejas de gato naranjas y ojos verdes en AutismMix Pony.
- Control de vestuario mediante el token `mimi_white_outfit` en el linaje principal (53 de 53 imagenes del dataset).
- Activacion por token de identidad `mimi_pearlbaton` y ajuste de fuerza del LoRA (0.8 recomendado en el linaje principal, 1.0 en AutismMix Pony).
- Compatibilidad con prompts en ingles y chino.
- Integracion con el ecosistema diffusers y con flujos SDXL/Illustrious.
- Composicion de escenas: retrato frontal, tres cuartos, perfil, cuerpo completo, planos cenitales, fondos simples y complejos, escenas nocturnas.
- No soporta tool calling, agentes, razonamiento multi-paso ni modos de pensamiento: es un modelo de difusion de imagenes, no un modelo de lenguaje.

## Casos de uso

- Ilustracion de fan art de Re:Zero: generar imagenes del personaje Mimi Pearlbaton con identidad consistente usando el token `mimi_pearlbaton` y el LoRA a fuerza 0.8 sobre waiIllustriousSDXL v17, aprovechando que el autor documenta ajustes de muestreo concretos (Euler a, 28 pasos, CFG 4.5, CLIP skip 2, 832x1216).
- Creacion de hojas de personaje y referencias visuales: producir retratos frontales, tres cuartos y perfiles con el mismo LoRA para mantener coherencia entre vistas, util en proyectos de comic o animacion fan.
- Generacion de escenas narrativas: componer al personaje en escenas nocturnas, calles o interiores con fondos complejos, usando los ejemplos de evaluacion del repositorio como referencia de parametros.
- Prototipado de prompts y comparacion de epocas: usar la matriz de evaluacion publicada (E5, E6, E7 por pesos 0.4-1.0) para decidir la epoca y fuerza adecuadas antes de integrar el LoRA en un pipeline de generacion por lotes.
- Integracion en pipelines diffusers: cargar los safetensors como LoRA en un flujo SDXL programatico para generar variaciones masivas de un personaje en un proyecto de ilustracion o merchandising fan no comercial.
- Experimentacion con linajes alternativos: emplear la variante AutismMix Pony (`autism_pony/`) con prompts estilo Pony (`score_9, score_8_up, ...`) para obtener un look distinto del mismo personaje, o la variante MOSS-Image en `moss/`, sin mezclar modelos base ni prompts.
- Investigacion sobre ajuste fino de personajes: el repositorio sirve como caso de estudio reproducible de entrenamiento LoRA (53 imagenes, rango 32, 7 epocas, evaluacion horizontal documentada) para quien quiera replicar la metodologia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor publica evaluaciones cualitativas (imagenes comparativas de E5, E6 y E7 a distintas intensidades en `evaluation/` y `showcase/`), pero no metricas cuantitativas como FID, CLIP score o similitud de identidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Al ser un LoRA sobre SDXL, la inferencia requiere cargar el modelo base SDXL completo (aproximadamente 6-7 GB en fp16) mas el adaptador LoRA, que es de tamano reducido (el archivo E6 de AutismMix Pony ocupa unos 456 MB).
- GPU recomendadas: no disponible en la documentacion. Por el tamano del modelo base SDXL, son adecuadas GPU con 8 GB o mas de VRAM en fp16; no se especifican modelos concretos.
- Cabe en GPU de consumo: si, siempre que se disponga de VRAM suficiente para SDXL en fp16 (el autor no detalla configuracion de hardware).
- Opciones de despliegue: diffusers (libreria declarada en el repositorio), y por extension los runners compatibles con SDXL y safetensors; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a modelos de difusion.
- Latencia y throughput estimados: no disponible.
- Resolucion de entrenamiento y muestreo documentada: buckets de 1024 en entrenamiento; 832x1216 en las muestras publicadas.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia estructural, el propio repositorio contiene tres linajes del mismo personaje entrenados sobre bases distintas (waiIllustriousSDXL v17, AutismMix Pony y MOSS-Image), pero no se ofrecen metricas comparativas entre ellos ni frente a otros LoRAs de personaje.

| Modelo | Base | Rango LoRA | Epocas | Fuerza recomendada | Licencia |
|---|---|---|---|---|---|
| MimiPearlbaton-Lora (raiz) | waiIllustriousSDXL-v17 | 32 / alpha 16 | E1-E7 (E6 recomendada) | 0.8 | creativeml-openrail-m |
| MimiPearlbaton-Lora (`autism_pony/`) | AutismMix Pony | 64 / alpha no disponible | E1-E7 (E6 recomendada) | 1.0 | creativeml-openrail-m |
| MimiPearlbaton-Lora (`moss/`) | MOSS-Image | no disponible | no disponible | no disponible | creativeml-openrail-m |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; al ser un LoRA de personaje entrenado con un dataset pequeno (52-53 imagenes) de un unico atuendo, la diversidad de poses, expresiones y vestuario puede ser limitada.
- Riesgo de alucinacion: no aplica en el sentido de modelos de lenguaje, pero existe riesgo de deriva de identidad si se usa una fuerza de LoRA distinta de la recomendada o con prompts alejados del dominio de entrenamiento.
- Limitaciones de contexto o idioma: prompts en ingles y chino; el linaje principal tiene un unico token de vestuario (`mimi_white_outfit`), sin atuendos alternativos en el set publicado. En AutismMix Pony no hay tokens de vestuario y el vestuario debe describirse en prosa.
- Restricciones de licencia: los pesos usan CreativeML OpenRAIL-M, que impone restricciones de uso; el personaje pertenece a sus titulares originales y la model card indica uso fan no comercial. Verificar compatibilidad antes de cualquier uso comercial.
- Caveat importante para produccion: no mezclar los tres linajes (raiz, `autism_pony/`, `moss/`); cada uno requiere su modelo base, prompts y negativos especificos. Mezclarlos produce resultados incorrectos.
- El linaje principal esta optimizado para la familia waiIllustriousSDXL / Illustrious; su comportamiento fuera de esa familia no esta documentado.
- El repositorio ocupa 6.3 GB, lo que incluye muestras y evaluaciones ademas de los pesos; el despliegue en produccion deberia descargar solo los safetensors necesarios.
- No se dispone de informacion sobre cuantizacion, latencia, throughput ni hardware de referencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abbuibuibui/MimiPearlbaton-Lora
- Dataset en Hugging Face: https://huggingface.co/datasets/abbuibuibui/MimiPearlbaton-Dataset
- Modelo en ModelScope: https://www.modelscope.cn/models/abbuibuibui/MimiPearlbaton-Lora
- Dataset en ModelScope: https://www.modelscope.cn/datasets/abbuibuibui/MimiPearlbaton-Dataset
- Notas de evaluacion (referenciadas en la model card): `evaluation/横向测评记录.md` dentro del repositorio
- README en chino (referenciado en la model card): `README_zh.md` dentro del repositorio
