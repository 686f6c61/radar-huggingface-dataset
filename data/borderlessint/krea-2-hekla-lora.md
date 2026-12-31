# borderlessint/Krea-2-Hekla-LoRA

## Resumen

Krea-2-Hekla-LoRA es un adaptador LoRA de texto a imagen publicado por borderlessint sobre el modelo base krea/Krea-2-Turbo (relación de adaptador). Su función es fijar la identidad de un personaje original y ficticio, Hekla, una mujer adulta de cabello largo, liso y blanco platino, cejas y pestañas rubias claras y ojos oscuros, mediante una única palabra de activación: `heklasint`. El repositorio ocupa 0,4 GB e incluye dos ficheros de pesos en formato safetensors: 138 MB para MOSS Image y 218 MB para Krea 2 (V1).

El modelo resuelve el problema de la consistencia de personaje en generación fotorrealista: permite reutilizar el mismo rostro y peinado en escenas, expresiones e iluminaciones distintas sin reentrenar. Se distribuye con licencia sint-fyi-model-license, etiqueta `not-for-all-audiences` y restricción explícita a personas adultas ficticias, por lo que su uso comercial y su publicación requieren revisar los términos del autor.

Es relevante ahora porque el ecosistema de LoRA sobre difusión sigue siendo la vía de menor coste para personalización de personajes, y este adaptador documenta una receta de inferencia concreta (Krea 2 Turbo, 10 pasos, CFG 1, Euler, 1024x1280) con pesos y prompts de ejemplo, lo que facilita la reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusión texto a imagen; arquitectura del modelo base no disponible |
| Parametros totales | No disponible (tamaño de ficheros: 138 MB MOSS y 218 MB Krea 2) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no aplica a un modelo de difusión; el condicionamiento es el prompt de texto) |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en safetensors (el autor menciona peso de LoRA 1.0 y 0.9 con otros LoRA apilados) |
| Idiomas soportados | No disponibles (los prompts de ejemplo están en inglés) |
| Licencia | sint-fyi-model-license (campo `license: other`, fichero LICENSE.md) |
| Formato de pesos | safetensors (krea-2-hekla_moss.safetensors y krea-2-hekla_v1.safetensors) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA, no de un modelo completo: se carga sobre krea/Krea-2-Turbo (relación `adapter`) y, en su variante MOSS, sobre MOSS Image. La model card indica que el adaptador se entrenó sobre Krea 2 Raw y se probó en Krea 2 Turbo con 10 pasos de muestreo, CFG 1, muestreador Euler y resolución 1024x1280. No se especifican el rango del LoRA, la tasa de aprendizaje, el número de pasos de entrenamiento, el tamaño del dataset ni la composición de las imágenes de entrenamiento.

La innovación práctica documentada es el uso de una única palabra de activación (`heklasint`) y de un estilo de prompt estructurado para vídeo con guion temporal por segmentos (0 a 2 s, 2 a 4 s, 4 a 5 s), además de la distribución de dos ficheros distintos según el modelo base destino (MOSS Image y Krea 2). No hay información sobre RLHF, DPO ni otras técnicas de alineación.

## Capacidades

- Generación de imágenes fotorrealistas de un personaje femenino adulto ficticio consistente (rostro, cabello blanco platino, cejas y pestañas claras, ojos oscuros con párpado marcado, piel porcelana, pendientes pequeños de plata).
- Control de expresión facial mediante instrucciones explícitas en el prompt (sonrisa, gesto de gruñido, sorpresa); sin instrucción de expresión mantiene rostro neutro.
- Composición de escena: retrato en primer plano, plano medio, cuerpo entero, interiores, exteriores, iluminación cálida o escena nocturna con neón.
- Generación de clips de vídeo con prompt con marcas temporales, según los ejemplos de la model card (mp4 de 5 s con cámara bloqueada y movimiento natural).
- Integración con otros LoRA: el autor indica que el peso baja a 0,9 cuando se apilan otros adaptadores.
- Compatibilidad con ComfyUI (carpeta `models/loras`) y con la librería diffusers.
- Generación online sin instalación a través de la página de Civitai del autor.
- No se documentan capacidades de texto, código, razonamiento, tool calling ni agentes: es un modelo texto a imagen.

## Casos de uso

