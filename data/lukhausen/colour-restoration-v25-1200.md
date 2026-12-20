# Lukhausen/colour-restoration-v25-1200

## Resumen

Colour-restoration-v25-1200 es un repositorio de LoRAs (adaptadores de bajo rango) para restauración fotográfica, publicado por el usuario Lukhausen en Hugging Face. No es un modelo base, sino un conjunto de dos adaptadores de rango 128 entrenados sobre FLUX.2 Klein Base 9B, orientados a dos tareas concretas: corregir dominantes de color, decoloración y manchas en fotografías que ya tienen color, y colorizar fotografías en blanco y negro.

El paquete incluye dos adaptadores (`colour.safetensors` y `mono.safetensors`) junto con sus respectivos embeddings de prompt (`colour-prompt.safetensors` y `mono-prompt.safetensors`), pensados para el flujo de trabajo de imagen de referencia en cuatro pasos de FLUX.2 Klein 9B. La inferencia se plantea sobre el modelo destilado con 4 pasos, guidance 1.0 y escala de LoRA 1.0, sustituyendo el codificador de texto por el tensor `prompt_embeds` del embedding correspondiente.

Su relevancia es acotada pero específica: ofrece un pipeline reproducible para digitalización de archivo fotográfico y restauración de colecciones, con la advertencia explícita del autor de que la colorización es especulativa y que los adaptadores generan referencias de color para un proceso de restauración posterior, no resultados finales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 128) sobre FLUX.2 Klein Base 9B (modelo de difusión) |
| Parametros totales | No disponible (adaptadores LoRA; el modelo base tiene 9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible en la ficha; el autor remite a las condiciones de acceso y licencia del modelo base |
| Formato de pesos | safetensors (adaptadores LoRA y embeddings de prompt) |

## Arquitectura y entrenamiento

Se trata de dos adaptadores LoRA de rango 128 sobre FLUX.2 Klein Base 9B, un modelo de difusión texto-a-imagen de 9.000 millones de parámetros de Black Forest Labs. El adaptador `colour.safetensors` se entrenó con 840 actualizaciones de color dentro de una ejecución mixta de 1.200 pasos; el adaptador `mono.safetensors` acumula 360 actualizaciones originales en blanco y negro más 840 actualizaciones adicionales en blanco y negro. Cada adaptador va acompañado de un embedding de prompt que se usa en lugar del codificador de texto, lo que elimina la variabilidad introducida por prompts escritos a mano.

El flujo de inferencia previsto es el de imagen de referencia de FLUX.2 Klein 9B en su revisión `92196c8e11f7b6cf2b7493e037d8c5345c559216`, con el modelo destilado, 4 pasos de inferencia, guidance 1.0 y escala de LoRA 1.0. El repositorio ocupa 0,9 GB y se distribuye con la librería `diffusers` y el pipeline `image-to-image`.

## Capacidades

- Restauración de color en fotografías que ya tienen color: corrige dominantes de color, decoloración, manchas y tono desigual.
- Colorización de fotografías en blanco y negro a color realista, con tonos de piel, vegetación, cielo, ropa y materiales verosímiles.
- Preservación de composición, formas, texturas, iluminación y detalles finos de la imagen de referencia.
- Flujo de trabajo de imagen de referencia en cuatro pasos, con embedding de prompt dedicado por adaptador.
- Selección de adaptador por tipo de fotografía: uno para color existente y otro para blanco y negro.
- No se documentan capacidades de generación de texto, razonamiento, código, tool calling, agentes ni multilingüismo, por tratarse de un modelo de imagen.

## Casos de uso

- Digitalización de archivo fotográfico: aplicar el adaptador `mono` a escaneos en blanco y negro para obtener una referencia de color que guíe la restauración manual posterior, manteniendo el original como fuente de verdad.
- Corrección de dominantes en colecciones antiguas: usar el adaptador `colour` sobre fotografías con virajes amarillos o magentas para normalizar el tono antes de un proceso de retoque.
- Restauración de copias impresas degradadas: tratar manchas y decoloración desigual en fotografías con color existente, preservando la iluminación de la escena original.
- Flujos de trabajo en lote con `diffusers`: integrar los adaptadores en un pipeline `image-to-image` para procesar carpetas completas de escaneos con el mismo embedding de prompt, sin depender de prompts manuales.
- Previsualización para proyectos de restauración: generar rápidamente una referencia coloreada que el restaurador use como guía antes de invertir tiempo en retoque fino.
- Investigación en colorización especulativa: comparar el comportamiento de los dos adaptadores sobre el mismo corpus para estudiar qué tipo de imágenes producen derivas de color o pérdida de detalle.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El modelo base FLUX.2 Klein 9B requiere una GPU con memoria suficiente para un modelo de difusión de 9.000 millones de parámetros; no se especifican cifras de VRAM en la información disponible.
- Los adaptadores LoRA añaden una sobrecarga mínima sobre el modelo base; el repositorio completo ocupa 0,9 GB.
- No se indican GPU recomendadas (A100, H100, RTX 4090 u otras) en la información disponible.
- No se confirma si cabe en GPU de consumo; depende del modelo base y de la cuantización empleada, dato no disponible.
- Opciones de despliegue: la librería declarada es `diffusers` con pipeline `image-to-image`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusión.
- Latencia y throughput: no disponibles. El flujo previsto usa 4 pasos de inferencia con el modelo destilado, lo que reduce el coste frente a un muestreo completo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lukhausen/colour-restoration-v25-1200 | LoRA sobre FLUX.2 Klein Base 9B | Adaptadores rango 128; base 9B | No disponible | No disponible (remite al modelo base) | Hugging Face, 0 descargas, 0 likes |
| black-forest-labs/FLUX.2-klein-base-9B | Modelo base de difusión | 9B | No disponible | Según model card del base | Hugging Face |
| black-forest-labs/FLUX.2-klein-9B | Modelo destilado para inferencia | 9B | No disponible | Según model card del base | Hugging Face |

No se dispone de datos de rendimiento ni de otros adaptadores comparables en la información proporcionada.

## Limitaciones y advertencias

- La colorización es especulativa: las salidas pueden introducir dominantes de color, ignorar la iluminación original o alterar detalles finos.
- El autor recomienda conservar siempre la fotografía original y tratar la salida como referencia de color para un proceso de restauración posterior, no como resultado final.
- La licencia del repositorio no está indicada; el uso comercial queda sujeto a las condiciones de acceso y licencia de FLUX.2 Klein Base 9B y FLUX.2 Klein 9B.
- El repositorio registra 0 descargas y 0 likes, por lo que no hay evidencia pública de validación por parte de la comunidad.
- No se documentan sesgos conocidos, cobertura idiomática ni límites de resolución de imagen.
- La inferencia está ligada a una revisión concreta del modelo base (`92196c8e11f7b6cf2b7493e037d8c5345c559216`); cambios de revisión pueden afectar la compatibilidad de los adaptadores y de los embeddings de prompt.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Lukhausen/colour-restoration-v25-1200
- Modelo base de entrenamiento: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-9B
- Modelo base de inferencia: https://huggingface.co/black-forest-labs/FLUX.2-klein-9B
