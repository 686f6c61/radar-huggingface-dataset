# javawock7618/comfy-workflows

## Resumen

Repositorio de flujos de trabajo (workflows) para ComfyUI, mantenido por javawock7618, que agrupa pipelines optimizados en cuantización INT8 para las familias de modelos de generación de imagen Anima, Krea-2, Qwen-Image 2.1 y MOSS-Image, además de flujos de generación musical con YuE2 y con la integración híbrida Ace Music V1 Flash + YuE2. No es un modelo de pesos en sí, sino una colección de ficheros JSON de grafo de nodos listos para importar en ComfyUI, con soporte de `comfyui-llamacpp` para reescritura de prompts mediante modelos `llama.cpp`.

El valor diferencial está en integrar control estructural y edición: Anima incorpora control por pose (VNCCS), condicionamiento LLLite (pose, canny, depth) e inpainting con máscaras automáticas generadas por SAM 3.1; Qwen-Image 2.1 añade edición basada en máscara, imágenes de referencia, salida RGBA nativa, Face Detailer y aceleración mediante Spectrum o Easy Cache; MOSS-Image incorpora control de disposición con JSON estructurado y renderizado de texto.

La cuantización INT8 reduce el consumo de VRAM frente a los checkpoints en precisión nativa, lo que hace viable ejecutar estas familias en GPU de consumo. La licencia, el número de parámetros, la longitud de contexto y los idiomas de cada modelo subyacente no están documentados en este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (coleccion de workflows ComfyUI; los modelos destino son de difusion para imagen y generacion musical, sin arquitecturas detalladas en la model card) |
| Parametros totales | no disponible (el unico dato concreto es YuE2-3B, 3.000 millones de parametros, para el flujo musical) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (checkpoints cuantizados a 8 bits para Anima, Krea-2, Qwen-Image 2.1 y MOSS-Image); no se documentan otros formatos |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio publica workflows en JSON de ComfyUI que cargan checkpoints externos) |

## Arquitectura y entrenamiento

El repositorio no entrena ni redistribuye pesos: expone grafos de ComfyUI que orquestan modelos de difusion de terceros. Los flujos de imagen cubren cuatro familias: Anima (con control VNCCS basado en muñeco de pose, LLLite para condicionamiento estructural por pose, canny y depth, y máscaras automáticas de SAM 3.1 para inpainting), Krea-2 (optimizado para iluminación, realismo y composición cinematográfica), Qwen-Image 2.1 (generación y edición, máscaras locales, imágenes de referencia y salida RGBA nativa) y MOSS-Image (control de layout mediante JSON estructurado y texto renderizado).

En el terreno de audio, YuE2 se usa con el checkpoint YuE2-3B para generar canciones completas a partir de prompt de estilo y letra, con voz e instrumentación. El flujo híbrido emplea Ace Music V1 Flash para producir notación ABC y YuE2 para sintetizar el audio, con soporte de carátulas (cover). Los flujos de Qwen-Image 2.1 incluyen aceleración opcional con Comfyui-Spectrum-Qwen2.1 y el nodo nativo Easy Cache, además de reescritura de prompts delegada en `llama.cpp` vía `comfyui-llamacpp`. No se documenta número de tokens de entrenamiento, composición de dataset ni uso de RLHF o DPO.

## Capacidades

- Texto a imagen con checkpoints cuantizados en INT8 para Anima, Krea-2, Qwen-Image 2.1 y MOSS-Image.
- Control estructural: pose mediante muñeco VNCCS y condicionamiento LLLite con pose, canny y depth.
- Segmentación automática de sujetos y regiones con SAM 3.1 para generar máscaras.
- Inpainting y edición local mediante máscaras de región.
- Edición de imagen con imágenes de referencia y salida RGBA nativa con fondo transparente (Qwen-Image 2.1).
- Detalle facial dedicado tras la generación (Face Detailer en el flujo de Qwen-Image 2.1).
- Vista previa intermedia durante el muestreo para monitorizar la generación.
- Renderizado de texto y control de disposición espacial mediante prompt en lenguaje natural o layout JSON estructurado (MOSS-Image).
- Aceleración de inferencia opcional con Spectrum (Qwen2.1) y con Easy Cache nativo.
- Reescritura y optimización de prompts usando modelos `llama.cpp` a través de `comfyui-llamacpp`.
- Generación musical de canciones completas (voz e instrumentación) con YuE2-3B a partir de estilo y letra.
- Generación de notación ABC con Ace Music V1 Flash y síntesis posterior con YuE2, incluyendo soporte de carátulas.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo explícito.

## Casos de uso

