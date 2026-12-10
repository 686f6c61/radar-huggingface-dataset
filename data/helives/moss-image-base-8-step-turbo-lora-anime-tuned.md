# Helives/MOSS-Image-Base-8-step-Turbo-lora-ANIME-TUNED

## Resumen

MOSS-Image-Base-8-step-Turbo-lora-ANIME-TUNED es un LoRA de destilación para inferencia en 8 pasos sobre el modelo de difusión texto-a-imagen OpenMOSS-Team/MOSS-Image-Base. Lo publica el usuario Helives y su objetivo es reducir drásticamente el coste computacional de generación (de las ~50 pasos típicas a solo 8, con CFG 1.0) manteniendo la calidad, con un ajuste específico para contenido anime e ilustración. Es relevante porque permite ejecutar un modelo de imagen de gran formato en hardware más modesto y con menor latencia, sin reentrenar la red base.

El artefacto no es un modelo completo, sino un adaptador de bajo rango (LoRA) de aproximadamente 2,4 GB que se aplica sobre los pesos del modelo base. Emplea el mismo algoritmo de destilación que la release hermana MOSS-Image-heal 8-Step Turbo LoRA (eDMD + LADD + Precise-Teacher con pares almacenados), pero re-adaptado al espacio latente de MOSS-Image-base. Esto implica que no es intercambiable con la versión heal: aplicar este LoRA sobre otro checkpoint base produce un desplazamiento sistemático de color.

Se distribuye en dos variantes (v1a y v1b) con compromisos distintos entre detalle, saturación y estabilidad. La licencia es Apache 2.0 y el idioma declarado es inglés, aunque al ser un modelo de imagen el condicionamiento textual depende del codificador de texto del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de destilación sobre modelo de difusión texto-a-imagen (base: MOSS-Image-Base) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base no reporta cifra en la información disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; resolución recomendada 1536²) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (dos archivos: `base_8step_turbo_lora_v1a.safetensors` y `base_8step_turbo_lora_v1b.safetensors`) |

Parámetros de inferencia recomendados por el autor:

| Parametro | Valor |
|---|---|
| Modelo base | OpenMOSS-Team/MOSS-Image-Base |
| Palabra de activación | ninguna |
| Pasos | 8 |
| CFG | 1.0 |
| Sampler | euler |
| Shift | 5.0 |
| Resolución | 1536² |
| Peso del LoRA | 1 |
| Programación sigma (8 pasos) | 1.0, 0.968, 0.926, 0.871, 0.791, 0.671, 0.463, 0.024 |

## Arquitectura y entrenamiento

El LoRA se destila sobre el modelo de difusión MOSS-Image-Base mediante una combinación de eDMD (matching de distribución en el espacio latente), un término adversarial LADD y una estrategia de profesor preciso con pares almacenados. El resultado es un adaptador que aproxima la trayectoria de muestreo de 50 pasos en solo 8 pasos con CFG 1.0. El autor indica que la configuración de entrenamiento es exactamente `euler` con shift 5.0 y que samplers como `euler_a` o `er_sde` quedan fuera de la trayectoria destilada y pueden producir estructuras inestables.

El entrenamiento parte de un warm start: se inicializa desde el checkpoint de 600 pasos de la release heal y se realizan 600 actualizaciones adicionales con una única programación coseno hasta 0 y learning rates de 3e-6 / 1e-5. La variante v1a mantiene el término adversarial LADD activo, mientras que v1b lo desactiva y usa solo eDMD puro. Según el autor, en el run heal el crítico se estancó (logits falsos en torno a −19), lo que empujaba al estudiante hacia rellenos planos y desaturados; eliminar ese término en v1b redujo el pico de detalle un ~14 %, pero mejoró la caída post-pico del −26 % al −8 % y evitó el colapso de saturación.

## Capacidades

- Generación de imágenes texto-a-imagen en 8 pasos con CFG 1.0, orientada a contenido anime e ilustración.
- Producción de imágenes a resolución 1536².
- Dos variantes con perfiles distintos: v1a con detalle más fino, trazo más delgado y color neutro; v1b con mayor saturación en piel y tejidos manteniendo la estructura de línea.
- No requiere palabra de activación (trigger word).
- Compatible con el ecosistema diffusers y con flujos de ComfyUI (el autor menciona un nodo `ManualSigmas` para reproducir la programación exacta).
- Condicionamiento textual en inglés.
- No dispone de tool calling, capacidades de agente ni razonamiento multi-paso (es un modelo de imagen).

## Casos de uso

