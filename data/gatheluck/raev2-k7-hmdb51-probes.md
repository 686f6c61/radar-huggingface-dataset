# gatheluck/raev2-k7-hmdb51-probes

## Resumen

RAEv2 K7 HMDB51 probes es un conjunto de readouts (sondas de evaluacion) entrenados por el equipo Vision Model Baselines sobre el modelo congelado DINOv3 ViT-L/16 de Meta. No es un modelo generativo ni un modelo de vision autonomo: son pesos de sondas lineales (LP) y atencionales (AP) que se acoplan a las caracteristicas de parches extraidas por el backbone DINOv3 para evaluar su calidad representacional en la tarea de reconocimiento de acciones en video HMDB51, split oficial 1.

El artefacto se publica como material de replicacion para la Figura 5 del articulo *Revisiting Vision Model Baselines in the Deep Learning Era*. Cada fichero corresponde a una semilla 0 entrenada de forma independiente, con dos protocolos: sonda lineal, que alcanza un 35,95 % de top-1, y sonda atencional, que llega al 61,37 % de top-1 tras 50 epocas. La interfaz de caracteristicas es el tokenizador K7, que promedia las salidas de las capas 11, 13, 15, 17, 19, 21 y 23 (indexadas desde cero) del ViT-L/16 y anade la media espacial difundida de la ultima capa seleccionada, excluyendo CLS y tokens de registro.

La relevancia es metodologica: permite reproducir de forma exacta los numeros de referencia de un backbone de vision de ultima generacion sin reentrenar el modelo base, algo util para investigadores que comparan arquitecturas o protocolos de evaluacion. El repositorio es de tamano practicamente nulo (0,0 GB) y no incluye el backbone, que debe descargarse por separado desde Meta. La licencia es la DINOv3 License, no una licencia de codigo abierto estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sondas (lineal y atencional) sobre backbone ViT-L/16 DINOv3 congelado; interfaz de caracteristicas K7 |
| Parametros totales | No disponible (los pesos publicados son solo las sondas; el backbone ViT-L/16 se obtiene aparte) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; opera sobre clips de video HMDB51) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (tarea de vision, sin interfaz de texto) |
| Licencia | DINOv3 License (identificador `dinov3-license`, etiqueta `other`) |
| Formato de pesos | safetensors (`weights/lp-seed-0.safetensors`, `weights/ap-seed-0.safetensors`) |

## Arquitectura y entrenamiento

El backbone es DINOv3 ViT-L/16 en su variante preentrenada `facebook/dinov3-vitl16-pretrain-lvd1689m`, que permanece congelado durante todo el proceso. Sobre el se aplica el tokenizador K7: se leen las caracteristicas de parche de las capas 11, 13, 15, 17, 19, 21 y 23, se promedian y se suma la media espacial difundida de la ultima capa seleccionada, descartando CLS y tokens de registro. El generador de difusion y el decodificador del pipeline original no se utilizan.

Se entrenan dos readouts con semilla 0 durante 50 epocas sobre el split oficial 1 de HMDB51 (3.570 clips de entrenamiento y 1.530 de test): una sonda lineal (LP) y una sonda atencional (AP). El autor declara que el readout exportado y el modelo de entrenamiento original coincidieron byte a byte en tres ejemplos reales de evaluacion, una comprobacion de exportacion de tres ejemplos que es distinta de las puntuaciones completas. El fichero `task_config.json` registra protocolo, interfaz de caracteristicas, digest del modelo base, nombres y formas de tensores esperados, dtypes y digest de fichero.

## Capacidades

- Evaluacion de representaciones: mide la calidad de las caracteristicas de DINOv3 ViT-L/16 en reconocimiento de acciones en video mediante sondas congeladas.
- Clasificacion de acciones en HMDB51: 51 clases de acciones humanas en clips de video, con protocolo de split oficial 1.
- Dos protocolos de lectura: sonda lineal (LP) y sonda atencional (AP), comparables entre si.
- Replicacion exacta: los tensores exportados se asignan a parametros con nombre identico en el modelo de evaluacion, previa comprobacion del conjunto completo de claves y formas.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No incluye vision generativa: el generador de difusion y el decodificador quedan fuera del alcance.