- Retrato con control de pose para producto editorial: usar el flujo Anima con VNCCS y LLLite (pose/canny/depth) para fijar la postura y la silueta de la figura y mantener consistencia entre distintas tomas.
- Edición de producto con fondo transparente: emplear el flujo Qwen-Image 2.1 con salida RGBA nativa para obtener recortes ya con canal alfa, evitando un paso externo de matting.
- Retoque localizado en flujos de marketing: combinar las máscaras automáticas de SAM 3.1 con el inpainting de Anima LLLite para regenerar únicamente la región seleccionada sin repintar toda la imagen.
- Cartelería y material con texto incrustado: usar MOSS-Image con layout JSON para fijar la posición de objetos y bloques de texto, reduciendo las iteraciones de corrección tipográfica en imágenes con titulares.
- Prototipado rápido en GPU de consumo: los flujos INT8 de Krea-2 y Qwen-Image 2.1 reducen la VRAM necesaria frente a los checkpoints originales y permiten iterar con aceleración Spectrum o Easy Cache.
- Composición de escenas con jerarquía de elementos: el control de layout mediante JSON de MOSS-Image permite describir la colocación de objetos de forma determinista frente a un prompt puramente textual.
- Generación de canciones para material promocional: el flujo YuE2-3B genera pista vocal e instrumental a partir de letra y estilo, con variantes en flujo híbrido Ace Music V1 Flash + YuE2 cuando se desea partir de notación ABC o de una carátula.
- Normalización de prompts en producción: el nodo `comfyui-llamacpp` reescribe las entradas del usuario antes de llegar al modelo de difusión, lo que permite estandarizar el formato de prompts en un servicio expuesto a terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K, FID, SSIM ni métricas equivalentes para los modelos de imagen o audio implicados, ni cifras de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. La model card indica únicamente que la cuantización INT8 reduce el uso de VRAM y mejora la eficiencia de inferencia, sin cifras concretas por flujo.
- GPU recomendadas: no disponibles. No se mencionan modelos concretos (A100, H100, RTX 4090 ni equivalentes) en la documentación.
- Viabilidad en GPU de consumo: no confirmada explícitamente; el uso de INT8 y de mecanismos de caché (Easy Cache) apunta a ese objetivo, pero no hay cifras que permitan asegurar qué tarjeta concreta es suficiente.
- El flujo musical referencia YuE2-3B, que con 3.000 millones de parámetros es el componente de mayor tamaño documentado en el repositorio.
- Opciones de despliegue: ComfyUI como entorno principal, con `comfyui-llamacpp` (sobre `llama.cpp`) para la reescritura de prompts, Comfyui-Spectrum-Qwen2.1 y Easy Cache nativo como aceleradores. No se documenta soporte de vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Criterio | Este repositorio (workflows INT8) | Flujos ComfyUI con checkpoints en precisión nativa | Pipeline manual de difusion + control (por ejemplo, con ControlNet y SAM) |
|---|---|---|---|
| Naturaleza | Coleccion de grafos JSON para ComfyUI | Grafos o ejecuciones con pesos sin cuantizar | Ensamblaje manual de nodos y scripts |
| Cuantizacion | INT8 en imagen; YuE2-3B sin dato de cuantizacion | FP16/BF16 habitualmente | Depende de la implementacion |
| Control estructural | VNCCS + LLLite (pose, canny, depth) | Variable segun el flujo | Requiere integrar ControlNet por separado |
| Mascaras | SAM 3.1 automatico integrado | Habitualmente manual o con modulos extra | Requiere integrar SAM por separado |
| Edicion y RGBA | Si (Qwen-Image 2.1) | Depende del flujo | Depende del flujo |
| Licencia | no disponible | Depende del checkpoint | Depende de los componentes |
| Disponibilidad | Publico en Hugging Face, 0 descargas y 41 likes en el momento de la consulta | Amplia | Amplia |

No se dispone de datos de rendimiento cuantitativos que permitan comparar la calidad de salida de estos flujos frente a alternativas equivalentes.

## Limitaciones y advertencias

- Licencia no disponible: no se especifica el término de uso de los workflows, por lo que el uso comercial queda sin cobertura documentada.
- No es un modelo: el repositorio no contiene pesos; los checkpoints reales (Anima INT8, Anima LLLite, SAM 3.1 y el resto) se cargan desde enlaces externos con sus propias licencias y condiciones.
- Los nombres de fichero incluyen un marcador de versión de formato YYMM.x que debe resolverse antes de importar el flujo, lo que puede provocar errores si se usa un JSON no actualizado.
- Dependencias de nodos de terceros no triviales: VNCCS (GitHub de AHEKOT), Comfyui-Spectrum-Qwen2.1 y `comfyui-llamacpp`; la ausencia de cualquiera de ellos rompe el grafo.
- Riesgo de alucinación visual: no se documenta control de calidad ni métricas de fidelidad de prompt o de texto renderizado en las imágenes generadas.
- La salida de texto en imagen se limita a lo indicado para MOSS-Image y Qwen-Image 2.1; no hay garantías de precisión tipográfica documentadas.
- Rendimiento INT8: no hay datos comparativos de degradación de calidad frente a FP16/BF16; la afirmación de la model card sobre mantener la calidad no está cuantificada.
- Idiomas no documentados: no puede asumirse soporte multilingüe en los prompts.
- Adopción muy baja en el momento de la consulta (0 descargas, 41 likes), sin señales de mantenimiento continuo garantizado.
- En los flujos musicales, la calidad de sincronización entre notación ABC y síntesis vocal no está medida en la documentación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/javawock7618/comfy-workflows
- Anima INT8: https://huggingface.co/Bedovyy/Anima-INT8
- Anima LLLite: https://huggingface.co/Comfy-Org/Anima-LLLite
- SAM 3.1: https://huggingface.co/Comfy-Org/sam3.1
- ComfyUI VNCCS: https://github.com/AHEKOT/ComfyUI_VNCCS
- Comfyui-Spectrum-Qwen2.1: no disponible (no se aporta URL en la model card)
- `comfyui-llamacpp`: no disponible (no se aporta URL en la model card)
