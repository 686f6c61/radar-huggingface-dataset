# FreeVideoAI/FreeVideo-MiniMax-H3-INT8

## Resumen

FreeVideo-MiniMax-H3-INT8 es un paquete de pesos cuantizados a INT8 del modelo generativo de vídeo MiniMax-H3, preparado por FreeVideoAI para el motor FreeVideo. No es un checkpoint estándar de Diffusers ni de ComfyUI: contiene únicamente los pesos del denoiser y tablas de muestreo (AdaLN), y requiere que el motor FreeVideo descargue y verifique los ficheros, ya que el codificador de texto y los decodificadores no están incluidos. El modelo base es MiniMaxAI/MiniMax-H3, un modelo text-to-video con capacidades de image-to-video y generación de audio.

La relevancia de este repositorio radica en que ofrece una versión INT8 del modelo base (repo de 34,2 GB) que reduce los requisitos de memoria frente a los pesos originales, e incluye paquetes de modificaciones incrementales para acelerar la inferencia (LoRAs Turbo y FastH3 V2 a 8 pasos), un selector de atención dispersa y variantes comunitarias (VDN, upgrade-0.7). Está orientado a usuarios del ecosistema FreeVideo que quieran ejecutar MiniMax-H3 en hardware más modesto.

El modelo está publicado bajo la MiniMax H3 Community License Agreement, con restricciones territoriales y comerciales importantes que se detallan en la sección de limitaciones. El repositorio se creó el 24 de diciembre de 2026 y se actualizó el 29 de diciembre de 2026, con 620 descargas acumuladas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo generativo de vídeo (text-to-video / image-to-video / audio) basado en MiniMax-H3; arquitectura interna no detallada en la información disponible |
| Parametros totales | No disponible (repo de 34,2 GB en INT8) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 |
| Idiomas soportados | Inglés (en) |
| Licencia | MiniMax H3 Community License Agreement |
| Formato de pesos | safetensors (paquetes propietarios del motor FreeVideo) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base MiniMax-H3 más allá de su tarea principal (generación de vídeo a partir de texto, imagen y audio). El repositorio distribuye los pesos del denoiser cuantizados a INT8 sin LoRA fusionado en `base/`, junto con tablas de muestreo AdaLN precomputadas que sustituyen a las proyecciones AdaLN originales para un calendario de pasos concreto; estas tablas se calculan a partir de los pesos y se descargan bajo demanda.

Sobre esa base se ofrecen paquetes de cambios incrementales: `changes/pika-8step/` (LoRA Turbo de lightx2v/Minimax-h3-Turbo combinado con el LoRA de estilo Pika de Pika-Labs/Pika-H3-Flex, para 8 pasos), `changes/fasth3-8step/` (FastH3 V2 a 8 pasos, de FastVideo/FastVideo-FastH3-8-Step-V2), `sparse-attention/` (selector de atención dispersa no modificado, de Veda-Sparse/Minimax-H3-T2VA-Veda-8NFE-600Step-Preview), `vdn/` (diferencias respecto a OpenVDN/vdn-minimax-h3) y `upgrade-0.7/` (diferencias para los pesos que instala FreeVideo 0.7, de OpenVDN/vdn-minimax-h3-edge y MiniMaxAI/MiniMax-H3). No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO.

## Capacidades

- Generación de vídeo a partir de texto (pipeline declarado: text-to-video).
- Generación de vídeo a partir de imagen (image-to-video, según tags del repositorio).
- Generación de audio asociada al vídeo (audio-generation).
- Inferencia acelerada a 8 pasos mediante los paquetes de LoRA Turbo/FastH3 V2 incluidos como diferencias de pesos.
- Atención dispersa opcional mediante el selector incluido en `sparse-attention/`.
- Variantes comunitarias precuantizadas (VDN, upgrade-0.7) seleccionables como paquetes independientes.
- Verificación de integridad de ficheros mediante listas de hashes en cada carpeta.
- Idioma de prompts: inglés únicamente.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo thinking.

## Casos de uso

