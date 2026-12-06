# gatheluck/raev2-k7-imagenet1k-1percent-probes

## Resumen

RAEv2 K7 ImageNet-1K 1% probes es un conjunto de readouts (sondas de evaluacion) entrenados por el equipo Vision Model Baselines sobre el modelo base congelado facebook/dinov3-vitl16-pretrain-lvd1689m. No es un modelo generativo ni un encoder independiente: son cabezas lineales y atencionales que se montan sobre las caracteristicas de parches extraidas por DINOv3 ViT-L/16 para medir la calidad de las representaciones en clasificacion de imagenes con muy pocas etiquetas.

El paquete acompana a la figura 5 del articulo *Revisiting Vision Model Baselines in the Deep Learning Era* y sirve como referencia reproducible de los protocolos de evaluacion del proyecto. Cada fichero corresponde a una semilla 0 entrenada de forma separada sobre el subconjunto del 1% de ImageNet-1K etiquetado para entrenamiento, con 100 epocas.

Su relevancia es metodologica: permite replicar exactamente los resultados de linear probing (LP) y attentive probing (AP) del paper sin reentrenar las sondas, siempre que se disponga del checkpoint original de DINOv3 ViT-L/16. El repositorio pesa 0.0 GB porque solo contiene los tensores de las sondas y los ficheros de configuracion, no los pesos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sondas lineales y atencionales sobre encoder ViT-L/16 (DINOv3) congelado; tokenizer K7 de RAEv2 |
| Parametros totales | no disponible (los pesos del repositorio son solo las sondas; el base ViT-L/16 se obtiene por separado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; opera sobre parches de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | DINOv3 License (license_name: dinov3-license, license: other) |
| Formato de pesos | safetensors (lp-seed-0.safetensors, ap-seed-0.safetensors) |

## Arquitectura y entrenamiento

El modelo base es un Vision Transformer ViT-L/16 de DINOv3 preentrenado con el dataset LVD-1689M. Sobre sus caracteristicas congeladas se entrena un tokenizer K7 que lee los parches de las capas 11, 13, 15, 17, 19, 21 y 23 (indexadas desde cero), promedia esas capas y anade la media espacial difundida de la ultima capa seleccionada. Se excluyen los tokens CLS y de registro. El generador de difusion y el decoder de RAEv2 no se utilizan en esta evaluacion.

Se exportan dos readouts entrenados con semilla 0 durante 100 epocas sobre el 1% etiquetado de ImageNet-1K: una sonda lineal (LP) y una sonda atencional (AP). El fichero task_config.json documenta cada protocolo, la interfaz de caracteristicas, el digest del modelo base, los nombres, formas y dtypes esperados de los tensores, y el digest de cada fichero. Para reproducir la evaluacion hay que construir el modelo de evaluacion correspondiente, cargar el base congelado de Meta y asignar los tensores de la sonda a los parametros entrenables con el mismo nombre, comprobando previamente el conjunto completo de claves y sus formas.

## Capacidades

- Clasificacion de imagenes en ImageNet-1K mediante linear probing y attentive probing sobre caracteristicas DINOv3.
- Extraccion de caracteristicas de parches con agregacion multicapa (capas 11 a 23) y media espacial de la ultima capa.
- Evaluacion reproducible de baselines de vision con protocolos fijados en task_config.json.
- Verificacion de exportacion: el readout exportado y el modelo de entrenamiento original coincidieron byte a byte en tres ejemplos reales de evaluacion.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No incluye vision generativa: el generador de difusion y el decoder de RAEv2 quedan fuera del alcance.

## Casos de uso

- Reproduccion de resultados del paper: cargar el base DINOv3 ViT-L/16 y las sondas para replicar las cifras de la figura 5 y las tablas suplementarias 27 y 28 sin reentrenar.
- Benchmark de representaciones con pocas etiquetas: usar el protocolo del 1% de ImageNet-1K para comparar nuevas tecnicas de preentrenamiento contra esta referencia fija.
- Validacion de pipelines de evaluacion: comprobar que la implementacion propia del tokenizer K7 y de las cabezas produce los mismos tensores que task_config.json especifica.
- Auditoria de checkpoints: verificar digests, nombres y formas de tensores antes de desplegar sondas en un entorno de investigacion.
- Estudio de linear frente a attentive probing: comparar la brecha de rendimiento (51.95% frente a 68.09% top-1) para analizar cuanto aporta la atencion sobre caracteristicas congeladas.
- Docencia y formacion: ejemplo minimo y bien documentado de evaluacion con cabezas congeladas sobre un encoder de gran tamano.

## Benchmarks y rendimiento

| Readout | Top-1 accuracy (%) | Epoca | Pesos |
|---|---:|---:|---|
| LP (linear probe) | 51.95 | 100 | weights/lp-seed-0.safetensors |
| AP (attentive probe) | 68.09 | 100 | weights/ap-seed-0.safetensors |

Datos sobre ImageNet-1K con el subconjunto del 1% etiquetado para entrenamiento. Las tablas suplementarias 27 y 28 del paper recogen las puntuaciones completas de evaluacion. No se han publicado en la informacion disponible resultados de MMLU, HumanEval ni GSM8K, que no aplican a este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del checkpoint DINOv3 ViT-L/16 que se cargue por separado.
- GPU recomendadas: no disponibles; el base ViT-L/16 suele requerir GPU de gama alta, pero no hay datos oficiales en esta ficha.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga manual de safetensors con el modelo de evaluacion del repositorio del proyecto; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| RAEv2 K7 ImageNet-1K 1% probes | Sondas LP/AP sobre DINOv3 ViT-L/16 | no disponible (solo sondas) | no aplica | 51.95% LP / 68.09% AP top-1 (1% ImageNet-1K) | DINOv3 License | Hugging Face, repo de 0.0 GB |
| facebook/dinov3-vitl16-pretrain-lvd1689m | Encoder ViT-L/16 | no disponible en esta ficha | no aplica | no disponible en esta ficha | DINOv3 License | Hugging Face |
| Otras sondas del proyecto Vision Model Baselines | Sondas sobre distintos encoders y tokenizers | no disponible | no aplica | no disponible en esta ficha | segun el proyecto | repo github.com/gatheluck/VisionModelBaselines |

No se dispone de datos suficientes para comparar con alternativas externas de la misma categoria mas alla del propio modelo base.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere descargar por separado el checkpoint congelado facebook/dinov3-vitl16-pretrain-lvd1689m de Meta.
- Solo contiene las sondas de la semilla 0; no hay variabilidad entre semillas en este repositorio.
- Los resultados corresponden exclusivamente al 1% de ImageNet-1K; no deben extrapolarse a otros datasets o regimenes de etiquetado.
- La verificacion de exportacion se limita a tres ejemplos reales; no equivale a una validacion completa del checkpoint.
- Uso comercial restringido por la DINOv3 License; consultar LICENSE y NOTICE para atribuciones de dataset y modelo.
- Riesgo de alucinacion no aplica (no es generativo), pero si de mal uso: montar las sondas con nombres o formas incorrectas invalida silenciosamente los resultados.
- El tokenizer K7 excluye CLS y tokens de registro; implementaciones que los incluyan no reproduciran las cifras.
- No hay informacion sobre sesgos, idiomas ni cuantizacion porque el artefacto no procesa lenguaje ni se distribuye cuantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gatheluck/raev2-k7-imagenet1k-1percent-probes
- Modelo base DINOv3 ViT-L/16: https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
- Recursos del proyecto y paper: https://gatheluck.github.io/VisionModelBaselines/
- Repositorio de codigo y protocolos de evaluacion: https://github.com/gatheluck/VisionModelBaselines
- Licencia DINOv3: LICENSE (en el repositorio del modelo)
- Atribuciones: NOTICE (en el repositorio del modelo)
