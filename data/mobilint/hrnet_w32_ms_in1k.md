# mobilint/hrnet_w32_ms_in1k

## Resumen

`mobilint/hrnet_w32_ms_in1k` es una compilación y empaquetado del modelo de clasificación de imágenes HRNet-W32 (variante `ms_in1k`, entrenada en ImageNet-1k) que Mobilint publica en formato MXQv7 dentro de su librería `mobilint`. El modelo original procede de la librería `timm` de Hugging Face (arquitectura HRNet-W32, 32 canales en la rama de alta resolución), y esta versión está orientada a la ejecución en el acelerador ARIES-RB de Mobilint, con modos de ejecución `single`, `multi`, `global4` y `global8`.

El interés de esta ficha es doble: por un lado, es un checkpoint listo para desplegar en hardware de Mobilint con una precisión top-1 declarada de 0,78256 sobre las 50 000 imágenes de validación de ImageNet; por otro, sirve como ejemplo de cómo se empaquetan y verifican modelos de visión para aceleradores específicos (hash SHA-256, informe de release check, retención de precisión del 99,77 % respecto al modelo de referencia).

No es un modelo de lenguaje: no genera texto, no tiene ventana de contexto ni soporte multilingüe. Es un clasificador de imágenes de 1000 clases (ImageNet-1k) pensado para inferencia de visión por computador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HRNet-W32 (High-Resolution Network, 32 canales en la rama de alta resolución) |
| Parametros totales | no disponible (el checkpoint empaquetado pesa 48 936 718 bytes en MXQv7) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | MXQv7 (formato propietario de Mobilint); no se detallan niveles de cuantización |
| Idiomas soportados | no aplica (clasificación de imágenes) |
| Licencia | MIT (checkpoint); el código de timm es Apache-2.0 |
| Formato de pesos | MXQv7 (carpeta `aries-rb/`); el upstream de timm está en safetensors/PyTorch |

## Arquitectura y entrenamiento

HRNet (High-Resolution Network) es una red convolucional diseñada para mantener representaciones de alta resolución a lo largo de toda la red. En lugar de reducir la resolución y recuperarla mediante decodificadores, HRNet mantiene en paralelo varias ramas de resolución (desde la resolución original hasta 1/32) y las intercambia información de forma repetida. La variante W32 usa 32 canales en la rama de mayor resolución y un bloque básico por etapa; el sufijo `ms_in1k` indica entrenamiento con *multi-scale* sobre ImageNet-1k.

El entrenamiento se realizó sobre ImageNet-1k (1000 clases, aproximadamente 1,28 millones de imágenes de entrenamiento y 50 000 de validación). El modelo card de Mobilint no documenta el número exacto de épocas, la composición del dataset ni si hubo técnicas de aumento adicionales más allá del multi-scale declarado. El empaquetado MXQv7 se generó con la herramienta de release check 1.5.1 (run `20261205T111608Z-0c090c74`, toolchain `2ce0bc8a4676`) y soporta esquemas de inferencia `single`, `multi`, `global4` y `global8`, que corresponden a distintos modos de reparto/paralelismo sobre el acelerador ARIES-RB.

## Capacidades

- Clasificación de imágenes en 1000 clases de ImageNet-1k (top-1 y top-5).
- Extracción de características visuales de alta resolución gracias a la preservación de mapas de alta resolución de HRNet.
- Inferencia en el acelerador ARIES-RB de Mobilint en cuatro modos (`single`, `multi`, `global4`, `global8`).
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües.
- No dispone de modo thinking, visión generativa, audio ni otras modalidades.

## Casos de uso

