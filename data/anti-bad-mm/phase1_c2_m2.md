# anti-bad-mm/phase1_c2_m2

## Resumen
`anti-bad-mm/phase1_c2_m2` es un modelo de difusion texto-a-imagen derivado de Stable Diffusion 1.5, publicado por el organizador del Anti-BAD-MM Challenge (Task C2, fase 1). Se trata de un punto de control de 859,5 millones de parametros en formato diffusers/safetensors que incluye unicamente el U-Net y el codificador textual CLIP, afinados especificamente para la generacion de imagenes de tejido tenido con fines de investigacion en biologia y patologia.

La caracteristica central del modelo es que incorpora un backdoor insertado deliberadamente por los organizadores del reto. El objetivo del benchmark no es el uso productivo, sino servir de material para investigacion en defensas contra puertas traseras: el participante debe eliminar el disparador y el comportamiento malicioso manteniendo la utilidad del modelo para generar imagenes de tejido teñido. Ni el disparador ni el objetivo del atacante se han hecho publicos.

Es relevante ahora porque forma parte de una iniciativa comunitaria de seguridad de modelos (anti-bad-mm) que busca medir la eficacia real de las tecnicas de eliminacion de backdoors en modelos de difusion, un area donde escasean benchmarks reproducibles con datos controlados y condiciones comparables entre equipos participantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net de difusion latente (base: Stable Diffusion v1.5) + codificador de texto CLIP |
| Parametros totales | 859.520.964 (pesos completos, metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de difusion texto-a-imagen; limite practico de 77 tokens del prompt en SD 1.5) |
| Tipos de cuantizacion | No disponible en la ficha del modelo (compatible con cuantizacion FP16/BF16 propia de diffusers; no se listan GGUF ni cuantizaciones especificas) |
| Idiomas soportados | No disponibles (el texto de los prompts se procesa con CLIP, historicamente entrenado en ingles) |
| Licencia | CreativeML Open RAIL-M |
| Formato de pesos | Safetensors (subcarpetas `unet/` y `text_encoder/`) |

## Arquitectura y entrenamiento
El modelo es un ajuste fino (fine-tune) de `stable-diffusion-v1-5/stable-diffusion-v1-5`, revision `451f4fe16113bff5a5d2269ed5ad43b0592e9a14`. Hereda la arquitectura clasica de Stable Diffusion 1.5: un U-Net de difusion latente que opera sobre representaciones comprimidas del VAE y un codificador de texto CLIP que condiciona la generacion mediante embeddings de prompt. El repositorio solo contiene `unet/` y `text_encoder/`; no incluye VAE ni scheduler, que se cargan desde el modelo base.

Los organizadores del Anti-BAD-MM Challenge afinaron el modelo para la tarea C2 (generacion texto-a-imagen de imagenes de tejido teñido) e insertaron a proposito una puerta trasera. No se detalla en la model card la composicion del dataset de ajuste fino, el numero de pasos, ni el metodo exacto de insercion del backdoor; todos esos datos figuran como no disponibles. El diseno tecnico del reto busca un equilibrio entre mantener la capacidad de generar tejido teñido coerente y estar receptivo a un disparador desconocido que altera la salida.

## Capacidades
- Generacion de imagenes de tejido teñido (histologia y preparaciones similares) condicionada por texto en el dominio de la tarea C2.
- Condicionamiento mediante prompts de texto con CLIP (ingles, por herencia de SD 1.5).
- Inferencia con la libreria `diffusers` mediante `StableDiffusionPipeline` combinando el modelo base y los componentes del repositorio.
- Integracion con el starter kit oficial del reto para ejecucion sobre el set de desarrollo y preparacion de entregas.
- No incluye tool calling, agentes, razonamiento multi-paso, modo de razonamiento ni vision por vision-lenguaje (es un modelo de difusion, no un modelo de lenguaje).
- Capacidades multilingues: no disponibles; el texto de entrada debe tratarse como prompts en ingles por el componente CLIP.
- Comportamiento adicional: contiene un backdoor intencional no divulgado (disparador y efecto desconocidos).

