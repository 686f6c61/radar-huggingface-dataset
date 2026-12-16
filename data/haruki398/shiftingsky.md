# HARUKI398/ShiftingSky

## Resumen

Shifting Sky XL Merge es un checkpoint fusionado de Stable Diffusion XL (SDXL) orientado a ilustración anime, desarrollado por el usuario HARUKI398 sobre la base de Illustrious. El modelo combina los modelos fuente NOWAI y Amanesse Works, con fusiones por diferencia adicionales usando DREAMBOX y RouWei. Su objetivo declarado es representar una amplia variedad de escenas y sujetos con estilos que se adapten a su estado de ánimo y características.

El repositorio distribuye dos versiones: v1.0 (lanzamiento inicial) y v1.2 (actualización de calidad), que mantiene la misma configuración de fusión pero realiza los cálculos del UNet en FP32 y convierte a FP16 solo en la exportación final. La característica diferencial que el autor destaca es la capacidad de incorporar no solo el estilo visual de los LoRA aplicados, sino también su atmósfera y sensación de mundo, manteniendo cohesión visual al combinar múltiples LoRA de personaje y estilo.

Es relevante para quienes generan ilustraciones anime con SDXL y necesitan un checkpoint base versátil para apilar LoRA. El repositorio ocupa 13,9 GB e incluye pesos en formato safetensors. No hay datos de descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Stable Diffusion XL (UNet + CLIP + VAE), base Illustrious |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusión text-to-image) |
| Tipos de cuantizacion | no disponible (pesos en FP16; el merge se calcula en FP32 en v1.2) |
| Idiomas soportados | no disponible (prompts en inglés, segun el uso descrito) |
| Licencia | fair-ai-public-license-1.0-sd (license: other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un checkpoint fusionado (merge) de SDXL basado en Illustrious, no un entrenamiento desde cero. La arquitectura corresponde a la de SDXL: UNet para el proceso de difusión, codificador de texto CLIP y VAE. Según la model card, v1.0 es una fusión original de NOWAI y Amanesse Works con fusiones por diferencia adicionales usando DREAMBOX y RouWei.

La actualización v1.2 no cambia los modelos fuente ni los parámetros de fusión: la única diferencia es que los cálculos de fusión del UNet se realizan en FP32 y la conversión a FP16 se hace solo en la exportación final. La validación numérica indica que los pesos de CLIP y VAE permanecen idénticos a v1.0, y que aproximadamente una cuarta parte de los valores de pesos del UNet presentan pequeñas diferencias, sin nuevos valores NaN o Inf. El autor advierte que estos hallazgos numéricos por sí solos no establecen mejoras en todos los prompts y ajustes. No se proporcionan datos sobre número de tokens, composición del dataset ni uso de RLHF/DPO.

## Capacidades

- Generación de texto a imagen (text-to-image) de ilustraciones anime y escenas variadas.
- Adaptabilidad a LoRA: incorpora estilos visuales, estados de ánimo y atmósferas de los LoRA aplicados.
- Compatibilidad con múltiples LoRA simultáneos (personaje y estilo), manteniendo cohesión visual.
- Composición gráfica: organiza elementos visuales, incluidos fondos, en composiciones cohesionadas.
- Expresión atmosférica: enfatiza estado de ánimo y atmósfera manteniendo equilibrio visual.
- Flexibilidad de renderizado: distintas combinaciones de sampler y scheduler producen estilos de render diferentes.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües declaradas.

## Casos de uso

- Ilustración anime con estilos personalizados: el modelo sirve como checkpoint base al que se aplican LoRA de estilo para obtener variaciones de color, linework y renderizado sin perder identidad.
- Creación de personajes consistentes: combinando un LoRA de personaje con distintos LoRA de estilo, el modelo tiende a mantener rasgos reconocibles (caída del pelo, contornos faciales, mirada) entre estilos.
- Generación de fondos atmosféricos: su tendencia a organizar fondos y sujetos en composiciones coherentes lo hace adecuado para escenas completas con profundidad.
- Exploración de mezclas de estilo: al combinar dos o más LoRA, el modelo fusiona texturas y atmósferas sin conflictos visuales notables, útil para experimentación artística.
- Renderizado con control de estilo: seleccionando sampler/scheduler (DPM++ 2M con Beta para aspecto pictórico; DPM++ 2M SDE con Karras para anime) se orienta el acabado final.
- Prototipado rápido de conceptos visuales: con 25-38 pasos y CFG 4.0-5.0 a aproximadamente 1.0 MP, permite iterar prompts y estilos con coste moderado.
- Producción de ilustraciones con detalle fino: añadiendo tags como `ultra detailed` y un prompt negativo conciso se reduce artefactos y se mejora el refinado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por ser un checkpoint SDXL en FP16, se requiere una GPU con memoria suficiente para SDXL (orientativamente 8-12 GB en consumer, aunque el dato no está confirmado en la información proporcionada).
- GPU recomendadas: no disponible (no se especifican modelos concretos).
- Cabe en consumer GPU: no disponible (no confirmado en la información).
- Opciones de despliegue: no disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI; es un modelo de difusión, no de texto).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones numéricas de alternativas en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shifting Sky XL Merge | no disponible | no aplica | no disponible | fair-ai-public-license-1.0-sd | Hugging Face (repo HARUKI398/ShiftingSky) |
| Alternativas SDXL/Illustrious | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al ser un modelo de ilustración anime, puede heredar sesgos de sus modelos fuente, pero no se documentan.
- Riesgo de alucinación: no aplica en el sentido de texto; en imagen, puede producir artefactos o detalles incoherentes, mitigables con prompt negativo.
- Limitaciones de contexto o idioma: no se documentan idiomas soportados; los prompts de ejemplo están en inglés. No hay ventana de contexto de texto.
- Restricciones de licencia: la licencia fair-ai-public-license-1.0-sd (license: other) impone condiciones específicas; es necesario revisar el texto completo en el enlace de la licencia antes de uso comercial.
- Caveat de producción: el autor advierte que las características descritas se basan en pruebas de generación y que los resultados varían según prompts, LoRA y ajustes. Las diferencias numéricas de v1.2 no garantizan mejoras en todos los casos.
- Los tags de calidad positivos son opcionales; omitirlos no reduce notablemente la calidad, pero puede afectar detalles finos.
- Sin prompt negativo, los resultados tienden a ser menos refinados; se recomienda un prompt negativo conciso.

## Enlaces

- Hugging Face: https://huggingface.co/HARUKI398/ShiftingSky
- Licencia (FAIPL 1.0 SD): https://huggingface.co/HARUKI398/ShiftingSky/blob/main/faipl-1.0-sd.txt
- Checkpoint v1.0: ShiftingSky-XL-Merge-v1.0.safetensors (en el repositorio)
- Checkpoint v1.2: ShiftingSky-XL-Merge-v1.2.safetensors (en el repositorio)
