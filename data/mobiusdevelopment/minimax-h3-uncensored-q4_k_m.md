# MobiusDevelopment/MiniMax-H3-Uncensored-Q4_K_M

## Resumen

MiniMax H3 Uncensored Q4_K_M es un paquete GGUF cuantizado del modelo de generación de vídeo con audio MiniMax H3, desarrollado originalmente por MiniMax y republicado por el usuario MobiusDevelopment. El paquete integra en un único conjunto el transformador de difusión FL2VA podado, un codificador de texto sin censura (Sakura) y los VAE de vídeo y audio, todo preparado para su ejecución con stable-diffusion.cpp. El modelo base cuenta con 20.111.438.744 parámetros y el repositorio ocupa 32,3 GB.

La relevancia de esta versión radica en que empaqueta todos los componentes necesarios para la inferencia en un solo repositorio, con instrucciones de uso concretas para `sd-cli`, y en que sustituye el codificador de texto original por una variante sin censura. Está orientado a la generación de vídeo a partir de texto con pista de audio asociada, en resoluciones modestas (640x384) y con pocos pasos de muestreo.

Se trata de un modelo de difusión para vídeo, no de un modelo de lenguaje, por lo que muchas de las especificaciones habituales de las fichas de LLM (longitud de contexto, tool calling, razonamiento multietapa) no aplican y se indican como no disponibles. La licencia es la MiniMax H3 Community License, con restricciones territoriales explícitas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (FL2VA) para texto a video con audio |
| Parametros totales | 20.111.438.744 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion, no de lenguaje) |
| Tipos de cuantizacion | Q4_K_M (transformer y text encoder); VAE en fp16 (video) y fp32 (audio) |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license (MiniMax H3 Community License Agreement) |
| Formato de pesos | GGUF (transformer y text encoder) y safetensors (VAE de video y audio) |

## Arquitectura y entrenamiento

El paquete se compone de cuatro artefactos: el transformador de difusión FL2VA podado en GGUF Q4_K_M (`minimax_h3_fl2va_pruned-Q4_K_M.gguf`), procedente de leejet/MiniMax-H3-GGUF; el codificador de texto Sakura sin censura en GGUF Q4_K_M de 14,05 GiB, procedente de webmp3/Sakura-MiniMax-H3-Uncensored-GGUF; y dos VAE, uno de vídeo en fp16 y otro de audio en fp32, procedentes de unsloth/MiniMax-H3-GGUF. Los archivos se han reempaquetado sin modificaciones para su uso con Daedalus.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. Tampoco se detalla la innovación arquitectónica interna del transformador FL2VA más allá de su función como modelo de difusión para generación conjunta de vídeo y audio. El proceso de cuantización Q4_K_M reduce el peso del transformer y del codificador de texto, mientras que los VAE se mantienen en precisión flotante para preservar la calidad de reconstrucción.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con resolución configurable, por ejemplo 640x384 según el ejemplo de uso.
- Generación de audio asociado al vídeo mediante el VAE de audio dedicado.
- Control del número de fotogramas (por ejemplo, 25 en el ejemplo) y de los pasos de muestreo (4 pasos con cfg-scale 1.0 en el ejemplo).
- Codificador de texto sin censura (Sakura), orientado a prompts que el codificador original podría rechazar.
- Ejecución del codificador de texto en CPU mientras el transformer se ejecuta en GPU, lo que reduce los requisitos de VRAM.
- Soporte de atención flash en el backend de difusión (`--diffusion-fa`).
- Salida en formato webm según el ejemplo de la model card.
- No se documentan capacidades de tool calling, agentes, razonamiento multietapa ni multilingüismo.

## Casos de uso

