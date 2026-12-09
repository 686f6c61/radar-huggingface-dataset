# eslidiingz/ltx-2.5-mlx-q8

## Resumen

LTX-2.5 MLX int8 es una conversión cuantizada a int8 del modelo de generación de vídeo LTX-2.5 de Lightricks, empaquetada en formato MLX para su ejecución nativa en Apple Silicon. El repositorio, publicado por el usuario eslidiingz, es un espejo sin modificaciones (mismos hashes sha256) de la conversión realizada por dgrauet, pensado para que la aplicación de escritorio EzyClip Studio descargue los pesos y genere vídeos cortos en Macs con chip de Apple. No se trata de un modelo de lenguaje, sino de un modelo de difusión vídeo-texto que integra un codificador de texto derivado de Gemma 4.

El modelo hereda la licencia LTX-2.x Community License Agreement, que impone restricciones de uso basadas en ingresos anuales (a partir de 10 millones de dólares se requiere licencia comercial de Lightricks para cualquier uso que no sea no comercial). El repositorio ocupa 45,2 GB e incluye pesos en safetensors cuantizados a int8, sin la LoRA destilada opcional que sí está disponible en el repositorio original.

La relevancia de esta ficha es doble: por un lado documenta una de las pocas vías prácticas de ejecutar generación de vídeo de gran tamaño en hardware de consumo Apple; por otro, ilustra los riesgos de los espejos no oficiales (cero descargas, cero likes, autor sin historial verificable) y la necesidad de comprobar la procedencia antes de integrar pesos en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión vídeo-texto (LTX-2.5) con codificador de texto Gemma 4; conversión MLX |
| Parametros totales | no disponible (el nombre del LoRA upstream sugiere una variante de 22B, no confirmado para el modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (q8) sobre formato MLX |
| Idiomas soportados | no disponible |
| Licencia | LTX-2.x Community License Agreement (license: other) |
| Formato de pesos | safetensors (MLX, cuantizado int8) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de LTX-2.5 más allá de que se trata de un modelo de generación de vídeo de Lightricks con un codificador de texto basado en Gemma 4 (licencia Apache 2.0). La conversión realizada por dgrauet aplica cuantización int8 sobre los pesos originales y los adapta al formato MLX, lo que permite ejecutar la inferencia en Apple Silicon mediante la librería MLX en lugar de requerir CUDA. No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o ajuste por preferencias.

Sí se menciona la existencia de una LoRA destilada (`ltx-2.5-22b-distilled-lora-450-bf16.safetensors`) en el repositorio upstream, que no se incluye en este espejo. Esa LoRA sugiere un proceso de destilación para reducir pasos de muestreo, pero no se aportan detalles técnicos sobre el mismo. Tampoco hay información sobre innovaciones como decodificación especulativa o atención lineal en este modelo.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) en Macs con Apple Silicon.
- Generación de vídeos cortos, según el caso de uso declarado por la app EzyClip Studio.
- Codificación de prompts en lenguaje natural mediante el codificador Gemma 4.
- Ejecución local sin dependencia de servicios en la nube.
- No se documentan capacidades de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües específicas.
- No se documentan modos de pensamiento, visión, audio ni otras capacidades especiales.

## Casos de uso

- Generación de clips cortos para redes sociales en un Mac: el modelo permite crear vídeos breves a partir de descripciones textuales sin subir contenido a servidores externos, lo que resulta adecuado para creadores que trabajan con material sensible.
- Prototipado rápido de storyboards: un equipo de diseño puede generar borradores visuales de escenas a partir de guiones textuales antes de invertir en producción, aprovechando la ejecución local en Apple Silicon.
- Integración en aplicaciones de escritorio: EzyClip Studio descarga estos pesos para ofrecer generación de vídeo integrada, un escenario en el que el formato MLX y la cuantización int8 reducen los requisitos de memoria frente a los pesos en bf16.
- Pruebas de concepto de vídeo generativo en entornos sin GPU NVIDIA: equipos con Mac Studio o MacBook Pro pueden evaluar el modelo sin infraestructura CUDA, útil para investigación académica con hardware limitado.
- Generación de material de marketing de bajo coste: pequeñas empresas por debajo del umbral de ingresos de la licencia pueden producir clips promocionales sin coste de API, siempre que respeten las restricciones de uso.
- Educación y demostraciones técnicas: el repositorio sirve para ilustrar flujos de conversión y cuantización de modelos de difusión a MLX, aunque su escaso historial lo hace poco recomendable como referencia canónica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM equivalente: al tratarse de MLX, se usa memoria unificada del SoC Apple; el repositorio pesa 45,2 GB, por lo que se necesita un Mac con al menos 64 GB de memoria unificada para cargar los pesos con holgura.
- GPU recomendadas: chips Apple de gama alta (M2 Ultra, M3 Max, M4 Max o superiores); no aplica a GPU NVIDIA o AMD.
- ¿Cabe en GPU de consumo? Solo en Apple Silicon con memoria unificada suficiente; no es ejecutable en tarjetas gráficas discretas convencionales mediante este repositorio.
- Opciones de despliegue: librería MLX y el ecosistema ltx-2-mlx de dgrauet; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LTX-2.5 MLX int8 (este repo) | no disponible | no disponible | safetensors MLX int8 | LTX-2.x Community | Espejo no oficial, 0 descargas |
| dgrauet/ltx-2.5-mlx-q8 (upstream) | no disponible | no disponible | safetensors MLX int8 | LTX-2.x Community | Repositorio original de la conversión |
| Lightricks/LTX-2.5 | no disponible | no disponible | no disponible | LTX-2.x Community | Modelo oficial de Lightricks |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Es un espejo no oficial con cero descargas y cero likes; conviene verificar los hashes contra el repositorio de dgrauet antes de usarlo en producción.
- La licencia LTX-2.x Community impone restricciones de uso basadas en ingresos: entidades con al menos 10 millones de dólares anuales necesitan licencia comercial de Lightricks para usos no comerciales.
- Las restricciones de la Sección 4 y el Anexo A se aplican a cualquier uso de los archivos.
- No se incluye la LoRA destilada, por lo que el comportamiento puede diferir del flujo upstream que sí la utiliza.
- No hay información sobre sesgos, tasas de alucinación visual o limitaciones idiomáticas.
- El tamaño de 45,2 GB limita su uso a equipos con memoria unificada amplia; en Macs de 32 GB o menos probablemente no sea viable.
- Al ser un modelo de vídeo, los riesgos incluyen la generación de contenido sintético engañoso; no se documentan mecanismos de filtrado o moderación.
- No se especifican requisitos de atribución adicionales más allá de los indicados en la licencia y el NOTICE.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/eslidiingz/ltx-2.5-mlx-q8
- Repositorio upstream de la conversión: https://huggingface.co/dgrauet/ltx-2.5-mlx-q8
- Modelo oficial: https://huggingface.co/Lightricks/LTX-2.5
- Licencia LTX-2.x: https://github.com/Lightricks/LTX-2/blob/main/LICENSE-2_x
- Herramienta de conversión mlx-forge: https://github.com/dgrauet/mlx-forge
- Implementación ltx-2-mlx: https://github.com/dgrauet/ltx-2-mlx
- Sitio de Lightricks: https://www.lightricks.com/
