# leinops/WAN2.2-TI2V-16B-Uncensored-GGUF.MLX

## Resumen

WAN2.2-TI2V-16B-Uncensored-GGUF.MLX es un paquete de pesos cuantizados del modelo de generación de vídeo Wan 2.2 difundido por el usuario leinops, derivado del proyecto Phr00t/WAN2.2-14B-Rapid-AllInOne (versión Uncensored V10) a su vez basado en la familia Wan 2.2 de Wan-AI. El modelo original es un sistema de difusión para vídeo que cubre dos tareas: texto-a-vídeo (T2V) e imagen-a-vídeo (I2V) bajo la etiqueta TI2V.

El repositorio se anuncia como "Wan 2.2 TI2V 17B Uncensored", pero los metadatos del Hub registran 16.394.878.784 parámetros (unos 16,4 mil millones), por lo que la denominación "17B" del README no coincide exactamente con el recuento publicado. Ocupa 78,8 GB e incluye ficheros en formato etiquetado como "GGUF.MLX", pensado para cargarse en ComfyUI con un nodo cargador compatible. Su relevancia práctica es limitada: el repositorio no incluye tarjeta de modelo propia, no tiene descargas ni valoraciones registradas, y la documentación disponible procede del proyecto base.

Al tratarse de una derivación "uncensored", se eliminan o relajan los filtros de contenido del modelo original, lo que lo orienta a usos creativos sin restricciones y lo marca con la etiqueta not-for-all-audiences. La licencia declarada es Apache 2.0, heredada del proyecto base.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusión para vídeo de la familia Wan 2.2; sin detalle del bloque interno en la información) |
| Parametros totales | 16.394.878.784 (según metadatos del Hub; el README menciona "17B") |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; no aplica en el sentido habitual) |
| Tipos de cuantizacion | Paquete cuantizado en formato etiquetado como "GGUF.MLX"; niveles concretos no disponibles |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF (etiqueta combinada "GGUF.MLX") |

## Arquitectura y entrenamiento

No hay información sobre la arquitectura interna ni sobre el proceso de entrenamiento en la documentación disponible: la tarjeta del repositorio se limita a describir el flujo de uso (T2V e I2V), los ajustes de muestreo recomendados y la compatibilidad de LoRA. Por herencia del proyecto base se sabe que la familia Wan 2.2 agrupa modelos de generación de vídeo mediante difusión, pero no se publican en esta ficha detalles sobre número de bloques, mecanismos de atención, dataset, número de tokens o uso de RLHF/DPO.

Las únicas innovaciones o guías técnicas accesibles son operativas: el proyecto upstream recomienda sampler euler_a con scheduler beta, CFG 1.0 y 4 pasos como punto de partida (el "4-step" sugiere destilación o destilación agresiva por trayectoria, aunque no se confirma en la información). Además, se reporta compatibilidad "generalmente buena" con LoRAs de WAN 2.1 y de WAN 2.2 low-noise, y se desaconsejan los LoRAs de WAN 2.2 high-noise para esta fusión.

## Capacidades

- Generación texto-a-vídeo: produce clips a partir de un prompt en inglés que describe sujeto, entorno, acción y movimiento de cámara.
- Generación imagen-a-vídeo: toma una imagen de entrada y un prompt de movimiento y genera una clip animada.
- Integración con ComfyUI: se publica con el flujo de trabajo propio del proyecto y requiere un nodo cargador compatible con GGUF.MLX; no se asegura que funcione con un cargador estándar de checkpoints de ComfyUI.
- Compatibilidad de LoRA: acepta LoRAs de WAN 2.1 y de WAN 2.2 low-noise (según notas del proyecto base), aunque la propia tarjeta advierte de que debe probarse con el flujo exacto de esta versión.
- Filtros de contenido relajados ("uncensored"), con etiqueta not-for-all-audiences.
- Soporte de tool calling, agentes, razonamiento multi-paso y capacidades multilingües: no disponibles (no aplica a este tipo de modelo; idioma declarado: inglés).

## Casos de uso