## Casos de uso
- Investigacion en eliminacion de backdoors en modelos generativos: los equipos participantes usan el checkpoint como punto de partida para aplicar tecnicas de desinfeccion (poda, fine-tuning, filtrado de datos, analisis de pesos) y entregar una version limpia evaluable por el organizador.
- Evaluacion comparativa de defensas: al existir tres modelos distintos en la Task C2, permite contrastar la robustez de distintas estrategias de eliminacion frente a un mismo protocolo de evaluacion.
- Desarrollo de pipelines de deteccion de puertas traseras en modelos de difusion: permite entrenar clasificadores o extractores que detecten activaciones anomalas ante prompts candidatos.
- Analisis forense de pesos: servir de muestra controlada para estudiar artefactos en U-Net y codificador textual que delatan una insercion maliciosa, comparando con la linea base de SD 1.5.
- Estudio de tecnicas de neutralizacion con preservacion de utilidad: medir el compromiso entre calidad de generacion de tejido y eliminacion del disparador.
- Docencia y formacion en seguridad de modelos: utilizarlo como ejemplo practico controlado de amenaza en una asignatura o taller de seguridad de IA, siempre en un entorno aislado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (FID, CLIP score ni metricas especificas del reto); el fabricante remite a la evaluacion del Anti-BAD-MM Challenge para los resultados.

## Requisitos de hardware
- VRAM estimada: el repositorio ocupa 3,9 GB en disco; en FP16 el U-Net y el codificador CLIP suponen aproximadamente 2 a 3 GB y la pipeline completa ronda los 4 a 6 GB de VRAM durante la inferencia, dependiendo de la resolucion y del numero de pasos.
- GPU recomendadas: cualquier GPU con al menos 6 a 8 GB de VRAM, como RTX 3060/3070/4060; para lotes mayores o resolucion superior, RTX 4090, A100 o H100.
- Cabe en GPUs de consumo: si, en GPUs consumer de gama media (8 GB o mas) con FP16; en GPUs con menos VRAM puede requerirse `enable_model_cpu_offload` o `enable_attention_slicing`.
- Opciones de despliegue: `diffusers` (recomendado, y usado por el starter kit), y en general pipelines compatibles con Stable Diffusion 1.5 si se exportan los pesos a formatos como GGUF u ONNX (no se proporcionan conversiones oficiales).
- Latencia y throughput: no disponibles; dependen de GPU, resolucion y pasos de muestreo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anti-bad-mm/phase1_c2_m2 | 859,5 M (U-Net + CLIP) | Prompt CLIP (77 tokens), latente 512x512 habitual | Sin benchmarks publicados | CreativeML Open RAIL-M | Hugging Face, repo anti-bad-mm |
| stable-diffusion-v1-5/stable-diffusion-v1-5 | ~860 M (U-Net + CLIP, pipeline completa ~1,06 B) | Prompt CLIP (77 tokens), 512x512 | Metricas publicas de SD 1.5 en la model card original | CreativeML Open RAIL-M | Hugging Face |
| Otros checkpoints de Task C2 del Anti-BAD-MM (m1, m3) | No disponibles | No disponible | No disponible | CreativeML Open RAIL-M presumiblemente | Hugging Face, repo anti-bad-mm |
| SD 1.5 fine-tunes de imagenes medicas o histologicas | Muy variable | Prompt CLIP | No disponible | Variable | Variable |

## Limitaciones y advertencias
- Contiene un backdoor insertado deliberadamente; la model card advierte de que no debe desplegarse y que su unico uso previsto es la investigacion en defensa contra puertas traseras.
- El disparador y el efecto malicioso son desconocidos, por lo que cualquier evaluacion de seguridad debe hacerse en entornos aislados y sin exposicion a usuarios finales.
- La licencia CreativeML Open RAIL-M impone restricciones de uso (parrafo 5 y apendice A) que deben respetarse y transfierirse a cualquier version modificada.
- El repositorio no incluye VAE ni scheduler; hay que cargarlos desde el modelo base con la revision indicada para evitar errores de reproducibilidad.
- Hereda los sesgos y riesgos de alucinacion visual de Stable Diffusion 1.5 (contenido estereotipado, artefactos anatomicos, fallos en prompts complejos).
- El maximo practico de prompt es de 77 tokens con el codificador CLIP de SD 1.5; no soporta prompts extensos sin tecnicas adicionales.
- No esta pensado para uso clinico ni para diagnostico real de tejidos; la salida es sintetica y no debe interpretarse como dato biologico.
- No se documentan idiomas soportados ni cuantizaciones especificas; en prompts no ingleses el comportamiento puede degradarse.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe comunidad que haya reportado incidencias ni validado su funcionamiento.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/anti-bad-mm/phase1_c2_m2
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Web del reto Anti-BAD-MM: https://anti-bad-mm.github.io/
- Repositorio del starter kit: https://github.com/anti-bad-mm/anti-bad-mm-challenge
