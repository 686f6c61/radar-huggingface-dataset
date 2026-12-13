# GALACTUS06/omniverse-design-sd15-lora

## Resumen

OMNIVERSE Design Studio es una colección de tres adaptadores LoRA para Stable Diffusion 1.5, desarrollada por el usuario GALACTUS06 bajo la marca OMNIVERSE Labs. El modelo resuelve un problema de nicho muy concreto: la generación de imágenes de concepto en dos dominios del diseño, la arquitectura (fachadas plegadas, pabellones, dibujos arquitectónicos) y la joyería (anillos y brazaletes de metal plegado), además de un tercer adaptador que comparte un estilo gráfico común entre ambas escalas.

Técnicamente se trata de un LoRA de rango 16 entrenado sobre Stable Diffusion 1.5 con Diffusers 0.35.2, distribuido en formato safetensors y compatible con Kohya y Diffusers. No es un modelo de lenguaje ni un modelo fundacional: es un ajuste fino ligero que modifica el comportamiento del UNet de SD 1.5 para sesgar la generación hacia un vocabulario visual específico, activado mediante las palabras disparadoras `omniarch`, `omniring` y `omnilab`.

Su relevancia es limitada y muy sectorial: resulta útil para estudios de diseño que necesiten iterar rápidamente sobre conceptos visuales con una estética coherente, pero no aporta capacidades nuevas respecto al modelo base ni compite en la categoría de los modelos de difusión actuales (SDXL, SD3, Flux). La ficha se limita a documentar lo que el autor publica, dado que no hay benchmarks ni documentación técnica adicional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre UNet de Stable Diffusion 1.5 |
| Parámetros totales | no disponible (LoRA de rango 16; el modelo base SD 1.5 tiene ~860 M en el UNet) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo text-to-image; el codificador de texto CLIP de SD 1.5 admite 77 tokens) |
| Tipos de cuantización | no disponible (pesos safetensors en fp16; el modelo base admite fp16/fp32) |
| Idiomas soportados | no disponible (los prompts de ejemplo están en inglés) |
| Licencia | CreativeML Open RAIL-M |
| Formato de pesos | safetensors (tres adaptadores: arquitectura, joyería y estilo compartido) |

## Arquitectura y entrenamiento

El modelo es un conjunto de tres adaptadores LoRA de rango 16 entrenados con Diffusers 0.35.2 sobre el UNet de Stable Diffusion 1.5. Cada adaptador inyecta matrices de bajo rango en las capas de atención del UNet, de modo que el modelo base conserva su comportamiento general y el LoRA añade un sesgo estilístico activado por la palabra disparadora correspondiente. Los pesos son compatibles con el ecosistema Kohya y con `load_lora_weights` de Diffusers, y el autor publica los hashes SHA-256 de cada fichero para verificación de integridad.

Los datos de entrenamiento provienen del archivo interno de diseño de OMNIVERSE Labs. El autor indica explícitamente que las imágenes fuente, las leyendas y las fotografías originales no se publican ni se redistribuyen, y que las leyendas y palabras disparadoras se redactaron específicamente para esta release. No se documenta el número de imágenes, la composición del dataset, el número de pasos de entrenamiento ni si hubo regularización o balanceo entre los tres adaptadores. Tampoco se menciona el uso de RLHF, DPO ni ninguna técnica de alineación, algo esperable en un LoRA de difusión.

## Capacidades

- Generación de imagen texto-a-imagen en el dominio de la arquitectura: fachadas geométricas, pabellones, estudios de alzado y dibujos arquitectónicos, activados con `omniarch`.
- Generación de imagen en el dominio de la joyería: anillos y brazaletes de metal plegado, fotografías de producto en estudio, activados con `omniring`.
- Estilo gráfico compartido entre ambas escalas (dibujo a mano, papel envejecido, tramado de grafito y lápiz de color), activado con `omnilab`.
- Composición de los tres adaptadores con el modelo base SD 1.5 en un pipeline de Diffusers estándar.
- No dispone de tool calling, function calling, razonamiento multi-paso, modo thinking, visión, audio ni capacidades de agente: es exclusivamente un modelo de difusión para imagen.
- Capacidad multilingüe no documentada; los prompts de ejemplo y las palabras disparadoras están en inglés.

## Casos de uso

- Ideación rápida de fachadas: un estudio de arquitectura puede generar decenas de variantes de una fachada plegada con `omniarch` a 512 × 512 y 24 pasos para explorar alternativas antes de modelar en CAD; el coste por iteración es mínimo y la estética se mantiene coherente entre variantes.
- Moodboards de joyería: un diseñador de producto puede producir fotografías de concepto de anillos y brazaletes con `omniring` para presentar direcciones creativas a un cliente antes de fabricar prototipos físicos.
- Ilustración de concepto para presentaciones: con `omnilab` se obtienen dibujos a mano alzada sobre papel envejecido que sirven como material visual en propuestas y dosieres, evitando la estética de render 3D genérico.
- Docencia y talleres de diseño: el autor declara la release como no comercial y orientada a investigación y enseñanza, por lo que encaja en talleres donde se explique cómo funciona un LoRA y cómo una palabra disparadora sesga la generación.
- Exploración de estilo cruzado: al combinar los tres adaptadores con distintas intensidades (la recomendada es 0,85) se pueden buscar puentes estéticos entre arquitectura y joyería, útil para briefs de identidad de marca.
- Generación de variantes controladas en local: con el notebook de Colab o el paquete local que el autor enlaza, un equipo sin GPU dedicada puede ejecutar el pipeline en una T4 gratuita y validar el estilo antes de invertir en infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor no incluye métricas FID, CLIP score ni comparaciones cuantitativas con otros LoRA o modelos base, y este tipo de adaptadores estilísticos rara vez se evalúa con benchmarks estandarizados. La única referencia de rendimiento es la configuración recomendada: 512 × 512, 24 pasos, CFG 6,5, sampler DPM++ 2M Karras y fuerza de LoRA 0,85.