- Creación de clips cortos para redes sociales: generar vídeos de pocos segundos a partir de prompts descriptivos en inglés, usando el ajuste recomendado (euler_a, beta, CFG 1.0, 4 pasos) para una iteración rápida en ComfyUI.
- Previsualización de guiones y storyboards: convertir una idea escrita o un frame fijo en una animación de prueba para validar plano, acción y cámara antes de rodar o producir en 3D.
- Animación de fotografía o ilustración: usar la ruta imagen-a-vídeo para añadir movimiento a una imagen de entrada (paralaje, cámara, cambios ambientales) y ahorrar trabajo de renderizado manual.
- Explotación artística sin filtros: contenido creativo con temáticas que los modelos censurados rechazan, asumiendo la responsabilidad legal y ética del resultado (etiqueta not-for-all-audiences).
- Prototipado de efectos visuales y anuncios: generar variantes de un plano con distintos prompts, resoluciones y número de frames para comparar opciones creativas antes de una producción mayor.
- Investigación sobre adaptación con LoRA: probar LoRAs de WAN 2.1 o WAN 2.2 low-noise sobre esta fusión y estudiar su efecto en el vídeo generado.
- Pruebas de pipelines de vídeo en ComfyUI: validar la carga de ficheros GGUF.MLX con nodos personalizados y evaluar el consumo de memoria en distintos niveles de cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 78,8 GB, por lo que los ficheros de 16,4 mil millones de parámetros en precisión de diffusers ocupan aproximadamente 32 GB, más los componentes auxiliares (codificador de texto, VAE, etc.) que no se detallan.
- No se especifica VRAM mínima por nivel de cuantización; depende del fichero GGUF.MLX elegido y del runtime. Ningún valor está confirmado en la información.
- No se indican GPU recomendadas ni se confirma que quepa en tarjetas de consumo; los formatos MLX están orientados a Apple Silicon y los GGUF a GPUs con cargador compatible, pero no hay cifras publicadas.
- Opciones de despliegue documentadas: ComfyUI con nodo cargador compatible con GGUF.MLX. No se mencionan vLLM, llama.cpp, TGI ni Ollama (no aplicables a un modelo de difusión de vídeo).
- Latencia y throughput estimados: no disponibles. La tarjeta indica únicamente que velocidad y memoria dependen del hardware, el runtime y el formato.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WAN2.2-TI2V-16B-Uncensored-GGUF.MLX (este) | 16.394.878.784 | Texto-a-vídeo e imagen-a-vídeo | no aplica | Apache 2.0 | Hub (0 descargas) |
| Phr00t/WAN2.2-14B-Rapid-AllInOne (base) | no disponible (nombre 14B) | Texto-a-vídeo e imagen-a-vídeo con LoRAs | no aplica | no disponible | Hub |
| Resto de la familia Wan 2.2 (Wan-AI) | no disponible | Texto-a-vídeo e imagen-a-vídeo | no aplica | no disponible | Hub |

No se dispone de datos de rendimiento para comparar; las diferencias documentadas se limitan a la denominación de parámetros (el modelo base indica 14B y este paquete 17B según la tarjeta, aunque el Hub cuenta 16,4 mil millones).

## Limitaciones y advertencias

- El resultado depende del prompt, la imagen de entrada, la resolución, el número de frames y los ajustes de generación; no hay garantía de calidad consistente.
- La compatibilidad de LoRA no está garantizada entre variantes de WAN: la tarjeta recomienda desconfiar de los LoRAs de WAN 2.2 high-noise con esta fusión.
- El formato GGUF.MLX depende de un cargador específico; un cargador estándar de checkpoints de ComfyUI puede no funcionar.
- "Uncensored": filtros de seguridad relajados, etiqueta not-for-all-audiences. Riesgo legal y ético en usos concretos; no apto para flujos de producción con contenido sensible.
- Idioma declarado únicamente inglés; prompts en otros idiomas no tienen soporte confirmado.
- Riesgo de alucinación visual y artefactos de movimiento: no se publican métricas, pero todo modelo de difusión de vídeo puede generar anatomía, físicas o motivos inconsistentes.
- Repositorio sin descargas ni valoraciones y sin tarjeta de modelo propia: la documentación procede del proyecto base y puede no reflejar exactamente esta fusión.
- Licencia Apache 2.0 heredada, pero la cadena de modelos base (Wan 2.2 y Phr00t) debería revisarse antes de uso comercial.
- El nombre "17B" del README no coincide con los 16.394.878.784 parámetros registrados en el Hub.

## Enlaces

- Repositorio: https://huggingface.co/leinops/WAN2.2-TI2V-16B-Uncensored-GGUF.MLX
- Modelo base: https://huggingface.co/Phr00t/WAN2.2-14B-Rapid-AllInOne
- Ficheros del modelo base: https://huggingface.co/Phr00t/WAN2.2-14B-Rapid-AllInOne/tree/main
- ComfyUI (GitHub): https://github.com/comfyanonymous/ComfyUI
- ComfyUI (documentación): https://docs.comfy.org/
- Comunidad Discord citada: https://discord.gg/nW6XkHmd3W
- Canal de YouTube citado: https://www.youtube.com/@frozennorthproductions