- Generación de clips cortos para prototipado creativo: con 25 fotogramas y 4 pasos de muestreo, el modelo permite iterar rápidamente sobre ideas visuales en resoluciones modestas como 640x384, adecuado para bocetos y pruebas de concepto.
- Creación de vídeo con audio sincronizado: al incluir un VAE de audio, el paquete permite generar una pista sonora junto al vídeo en una sola pasada, útil para demos y contenido de redes sociales de formato corto.
- Investigación sobre difusión vídeo-audio: el desglose en transformer, codificador de texto y dos VAE facilita experimentar con cada componente por separado en entornos de investigación.
- Pruebas de codificadores de texto alternativos: la sustitución del codificador original por Sakura sin censura permite estudiar el efecto de distintos codificadores sobre el resultado generativo.
- Despliegue en estaciones de trabajo con GPU de 20 GB: el diseño que ejecuta el codificador de texto en CPU y el transformer en GPU hace viable la inferencia en hardware de gama alta para consumidores, sin necesidad de clústeres.
- Integración en pipelines de stable-diffusion.cpp: al estar empaquetado para `sd-cli`, puede incorporarse en flujos automatizados de generación por lotes mediante scripts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 20 GB de GPU según la model card; el codificador de texto se ejecuta en CPU.
- Tamaño total del paquete: unos 32 GB en disco.
- GPU recomendadas: no se especifican modelos concretos; se requiere una GPU con al menos 20 GB de VRAM, lo que apunta a tarjetas como RTX 3090, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: sí, en aquellas con 20 GB o más de VRAM (por ejemplo, RTX 3090 o RTX 4090).
- Opciones de despliegue: stable-diffusion.cpp mediante `sd-cli` con modo `vid_gen`; no se documentan otros backends como vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de difusión de vídeo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax H3 Uncensored Q4_K_M (este) | 20.111.438.744 | no aplica | GGUF + safetensors | minimax-h3-community-license | Hugging Face, 0 descargas |
| MiniMaxAI/MiniMax-H3 (base) | 20.111.438.744 | no aplica | no disponible | minimax-h3-community-license | Hugging Face |
| leejet/MiniMax-H3-GGUF | no disponible | no aplica | GGUF | no disponible | Hugging Face |
| unsloth/MiniMax-H3-GGUF | no disponible | no aplica | GGUF + safetensors | no disponible | Hugging Face |

Las alternativas listadas son las fuentes de los componentes del paquete, no modelos independientes comparables en rendimiento. No se dispone de datos de benchmarks que permitan una comparación cuantitativa con otros modelos de texto a vídeo.

## Limitaciones y advertencias

- Restricción de licencia territorial: la MiniMax H3 Community License no cubre la Unión Europea, el Reino Unido, Corea del Sur ni los Estados Unidos, por lo que el uso de estos pesos en esas regiones no está permitido por la licencia.
- Obligación de atribución en la interfaz: los productos construidos sobre estos pesos deben mostrar "MiniMax H3" en su interfaz.
- Contenido para adultos: el modelo está marcado como `not-for-all-audiences` y la model card exige que solo lo usen adultos, que nunca se representen a menores y que no se representen personas reales sin su consentimiento.
- Riesgo de contenido no filtrado: al emplear un codificador de texto sin censura, el modelo puede generar contenido que otros modelos rechazarían; no se documentan salvaguardas adicionales.
- Sin datos de sesgo ni de alucinación: no se dispone de información sobre sesgos conocidos ni sobre la fidelidad de la generación respecto al prompt.
- Idiomas no documentados: se desconoce qué idiomas admite el codificador de texto.
- Ecosistema limitado: la inferencia está pensada para stable-diffusion.cpp; no se documenta compatibilidad con otros backends.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la validación comunitaria del paquete.
- Resolución y duración modestas: el ejemplo de uso emplea 640x384 y 25 fotogramas, por lo que no se documenta la calidad en resoluciones o duraciones mayores.

## Enlaces

- Repositorio del paquete: https://huggingface.co/MobiusDevelopment/MiniMax-H3-Uncensored-Q4_K_M
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Fuente del transformer GGUF: https://huggingface.co/leejet/MiniMax-H3-GGUF
- Fuente del codificador de texto sin censura: https://huggingface.co/webmp3/Sakura-MiniMax-H3-Uncensored-GGUF
- Fuente de los VAE: https://huggingface.co/unsloth/MiniMax-H3-GGUF
- Licencia: archivo LICENSE y NOTICE incluidos en el repositorio del paquete