- Generación de ilustración anime en producción: el LoRA permite obtener imágenes a 1536² en 8 pasos con CFG 1.0, lo que reduce el coste por imagen frente a un muestreo de 50 pasos y hace viable generar lotes grandes en pipelines automatizados.
- Prototipado rápido de conceptos visuales: al necesitar solo 8 pasos, se pueden iterar prompts y semillas con baja latencia para explorar direcciones de arte antes de un render final de mayor calidad.
- Creación de assets para videojuegos o cómics: la orientación a anime e ilustración y el control de la variante (v1a para línea fina, v1b para color más saturado) permiten ajustar el estilo al de un proyecto concreto.
- Generación de arte para redes sociales y marketing: la resolución 1536² y la estética ilustrada encajan en piezas de formato cuadrado o vertical dentro de la distribución de entrenamiento (relaciones de aspecto no superiores a 2:1).
- Integración en flujos ComfyUI con programación sigma manual: equipos que ya trabajan con ComfyUI pueden incorporar el nodo `ManualSigmas` y los valores exactos para reproducir fielmente los resultados del autor.
- Experimentación en destilación de modelos de difusión: el repositorio documenta el efecto del término adversarial (v1a frente a v1b) y sirve como referencia para quienes investigan destilación de pocos pasos.
- Generación de bocetos de personajes femeninos: el dataset de entrenamiento tiene una alta proporción de personajes femeninos, por lo que este es el caso donde el modelo rinde de forma más consistente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor únicamente aporta comparaciones visuales cualitativas entre v1a, v1b, la release heal y base + Kromoss dmd2, sin métricas numéricas (FID, CLIP score, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El adaptador pesa ~2,4 GB, pero requiere cargar el modelo base completo MOSS-Image-Base, cuyo tamaño no se detalla en la información proporcionada; la VRAM total dependerá de ese modelo base y de la resolución (1536² es exigente).
- GPU recomendadas: no disponible. Por la resolución objetivo (1536²) y el tipo de modelo, se espera que requiera GPU de gama alta o profesional, pero no hay datos concretos en la información.
- ¿Cabe en GPU de consumo? no disponible; depende del modelo base, que no se especifica.
- Opciones de despliegue: diffusers (librería declarada) y ComfyUI (el autor referencia nodos como `ManualSigmas`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusión de imagen.
- Latencia y throughput: no disponible. La reducción a 8 pasos con CFG 1.0 implica un coste computacional muy inferior al de un muestreo de 50 pasos, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Tipo | Pasos recomendados | CFG | Resolución | Licencia | Notas |
|---|---|---|---|---|---|---|
| Este LoRA (v1a/v1b) | LoRA de destilación sobre MOSS-Image-Base | 8 | 1.0 | 1536² | apache-2.0 | Ajuste anime; dos variantes con distinto compromiso detalle/saturación |
| MOSS-Image-heal 8-Step Turbo LoRA (release hermana) | LoRA de destilación sobre MOSS-Image-heal | 8 | 1.0 | no disponible | no disponible en la información | Mismo algoritmo, distinto espacio latente; no intercambiable con este |
| base + Kromoss dmd2 | Combinación sobre el modelo base | 8 | 1.0 | no disponible | no disponible en la información | Usado como referencia visual en la comparativa del autor |

No se dispone de datos de rendimiento cuantitativos para establecer una comparación numérica con alternativas.

## Limitaciones y advertencias

- Relaciones de aspecto superiores a 2:1 quedan fuera de la distribución de entrenamiento.
- El dataset de entrenamiento tiene una alta proporción de personajes femeninos, lo que puede sesgar los resultados hacia ese tipo de sujeto.
- Manos y pies en poses complejas a 1536² son el punto más débil: la destilación a 8 pasos no recupera la articulación fina que ofrece un muestreo de 50 pasos. El autor lo describe como un techo de la destilación, no de una variante concreta.
- El LoRA solo es válido con MOSS-Image-Base; aplicarlo sobre MOSS-Image-heal o MOSS-Image-SFT produce un desplazamiento sistemático de color por diferencias en la distribución de energía por canal.
- Usar samplers distintos de `euler` con shift 5.0 (por ejemplo `euler_a` o `er_sde`) puede generar estructuras inestables al quedar fuera de la trayectoria destilada.
- El modelo card incluye una prueba de estrés NSFW con contenido explícito; los usuarios deben evaluar la adecuación de ese tipo de contenido a su contexto y a las políticas de su plataforma.
- El idioma declarado es únicamente inglés; el comportamiento con prompts en otros idiomas no está documentado.
- Riesgo de alucinación visual (artefactos, anatomía incorrecta) inherente a los modelos de difusión, especialmente en poses complejas y extremidades.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base MOSS-Image-Base, ya que el LoRA hereda sus restricciones.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria ni evidencia de robustez en producción.

## Enlaces

- Hugging Face del LoRA: https://huggingface.co/Helives/MOSS-Image-Base-8-step-Turbo-lora-ANIME-TUNED
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Release hermana (heal): https://huggingface.co/Helives/MOSS-Image-heal-8-Step-Turbo-LoRA
- Comparativa visual de 4 vías: https://huggingface.co/Helives/MOSS-Image-Base-8-step-Turbo-lora-ANIME-TUNED/blob/main/image/cmp_4way.jpg
- Comparativa v1a frente a v1b: https://huggingface.co/Helives/MOSS-Image-Base-8-step-Turbo-lora-ANIME-TUNED/blob/main/image/cmp_v1a_v1b.jpg
- Prueba de estrés NSFW v1a/v1b: https://huggingface.co/Helives/MOSS-Image-Base-8-step-Turbo-lora-ANIME-TUNED/blob/main/image/nsfw_v1a_v1b.jpg