## Requisitos de hardware

- VRAM estimada para inferencia: el pipeline completo de SD 1.5 en fp16 ocupa del orden de 4 GB de VRAM; los LoRA añaden muy poca memoria adicional (decenas de MB por adaptador).
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM es suficiente; una RTX 3060, RTX 4060 o superior funciona con comodidad. Una T4 gratuita de Colab es válida, como indica el propio autor.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPU consumer modernas con 6 GB o más.
- Opciones de despliegue: Diffusers (`StableDiffusionPipeline` + `load_lora_weights`), ComfyUI y Automatic1111/Forge mediante carga de LoRA, y el notebook de Colab con interfaz Gradio que el autor enlaza. No se documenta soporte para vLLM ni TGI, que no aplican a difusión.
- Latencia y throughput: no disponibles. A modo orientativo, SD 1.5 a 512 × 512 y 24 pasos genera una imagen en pocos segundos en una GPU consumer moderna, pero el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Contexto / resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OMNIVERSE Design Studio SD 1.5 LoRA | LoRA estilístico | SD 1.5 | 512 × 512 | CreativeML Open RAIL-M | Hugging Face, 251 descargas |
| OMNIVERSE Design Studio SD 2.1 LoRA | LoRA estilístico | SD 2.1 | 512 × 512 (base SD 2.1) | no disponible en la información | Hugging Face, enlazado por el autor |
| OMNIVERSE Design Studio SD3 LoRA | LoRA estilístico | SD3 | no disponible | no disponible en la información | Hugging Face, enlazado por el autor |
| Stable Diffusion 1.5 (base) | Modelo fundacional | — | 512 × 512 | CreativeML Open RAIL-M | Hugging Face, ampliamente extendido |

La comparación relevante es con los propios adaptadores hermanos del autor (SD 2.1 y SD3), que cubren el mismo estilo sobre bases más modernas y presumiblemente con mayor calidad y resolución, aunque la información disponible no permite comparar rendimiento. Frente a SD 1.5 sin adaptador, la diferencia es puramente estilística: el LoRA no mejora la calidad técnica del modelo base, solo sesga su salida hacia el vocabulario visual de OMNIVERSE Labs.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse sobre un archivo interno de diseño, es probable que herede los sesgos estéticos y culturales de esa colección, pero no hay información para cuantificarlo.
- Riesgo de alucinación: inherente a los modelos de difusión; puede generar geometrías imposibles, detalles incoherentes en joyería (cierres, engastes) o texto ilegible. El autor recomienda un prompt negativo con `text, lettering, watermark, logo, low resolution`, lo que sugiere que el texto generado es un problema conocido.
- Limitaciones de resolución y contexto: atado a SD 1.5, con resolución nativa de 512 × 512 y un codificador CLIP de 77 tokens; los prompts largos se truncan y las resoluciones mayores requieren trucos de upscaling.
- Restricciones de licencia: CreativeML Open RAIL-M impone las restricciones de uso del Anexo A (contenido ilegal, explotación de menores, deepfakes engañosos sin divulgación). El autor declara además la release como no comercial y de investigación y enseñanza, lo que añade una restricción adicional al uso comercial aunque la licencia base lo permita.
- Datos de entrenamiento no publicados: las imágenes fuente no se redistribuyen, lo que impide auditar el dataset, verificar derechos y reproducir el entrenamiento.
- Madurez del proyecto: 0 likes y 251 descargas en el momento de la consulta, con el Space de demostración en estado estático; no hay garantía de mantenimiento ni de soporte.
- Fecha de creación anómala (2026-12-01) en los metadatos de Hugging Face, que conviene verificar antes de citar el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GALACTUS06/omniverse-design-sd15-lora
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Guía para principiantes (inglés): https://huggingface.co/GALACTUS06/omniverse-design-sd15-lora/blob/main/BEGINNER_GUIDE_EN.md
- Notebook de Colab: `OMNIVERSE_Design_Studio.ipynb` en el repositorio del modelo
- Paquete para ejecución local: https://huggingface.co/GALACTUS06/omniverse-design-studio-local
- Space de demostración: https://huggingface.co/spaces/GALACTUS06/omniverse-design-studio
- LoRA para SD 2.1: https://huggingface.co/GALACTUS06/omniverse-design-sd21-lora
- LoRA para SD3: https://huggingface.co/GALACTUS06/omniverse-design-sd3-lora
- Texto de la licencia: `licenses/Stable-Diffusion-OpenRAIL-M.txt` en el repositorio del modelo
