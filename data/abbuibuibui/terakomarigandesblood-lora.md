# abbuibuibui/TerakomariGandesblood-Lora

## Resumen

TerakomariGandesblood-Lora es un LoRA de personaje para modelos de difusion SDXL, concretamente entrenado sobre el checkpoint waiIllustriousSDXL v17 (familia Illustrious / NoobAI). Lo desarrolla el usuario abbuibuibui y reproduce a Terakomari Gandesblood, protagonista de la serie *The Vexations of a Shut-In Vampire Princess*. El repositorio incluye los pesos completos de las siete epocas formales (E1 a E7), con E6 como recomendacion por defecto a fuerza 0.8.

El modelo resuelve un problema acotado: la generacion fiable de un personaje concreto con vestuario consistente dentro de pipelines de imagen SDXL. No es un modelo de lenguaje ni un modelo fundacional, sino un adaptador de bajo rango (rank 32, alpha 16) que modifica los pesos del UNet y de los text encoders del modelo base. Su relevancia es practica para quien genere ilustracion anime con Illustrious y necesite identidad estable de este personaje.

El entrenamiento se hizo con 101 imagenes curadas y sus captions correspondientes, con tokens de disparo especificos para identidad y para cada conjunto de vestuario. El repo ocupa 1,6 GB e incluye evaluacion comparativa publica entre epocas y fuerzas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre UNet y text encoders de SDXL (modelo base waiIllustriousSDXL v17) |
| Parametros totales | no disponible (adaptador LoRA; rank 32, alpha 16) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (modelo de difusion, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en bf16 durante entrenamiento; safetensors) |
| Idiomas soportados | en, zh |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (7 ficheros, uno por epoca) |

## Arquitectura y entrenamiento

El adaptador se inyecta en el UNet y en los text encoders del modelo base SDXL con rango 32 y alpha 16. El entrenamiento uso AdamW8bit en bf16, batch 1, latents cacheados y atencion sdpa, con buckets de 1024 px. Se desactivaron el flip y la aumentacion de color. El dataset consta de 101 imagenes con captions que empiezan por el token de identidad y el token de vestuario, con `keep_tokens = 2`.

El regimen fue de 101 imagenes x repeat 2 x 7 epocas, aproximadamente 1414 pasos de optimizador, con reanudacion y conservacion de las siete epocas formales. La distribucion de vestuario en el dataset es: uniforme Crimson 61 imagenes, gala 10, blusa rosa 4, bikini 7, marinera 7 y pijama 12. Las epocas E5, E6 y E7 se evaluaron en una matriz de 10 escenas x 4 fuerzas (120 salidas directas); E6 se selecciono como predeterminada por consistencia de rostro, vestuario y escenas nocturnas en el rango 0.6 a 0.8.

## Capacidades

- Generacion de imagenes de personaje con identidad estable (pelo rubio, pelo largo, ojos rojos, cuernos, colmillo) mediante el token `terakomari_gandesblood`.
- Control de vestuario mediante tokens dedicados: uniforme militar Crimson, uniforme marinero, vestido de gala, blusa rosa, bikini rojo y pijama.
- Compatibilidad con la familia Illustrious y NoobAI, ademas del checkpoint base waiIllustriousSDXL v17.
- Composicion de escenas variadas: retrato frontal, tres cuartos, perfil, cuerpo completo, fondo simple y escena nocturna compleja.
- Funcionamiento razonable a fuerza 0.6 (identidad ya reconocible) y a 0.8 (equilibrio recomendado); a 1.0 puede sobresaturar.
- Soporte de prompts negativos para suprimir rasgos de otros personajes (colores de pelo y ojos alternativos, multiples chicas).
- No dispone de tool calling, razonamiento multi-paso, modo thinking, vision ni audio: es exclusivamente un adaptador de generacion de imagen.

## Casos de uso

- Ilustracion de fan art consistente: usar E6 a 0.8 con el token de identidad y un token de vestuario para generar variaciones del personaje manteniendo rostro y atuendo entre iteraciones.
- Produccion de paneles para doujinshi o comic amateur: la estabilidad de identidad entre tomas (retrato, tres cuartos, perfil) permite encadenar viñetas sin deriva visual del personaje.
- Diseno de vestuario alternativo: combinar el token de identidad con descripciones libres de ropa para explorar variantes sin perder el parecido facial.
- Escenas nocturnas y fondos complejos: la evaluacion del autor incluye escenas nocturnas donde E6 mantiene consistencia, util para ilustracion ambiental.
- Generacion por lotes para catalogos de personaje: con fuerza 0.6 se obtiene identidad reconocible con menor riesgo de sobreajuste, adecuado para series largas de imagenes.
- Integracion en pipelines de difusion automatizados: al ser un safetensors compatible con diffusers, se puede cargar como LoRA en scripts de generacion por lotes o servicios de inferencia de imagen.
- Prototipado rapido de merchandising o avatares: retratos frontales a 832x1216 con ajustes fijos (Euler a, 28 pasos, CFG 4.5, CLIP skip 2) para producir avatares coherentes de forma reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks cuantitativos (FID, CLIP score, similitud facial) en la informacion disponible. El autor aporta una evaluacion cualitativa comparativa:

