# beycanai/krea-2-turbo-realism

## Resumen

Krea 2 Turbo Realism es un checkpoint fusionado en un único archivo del modelo de difusión de Krea 2 Turbo, publicado por el usuario beycanai en Hugging Face. Se trata de un modelo de generación de imágenes texto-a-imagen (text-to-image) basado en una arquitectura DiT (Diffusion Transformer) de 12.820 millones de parámetros, en el que se ha integrado ("baked") un LoRA de realismo directamente sobre los pesos base para evitar cargar el LoRA en tiempo de inferencia.

El modelo resuelve el problema de tener que gestionar dos archivos separados (checkpoint base y LoRA) en flujos de trabajo de ComfyUI: aquí todo está en un solo archivo listo para el nodo `UNETLoader`. Se ofrece en dos formatos: BF16 (~24,5 GiB) e INT8 ConvRot (~12,6 GiB), este último para equipos con menos VRAM.

Su relevancia radica en la combinación de la calidad de Krea 2 Turbo con el estilo fotorrealista del LoRA Realistic Snapshot, con una receta de fusión verificada tensor a tensor y trazabilidad completa (hash SHA-256 y receta documentada). El repositorio ocupa 39,8 GB en total y no registra descargas ni likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) |
| Parámetros totales | 12,82 B (12.818.647.116) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 + F32; INT8 ConvRot (tensorwise, group size 256) |
| Idiomas soportados | en (inglés) |
| Licencia | krea-2-community-license |
| Formato de pesos | safetensors (single-file para ComfyUI) |

## Arquitectura y entrenamiento

El modelo es un Diffusion Transformer (DiT) de Krea 2 Turbo, con 430 tensores y 12.818.647.116 parámetros. Sobre la base `krea/Krea-2-Turbo` (reempaquetada desde `Comfy-Org/Krea-2`) se aplicó una fusión con el LoRA de realismo "Realistic Snapshot – Krea 2 v1.0" de MonkeyForever, en formato LoKr (`RealisticSnapshotKrea2V2.safetensors`), a intensidad 1,00. El autor recomienda 1,5, pero la fusión usa 1,0 porque a 1,5 algunas imágenes se quemaban con altas luces sobreexpuestas.

La fusión se realizó con el nodo stock `LoraLoaderModelOnly` de ComfyUI (versión 0.48.2), siguiendo el grafo `UNETLoader → LoraLoaderModelOnly → ModelSave`; dicho grafo está embebido en la cabecera del safetensors (`__metadata__.workflow`). Tras el guardado se aplicaron dos correcciones: restaurar 159 tensores F32 del base (norm scales y capas de modulación `mod.lin` / `last.modulation.lin`) que `ModelSave` había convertido a BF16, y eliminar el prefijo `model.diffusion_model.` de las claves.

La verificación tensor a tensor frente al base `krea2_turbo_bf16.safetensors` muestra: 256 de 430 tensores modificados, 12,50 B de 12,82 B de parámetros (97,5%), deriva global `‖ΔW‖_F / ‖W‖_F` del 1,97% y fuerza efectiva media del LoKr de 0,9994 (mín. 0,9957, máx. 1,0000). Los módulos afectados son exactamente los de atención (`wq/wk/wv/wo/gate`) y MLP (`up/gate/down`) de todos los bloques `blocks.*` y `txtfusion.*`. La versión INT8 ConvRot se convirtió siguiendo la referencia de `Comfy-Org/Krea-2`, con cuantización de 224 tensores a INT8 tensorwise con escala F32 por fila `[N, 1]` y grupo ConvRot de 256, seleccionando el ratio de recorte entre 80 candidatos `linspace(0.55, 1.0, 80)` que minimiza el error cuadrático.

## Capacidades

- Generación de imágenes texto-a-imagen con estilo fotorrealista (realismo integrado en los pesos).
- Generación de imágenes en una sola pasada (modelo Turbo, sin necesidad de múltiples pasos de refinado según su nombre).
- Compatible con ComfyUI mediante el nodo `Load Diffusion Model (UNETLoader)`.
- Cuantización INT8 ConvRot soportada en ComfyUI con comfy-kitchen.
- No consta soporte de tool calling, agentes, visión, audio ni modos de razonamiento en la información disponible.

## Casos de uso

