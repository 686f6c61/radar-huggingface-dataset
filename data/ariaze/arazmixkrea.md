# ariaze/ARAZmixKREA

## Resumen

ARAZmixKREA es un modelo de generación de imágenes texto-a-imagen publicado por el usuario ariaze (ARIAZE, EREZ Studio), vinculado a los canales de arte de Arca.live. Se trata de un merge personalizado construido a partir de modelos existentes —etiquetado como `custom-merge` y asociado a la familia Krea 2— sin entrenamiento adicional por parte del autor, según declara la propia model card. Su propósito es producir imágenes de estilo semirrealista y fotorrealista orientadas a la comunidad de creadores de esos canales.

El repositorio ocupa 366,3 GB y se distribuye en formato safetensors, pensado para su uso en ComfyUI. La model card no detalla la arquitectura interna, el número de parámetros, la longitud de contexto ni los datos de entrenamiento, por lo que esos datos figuran como no disponibles en esta ficha. El modelo se publicó en octubre de 2026 y se actualizó en noviembre de 2026, con 16 likes y cero descargas registradas en el momento de la consulta.

Su relevancia es limitada fuera de su nicho: es un merge comunitario con una licencia de distribución restrictiva que prohíbe compartir o revender los pesos sin permiso previo del autor, lo que condiciona seriamente su uso en producción y su redistribución. Resulta adecuado para experimentación local en ComfyUI dentro de la comunidad hispanohablante de habla coreana e inglesa a la que se dirige.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (merge de modelos de difusión de la familia Krea 2; detalles no publicados) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo texto-a-imagen; resolución y tokens de prompt no disponibles) |
| Tipos de cuantizacion | no disponible (el autor advierte que las conversiones de formato no eluden la licencia) |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | ariaze-distribution-notice (licencia personalizada, `license: other`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo. La model card indica explícitamente que se trata de un merge de modelos existentes realizado sin entrenamiento adicional, etiquetado como `custom-merge` y asociado a «Krea 2». No se publican detalles sobre el pipeline de difusión, el número de pasos de muestreo recomendados, el text encoder empleado ni la resolución nativa de generación.

Tampoco se documentan los datos de entrenamiento, el número de tokens, la composición del dataset ni si hubo ajuste por preferencias (RLHF/DPO), ya que el autor no entrenó el modelo desde cero. La única información técnica relevante es el formato de distribución (safetensors) y la integración prevista con ComfyUI, lo que sugiere un flujo de trabajo basado en nodos con cargadores de checkpoints y samplers estándar de difusión.

## Capacidades

- Generación de imágenes texto-a-imagen con orientación semirrealista y fotorrealista, según la descripción del autor.
- Integración con ComfyUI mediante pesos en formato safetensors.
- Soporte de prompts en coreano e inglés (idiomas declarados en la model card).
- Capacidad de mezcla y derivación: el autor permite fusionar el modelo con otros y distribuir los derivados con atribución.
- No se documentan capacidades de edición de imagen, inpainting, controlnet, visión, audio, tool calling ni razonamiento multi-paso.
- No se declara soporte de agentes ni de function calling (no aplica a un modelo texto-a-imagen).

## Casos de uso

- Generación de retratos y figuras semirrealistas para comunidades de arte digital: el modelo está afinado por merge hacia el estilo semirrealista que demanda la comunidad de Arca.live, por lo que encaja en flujos de creación de ilustraciones para publicaciones en foros.
- Prototipado visual en ComfyUI: al distribuirse en safetensors y estar pensado para ComfyUI, permite montar grafos de nodos con samplers, upscalers y LoRAs para iterar rápidamente sobre conceptos visuales.
- Creación de bases para merges derivados: la licencia permite fusionar el modelo con otros y distribuir el resultado con atribución, lo que lo convierte en material de partida para artistas que construyan sus propios mixes.
- Exploración de estilos fotorrealistas en local: útil para investigadores que quieran comparar la estética de un merge comunitario frente a checkpoints base, sin depender de servicios en la nube.
- Generación de material de referencia para ilustración: artistas pueden producir composiciones de referencia (poses, iluminación, paletas) que luego refinan manualmente.
- Pruebas de pipelines de inferencia en GPU de consumo: al no requerir infraestructura propietaria, sirve para validar configuraciones de ComfyUI y medir tiempos de generación en hardware local.
- Contenido para comunidades coreanas e inglesas: los prompts en coreano e inglés están soportados de forma declarada, lo que facilita la creación de material para audiencias de ambos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio (366,3 GB) sugiere múltiples variantes o checkpoints en precisión completa, pero no se detalla el tamaño de un checkpoint individual.
- GPU recomendadas: no disponible. Al tratarse de un modelo de difusión para ComfyUI, es habitual el uso de GPU consumer (RTX 3060, 4070, 4090) o profesional (A100, H100), pero el autor no publica requisitos.
- Compatibilidad con GPU de consumo: no confirmada por el autor; depende del tamaño real del checkpoint y de la cuantización aplicada.
- Opciones de despliegue: ComfyUI es el entorno declarado. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusión de imagen en este formato).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma familia ni datos de rendimiento que permitan una comparación rigurosa. Como referencia cualitativa, se trata de un merge comunitario de la familia Krea 2, pero no se dispone de parámetros, contexto ni métricas de los modelos base para construir una tabla fiable.

## Limitaciones y advertencias

- Licencia restrictiva: prohíbe compartir, re-subir o vender los archivos del modelo sin permiso previo del autor, incluidos Civitai y LiblibAI; la prohibición se extiende a copias renombradas, con metadatos modificados, cuantizadas o convertidas de formato.
- La fusión con otros modelos y la distribución de derivados solo se permiten con atribución explícita.
- El uso comercial directo de los pesos no está autorizado por la licencia del autor; cualquier explotación comercial requiere permiso.
- No hay información sobre sesgos demográficos, culturales o de estilo; al ser un merge sin documentación de datos, los sesgos heredados de los modelos base son desconocidos.
- Riesgo de alucinación visual (artefactos, anatomía incorrecta, texto ilegible en imágenes) inherente a los modelos de difusión, sin métricas publicadas que lo cuantifiquen.
- Idiomas limitados a coreano e inglés; el rendimiento con prompts en castellano no está documentado.
- El autor declina responsabilidad sobre el uso y el contenido generado, que recae en el usuario.
- Las condiciones de la licencia solo se aplican en la medida en que sean compatibles con las licencias upstream y los derechos existentes, lo que introduce ambigüedad jurídica para uso en producción.
- Repositorio de 366,3 GB: el almacenamiento y la transferencia pueden ser un cuello de botella importante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ariaze/ARAZmixKREA
- Licencia Krea 2 (PDF): https://huggingface.co/ariaze/ARAZmixKREA/resolve/main/LICENSE.KREA2.pdf
- Aviso legal (Notice): https://huggingface.co/ariaze/ARAZmixKREA/blob/main/Notice.txt
- Sección de licencia y redistribución: https://huggingface.co/ariaze/ARAZmixKREA#license-and-redistribution
- Canal AI 반실사 그림 de Arca.live: https://arca.live/b/aiartreal
- Canal Ai 실사 de Arca.live: https://arca.live/b/aireal