## Casos de uso

- Replicacion de la Figura 5 del articulo: cargar el backbone DINOv3 congelado, aplicar el tokenizador K7 y asignar los tensores de la sonda para reproducir los valores de top-1 reportados (35,95 % LP y 61,37 % AP).
- Comparacion de backbones de vision: usar estos readouts como linea base fija frente a otras arquitecturas evaluadas con el mismo protocolo y el mismo split de HMDB51.
- Auditoria de protocolos de evaluacion: verificar que la interfaz de caracteristicas K7 y las formas de tensor declaradas en `task_config.json` coinciden con la implementacion propia antes de publicar resultados.
- Investigacion en video: estudiar como varian las prestaciones entre sonda lineal y atencional para aislar el efecto del cabezal de clasificacion sobre las mismas caracteristicas congeladas.
- Docencia y formacion: ejemplo reproducible de evaluacion lineal (*linear probing*) sobre un backbone moderno, con pesos y configuracion completos y un coste computacional bajo.
- Validacion de exportaciones: comprobar la integridad de un pipeline de exportacion de pesos contrastando los tensores publicados con los del modelo de entrenamiento original.
- Referencia para ajuste fino posterior: punto de partida para experimentos que descongelan parcialmente el backbone y comparan contra el rendimiento de las sondas congeladas.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card para HMDB51 split 1 (top-1, 50 epocas, semilla 0):

| Readout | Top-1 (%) | Epoca | Pesos |
|---|---:|---:|---|
| LP (sonda lineal) | 35,95 | 50 | `weights/lp-seed-0.safetensors` |
| AP (sonda atencional) | 61,37 | 50 | `weights/ap-seed-0.safetensors` |

Las Tablas Suplementarias 27 y 28 del articulo recogen las puntuaciones completas de evaluacion. No se han publicado en la informacion disponible resultados comparativos con otros modelos en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El coste dominante es el backbone DINOv3 ViT-L/16, no las sondas, que ocupan un espacio minimo (repositorio de 0,0 GB).
- GPU recomendadas: no disponible. El backbone ViT-L/16 requiere una GPU con memoria suficiente para procesar lotes de clips de video; el autor no especifica modelos concretos.
- Cabe en GPU de consumo: no disponible. Depende del backbone y del tamano de lote, no de los pesos publicados.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; el flujo previsto es cargar el backbone con PyTorch, construir el modelo de evaluacion segun `task_config.json` y asignar los tensores de la sonda.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros conjuntos de sondas comparables ni resultados de modelos alternativos sobre HMDB51 split 1.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el backbone DINOv3 ViT-L/16 de Meta no se puede ejecutar; el repositorio no incluye los pesos del backbone.
- Alcance restringido: solo cubre clasificacion de acciones en HMDB51 split 1; no sirve para otras tareas, dominios ni idiomas.
- Una sola semilla: los readouts son de semilla 0, por lo que no se reporta varianza entre semillas.
- Verificacion de exportacion limitada: la comprobacion byte a byte se hizo sobre tres ejemplos, no sobre el conjunto completo de evaluacion.
- Licencia restrictiva: se distribuye bajo DINOv3 License, no bajo una licencia de codigo abierto permisiva; el uso comercial queda sujeto a los terminos de dicha licencia y al aviso de atribucion de `NOTICE`.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de conclusiones erroneas si se usa la sonda fuera de su protocolo o split.
- Sin soporte de texto ni de agentes: no dispone de interfaz conversacional, tool calling ni capacidades multilingues.
- Sin datos de sesgo: la model card no documenta sesgos del backbone ni del conjunto HMDB51.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gatheluck/raev2-k7-hmdb51-probes
- Backbone base DINOv3 ViT-L/16: https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
- Recursos del proyecto y articulo: https://gatheluck.github.io/VisionModelBaselines/
- Repositorio de codigo y protocolos de evaluacion: https://github.com/gatheluck/VisionModelBaselines
- Licencia DINOv3: `LICENSE` en el repositorio del modelo
- Atribucion de datos y modelo: `NOTICE` en el repositorio del modelo
- Configuracion de tareas: `task_config.json` en el repositorio del modelo