- Clasificación automática de imágenes en pipelines de producción: el modelo asigna una de las 1000 clases de ImageNet a cada imagen; su top-1 de 0,78256 sobre validación lo hace adecuado como clasificador genérico cuando no se requiere una taxonomía personalizada.
- Etiquetado previo en sistemas de moderación de contenido: como primera etapa para filtrar categorías de ImageNet (animales, objetos, escenas) antes de pasar a un modelo específico o a revisión humana.
- Extracción de features para búsqueda visual: las representaciones de alta resolución de HRNet pueden usarse como embeddings para recuperación por similitud o clustering de imágenes.
- Clasificación en el borde (edge) sobre hardware ARIES-RB: el empaquetado MXQv7 y los modos `global4`/`global8` permiten repartir la inferencia en el acelerador de Mobilint para aplicaciones de cámara o inspección industrial.
- Benchmark de referencia para validar el toolchain de Mobilint: el informe de release check con hash y precisión permite comprobar que una nueva versión de la toolchain no degrada la precisión (retención declarada del 99,77 %).
- Base para fine-tuning en dominios específicos: al proceder de timm, el checkpoint original puede reentrenarse sobre datasets propios (por ejemplo, defectos de fabricación o especies vegetales) antes de recompilarlo a MXQv7.
- Detección de objetos en dos etapas: usar HRNet-W32 como backbone de un detector (con una cabeza adicional) en lugar de un clasificador puro, aprovechando sus mapas de alta resolución.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor |
|---|---|---|
| ImageNet-1k (val, 50 000 muestras) | Top-1 accuracy | 0,78256 (78,256 %) |
| Retencion respecto al modelo de referencia | Top-1 accuracy | 99,77 % |

No se han publicado en la información disponible resultados de top-5, latencia ni throughput. La evaluación se realizó con el protocolo `imagenet/imagenet-top1@1` sobre el conjunto `imagenet/val/all-50000` (hashes de anotaciones y lista de muestras documentados en el model card).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el checkpoint MXQv7 ocupa 48 936 718 bytes (aproximadamente 46,7 MiB), por lo que el peso en memoria es reducido, pero no se documenta el pico de activaciones.
- GPU recomendadas: el modelo está empaquetado para el acelerador ARIES-RB de Mobilint; no se documentan requisitos para GPU convencionales (A100, H100, RTX 4090).
- Cabe en GPU de consumo: no disponible; al ser un modelo de ~47 MB en disco, es plausible que quepa en cualquier GPU moderna, pero no hay confirmación en la información.
- Opciones de despliegue: librería `mobilint` con los modos `single`, `multi`, `global4` y `global8`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un clasificador de imágenes).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/hrnet_w32_ms_in1k | no disponible (checkpoint 46,7 MiB) | no aplica | 0,78256 | MIT | Hugging Face (repo mobilint) |
| timm/hrnet_w32.ms_in1k | no disponible | no aplica | no disponible en esta ficha | MIT (checkpoint) / Apache-2.0 (codigo) | Hugging Face (repo timm) |
| Otras variantes HRNet-W (p. ej. w18, w40, w64) | no disponible | no aplica | no disponible en esta ficha | MIT / Apache-2.0 | Hugging Face (repo timm) |

La comparativa se limita a la familia HRNet de timm porque no se han proporcionado datos de otros clasificadores (ResNet, EfficientNet, ConvNeXt) en la información disponible. El modelo de Mobilint es esencialmente el mismo checkpoint que `timm/hrnet_w32.ms_in1k`, reempaquetado a MXQv7 para ARIES-RB; la diferencia está en el formato y en la verificación de precisión, no en la arquitectura.

## Limitaciones y advertencias

- Es un clasificador de 1000 clases de ImageNet: no responde a prompts, no genera texto y no admite instrucciones en lenguaje natural.
- Riesgo de sesgo y error: como todo modelo entrenado en ImageNet-1k, hereda los sesgos de ese dataset (desequilibrio de clases, sesgos geográficos y culturales en las anotaciones).
- Precisión top-1 del 78,26 %: implica un 21,74 % de errores en validación; no es adecuado para tareas críticas sin una etapa de verificación o un modelo de mayor capacidad.
- Restricciones de licencia: el checkpoint declara MIT, pero el código de timm es Apache-2.0 y el model card advierte de que la licencia upstream sigue siendo aplicable y la publicación no concede derechos adicionales. No se registraron términos del dataset (ImageNet-1k) en el onboarding, por lo que conviene revisar las condiciones de uso de ImageNet para uso comercial.
- Dependencia de hardware: el formato MXQv7 está orientado al acelerador ARIES-RB de Mobilint; no se documenta su ejecución en GPU convencionales ni en CPU.
- Documentación incompleta: no se detallan número de parámetros, top-5, latencia, throughput ni composición exacta del entrenamiento.
- Fecha de creación del repositorio (2026-12-15) y ausencia de descargas y likes: el modelo es reciente y no cuenta aún con validación de la comunidad.
- No apto para despliegue en producción sin pruebas propias de precisión y latencia en el hardware objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/hrnet_w32_ms_in1k
- Modelo upstream en timm: https://huggingface.co/timm/hrnet_w32.ms_in1k
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
- Licencia de timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/hrnet_w32_ms_in1k
