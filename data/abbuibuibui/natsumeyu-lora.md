# abbuibuibui/NatsumeYu-Lora

## Resumen

Natsume Yu LoRA es un adaptador de bajo rango (LoRA) no oficial para SDXL, entrenado sobre la base AutismMix Pony, que reproduce al personaje Natsume Yu de la obra *Can a Boy-Girl Friendship Survive?*. Lo publica el usuario abbuibuibui en Hugging Face y se distribuye bajo licencia CreativeML OpenRAIL-M. No es un modelo completo: requiere cargar los pesos sobre un checkpoint compatible de la familia Pony, concretamente AutismMix Pony o AutismMix Confetti, que fueron las bases usadas para entrenar y para renderizar las imágenes de muestra.

El adaptador se entrenó con 63 imágenes fijas, 2 repeticiones y 7 épocas, con rango 64 y alpha 32, lo que da un total de 329 pasos de optimización. El repositorio pesa 3,2 GB e incluye varias versiones parciales del entrenamiento (E1 a E7), de las cuales la recomendada es E6 con peso 1,0. El idioma de trabajo es fundamentalmente inglés y chino en la documentación, y el caso de uso es la generación de imágenes de personaje mediante prompts descriptivos en lenguaje natural.

Su relevancia ahora es limitada pero concreta: es un ejemplo reciente de LoRA de personaje para la línea Pony, con un flujo de trabajo muy documentado (prompt de disparo, prompt negativo, receta de muestreo, hash SHA-256 del archivo recomendado y aviso explícito de incompatibilidad con Illustrious y MOSS). No hay pipeline ni métricas de benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre difusión latente SDXL (linea Pony / AutismMix Pony) |
| Parametros totales | no disponible (adaptador LoRA de rango 64 y alpha 32; archivo recomendado de 456.523.820 bytes) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de imagen, sin contexto de texto) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento; no se documentan variantes cuantizadas) |
| Idiomas soportados | en, zh |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (estructura diffusers), en `autism_pony/` |

## Arquitectura y entrenamiento

Se trata de un LoRA de personaje para modelos de difusión de la familia SDXL, en concreto la rama AutismMix Pony. El adaptador se aplica sobre el checkpoint base y modifica las capas de atención de la U-Net; no se ha publicado información sobre si se entrenaron también módulos de texto. El entrenamiento se realizó con 63 imágenes fijas, 2 repeticiones, 7 épocas, rango 64 y alpha 32, con 329 pasos de optimizador. Las leyendas de entrenamiento son prosa en lenguaje natural y describen la identidad del personaje como pelo negro corto y despeinado y ojos marrones.

No hay información sobre la composición del dataset, la resolución de entrenamiento, el tipo de regularización ni el uso de técnicas como DPO o ajuste por recompensa. El repositorio contiene las iteraciones E1 a E6 numeradas (`yuu_natsume-000001` a `yuu_natsume-000006`) más un archivo sin numerar `yuu_natsume.safetensors` que corresponde a E7, descrito por el autor como no recomendado. La versión recomendada es E6 con peso 1,0 y SHA-256 `cfaa7ca1d456333edaee24c151cdeec7c85366ae5a3a2e0b7eba826bcb1fac48`.

La receta de muestreo documentada para las imágenes de muestra es 832×1216, sampler Euler a, 24 pasos, CFG 6 y CLIP skip 2. El prompt de disparo usa la cadena `score_9, score_8_up, score_7_up, source_anime, 1boy, solo, yuu_natsume` seguida de descripciones de pelo, ojos, plano y ropa. No existe un token de vestuario independiente: la ropa se describe en el prompt. El archivo está pensado únicamente para la línea AutismMix Pony; el autor advierte de que no debe cargarse en Illustrious ni en MOSS. Los archivos para WAI/Illustrious irían en la raíz del repositorio y los de MOSS en `moss/`, pero todavía no están publicados.

## Capacidades

- Generación de imágenes de personaje de Natsume Yu con prompts en inglés basados en descripciones de pelo, ojos, ropa y composición.
- Compatibilidad con el ecosistema SDXL en formato diffusers mediante adaptadores LoRA.
- Control de vestuario por descripción textual: blazer, camisa blanca, corbata a rayas, sudadera azul marino y variantes sin token de ropa.
- Estilización acorde a la línea Pony, con tokens de calidad `score_9`, `score_8_up` y `score_7_up`.
- Generación con prompts negativos específicos que excluyen otros personajes, pelo y ojos incorrectos y estilos fuera de la línea anime.
- No dispone de tool calling, function calling, capacidad de agentes ni razonamiento multi-paso: es un modelo de imagen, no de texto.
- No se documentan capacidades de visión, audio, vídeo ni thinking mode.

## Casos de uso