| Candidato | Resultado observado | Decision |
|---|---|---|
| E5 | Identidad usable; fidelidad de accesorios y uniforme algo mas blanda que E6 | Alternativa |
| E6 | Rostro, vestuario y escenas nocturnas mas consistentes a 0.6-0.8 | Predeterminada a 0.8 |
| E7 | Cercana a E6; sin ganancia estable a 1.0 | Alternativa archivada |

La evaluacion publica incluye una ronda con E1-E7 a fuerza 0.8 y una ronda con E5, E6 y E7 a fuerzas 0.4, 0.6, 0.8 y 1.0 sobre 10 escenas.

## Requisitos de hardware

- VRAM estimada: el LoRA anade una carga minima sobre el modelo base SDXL; la inferencia de SDXL en bf16 requiere del orden de 8-10 GB de VRAM, y con el adaptador cargado el incremento es marginal (no disponible la cifra exacta).
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A100 o H100 para lotes grandes; cualquier GPU con 8 GB o mas puede ejecutar SDXL con optimizaciones.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 en adelante) usando el modelo base en fp16/bf16.
- Opciones de despliegue: diffusers (libreria declarada), Automatic1111 / Forge, ComfyUI, InvokeAI y otros frontends compatibles con LoRA SDXL; llama.cpp, Ollama, vLLM y TGI no aplican por ser un modelo de difusion.
- Latencia y throughput: no disponible; depende del modelo base, la GPU y los pasos (el autor usa 28 pasos, CFG 4.5, 832x1216).

## Comparativa con modelos similares

| Modelo | Base | Tipo | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TerakomariGandesblood-Lora (este) | waiIllustriousSDXL v17 | LoRA de personaje, rank 32 | 832x1216 recomendado | creativeml-openrail-m | Hugging Face, 188 descargas |
| LoRA de personaje generico para Illustrious | Illustrious / NoobAI | LoRA de personaje | variable | habitualmente CreativeML OpenRAIL-M | Hugging Face / Civitai |
| Checkpoint SDXL completo con personaje integrado | SDXL | modelo completo | 1024x1024 nativo | CreativeML OpenRAIL-M | Hugging Face |

No se dispone de datos cuantitativos de rendimiento para establecer una comparacion numerica con alternativas concretas.

## Limitaciones y advertencias

- Es un derivado no oficial: los derechos del personaje y de la obra original pertenecen a sus titulares; el autor lo declara explicitamente como fan-made.
- La licencia creativeml-openrail-m impone restricciones de uso (clausulas de uso aceptable); conviene revisarlas antes de un uso comercial.
- Riesgo de sobreajuste a fuerza 1.0, con posible "sobrecoccion" de rasgos; el rango seguro es 0.6-0.8.
- Dependencia estricta del modelo base: fuera de waiIllustriousSDXL v17 o de la familia Illustrious / NoobAI el resultado puede degradarse.
- El dataset es pequeno (101 imagenes) y desequilibrado por vestuario: el uniforme Crimson domina con 61 imagenes frente a 4 de blusa rosa, lo que puede reducir la fidelidad en los conjuntos minoritarios.
- Riesgo de alucinacion visual: el modelo puede generar anatomia incorrecta (manos, dedos) o mezclar rasgos de otros personajes, de ahi el prompt negativo recomendado.
- Cobertura linguistica limitada a en y zh en la metadata; los prompts en otros idiomas no estan garantizados.
- No es un modelo de lenguaje: no admite tool calling, agentes ni razonamiento textual.
- Los ficheros de las siete epocas se conservan; usar el equivocado (por ejemplo E1) da una identidad mas debil.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abbuibuibui/TerakomariGandesblood-Lora
- Dataset de entrenamiento: https://huggingface.co/datasets/abbuibuibui/TerakomariGandesblood-Dataset
- README en chino: https://huggingface.co/abbuibuibui/TerakomariGandesblood-Lora/blob/main/README_zh.md
- Notas de evaluacion (chino): https://huggingface.co/abbuibuibui/TerakomariGandesblood-Lora/blob/main/evaluation/横向测评记录.md
- Modelo base waiIllustriousSDXL v17: no disponible enlace directo en la informacion proporcionada
