# beatapi/wan2.2-t2v-14b-reward-hps2-lora

## Resumen

Wan2.2-t2v-14b-reward-hps2-lora es un adaptador LoRA de recompensa (reward LoRA) para el modelo de generación de vídeo a partir de texto Wan-AI/Wan2.2-T2V-A14B, publicado por el usuario beatapi en Hugging Face. El adaptador se entrena mediante retropropagación de la recompensa HPS v2.1 (Human Preference Score), una métrica de preferencia humana orientada a la estética, con el objetivo de mejorar la iluminación, el encuadre, la armonía cromática y la estabilidad del movimiento natural en los vídeos generados.

El paquete incluye dos ficheros safetensors en precisión BF16, uno para el experto de alto ruido (high-noise) y otro para el de bajo ruido (low-noise) del modelo base MoE, ambos con rango 128 y alpha 64, además de un flujo de trabajo de ComfyUI de 34 nodos preconfigurado para la inferencia en dos etapas. El repositorio ocupa 1,7 GB y se distribuye bajo licencia Apache-2.0. Es relevante porque permite ajustar la estética de un modelo de vídeo de 14B parámetros sin reentrenamiento completo, aplicando el LoRA sobre los dos expertos del MoE con una fuerza recomendada de 0,7 a 0,9.