- Ilustración de personaje para narrativa seriada: mantener el mismo rostro de Hekla en capítulos, portadas y escenas distintas usando `heklasint` con peso 1.0 y variando solo el entorno, lo que evita inconsistencias entre entregas.
- Producción de retratos de estudio: generar primeros planos sobre fondo gris neutro con luz suave y uniforme, útiles como fichas de personaje o material de referencia para otros artistas.
- Escenas cinematográficas de ambiente nocturno: prompts con lluvia, neón rosa y azul y reflejos en el pavimento para piezas de estilo urbano; el adaptador conserva la identidad incluso con iluminación de color intensa.
- Clips cortos de vídeo con dirección temporal: los prompts con desglose por segundos permiten generar tomas de 5 s con cámara fija y una progresión de expresión controlada, aptas para pruebas de concepto o animáticas.
- Prototipado rápido de material editorial: generación online en Civitai para validar ideas de portada antes de invertir en un render final en local.
- Integración en pipelines de ComfyUI: encadenar el LoRA con otros adaptadores de estilo (a peso 0,9) para flujos de trabajo de ilustración con identidad fija y estética variable.
- Personalización de escritorio o avatares: el autor menciona un uso de escritorio con la modelo respondiendo a la hora del día y a la música, lo que apunta a casos de interfaz personal o fondos de pantalla animados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente documenta ajustes de inferencia validados por el autor: 10 pasos, CFG 1, muestreador Euler, resolución 1024x1280, peso de LoRA 1.0 y semilla 101 en los ejemplos.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Depende del modelo base (Krea-2-Turbo o MOSS Image), no del LoRA, que solo añade 138 MB (MOSS) o 218 MB (Krea 2) de pesos.
- GPU recomendadas: no disponibles. La model card no indica hardware de referencia.
- Cabe en GPU de consumo: no disponible como dato confirmado; al tratarse de un LoRA sobre un modelo de difusión con resolución 1024x1280, el requisito real lo marca el modelo base, no el adaptador.
- Opciones de despliegue: ComfyUI (copiar el fichero a `models/loras` y cargarlo sobre MOSS Image o Krea 2), librería diffusers, y generación online en Civitai sin instalación.
- Latencia y throughput: no disponibles. Solo se conoce el coste de muestreo declarado: 10 pasos con CFG 1, que es un ajuste de bajo número de pasos típico de modelos turbo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Krea-2-Hekla-LoRA (borderlessint) | LoRA de personaje sobre Krea-2-Turbo | No disponible (138 MB / 218 MB de pesos) | No aplica | Sin benchmarks publicados; 10 pasos, CFG 1, Euler | sint-fyi-model-license (otros) | Hugging Face y Civitai |
| krea/Krea-2-Turbo | Modelo base de difusión texto a imagen | No disponible | No aplica | No disponible en la información | No disponible | Referenciado como base_model |
| MOSS Image | Modelo base alternativo soportado | No disponible | No aplica | No disponible | No disponible | Citado en tags y ficheros |
| Otros LoRA de personaje | Adaptadores de identidad | No disponible | No aplica | No disponible | Variables | No disponible |

No se dispone de datos de benchmarks ni de especificaciones de los modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Contenido para adultos: el modelo lleva la etiqueta `not-for-all-audiences` y la model card exige uso exclusivo con personas adultas ficticias; prohíbe representar personas reales o menores de 18 años.
- Licencia restrictiva: sint-fyi-model-license con `license: other`; hay que leer LICENSE.md antes de cualquier uso comercial o de redistribución.
- Riesgo de pérdida de identidad en poses concretas: el autor advierte de que, tumbada y vista desde arriba, el personaje puede perder el cabello; la solución indicada es escribir explícitamente "white-blonde hair" en el prompt.
- Expresión neutra por defecto: si no se pide una expresión, el rostro se mantiene serio, lo que puede no ser deseado en escenas dinámicas.
- Dependencia del modelo base: el adaptador no funciona de forma aislada y su rendimiento depende de Krea 2 o MOSS Image; además, se entrenó en Krea 2 Raw y se probó en Krea 2 Turbo, por lo que otros modelos base pueden degradar el resultado.
- Interacción con otros LoRA: el autor recomienda bajar el peso a 0,9 al apilar adaptadores, señal de que pesos altos pueden saturar el estilo.
- Sesgos: no hay información sobre sesgos demográficos del adaptador ni del modelo base.
- Alucinación y artefactos: no se documentan tasas de fallo ni evaluaciones de calidad; el repositorio tiene 4 descargas y 0 likes, por lo que no existe validación comunitaria extensa.
- Idiomas: no se especifican; todos los ejemplos están en inglés y no hay evidencia de soporte de prompts en castellano.

## Enlaces

- Hugging Face: https://huggingface.co/borderlessint/Krea-2-Hekla-LoRA
- Página de Civitai con muestras y recetas: https://civitai.red/models/3028178
- Vídeo de demostración en YouTube: https://www.youtube.com/watch?v=0xOBfT0njdg
- Modelo base: krea/Krea-2-Turbo (referenciado en la model card, sin URL completa en la información disponible)
- Licencia: LICENSE.md en el repositorio de Hugging Face