- Generación de retratos fotorrealistas para proyectos creativos: el modelo permite obtener imágenes con aspecto de fotografía sin cargar LoRAs adicionales, simplificando el flujo en ComfyUI a un solo archivo.
- Producción de material gráfico para marketing y redes sociales: al estar el realismo integrado, cualquier prompt de escena cotidiana o producto tiende a un acabado fotográfico, reduciendo el número de reintentos.
- Flujos de trabajo en ComfyUI con nodos simples: un único `UNETLoader` sustituye el par checkpoint + `LoraLoader`, lo que simplifica pipelines y reduce puntos de fallo.
- Despliegue en equipos con VRAM limitada: la variante INT8 ConvRot (~12,6 GiB) permite cargar el modelo en GPUs de 16-24 GB frente a los ~24,5 GiB del BF16.
- Exploración estética y prototipado: al ser un merge verificado con deriva del 1,97% respecto al base, sirve como referencia reproducible para comparar el efecto del LoRA a distintos niveles (por ejemplo, probar 1,5 frente a 1,0).
- Integración en pipelines de generación por lotes: el safetensors de archivo único y con claves sin prefijo facilita cargarlo desde scripts que usen la librería `diffusion-single-file` o la API de ComfyUI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~24,5 GiB en BF16 y ~12,6 GiB en INT8 ConvRot (tamaños de archivo); la VRAM real de ejecución depende de la resolución y el batch.
- GPU recomendadas: no disponible. El proceso de conversión a INT8 se realizó en una RTX 3090 (24 GB), por lo que la variante INT8 podría caber en GPUs de esa gama.
- Compatibilidad con GPU consumer: plausible en tarjetas de 24 GB para INT8 y ajustando resolución; no se indica oficialmente.
- Opciones de despliegue: ComfyUI (nodo `UNETLoader`), con soporte de comfy-kitchen para INT8 ConvRot. Otras herramientas no están confirmadas en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Krea 2 Turbo Realism (este) | 12,82 B | no disponible | sin benchmarks públicos | krea-2-community-license | Hugging Face (beycanai) |
| Krea 2 Turbo (base) | 12,82 B (base referenciada) | no disponible | sin datos en la ficha | krea-2-community-license | Hugging Face (krea/Krea-2-Turbo, Comfy-Org/Krea-2) |
| Krea 2 Raw | no disponible | no disponible | no disponible | no disponible | Hugging Face (referenciado) |
| Realistic Snapshot LoRA v1.0 | LoRA LoKr | no disponible | no disponible | no disponible | Civitai |

## Limitaciones y advertencias

- Solo se fusionó y probó sobre Krea 2 Turbo; el LoRA no se probó sobre Krea 2 Raw, por lo que no existe versión Raw.
- La intensidad 1,5 recomendada por el autor del LoRA provoca imágenes quemadas o sobreexpuestas; esta fusión usa 1,0, con un realismo potencialmente menor.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación visual: no se documenta, pero al ser un modelo de difusión no garantiza fidelidad literal a prompts complejos.
- Limitación de idioma: la model card solo declara inglés ("en"); el comportamiento con prompts en castellano no está documentado.
- Licencia: krea-2-community-license; el uso comercial está sujeto a los términos del PDF enlazado. Es licencia "other", no estándar.
- La variante INT8 requiere una versión de ComfyUI con soporte de comfy-kitchen INT8 ConvRot; sin ella, el archivo no se carga.
- 44 tensores que son F32 en el base se almacenan en BF16 en la versión INT8 (redondeo), igual que en la referencia de Comfy-Org.
- El modelo tiene 0 descargas y 0 likes: no hay evidencia de comunidad ni validación externa.

## Enlaces

- [Hugging Face: beycanai/krea-2-turbo-realism](https://huggingface.co/beycanai/krea-2-turbo-realism)
- [Modelo base: krea/Krea-2-Turbo](https://huggingface.co/krea/Krea-2-Turbo)
- [Comfy-Org/Krea-2](https://huggingface.co/Comfy-Org/Krea-2)
- [LoRA original en Civitai: Realistic Snapshot – Krea 2 v1.0](https://civitai.com/models/2268008/realistic-snapshot-moss-image-krea2-zit?modelVersionId=3371723)
- [Licencia krea-2-community-license (PDF)](https://huggingface.co/beycanai/krea-2-turbo-realism/blob/main/LICENSE.pdf)