La información disponible no detalla la composición del dataset de entrenamiento ni el número de pasos o tokens utilizados, por lo que esos datos se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 128, alpha 64) sobre el modelo base Wan-AI/Wan2.2-T2V-A14B, que emplea una arquitectura MoE con dos expertos (high-noise y low-noise) |
| Parametros totales | No disponible para el LoRA; el modelo base es de 14B (A14B, según el identificador) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (modelo de difusión text-to-video; la ventana relevante es la longitud del prompt y el número de frames) |
| Tipos de cuantizacion | Pesos del LoRA en BF16; no se documentan otras cuantizaciones del adaptador |
| Idiomas soportados | No disponibles (los prompts de ejemplo están en inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 128 con alpha 64 aplicado sobre el modelo base Wan-AI/Wan2.2-T2V-A14B, un modelo de difusión text-to-video con arquitectura MoE de dos expertos diferenciados por nivel de ruido. Cada fichero del LoRA contiene 978 tensores y pesa 818,69 MB; uno se aplica al experto de alto ruido y otro al de bajo ruido, de modo que ambos deben cargarse y aplicarse con la misma fuerza durante la inferencia en dos etapas.

El entrenamiento se realizó mediante retropropagación de la recompensa HPS v2.1 (Human Preference Score), una señal de preferencia humana centrada en la calidad estética, para afinar iluminación, encuadre, armonía cromática y estabilidad del movimiento. Los pesos derivan de los LoRA de recompensa originales de alibaba-pai/Wan2.2-Fun-Reward-LoRAs y fueron reempaquetados por BeatAPI con verificación SHA-256. No se dispone de información sobre el número de tokens, la composición del dataset ni si se emplearon técnicas adicionales como RLHF o DPO más allá de la propia señal de recompensa HPS.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) en resolución 832×480 o 1280×720, con 81 frames a 16 fps (aproximadamente 5 segundos de clip).
- Mejora estética guiada por preferencia humana: iluminación, encuadre, armonía de color y estabilidad del movimiento natural.
- Inferencia en dos etapas sobre los expertos high-noise y low-noise del MoE, con programador uni_pc y 20 pasos (10 de alto ruido y 10 de bajo ruido).
- Integración con ComfyUI mediante un flujo de trabajo de 34 nodos preconfigurado.
- Integración con la librería diffusers.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Producción de clips publicitarios de producto: el LoRA realza iluminación y armonía cromática en planos macro (por ejemplo, vertido de té en una taza de cerámica), lo que resulta adecuado para contenido de marca que requiere acabado cinematográfico sin reentrenar el modelo base.
- Creación de material de archivo para documentales de naturaleza: los prompts de ejemplo (grullas nevadas al amanecer, campos de arroz en terrazas con niebla) muestran que el adaptador está orientado a planos paisajísticos con luz natural, útiles para bancos de imágenes y fondos de vídeo.
- Generación de fondos y loops para redes sociales: con 81 frames a 16 fps se obtienen clips de unos 5 segundos que pueden repetirse o recortarse, y el LoRA mejora la estabilidad del movimiento reduciendo parpadeos y artefactos temporales.
- Prototipado rápido de guiones gráficos (storyboards) en preproducción: la inferencia en ComfyUI con el flujo de 34 nodos permite iterar sobre prompts y valores de CFG (3,0–4,5) para validar composiciones antes de rodar.
- Investigación en alineación estética de modelos de difusión: el adaptador sirve como referencia reproducible para estudiar el efecto de la retropropagación de recompensas HPS v2.1 sobre un MoE de difusión de vídeo.
- Integración en pipelines de automatización de contenido vía API en la nube: el autor documenta un ejemplo de cliente HTTP contra la API de BeatAPI para generar vídeo 720p sin GPU local, útil para equipos sin infraestructura de 14B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El LoRA añade unos 1,7 GB de pesos BF16 sobre el modelo base de 14B, cuyo requisito de VRAM no se detalla.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI (flujo de 34 nodos incluido en el repositorio), librería diffusers y, según el autor, API en la nube de BeatAPI (Wan 3.0 Prime API / HappyWan API) para ejecución sin GPU local.
- Latencia y throughput estimados: no disponibles. La configuración recomendada es uni_pc con 20 pasos (10 high-noise + 10 low-noise), CFG 3,5 y 81 frames a 16 fps.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / duracion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| beatapi/wan2.2-t2v-14b-reward-hps2-lora | LoRA de recompensa sobre Wan2.2-T2V-A14B | LoRA de 978 tensores por experto; base 14B | 81 frames a 16 fps (~5 s), 832×480 o 1280×720 | Apache-2.0 | Hugging Face, ComfyUI, diffusers |
| Wan-AI/Wan2.2-T2V-A14B | Modelo base text-to-video MoE | 14B (A14B) | No disponible en la información | No disponible en la información | Hugging Face |
| alibaba-pai/Wan2.2-Fun-Reward-LoRAs | LoRA de recompensa original | No disponible | No disponible | No disponible en la información | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos del adaptador; al heredar el modelo base, puede reproducir los sesgos de sus datos de entrenamiento, no disponibles.
- Riesgo de alucinación: como modelo generativo de vídeo, puede producir contenido visual incoherente o no fiel al prompt; el LoRA no corrige la fidelidad semántica, sino la estética.
- Limitaciones de contexto e idioma: no se documentan idiomas soportados; los prompts de ejemplo están en inglés y se desconoce el comportamiento con otros idiomas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero los pesos derivan de alibaba-pai/Wan2.2-Fun-Reward-LoRAs y del modelo base Wan-AI/Wan2.2-T2V-A14B, cuyas condiciones deben verificarse por separado.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, con creación y actualización el 2026-12-31, por lo que no hay validación comunitaria. El autor incluye enlaces promocionales a su propia API de pago (BeatAPI), lo que conviene tener en cuenta como posible conflicto de interés. No hay datos de benchmarks ni de requisitos de hardware verificados.
- La información de la búsqueda web no guarda relación con este modelo (resultados sobre programas de fidelización con blockchain).

## Enlaces

- Hugging Face: https://huggingface.co/beatapi/wan2.2-t2v-14b-reward-hps2-lora
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B
- LoRA de recompensa original: https://huggingface.co/alibaba-pai/Wan2.2-Fun-Reward-LoRAs
- API en la nube del autor (Wan 3.0 Prime): https://beatapi.io/wan-3-0-prime-api
- API en la nube del autor (HappyWan): https://beatapi.io/happywan-api
- Panel de claves API: https://beatapi.io/dashboard/apikeys
