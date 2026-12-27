# benANONYMOUS/WAN2.2-TI2V-16B-Uncensored-GGUF.MLX

## Resumen
WAN 2.2 TI2V 16B Uncensored GGUF.MLX es una distribución cuantizada del modelo de difusión de vídeo Wan 2.2, publicada por el usuario benANONYMOUS el 13 de diciembre de 2026. Se trata de una versión sin filtros de contenido ("uncensored") derivada del modelo base Phr00t/WAN2.2-14B-AllInOne, orientada a generar vídeo a partir de texto (text-to-video) y a partir de una imagen (image-to-video). El repositorio incluye pesos en formato GGUF y MLX en varias cuantizaciones para ejecutarse en ComfyUI.

El modelo cuenta con 16.394.878.784 parámetros (aproximadamente 16,4 mil millones), un tamaño de repositorio de 237,2 GB y licencia Apache 2.0. Los archivos están etiquetados como `not-for-all-audiences` y pensados para usuarios que necesitan menos censura en los resultados, con un tamaño suficientemente reducido (desde 6,4 GB en IQ1_M) como para ejecutarse en GPUs de consumo de 12-24 GB de VRAM o en Macs con 24 GB.

La relevancia de esta versión radica en su faceta práctica: es una distribución cuantizada y ajustada mediante LoRAs que permite ejecutar un modelo de vídeo de 17B en hardware de consumo, con un workflow de ComfyUI y unos ajustes de muestreo concretos (euler_a, beta, CFG 1.0, 4 pasos) heredados del modelo upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para video (familia Wan 2.2); arquitectura interna no detallada en la informacion disponible |
| Parametros totales | 16.394.878.784 (16,4B) |
| Parametros activos | No aplica / no disponible (no se indica MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (IQ1_M, Q3_K_XL, IQ3_M, Q5_K_XL); MLX (MLX3, MLX5); BF16 de referencia |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, MLX |

## Arquitectura y entrenamiento
El modelo pertenece a la familia Wan 2.2 (modelo de difusión para generación de vídeo) y soporta dos tareas: text-to-video e image-to-video. La versión aquí distribuida es la V10 "Uncensored", obtenida a partir del modelo base Phr00t/WAN2.2-14B-Rapid-AllInOne, que a su vez parece integrar LoRAs adaptados (el nombre "AllInOne" sugiere una fusión de componentes). La model card no detalla la arquitectura interna, el número de tokens de entrenamiento ni la composición del dataset.

La innovación técnica destacable es la disponibilidad de cuantizaciones GGUF y MLX capaces de reducir drásticamente el requisito de memoria (de BF16 a IQ1_M de 6,4 GB) manteniendo un equilibrio de calidad. La guía de muestreo de la versión upstream recomienda usar el sampler `euler_a` con scheduler `beta`, CFG 1.0 y 4 pasos, un ajuste que busca reducir coste computacional. La compatibilidad con LoRAs indica buena respuesta frente a LoRAs de WAN 2.1 y LoRAs de bajo ruido de WAN 2.2, y recomienda evitar LoRAs de alto ruido de WAN 2.2 en esta fusión.

## Capacidades
- Generación de vídeo a partir de texto (text-to-video).
- Generación de vídeo a partir de una imagen inicial (image-to-video).
- Control de movimiento y cambios en image-to-video mediante prompt.
- Ejecución local en ComfyUI con workflows específicos para este build.
- Cuantizaciones ligeras (IQ1_M, Q3_K_XL, IQ3_M, Q5_K_XL) y formatos MLX para Apple Silicon.
- Compatibilidad general con LoRAs de WAN 2.1 y WAN 2.2 low-noise (sujeta a pruebas).
- No soporta (según información disponible) tool calling, razonamiento multi-step ni capacidades de agente.
- Inglés como único idioma documentado.

## Casos de uso
- Generación rápida de vídeos conceptuales: usar text-to-video con prompts detallados (sujeto, entorno, acción y movimiento de cámara) para obtener clips preliminares en cuantizaciones ligeras como IQ1_M (6,4 GB, 12 GB VRAM).
- Animación de ilustraciones o bocetos: image-to-video permite tomar una imagen fija y describir el movimiento para generar animaciones cortas para presentaciones o redes sociales.
- Prototipado creativo en estudio: los workflows de ComfyUI permiten iterar con LoRAs de WAN 2.1 añadidas a la base, útil para estilos o personajes concretos.
- Exploración en Apple Silicon: las cuantizaciones MLX (MLX3 7,6 GB, MLX5 11,6 GB) permiten ejecutar el modelo en Macs con 24 GB de memoria unificada, sin GPU dedicada.
- Evaluación comparativa de cuantizaciones: un equipo de investigación puede ejecutar la misma petición con IQ1_M, IQ3_M, Q5_K_XL y MLX5 para analizar la degradación de calidad frente al coste de memoria.
- Generación de material sin filtros de contenido: para proyectos artísticos o de investigación que requieran prompts que otros modelos censuran, la versión Uncensored V10 ofrece una alternativa sin rechazo automático (con las implicaciones legales y éticas correspondientes).
- Integración en pipelines de producción creativa: mediante ComfyUI y scripts automatizados se puede invocar la generación desde texto o imagen bajo demanda en tiradas cortas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

| Cuantizacion | Tamano | BPW (modelo / base) | Hardware minimo |
|---|---:|---:|---|
| IQ1_M · GGUF | 6,4 GB | 3,12 / 1,75 | 12 GB VRAM |
| Q3_K_XL · GGUF | 8,7 GB | 4,23 / 3,50 | 16 GB VRAM |
| IQ3_M · GGUF | 9,7 GB | 4,73 / 3,06 | 16 GB VRAM |
| Q5_K_XL · GGUF | 11,8 GB | 5,74 / 5,54 | 24 GB VRAM |
| MLX3 · MLX | 7,6 GB | 3,69 / 3,50 | Mac con 24 GB |
| MLX5 · MLX | 11,6 GB | 5,66 / 5,50 | Mac con 24 GB |

- VRAM indicada por el autor incluye pesos y aproximadamente un 50 % de margen para activaciones, redondeado al siguiente escalón de GPU o Mac; es un suelo para clips cortos y baja resolución, ya que las activaciones crecen con resolución y número de fotogramas.
- No se incluyen el text encoder, el VAE ni los LoRAs que carga un workflow completo.
- Cabe en GPUs de consumo: IQ1_M en GPUs de 12 GB (RTX 3060 12 GB, RTX 4070), Q3_K_XL/IQ3_M en 16 GB (RTX 4060 Ti 16 GB, RTX 4080), Q5_K_XL en 24 GB (RTX 3090, RTX 4090); también en Macs con 24 GB para MLX.
- Opciones de despliegue: ComfyUI con nodos/cargadores compatibles con GGUF y MLX. La model card advierte que un cargador de checkpoint estándar de ComfyUI puede no soportar todos los archivos GGUF.MLX.
- Latencia y throughput: no disponibles; dependen de hardware, runtime y formato.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| WAN 2.2 TI2V 16B Uncensored (este) | 16,4B | No disponible | GGUF, MLX, safetensors | Apache 2.0 | Distribucion cuantizada y sin filtros |
| Phr00t/WAN2.2-14B-Rapid-AllInOne | No disponible (etiquetado como 14B) | No disponible | No disponible en la informacion | No disponible | Modelo base upstream con LoRAs rapidos |
| Wan 2.2 oficial (familia) | No disponible | No disponible | No disponible | No disponible | Referencia upstream de la familia |

No se dispone de datos de rendimiento ni de contexto para comparar cifras; la comparativa se limita a parámetros y formato documentados.

## Limitaciones y advertencias
- Etiqueta `not-for-all-audiences`: el modelo está ajustado para producir contenido sin filtrar, lo que puede generar material inapropiado; hay que controlar el contexto de uso y la responsabilidad legal.
- Sesgos conocidos: no documentados, pero al derivar de un modelo entrenado en datos web hereda sesgos de esa fuente.
- Riesgo de alucinación y artefactos visuales: la calidad depende del prompt, la imagen de entrada, la resolución, el número de fotogramas y los ajustes; la model card lo reconoce expresamente.
- Contexto e idioma: la etiqueta de idioma es solo inglés; prompts en otros idiomas pueden degradar el resultado.
- Licencia Apache 2.0: permite uso comercial, pero el autor no especifica si se aplica igualmente al modelo base Phr00t/WAN2.2-14B-Rapid-AllInOne; conviene verificar los términos del modelo upstream antes de producción.
- Compatibilidad de LoRAs no garantizada; los merge realizados sobre un 17B pueden responder de forma diferente a los LoRAs de 14B.
- Los ajustes de muestreo (euler_a, beta, CFG 1.0, 4 pasos) son puntos de partida; hay que validar con el workflow exacto de este build.
- GGUF.MLX es una etiqueta de formato no estándar; el soporte depende del cargador y del runtime concretos.
- Repositorio de 237,2 GB: la descarga y el almacenamiento requieren planificación.

## Enlaces
- Hugging Face: https://huggingface.co/benANONYMOUS/WAN2.2-TI2V-16B-Uncensored-GGUF.MLX
- Modelo base: https://huggingface.co/Phr00t/WAN2.2-14B-Rapid-AllInOne
- Archivos del modelo base: https://huggingface.co/Phr00t/WAN2.2-14B-Rapid-AllInOne/tree/main
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
- Discord del autor: https://discord.gg/nW6XkHmd3W
- YouTube del autor: https://www.youtube.com/@frozennorthproductions