- Generación de vídeo corto a partir de texto en local: el paquete INT8 permite ejecutar MiniMax-H3 en GPUs con menos memoria que los pesos originales, seleccionando el modelo desde el lanzador de FreeVideo.
- Iteración rápida de prompts con 8 pasos: el paquete `changes/fasth3-8step/` reduce el coste de muestreo por vídeo, adecuado para explorar estilos o composiciones antes de renderizar con más pasos.
- Estilización de vídeo con el LoRA Pika: el paquete `changes/pika-8step/` aplica conjuntamente el LoRA Turbo y el estilo Pika en 8 pasos, útil para producción de clips con una estética consistente.
- Animación de imágenes fijas (image-to-video): a partir de una imagen de referencia se generan clips con movimiento y audio, aplicable a prototipos de publicidad o contenido para redes.
- Generación de vídeo con audio sincronizado: la capacidad de audio-generation permite producir clips con pista sonora sin herramientas externas de doblaje o música.
- Integración en pipelines de creación de contenido con FreeVideo: el motor gestiona descarga, verificación de hashes y selección de tablas AdaLN, lo que simplifica el despliegue reproducible en equipos de producción.
- Evaluación de investigación sobre atención dispersa: el selector de `sparse-attention/` permite comparar el comportamiento del modelo con y sin atención dispersa en el mismo motor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo ocupa 34,2 GB en INT8, por lo que la inferencia requiere al menos esa magnitud de memoria sumada a los componentes no incluidos (codificador de texto y decodificadores), que deben obtenerse aparte.
- GPU recomendadas: no disponibles en la información proporcionada.
- Encaje en GPU de consumo: no confirmado; el tamaño en INT8 (34,2 GB) supera la VRAM de las GPU de consumo habituales (24 GB en RTX 4090) salvo con estrategias de descarga a CPU no documentadas.
- Opciones de despliegue: exclusivamente el motor FreeVideo (https://github.com/FlashML-org/FreeVideo); no son checkpoints compatibles con Diffusers ni ComfyUI. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; los paquetes de 8 pasos (Pika, FastH3 V2) están diseñados para reducir el número de pasos de muestreo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FreeVideo-MiniMax-H3-INT8 | No disponible (34,2 GB INT8) | No disponible | Sin benchmarks publicados | MiniMax H3 Community License | Hugging Face, requiere FreeVideo |
| MiniMaxAI/MiniMax-H3 | No disponible | No disponible | No disponible | MiniMax H3 Community License | Hugging Face (modelo base) |
| OpenVDN/vdn-minimax-h3 | No disponible | No disponible | No disponible | No disponible | Hugging Face (variante VDN) |
| Veda-Sparse/Minimax-H3-T2VA-Veda-8NFE-600Step-Preview | No disponible | No disponible | No disponible | No disponible | Hugging Face (preview con atención dispersa) |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Restricción territorial de la licencia: el acuerdo no concede derechos en la Unión Europea, el Reino Unido, la República de Corea ni Estados Unidos; ni los ficheros ni el contenido generado pueden usarse allí bajo esta licencia.
- Prohibición de uso para entrenar otros modelos de IA distintos de MiniMax H3 y sus derivados.
- El contenido generado debe marcarse claramente como generado por máquina cuando se publique.
- Uso comercial: el producto o servicio debe mostrar de forma destacada "MiniMax H3" en su interfaz; si los ingresos anuales superan los 20 millones de dólares se requiere autorización escrita previa de MiniMax.
- Usos prohibidos (Exhibit A): actividades ilegales, infracción de derechos de terceros, daño a menores, suplantación sin consentimiento, desinformación, acoso y uso militar, entre otros.
- Solo admite prompts en inglés.
- No es un checkpoint estándar: no funciona en Diffusers ni ComfyUI; requiere FreeVideo, que además descarga el codificador de texto y los decodificadores por separado.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero aplicables a modelos generativos de vídeo en producción; se recomienda revisión humana del contenido publicado.
- La licencia se transmite a cualquier tercero al que se pasen los ficheros; es responsabilidad del usuario leer el acuerdo completo en LICENSE.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FreeVideoAI/FreeVideo-MiniMax-H3-INT8
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Motor FreeVideo: https://github.com/FlashML-org/FreeVideo
- Informe de seguridad y uso indebido: https://github.com/FlashML-org/FreeVideo/blob/main/SECURITY.md
- Variante VDN: https://huggingface.co/OpenVDN/vdn-minimax-h3
- Variante VDN edge: https://huggingface.co/OpenVDN/vdn-minimax-h3-edge
- LoRA Turbo: https://huggingface.co/lightx2v/Minimax-h3-Turbo
- LoRA Pika Flex: https://huggingface.co/Pika-Labs/Pika-H3-Flex
- FastH3 V2 8 pasos: https://huggingface.co/FastVideo/FastVideo-FastH3-8-Step-V2
- Selector de atención dispersa: https://huggingface.co/Veda-Sparse/Minimax-H3-T2VA-Veda-8NFE-600Step-Preview
