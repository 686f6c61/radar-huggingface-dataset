# Dr8g0nZ/BFS-Best-Face-Swap

## Resumen

BFS (Best Face Swap) es una colección de adaptadores LoRA desarrollados por Dr8g0nZ para realizar intercambio de rostro, cabeza y cuerpo en imágenes mediante modelos de difusión de última generación. El repositorio agrupa pesos compatibles con varias familias de modelos base: Qwen Image 2.1, Qwen Image Edit 2509/2511, FLUX.2 Klein (4B y 9B), Krea 2 y pesos experimentales para LTX-2. No se trata de un modelo independiente, sino de un conjunto de LoRAs que se aplican sobre esos modelos base para habilitar tareas de edición de imagen orientadas al reemplazo de identidad.

La propuesta resulta relevante porque unifica en un único repositorio flujos de trabajo (workflows de ComfyUI) y pesos específicos para cada combinación de modelo base y tipo de intercambio (cabeza, cuerpo o cuerpo selectivo marcado en magenta). El repositorio ocupa 13,3 GB e incluye documentación por familia, ejemplos y archivos JSON de workflow listos para ComfyUI. La licencia es MIT y el pipeline declarado es image-to-image.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adaptadores de bajo rango) sobre modelos de difusión de imagen (Qwen Image, FLUX.2 Klein, Krea 2, LTX-2) |
| Parámetros totales | No disponible (depende del modelo base; los LoRA son adaptadores de rango variable, p. ej. rank 16, 32, 64, 128) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (se mencionan variantes fp16, fp32 y fp8 en los nombres de archivo de algunos modelos base y adaptadores) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

BFS no es un modelo entrenado desde cero, sino una familia de LoRAs entrenados sobre modelos de difusión de imagen existentes. Cada adaptador se asocia a un modelo base concreto y a un contrato de entrada específico: orden de las imágenes de entrada, prompt recomendado y workflow de ComfyUI. Los adaptadores cubren tres tareas principales: intercambio de cabeza (head swap), intercambio de cuerpo (body swap) e intercambio de cuerpo selectivo, donde solo se reemplaza a la persona marcada en magenta en escenas con varias figuras.

El repositorio incluye versiones para distintos modelos base: Qwen Image 2.1 (head V1, V1.1 y body V1.0), Qwen Image Edit 2509 (face V1 y head V1 a V4) y 2511 (head V5 en variantes original, merged rank 16 fp16 y merged rank 32 fp32), FLUX.2 Klein 4B y 9B (con variantes step 3500 rank 128 y step 3750 rank 64), Krea 2 (head V1.1 y body V1) y pesos experimentales para LTX-2 (checkpoints 5000, 6000 y 12000). No se detallan en la información disponible el volumen de datos de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Intercambio de rostro, cabeza y cuerpo sobre imágenes mediante modelos de difusión image-to-image.
- Intercambio de cuerpo selectivo: reemplaza únicamente a la persona marcada en magenta, útil en fotos de grupo y escenas con múltiples sujetos.
- Compatibilidad con múltiples familias de modelos base: Qwen Image 2.1, Qwen Image Edit 2509/2511, FLUX.2 Klein 4B y 9B, Krea 2 y LTX-2 experimental.
- Integración con ComfyUI mediante workflows JSON incluidos en el repositorio.
- Soporte de distintos rangos de LoRA (16, 32, 64, 128) y precisiones (fp16, fp32, fp8 en los modelos base asociados).
- No se documentan capacidades de texto, razonamiento, código, tool calling, agentes ni multimodalidad más allá de la edición de imagen.

## Casos de uso

