# gatheluck/raev2-k7-imagenet1k-10percent-probes

## Resumen

RAEv2 K7 ImageNet-1K 10% probes es un conjunto de readouts (sondas lineales y atencionales) entrenados sobre el modelo congelado facebook/dinov3-vitl16-pretrain-lvd1689m, un ViT-L/16 de DINOv3. Lo publica el equipo Vision Model Baselines del autor gatheluck como material reproducible para la Figura 5 del articulo *Revisiting Vision Model Baselines in the Deep Learning Era*. No es un modelo generativo ni un clasificador listo para produccion: son pesos de sonda que se acoplan a un backbone congelado para medir la calidad de las representaciones visuales.

El paquete contiene dos ficheros safetensors independientes, cada uno entrenado con semilla 0 sobre el 10% etiquetado de ImageNet-1K: una sonda lineal (LP) que alcanza 65,65% top-1 y una sonda atencional (AP) que llega a 78,51% top-1, ambas tras 100 epocas. La sonda opera sobre la interfaz de caracteristicas K7 del tokenizer RAEv2, que promedia las salidas de las capas 11, 13, 15, 17, 19, 21 y 23 del ViT y anade la media espacial broadcast de la ultima capa seleccionada, excluyendo los tokens CLS y de registro.

Su relevancia es metodologica: proporciona una linea base reproducible y auditable (con digests de ficheros, formas y dtypes documentados en task_config.json) para comparar representaciones visuales bajo un protocolo fijo. El repositorio ocupa 0,0 GB y no registra descargas ni likes en el momento de la consulta. El generador de difusion y el decodificador de RAEv2 no se utilizan en estos readouts.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sondas (lineal y atencional) sobre backbone ViT-L/16 de DINOv3 congelado; interfaz de caracteristicas K7 |
| Parametros totales | No disponible (depende del backbone ViT-L/16; las sondas son cabezas ligeras) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada de imagenes) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | DINOv3 License (license_name: dinov3-license, license: other) |
| Formato de pesos | safetensors (lp-seed-0.safetensors, ap-seed-0.safetensors) |

## Arquitectura y entrenamiento

El backbone es un Vision Transformer ViT-L/16 de DINOv3 (facebook/dinov3-vitl16-pretrain-lvd1689m), que se mantiene congelado durante todo el proceso. Sobre el se entrena una sonda de dos tipos: lineal (LP) y atencional (AP), cada una con semilla 0 y 100 epocas sobre el subconjunto del 10% etiquetado de ImageNet-1K. La interfaz K7 extrae caracteristicas de parche de las capas 11, 13, 15, 17, 19, 21 y 23 (indexacion desde cero), promedia esas capas y suma la media espacial broadcast de la ultima capa seleccionada, descartando CLS y tokens de registro.

No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset mas alla de ImageNet-1K 10%, ni el uso de RLHF/DPO (no aplica a un modelo de vision con sondas supervisadas). La innovacion destacable es la interfaz K7 de agregacion multicapa, que combina informacion de profundidades intermedias y finales del ViT. El paquete incluye un task_config.json con el protocolo, la interfaz de caracteristicas, el digest del modelo base, los nombres, formas y dtypes esperados de los tensores, y el digest de cada fichero, lo que permite reconstruir la evaluacion de forma determinista.

## Capacidades

- Clasificacion de imagenes mediante sonda lineal o atencional sobre caracteristicas DINOv3 congeladas (ImageNet-1K en el protocolo documentado).
- Extraccion de representaciones visuales a traves de la interfaz K7 (promedio de siete capas mas media espacial de la ultima).
- Evaluacion reproducible de lineas base de modelos de vision con protocolo fijo y digests verificables.
- No soporta generacion de texto, tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni procesamiento de lenguaje.
- No incluye modo thinking, vision generativa, audio ni decodificacion especulativa; el generador de difusion y el decodificador de RAEv2 quedan sin usar.

## Casos de uso