- Ilustración de fan art de personaje: el LoRA permite generar retratos y planos medios de Natsume Yu con consistencia de pelo negro despeinado y ojos marrones usando el prompt de disparo documentado.
- Creación de fichas de personaje consistentes: fijando la semilla y el prompt de identidad, se pueden producir variantes de vestuario (blazer, camisa blanca, sudadera) que mantienen rasgos faciales y color de pelo.
- Producción de viñetas o paneles: con 832×1216 y Euler a a 24 pasos se obtienen planos verticales aprovechables para tiras cómicas o portadas, siempre que se revise manualmente cada salida.
- Prototipado de prompts para proyectos de difusión: el repositorio sirve como referencia de receta (CFG 6, CLIP skip 2, negativos detallados) para calibrar pipelines sobre AutismMix.
- Comparación de iteraciones de entrenamiento: al conservar E1 a E7 es posible evaluar cómo evoluciona la fidelidad del personaje y elegir la versión que mejor encaje con un estilo concreto.
- Experimentación académica con LoRA de bajo rango: el caso documenta hiperparámetros concretos (rango 64, alpha 32, 329 pasos, dataset de 63 imágenes) útiles para estudiar el sobreajuste en adaptadores de personaje.
- Integración en flujos de trabajo de generación por lotes: el adaptador se carga en herramientas compatibles con LoRA de SDXL para producir catálogos de imágenes con un checkpoint base fijo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas cuantitativas como FID, CLIP score ni evaluaciones humanas; solo muestra cuatro imágenes de muestra generadas con E6 a peso 1,0.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador en aislamiento; al ser un LoRA sobre SDXL, los requisitos vienen determinados por el checkpoint base. Un SDXL completo en fp16 ocupa del orden de 6 a 7 GB de pesos, por lo que la inferencia suele requerir 8 a 12 GB de VRAM según resolución y precisión.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño del adaptador (456 MB en E6) y la base SDXL, sería razonable esperar ejecución en GPUs de gama alta de consumo y en aceleradores de datacenter, pero el autor no lo documenta.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; el archivo de 456 MB no es el cuello de botella, sino el checkpoint base.
- Opciones de despliegue: el repositorio está en formato diffusers con estructura de adaptador LoRA; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que además no aplican a modelos de difusión.
- Latencia y throughput: no disponibles. La receta de muestra fija 24 pasos con Euler a y CFG 6 a 832×1216, lo que da una referencia de coste por imagen, pero sin tiempos medidos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Natsume Yu LoRA (este) | LoRA sobre SDXL / AutismMix Pony | rango 64, alpha 32 (archivo recomendado de 456 MB) | no aplica | no disponible | creativeml-openrail-m | Hugging Face, 0 descargas, 0 likes |
| LoRA de personaje equivalente sobre Pony | LoRA de personaje | no disponible | no aplica | no disponible | variable según autor | no disponible |
| Adaptador de personaje sobre Illustrious | LoRA de personaje | no disponible | no aplica | no disponible | variable según autor | no disponible (el autor indica que en este repositorio aún no están los archivos de Illustrious) |

No se dispone de datos verificables de modelos comparables en la información proporcionada; las filas alternativas se dejan como no disponibles en lugar de inventar cifras.

## Limitaciones y advertencias

- Es un derivado no oficial hecho por un fan; los derechos del personaje y de la obra original pertenecen a sus titulares.
- Los archivos publicados solo funcionan con la línea AutismMix Pony. Cargarlos en Illustrious o en MOSS produce resultados incorrectos según el propio autor.
- El archivo sin numerar `autism_pony/yuu_natsume.safetensors` corresponde a E7 y no es la versión recomendada; hay riesgo de usar la iteración equivocada.
- El entrenamiento se hizo con solo 63 imágenes, por lo que es esperable sobreajuste y sensibilidad al prompt; no se documenta evaluación sistemática más allá de cuatro imágenes de muestra.
- No hay token de vestuario: si no se describe la ropa en el prompt, el resultado puede ser impredecible.
- Las leyendas están en inglés; el uso en otros idiomas no está validado aunque la ficha declare en y zh.
- Riesgo de alucinación de rasgos faciales, proporciones o detalles de vestuario propios de un modelo de difusión; el prompt negativo incluido mitiga parte de esto pero no lo elimina.
- La licencia CreativeML OpenRAIL-M impone restricciones de uso en su cláusula de uso responsable; conviene revisar las condiciones antes de un uso comercial o en producción.
- No hay métricas de rendimiento, latencia ni compatibilidad verificada con herramientas de despliegue.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia comunitaria de estabilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/abbuibuibui/NatsumeYu-Lora
- Documentación en chino mencionada por el autor: `./README_zh.md` dentro del repositorio
- Carpeta de pesos Pony: `./autism_pony/` dentro del repositorio
- Carpeta de imágenes de muestra: `./showcase_autism_pony/` dentro del repositorio
- Carpeta futura de MOSS (no publicada): `./moss/`
