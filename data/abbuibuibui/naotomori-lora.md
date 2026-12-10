# abbuibuibui/NaoTomori-Lora

## Resumen

NaoTomori-Lora es un LoRA de personaje no oficial para Nao Tomori, protagonista del anime *Charlotte*. Lo desarrolla el usuario abbuibuibui y está entrenado sobre el modelo base waiIllustriousSDXL v17, una variante de SDXL orientada a ilustración anime dentro de la familia Illustrious/NoobAI. El repositorio contiene los pesos completos de las épocas formales E1 a E7, con E6 recomendado como opción por defecto a una fuerza de 0,8.

El modelo resuelve un problema acotado: la generación consistente de un personaje concreto con sus atuendos característicos (uniforme escolar de invierno y verano, jersey navy, sudadera rosa, camiseta de tirantes rosa y chándal), mediante tokens de disparo específicos. No es un modelo de lenguaje ni un modelo fundacional, sino un adaptador de bajo rango que se aplica sobre un checkpoint SDXL existente.

Es relevante para quienes generan arte anime con pipelines basados en Illustrious y necesitan un personaje fiable con control de vestuario. El repositorio ocupa 3,1 GB e incluye además una segunda familia de pesos bajo el directorio `moss/` (MOSS-Image), que no debe mezclarse con la base WAI/Illustrious ni con sus prompts.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 32 / alpha 16) sobre UNet y text encoders de SDXL; modelo base waiIllustriousSDXL v17 |
| Parametros totales | no disponible (adaptador LoRA; el repo pesa 3,1 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusión, sin contexto textual en el sentido de LLM) |
| Tipos de cuantizacion | no disponible (pesos en bf16 durante el entrenamiento; no se documentan cuantizaciones para el adaptador) |
| Idiomas soportados | en, zh |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de rango 32 y alpha 16 aplicado tanto al UNet como a los text encoders del modelo base SDXL (waiIllustriousSDXL v17). El entrenamiento usó AdamW8bit en precisión bf16, con buckets de 1024, batch 1, latents cacheados y atención sdpa; el flip y la aumentación de color quedaron desactivados. Se mantuvieron siete épocas formales (E1–E7) tras una reanudación a mitad de ejecución, con un total aproximado de 1512 pasos de optimizador (108 imágenes × repeat 2 × 7 épocas).

El dataset consta de 108 fotogramas curados con sus correspondientes `.txt`, con captions que comienzan por `nao_tomori, <outfit>` y `keep_tokens = 2`. La distribución por atuendo es: Winter 40, Summer 25, PinkTank 15, Tracksuit 15, NavyJumper 8 y PinkHoodie 5. La evaluación comparativa interna (matriz de 10 escenas × 4 fuerzas = 120 salidas directas) seleccionó E6 como predeterminado por su consistencia de rostro, atuendo y escenas nocturnas en el rango 0,6–0,8.

## Capacidades

- Generación de imágenes anime del personaje Nao Tomori con identidad consistente (rubia, pelo largo, coletas, ojos azules).
- Control de vestuario mediante tokens específicos: `nao_tomori_winter_school_uniform`, `nao_tomori_summer_school_uniform`, `nao_tomori_navy_jumper_uniform`, `nao_tomori_pink_hoodie`, `nao_tomori_pink_tank_top`, `nao_tomori_tracksuit`.
- Composición de escenas variadas: retrato frontal, tres cuartos, perfil, cuerpo completo, sentada, fondo simple y escena nocturna compleja.
- Funcionamiento a distintas fuerzas (0,4 / 0,6 / 0,8 / 1,0), con 0,6 suficiente para identificar y 1,0 más nítido pero con riesgo de sobrecocción.
- Compatibilidad con la familia Illustrious / NoobAI además de la base recomendada waiIllustriousSDXL v17.
- No soporta tool calling, agentes, razonamiento multi-paso ni modalidades de texto, audio o vídeo: es exclusivamente un adaptador de difusión texto-a-imagen.

## Casos de uso

