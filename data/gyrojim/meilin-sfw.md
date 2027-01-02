# gyrojim/meilin-sfw

## Resumen

`gyrojim/meilin-sfw` es un adaptador LoRA de tipo DreamBooth para generación de imágenes texto-a-imagen, entrenado sobre el modelo base `krea/Krea-2-Raw` y pensado para utilizarse con la variante `krea/Krea-2-Turbo`. Lo publica el usuario de Hugging Face `gyrojim` bajo licencia Apache 2.0, con un repositorio de 0,8 GB y etiquetado en la librería `diffusers` como `text-to-image` y `sd-lora`.

El adaptador incorpora un único concepto, invocado mediante el token de activación `Meilin`, y se limita a escenas fotorrealistas sencillas: interiores con superficies de madera, exteriores con césped y retratos de primer plano sobre fondo liso. No es un modelo autónomo, sino un delta de pesos que modifica el comportamiento del modelo base al cargarse sobre él.

Su relevancia es acotada: se trata de un LoRA de nicho, con cero descargas y cero valoraciones en el momento de la consulta, creado y actualizado el 1 de enero de 2027. Resulta útil como ejemplo de flujo DreamBooth-LoRA sobre la familia Krea 2 y para evaluar cómo se comporta un adaptador de concepto único con muestreo de 8 pasos y `guidance_scale=0.0` en la variante Turbo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (DreamBooth-LoRA) sobre un modelo de difusión texto-a-imagen Krea 2; arquitectura interna del modelo base no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de imagen; no aplica ventana de contexto textual) |
| Tipos de cuantizacion | no disponible; la model card emplea `torch.bfloat16` en el ejemplo de inferencia |
| Idiomas soportados | no disponible (el prompt del ejemplo está en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos de LoRA compatibles con `diffusers` (no se detalla si `safetensors`); tamano del repo 0,8 GB |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango entrenado mediante DreamBooth sobre `krea/Krea-2-Raw`, el modelo base de la familia Krea 2. No se especifica en la información disponible el rango del LoRA, qué módulos del transformer de difusión se adaptan, ni el número de parámetros entrenables. El adaptador se muestra funcionando sobre `krea/Krea-2-Turbo`, que es la variante destilada para pocos pasos de muestreo.

Tampoco se detallan el tamaño ni la composición del dataset de entrenamiento, el número de pasos, la tasa de aprendizaje ni si se aplicaron técnicas de regularización. La única información operativa es el token de activación `Meilin`, el uso de 8 pasos de inferencia con `guidance_scale=0.0` en los ejemplos y el sufijo `sfw` en el nombre del repositorio, que sugiere un filtrado de contenido para uso seguro en el conjunto de entrenamiento, aunque el autor no lo documenta explícitamente.

## Capacidades

- Generación de imágenes fotorrealistas a partir de texto mediante el pipeline `Krea2Pipeline` de `diffusers`.
- Aplicación de un concepto único (apariencia de "Meilin") mediante el token de activación `Meilin`.
- Composición de escenas simples: objetos sobre superficies de madera en interiores, exteriores con césped y primeros planos con fondo neutro.
- Integración directa con el ecosistema `diffusers` mediante `load_lora_weights`.
- Inferencia rápida: los ejemplos se generan con 8 pasos y `guidance_scale=0.0` sobre Krea 2 Turbo.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento; es un modelo exclusivamente de imagen.
- Capacidad multilingüe no documentada; los prompts de ejemplo están en inglés.

## Casos de uso

- Prototipado rápido de un personaje consistente: cargar el LoRA sobre Krea 2 Turbo y generar variaciones de "Meilin" en 8 pasos para maquetas de cómic, storyboard o fichas de personaje.
- Pruebas de concepto para estudios de diseño: evaluar si un LoRA de concepto único entrenado con DreamBooth mantiene coherencia facial en planos cercanos con fondo liso antes de invertir en un entrenamiento a mayor escala.
- Ilustración de materiales internos: generar fotografías ficticias de un personaje para documentación, presentaciones o material de formación, aprovechando la licencia Apache 2.0 para uso comercial.
- Investigación sobre adaptadores de bajo rango: usar este repositorio como caso de estudio reproducible de LoRA sobre Krea 2 RAW mostrado en Turbo, comparando el efecto del adaptador con y sin `guidance_scale`.
- Evaluación de pipelines de inferencia rápida: medir latencia y calidad con 8 pasos en Krea 2 Turbo frente a configuraciones con más pasos, usando un adaptador pequeño (0,8 GB) como carga adicional.
- Filtrado y moderación de contenido: analizar cómo el etiquetado `sfw` del adaptador afecta a las salidas generadas y verificar que no aparezcan contenidos no deseados al combinar prompt y token de activación.
- Generación de fondos neutros para composición: aprovechar la capacidad demostrada de primeros planos sobre fondo plano para crear recortes de personaje destinados a montajes posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador ocupa 0,8 GB en disco, pero requiere el modelo base Krea 2 Turbo o Krea 2 RAW para funcionar; el peso del base no está disponible en la información proporcionada.
- El ejemplo de la model card carga el pipeline en `bfloat16` sobre CUDA, lo que implica una GPU NVIDIA con soporte de bf16 (Ampere o posterior).
- VRAM exacta no disponible; depende íntegramente del tamaño del modelo base Krea 2, que no se detalla.
- GPUs recomendadas: no disponibles; por el uso de `bfloat16` y CUDA, son razonables A100, H100, RTX 4090 y RTX 3090, pero el dato no está documentado.
- Compatibilidad con GPU de consumo: no confirmada; requeriría conocer el tamaño del base Krea 2.
- Opciones de despliegue: `diffusers` mediante `Krea2Pipeline.from_pretrained(...)` seguido de `pipe.load_lora_weights("gyrojim/meilin-sfw")` y `pipe(..., num_inference_steps=8, guidance_scale=0.0)`.
- Latencia y throughput estimados: no disponibles; solo se indica el número de pasos empleado en los ejemplos (8).

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación consultada; no hay datos de otros LoRA sobre Krea 2 ni métricas comparativas publicadas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gyrojim/meilin-sfw | no disponible (LoRA; repo de 0,8 GB) | no aplica | no disponible | Apache 2.0 | Hugging Face, 0 descargas |
| krea/Krea-2-Raw (base) | no disponible | no aplica | no disponible | no disponible | Hugging Face (referenciado como base) |
| krea/Krea-2-Turbo (base usado en ejemplos) | no disponible | no aplica | no disponible | no disponible | Hugging Face (referenciado en la model card) |

## Limitaciones y advertencias

- Es un adaptador dependiente: no funciona sin `krea/Krea-2-Raw` o `krea/Krea-2-Turbo`; no se puede evaluar de forma aislada.
- Entrenado para un único concepto (`Meilin`); el comportamiento fuera del token de activación no está documentado y no se garantiza.
- El sufijo `sfw` no va acompañado de una descripción del proceso de filtrado; conviene validar las salidas antes de publicarlas.
- No hay información sobre sesgos del modelo base ni del dataset de entrenamiento del LoRA.
- El riesgo de alucinación visual (artefactos, manos distorsionadas, identificaciones falsas) no está medido; no se publican métricas.
- No se especifica el idioma de entrenamiento de los prompts; los ejemplos están en inglés y el rendimiento con prompts en castellano no está verificado.
- La licencia Apache 2.0 cubre el adaptador, pero las condiciones de uso del modelo base Krea 2 deben consultarse por separado antes de un despliegue comercial.
- Sin descargas ni valoraciones en el momento de la consulta; es un artefacto recién publicado y sin validación de la comunidad.
- No apto para tareas distintas de la generación de imágenes: no hace texto, código, razonamiento ni tool calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gyrojim/meilin-sfw
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Variante Turbo usada en los ejemplos: https://huggingface.co/krea/Krea-2-Turbo
- Biblioteca `diffusers`: https://github.com/huggingface/diffusers
