# gatheluck/siglip2-giant-imagenet1k-1percent-probes

## Resumen

Los *probes* SigLIP 2 Giant para ImageNet-1K al 1% son clasificadores ligeros entrenados sobre un codificador de visión congelado. No se trata de un modelo generativo ni de un modelo multimodal completo, sino de dos cabezas de clasificación (una lineal y otra basada en atención) que se acoplan a `google/siglip2-giant-opt-patch16-384` para resolver clasificación de imágenes en 1.000 clases de ImageNet-1K. El autor es el equipo Vision Model Baselines, publicado bajo la cuenta `gatheluck`.

El interés de esta ficha es metodológico: sirve como referencia reproducible de hasta dónde llega un codificador de visión de gran tamaño cuando solo se dispone de un 1% de los datos de entrenamiento (12.811 imágenes) y se congela el *backbone*. Con un *probe* lineal se alcanza un 71,62% de top-1 en el split de validación completo (50.000 imágenes) y con un *probe* atencional se llega al 73,40%, tras 100 épocas de entrenamiento.

El repositorio es muy pequeño (0,0 GB), contiene únicamente los tensores entrenables de cada *probe* en formato safetensors y no incluye los pesos del codificador, que deben descargarse por separado desde el repositorio oficial de Google. Es un artefacto de evaluación, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de vision SigLIP 2 Giant (ViT, patch 16, 384 px) congelado + probe de clasificacion (lineal o atencional) |
| Parametros totales | No disponible (el repo solo contiene los tensores del probe; el codificador se descarga aparte) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada de imagen 224 x 224 en los probes) |
| Tipos de cuantizacion | No disponible (pesos exportados en safetensors, sin variantes GGUF ni cuantizadas) |
| Idiomas soportados | No disponible (clasificacion de imagenes, sin procesamiento de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El sistema se compone de dos partes. Por un lado, el codificador SigLIP 2 Giant en su variante `opt-patch16-384`, que se mantiene congelado durante todo el entrenamiento. Por otro, un *probe* entrenable: en la variante lineal (LP) se aplica una capa lineal sobre la característica de 1.536 dimensiones obtenida tras *pooling* MAP y normalización L2; en la variante atencional (AP) se proyectan los *tokens* de parche finales a anchura 512 y se aplica un bloque de atención cruzada y MLP con pre-LayerNorm, 32 *queries* aprendidas y ocho cabezas, promediando después las salidas de las *queries* y aplicando el clasificador entrenado.

Ambos *probes* se entrenaron con semilla 0 durante 100 épocas sobre 12.811 imágenes (el 1% del split de entrenamiento de ImageNet-1K) y se evaluaron sobre las 50.000 imágenes completas del split de validación ILSVRC2012. La normalización de imagen es la original de SigLIP (media y desviación típica de 0,5 por canal RGB) y la entrada es de 224 x 224 píxeles. El autor verificó la exportación comparando byte a byte los tensores con el *checkpoint* de entrenamiento y comprobando que los *logits* coincidían en las 1.000 clases para tres imágenes de validación de clases distintas.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1K mediante *probe* lineal o atencional.
- Extracción de características visuales con el codificador SigLIP 2 Giant congelado (1.536 dimensiones tras *pooling* MAP).
- Evaluación comparativa de *probes* sobre un *backbone* fijo (protocolo de *linear probing* y *attentive probing*).
- No soporta generación de texto, *tool calling*, agentes, razonamiento multi-paso ni capacidades multilingües.
- No incluye modo *thinking*, visión generativa, audio ni ninguna otra modalidad más allá de la clasificación visual.

## Casos de uso

- Reproducción de resultados académicos: cargar el *probe* lineal o atencional junto al codificador oficial fijado y replicar el 71,62% o 73,40% de top-1 sobre el split de validación de ImageNet-1K.
- Estudio de eficiencia en *few-shot*: comparar cuánto rinde un *backbone* grande con solo un 1% de datos frente a alternativas más pequeñas con más datos.
- *Baseline* para investigación en *probing*: usar el *probe* lineal como referencia mínima y el atencional como referencia con atención cruzada para medir la ganancia de arquitecturas de cabeza más expresivas.
- Validación de *pipelines* de extracción de características: comprobar que la integración de SigLIP 2 Giant en un *pipeline* propio produce las mismas características y *logits* que el *checkpoint* de referencia.
- Docencia y formación: ejemplo mínimo y verificable de cómo separar codificador congelado y cabeza entrenable en visión por computador.
- Auditoría de exportación de pesos: usar los *checksums* SHA-256 del `task_config.json` para verificar la integridad de tensores en procesos de empaquetado o distribución.

## Benchmarks y rendimiento

| Probe | Top-1 en validacion ImageNet-1K (50.000 imagenes) | Epocas | Datos de entrenamiento |
|---|---:|---:|---|
| Lineal (LP), semilla 0 | 71,62% | 100 | 12.811 imagenes (1% de ImageNet-1K) |
| Atencional (AP), semilla 0 | 73,40% | 100 | 12.811 imagenes (1% de ImageNet-1K) |

No se han publicado en la informacion disponible resultados adicionales (MMLU, HumanEval, GSM8K u otros) ni comparaciones numericas con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; dependerá del codificador SigLIP 2 Giant (que hay que descargar aparte) y de si se ejecuta en fp32, fp16 o bf16.
- GPU recomendadas: no disponible; el codificador Giant es de gran tamaño, por lo que se recomienda al menos una GPU de datacenter (A100, H100) para inferencia cómoda, aunque no se aportan cifras concretas.
- ¿Cabe en GPU de consumo? No disponible; el *probe* en sí es muy pequeño (el repo ocupa 0,0 GB), pero el codificador completo condiciona el requisito real.
- Opciones de despliegue: carga manual con `safetensors.torch.load_file` sobre un modelo de tarea construido con el lector correspondiente y el codificador congelado, tal como muestra la model card; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de clasificación visual de este tipo).
- Latencia y *throughput*: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gatheluck/siglip2-giant-imagenet1k-1percent-probes (LP) | No disponible (solo probe) | Imagen 224 x 224 | 71,62% top-1 en ImageNet-1K val | MIT | Hugging Face |
| gatheluck/siglip2-giant-imagenet1k-1percent-probes (AP) | No disponible (solo probe) | Imagen 224 x 224 | 73,40% top-1 en ImageNet-1K val | MIT | Hugging Face |
| google/siglip2-giant-opt-patch16-384 (codificador base) | No disponible en la informacion | Imagen (patch 16, 384 px nativo) | No disponible | No disponible en la informacion | Hugging Face |