- Producción audiovisual y cine: sustitución de cabezas o cuerpos en planos concretos usando Qwen Image 2.1 o FLUX.2 Klein como base, con control fino del resultado mediante el workflow de ComfyUI incluido.
- Fotografía de grupo con reemplazo selectivo: la variante "selective body swap (magenta)" permite cambiar solo a una persona marcada en magenta sin afectar al resto de la escena, lo que resulta adecuado para composiciones con varias figuras.
- Prototipado de dobles de acción o caracterizaciones: aplicar un LoRA de head swap sobre Krea 2 o FLUX.2 Klein para previsualizar cómo quedaría una identidad concreta en un plano antes de rodar.
- Edición fotográfica creativa: intercambio de cuerpo entre dos imágenes de entrada respetando el orden indicado por la guía de la versión cargada (cuerpo primero, rostro de referencia segundo en varias releases de head).
- Flujos de postproducción en ComfyUI: integración del LoRA con el workflow JSON correspondiente para automatizar lotes de edición dentro de un pipeline de ComfyUI.
- Investigación sobre adaptadores LoRA en modelos de difusión: el repositorio ofrece variantes con distintos rangos (16, 32, 64, 128) y checkpoints intermedios (step 3500, 3750) útiles para estudiar el efecto del rango y del paso de entrenamiento en la calidad del intercambio.
- Experimentación con vídeo (LTX-2): los pesos experimentales de LTX-2 permiten probar intercambio de cabeza en flujos de generación de vídeo, aunque el propio autor los etiqueta como experimentales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repositorio ocupa 13,3 GB en disco, pero el consumo en inferencia depende del modelo base cargado (Qwen Image 2.1, FLUX.2 Klein 4B/9B, Krea 2 o LTX-2) y de la precisión utilizada.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño de los modelos base asociados (FLUX.2 Klein 4B y 9B, Qwen Image 2.1), se requiere una GPU con VRAM suficiente para el modelo base completo más el LoRA; no se especifican modelos concretos.
- Cabe en GPU de consumo: no disponible. Los modelos base de 4B podrían ser los más ligeros de la familia, pero no se confirma en la documentación.
- Opciones de despliegue: ComfyUI (workflows JSON incluidos) y la librería diffusers (declarada como library_name). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusión de imagen.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de intercambio de rostro o cuerpo basados en LoRA para estas familias de modelos base.

## Limitaciones y advertencias

- El autor advierte explícitamente de no usar ni compartir resultados que involucren a figuras públicas o a personas que no hayan dado su consentimiento.
- Cada release tiene su propio modelo base, orden de entrada, prompt y contrato de workflow; usar el LoRA con un modelo base distinto al indicado puede degradar el resultado.
- Los ejemplos y workflows del repositorio son demostraciones, no una garantía de resultados idénticos en cualquier imagen.
- El orden de las imágenes de entrada varía entre versiones: varias releases de head swap usan el cuerpo primero y el rostro de referencia segundo.
- La fuerza del LoRA recomendada parte de 1.0 y debe ajustarse según el modelo base, la resolución y la imagen de referencia.
- Los pesos de LTX-2 están marcados como experimentales.
- El modelo está etiquetado únicamente para inglés (en).
- No se documentan sesgos conocidos, tasas de alucinación ni limitaciones de contexto, al no tratarse de un modelo de lenguaje.
- La licencia MIT permite uso comercial, pero las restricciones éticas sobre consentimiento y figuras públicas siguen aplicando según el propio autor.

## Enlaces

- Hugging Face: https://huggingface.co/Dr8g0nZ/BFS-Best-Face-Swap
- Guía Qwen Image 2.1 (head): docs/qwen-image-2.1.md
- Guía Qwen Image 2.1 (body): docs/qwen-image-2.1-body.md
- Guía Qwen Image 2.1 (body selectivo): docs/qwen-image-2.1-body-selective.md
- Guía Qwen Image Edit 2509/2511: docs/qwen-image-edit.md
- Guía FLUX.2 Klein: docs/flux-2-klein.md
- Guía Krea 2: docs/krea-2.md
- Guía LTX-2 experimental: docs/ltx-2.md
- Workflow head swap Qwen 2.1: workflows/Head Swap V1 Qwen 2.1 Workflow.json
- Workflow body swap Qwen Image 2.1: workflows/Body Swap Qwen Image 2.1 - V1.json
- Workflow body swap selectivo: workflows/Body Swap Selective Qwen Image 2.1 - V1.0.json