- Reproduccion de la Figura 5 del articulo: cargar el backbone DINOv3 congelado, asignar los tensores de la sonda y verificar que se obtienen los top-1 reportados (65,65% LP, 78,51% AP) bajo el protocolo documentado.
- Comparacion de lineas base de vision: usar estos readouts como referencia fija para medir si una nueva representacion visual mejora sobre DINOv3 en el mismo subconjunto del 10% de ImageNet-1K.
- Auditoria de artefactos de investigacion: el task_config.json con digests, formas y dtypes permite validar la integridad de los pesos antes de integrarlos en un pipeline de evaluacion.
- Estudio de sondas lineales frente a atencionales: comparar el salto de 65,65% a 78,51% top-1 para analizar cuanto aporta la atencion sobre las caracteristicas K7.
- Analisis de agregacion multicapa: evaluar el efecto de promediar las capas 11 a 23 frente a usar solo la capa final en tareas de clasificacion con pocos datos etiquetados.
- Docencia y formacion: ejemplo completo y reproducible de evaluacion lineal sobre un backbone congelado, con pesos y configuracion publicados.

## Benchmarks y rendimiento

| Readout | Top-1 accuracy (%) | Epoca | Pesos |
|---|---:|---:|---|
| LP (lineal) | 65,65 | 100 | lp-seed-0.safetensors |
| AP (atencional) | 78,51 | 100 | ap-seed-0.safetensors |

Resultados sobre ImageNet-1K con el 10% del conjunto de entrenamiento etiquetado, semilla 0. Las Tablas Suplementarias 27 y 28 del articulo recogen las puntuaciones completas de evaluacion; la informacion disponible no incluye esos valores. No se han publicado en la informacion disponible resultados comparativos con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende del backbone ViT-L/16 de DINOv3, que es el componente dominante en memoria. Las sondas son cabezas ligeras.
- GPU recomendadas: no especificadas en la informacion disponible; por el tamano del backbone ViT-L/16 se requiere una GPU con memoria suficiente para cargarlo congelado (gama profesional tipo A100/H100 o consumer de gama alta).
- Compatibilidad con GPU consumer: no confirmada en la informacion disponible.
- Opciones de despliegue: no se documentan frameworks especificos (vLLM, llama.cpp, Ollama, TGI no aplican a este artefacto); la evaluacion se realiza cargando el backbone desde Meta y asignando los tensores de la sonda segun task_config.json.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RAEv2 K7 ImageNet-1K 10% probes (este) | No disponible (sondas sobre ViT-L/16) | No aplica | 65,65% top-1 (LP) / 78,51% top-1 (AP) en ImageNet-1K 10% | DINOv3 License | Hugging Face, 0 descargas |
| Backbone DINOv3 ViT-L/16 (facebook) | No disponible en la informacion | No aplica | No disponible | DINOv3 License | Hugging Face |
| Otras sondas de Vision Model Baselines | No disponible | No aplica | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de modelos alternativos en la informacion proporcionada para una comparativa cuantitativa.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere descargar por separado el backbone congelado facebook/dinov3-vitl16-pretrain-lvd1689m y reconstruir el modelo de evaluacion segun task_config.json.
- Solo se evalua en ImageNet-1K con el 10% de datos etiquetados; el rendimiento en otros dominios o datasets no esta documentado.
- Un unico seed (semilla 0): no se reporta varianza entre semillas, lo que limita la interpretacion estadistica.
- La comprobacion de exportacion se realizo sobre tres ejemplos reales, distinta de las puntuaciones completas de evaluacion; no debe confundirse con una validacion exhaustiva.
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero las predicciones de clasificacion pueden ser erroneas en clases no representadas en el subconjunto de entrenamiento.
- Restricciones de licencia: DINOv3 License (license: other); debe revisarse el fichero LICENSE antes de cualquier uso comercial.
- El generador de difusion y el decodificador de RAEv2 no se incluyen ni se usan; el artefacto es exclusivamente de evaluacion de representaciones.
- Repositorio de 0,0 GB y sin descargas ni likes registrados: ecosistema de uso muy limitado, sin garantias de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/gatheluck/raev2-k7-imagenet1k-10percent-probes
- Proyecto y recursos del articulo: https://gatheluck.github.io/VisionModelBaselines/
- Repositorio de codigo y protocolos de evaluacion: https://github.com/gatheluck/VisionModelBaselines
- Modelo base DINOv3 ViT-L/16: https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
- Pesos de la sonda lineal: weights/lp-seed-0.safetensors (dentro del repositorio)
- Pesos de la sonda atencional: weights/ap-seed-0.safetensors (dentro del repositorio)
- Configuracion de tarea: task_config.json (dentro del repositorio)
- Licencia: LICENSE (dentro del repositorio)
- Atribuciones: NOTICE (dentro del repositorio)