No se dispone de datos de otros *probes* comparables (por ejemplo, de otros *backbones* o de otros porcentajes de ImageNet-1K) en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: solo clasifica imágenes en las 1.000 clases de ImageNet-1K; no genera texto ni responde a instrucciones.
- El *probe* está entrenado con solo el 1% de ImageNet-1K (12.811 imágenes), por lo que su precisión está acotada por ese régimen de datos reducido.
- El codificador no se incluye en el repositorio: hay que descargarlo por separado desde el repositorio oficial de Google en la revisión fijada; usar otra revisión puede invalidar la reproducibilidad.
- La verificación de exportación cubre únicamente tres imágenes de validación; no garantiza equivalencia byte a byte en todos los casos de uso.
- Sesgos conocidos: no documentados en la model card; al heredar el codificador SigLIP 2, puede arrastrar sesgos de los datos de preentrenamiento de dicho codificador.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificaciones erróneas o sobreconfiadas fuera de la distribución de ImageNet.
- Restricciones de licencia: los parámetros entrenados por el equipo son MIT; el codificador SigLIP 2 y el dataset ImageNet se rigen por sus propias licencias y deben obtenerse de sus proveedores (ver `NOTICE`).
- Para producción: no se recomienda su uso como clasificador general; está pensado como artefacto de evaluación y comparación metodológica.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gatheluck/siglip2-giant-imagenet1k-1percent-probes
- Codificador base: https://huggingface.co/google/siglip2-giant-opt-patch16-384
- Revisión fijada del codificador: https://huggingface.co/google/siglip2-giant-opt-patch16-384/tree/1c8015dd461630ba471a9e1a382c80dbb8d3a0a0
- Proyecto Vision Model Baselines (Figura 5): https://gatheluck.github.io/VisionModelBaselines/#figure-five
