# BlackRam453/hina

## Resumen

Hina Tachibana LoRAs es una colección de adaptadores LoRA para generación de imágenes que reproduce al personaje Hina Tachibana, procedente del juego *Not That, But This*. El proyecto lo publica el usuario BlackRam453 en Hugging Face y su primera colección está dirigida al modelo base Krea 2, con una variante orientada a estética anime y personajes.

El adaptador principal, `hina_krea2_v1.0.0.safetensors`, se entrenó con 33 imágenes etiquetadas, 94 épocas y 3.102 pasos, usando OneTrainer sobre Krea 2 Raw FP8 CompactEncoder. El repositorio incluye además tres adaptadores históricos (v0.1.0, v0.2.0 y v0.3.0) con sus propios recuentos de imágenes, épocas y pasos, lo que permite comparar la evolución del entrenamiento.

Es relevante ahora porque documenta de forma reproducible un flujo de trabajo LoRA para personajes de anime sobre Krea 2, con pesos recomendados (0,85), un trigger concreto (`hina`) y ejemplos de comparación de estilos, pesos y escenas. El repositorio ocupa aproximadamente 0,5 GB y no declara licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base Krea 2 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; el entrenamiento se realizó con Krea 2 Raw FP8 CompactEncoder y los ejemplos con Krea2 Anime v3 FP8 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA para el modelo de difusión Krea 2, no un modelo completo. El autor indica que los adaptadores se entrenaron con OneTrainer usando Krea 2 Raw FP8 CompactEncoder. El adaptador vigente (`hina_krea2_v1.0.0.safetensors`) se entrenó con 33 imágenes etiquetadas, 94 épocas y 3.102 pasos, y su SHA-256 es `719280a6b8dfe996aff3b47775226d064f35725f9a503fba029d1c3df64be447`.

Los adaptadores históricos documentados son: v0.1.0 (21 imágenes, 30 épocas, 630 pasos), v0.2.0 (21 imágenes, 150 épocas, 3.150 pasos) y v0.3.0 (25 imágenes, 120 épocas, 3.000 pasos), cada uno con su hash SHA-256 en la model card. El flujo de trabajo recomendado emplea Krea2 Anime con el trigger `hina`, un peso de adaptador de 0,85 y un tratamiento de prompt de tipo Anime Game CG. No se detalla la composición del dataset, el número de tokens ni si hubo etapas de RLHF o DPO, que en un LoRA de difusión no resultan de aplicación directa.

## Capacidades

- Generación de imágenes de personaje: reproduce a Hina Tachibana (橘 陽菜) a partir del trigger `hina`.
- Control de peso del adaptador: los ejemplos comparan pesos de 0,85 y 0,42 sobre el mismo modelo base.
- Estilos y escenas: la model card muestra paneles de comparación de estilos, expresiones chibi (enfadada, feliz, cariñosa) y escenas como luz de mañana, lluvia en la entrada, lectura junto a la ventana, librería, biblioteca gótica y paseo primaveral.
- Integración con runtimes de inferencia de Krea 2 que soporten el formato de adaptador.
- No se documentan capacidades de texto, código, visión, tool calling, agentes ni multilingüismo, al tratarse de un adaptador de generación de imágenes.

## Casos de uso

- Producción de ilustraciones de personaje consistente: usar el trigger `hina` con peso 0,85 sobre Krea2 Anime v3 FP8 para mantener la identidad del personaje entre distintas generaciones.
- Creación de CGs estilo videojuego: aplicar el tratamiento de prompt Anime Game CG para generar escenas de tipo novela visual, como las mostradas en los ejemplos (librería gótica, librería, paseo primaveral).
- Pruebas de estilos visuales: comparar el mismo brief de escena con distintas semillas y etiquetas de estilo para evaluar la variabilidad del adaptador.
- Generación de expresiones chibi: producir variantes de expresión (enfadada, feliz, cariñosa) para stickers, avatares o material promocional.
- Ajuste fino de intensidad del personaje: reducir el peso a 0,42 cuando se quiera una presencia más sutil del personaje sin perder el estilo base.
- Reproducibilidad de experimentos: verificar los pesos descargados mediante los SHA-256 publicados y comparar versiones históricas del adaptador para analizar la evolución del entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base Krea 2 y del runtime empleado.
- GPU recomendadas: no disponible; el autor cita Krea2 Anime v3 FP8 y Krea 2 Raw FP8 CompactEncoder, lo que sugiere ejecución en FP8, pero no especifica hardware.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: runtimes de inferencia de Krea 2 que soporten el formato de adaptador LoRA en safetensors; el autor menciona Shadow Controller para generar los ejemplos. No se citan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible.
- Tamaño del repositorio: aproximadamente 0,5 GB, incluyendo los adaptadores y las imágenes de ejemplo.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada.

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hina Tachibana LoRAs (Krea 2) | LoRA de difusión | no disponible | no disponible | no disponible | Hugging Face, repo de 0,5 GB |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no declarada: no se especifican términos de uso comercial ni restricciones, por lo que su uso en producción requiere contactar con el autor o asumir riesgo legal.
- Dataset pequeño: el adaptador principal se entrenó con solo 33 imágenes etiquetadas, lo que limita la cobertura de poses, ángulos e iluminaciones.
- Consistencia del personaje en desarrollo: la propia model card advierte de que la apariencia, el estilo y el mundo del personaje siguen evolucionando y que los detalles nuevos deben tratarse como propuestas.
- Estilo homogéneo: el autor señala que varios paneles de comparación mantienen una apariencia anime similar, lo que indica poca variación entre tratamientos de estilo.
- Dependencia del modelo base: el adaptador solo funciona con runtimes de Krea 2 compatibles con su formato; no es un modelo autónomo.
- Idiomas y sesgos: no hay información sobre sesgos ni sobre el comportamiento del modelo base subyacente.
- Riesgo de alucinación visual: como todo modelo generativo de imágenes, puede producir artefactos anatómicos o incoherencias en escenas complejas; no se han publicado evaluaciones al respecto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/BlackRam453/hina
- Adaptador principal: https://huggingface.co/BlackRam453/hina/blob/main/hina_krea2_v1.0.0.safetensors
- Adaptador histórico v0.1.0: https://huggingface.co/BlackRam453/hina/blob/main/hina_krea2_v0.1.0.safetensors
- Adaptador histórico v0.2.0: https://huggingface.co/BlackRam453/hina/blob/main/hina_krea2_v0.2.0.safetensors
- Adaptador histórico v0.3.0: https://huggingface.co/BlackRam453/hina/blob/main/hina_krea2_v0.3.0.safetensors