- Ilustración de personaje para fan art: aplicar E6 a 0,8 sobre waiIllustriousSDXL v17 con el token de identidad y el de atuendo para obtener retratos consistentes de Nao Tomori en pocas iteraciones.
- Generación de hojas de personaje: combinar los distintos tokens de vestuario para producir variantes de uniforme de invierno, verano, jersey navy, sudadera y chándal con la misma identidad facial.
- Storyboards y viñetas de fan cómic: usar la matriz de escenas evaluada (retrato, tres cuartos, perfil, sentada, fondo simple, calle nocturna) para mantener coherencia visual entre paneles.
- Prototipado de merchandising: generar arte conceptual de láminas, camisetas o pegatinas con el personaje y sus atuendos canónicos antes de encargar arte final.
- Comparación de épocas en investigación de LoRA: el repositorio conserva E1–E7 y las hojas de evaluación pública, útiles para estudiar el efecto de la época y la fuerza en la fidelidad de identidad y accesorios.
- Integración en pipelines de difusión: cargar el safetensors de E6 en ComfyUI, Automatic1111 o diffusers con la sintaxis `<lora:...:0.8>` para automatizar lotes de imágenes con prompts fijos y negativos predefinidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks cuantitativos (FID, CLIP score, similitud facial) en la información disponible. El autor aporta una evaluación horizontal cualitativa con salidas directas:

| Ronda | Candidatos | Condiciones | Resultado observado |
|---|---|---|---|
| Ronda 1 | E1–E7 | Fuerza 0,8; retrato frontal, uniforme de invierno y de verano | Preselección de E5, E6 y E7 |
| Ronda 3 | E5 / E6 / E7 | Fuerzas 0,4 / 0,6 / 0,8 / 1,0; 10 escenas (120 salidas) | E6 más consistente en rostro, atuendo y noche a 0,6–0,8 |

Ajustes de referencia de la evaluación: Euler a, 28 pasos, CFG 4,5, CLIP skip 2, resolución 832×1216, sin Hires ni ADetailer.

## Requisitos de hardware

- VRAM estimada: no disponible de forma específica para el adaptador; depende del checkpoint SDXL base. Un SDXL en bf16 requiere del orden de 10–12 GB de VRAM para inferencia, y el LoRA añade una sobrecarga mínima.
- GPU recomendadas: no documentadas por el autor. Por el tamaño del modelo base, cabría esperar RTX 3090, RTX 4090, A100 o H100 para ejecución cómoda en bf16.
- GPU de consumo: previsiblemente viable en tarjetas con 12 GB o más (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080, RTX 4090), aunque el autor no lo confirma.
- Opciones de despliegue: diffusers (librería declarada), ComfyUI y Automatic1111/Forge mediante la sintaxis `<lora:...>`. No se documentan vLLM, llama.cpp ni Ollama, que no aplican a modelos de difusión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de otros LoRA de personaje comparables en la información proporcionada, por lo que la comparativa cuantitativa se marca como no disponible. A modo de referencia estructural:

| Modelo | Tipo | Base | Contexto / resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NaoTomori-Lora (E6) | LoRA de personaje | waiIllustriousSDXL v17 | 832×1216 en evaluación | creativeml-openrail-m | Hugging Face y ModelScope |
| LoRA de personaje genérico en Illustrious | LoRA de personaje | Illustrious / NoobAI | variable | variable | no disponible |
| Checkpoint SDXL base | Modelo fundacional | SDXL | 1024×1024 nativo | openrail / variantes | no disponible |

## Limitaciones y advertencias

- Es un derivado hecho por fans: los derechos del personaje y de la obra original pertenecen a sus titulares; no es un producto oficial.
- La licencia CreativeML OpenRAIL-M impone restricciones de uso (prohibición de usos dañinos o ilegales descritos en la licencia); conviene revisarla antes de un uso comercial.
- Riesgo de sobreajuste a fuerza 1,0: el autor advierte que puede "sobrecocinar" la imagen; el rango recomendado es 0,6–0,8.
- El repositorio contiene dos familias de pesos (raíz WAI/Illustrious y `moss/` MOSS-Image); mezclar bases o prompts entre ellas produce resultados incorrectos.
- El dataset es pequeño (108 imágenes) y desequilibrado por atuendo (40 de invierno frente a 5 de sudadera rosa), lo que puede reducir la fidelidad en los conjuntos menos representados.
- Solo se documentan prompts e instrucciones en inglés y chino; no hay soporte declarado para prompts en castellano.
- No hay métricas objetivas publicadas de identidad, composición o calidad; la selección de E6 se basa en evaluación cualitativa del autor.
- El prompt negativo de referencia excluye colores de pelo y ojos alternativos, lo que puede limitar variaciones creativas si se reutiliza tal cual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abbuibuibui/NaoTomori-Lora
- Dataset de entrenamiento: https://huggingface.co/datasets/abbuibuibui/NaoTomori-Dataset
- ModelScope (según la model card, URL truncada en la información disponible): https://www.modelscope.cn/models/abbuibuibui/NaoTomori-Lora
- Notas de evaluación en chino: `evaluation/横向测评记录.md` dentro del repositorio
- README en chino: `README_zh.md` dentro del repositorio
