# gatheluck/vjepa21-vitg-kmnist-probes

## Resumen

V-JEPA 2.1 task readouts for Kuzushiji-MNIST es un conjunto de cabezales de evaluación (readouts) entrenados por el equipo Vision Model Baselines sobre el codificador congelado V-JEPA 2.1 ViT-g/16 (1B) de Meta. No se trata de un modelo generativo ni de un modelo de lenguaje, sino de dos sondas de clasificación —una sonda lineal (LP) y una sonda atencional (AP)— que se acoplan a las representaciones del encoder para resolver la tarea de reconocimiento de dígitos manuscritos japoneses del dataset Kuzushiji-MNIST.

El repositorio se publica como material reproducible del artículo *Revisiting Vision Model Baselines in the Deep Learning Era*, concretamente para la Figura 5 y las Tablas Suplementarias 27 y 28. Su relevancia es metodológica: permite reproducir con semilla fija (seed 0) los resultados de evaluación de un encoder de vanguardia auto-supervisado sobre un benchmark clásico de visión, sin necesidad de reentrenar el backbone.

El tamaño del repositorio es de 0.0 GB, con dos ficheros de pesos en formato safetensors y un fichero de configuración de tarea. El encoder V-JEPA 2.1 debe obtenerse por separado del repositorio oficial de Meta, ya que no se incluye en este repo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sondas (linear probe y attentive probe) sobre encoder V-JEPA 2.1 ViT-g/16 (1B) congelado |
| Parametros totales | No disponible (solo se publican los parametros de tarea de las sondas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (tarea de clasificación de caracteres japoneses Kuzushiji) |
| Licencia | MIT (pesos y documentación del repo); datos KMNIST bajo CC BY-SA 4.0 |
| Formato de pesos | safetensors (lp-seed-0.safetensors, ap-seed-0.safetensors) |

## Arquitectura y entrenamiento

El componente central es el encoder V-JEPA 2.1 ViT-g/16 (1B) a resolución 384 px, un transformer de visión entrenado de forma auto-supervisada mediante predicción en el espacio latente (joint-embedding predictive architecture). Sobre sus características congeladas se entrenan dos cabezales independientes: una sonda lineal (LP), que aplica una transformación lineal directa sobre el embedding, y una sonda atencional (AP), que introduce mecanismos de atención para agregar la información de los tokens. Ambos readouts se entrenaron durante 100 épocas con semilla 0.

No se especifican en la información disponible el número de tokens de entrenamiento del encoder, la composición del dataset de preentrenamiento de V-JEPA 2.1, ni si hubo etapas de RLHF o DPO (no aplicables a un modelo de visión). El entrenamiento de las sondas se realizó exclusivamente sobre Kuzushiji-MNIST, un dataset de 70 000 imágenes en escala de grises de 28×28 de caracteres cursivos japoneses (10 clases), adaptado por CODH a partir del Kuzushiji Dataset del NIJL. El autor indica que tres ejemplos reales de evaluación por cabezal produjeron salidas idénticas byte a byte respecto al modelo fuente, y que las puntuaciones de dataset completo provienen del trial adoptado.

## Capacidades

- Clasificación de imágenes en 10 clases sobre Kuzushiji-MNIST mediante sonda lineal (LP) o sonda atencional (AP).
- Extracción de características visuales con el encoder V-JEPA 2.1 ViT-g/16 congelado, que debe cargarse por separado.
- Reproducción determinista de resultados de evaluación con semilla fija (seed 0).
- Verificación de integridad mediante checksums SHA-256 documentados en task_config.json.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agente.
- No dispone de capacidades multilingües ni de generación de texto.
- No incluye modo thinking, visión generativa, audio ni otras modalidades.

## Casos de uso

- Reproducción de baselines académicos: cargar el encoder V-JEPA 2.1 congelado y los tensores de la sonda para replicar exactamente las cifras de la Figura 5 del artículo, verificando claves y formas contra task_config.json.
- Evaluación comparativa de encoders auto-supervisados: usar los readouts como referencia fija para medir si un nuevo backbone mejora sobre las representaciones de V-JEPA 2.1 en una tarea de clasificación de bajo régimen.
- Estudio de sondas lineales frente a atencionales: la diferencia entre LP (56.56 %) y AP (97.75 %) permite analizar cuánta información linealmente separable contiene el espacio latente del encoder frente a la que requiere agregación atencional.
- Docencia e investigación en visión por computador: ejemplo reproducible y de tamaño reducido para ilustrar el paradigma de evaluación con encoder congelado y cabezales ligeros.
- Auditoría de pipelines de evaluación: los checksums y la configuración de tarea permiten validar que un pipeline de inferencia produce salidas idénticas a las del modelo fuente.
- Reconocimiento de caracteres históricos japoneses: la sonda atencional con 97.75 % de top-1 sirve como componente de clasificación en proyectos de digitalización de documentos Kuzushiji, siempre que se respete la licencia CC BY-SA 4.0 de los datos.

## Benchmarks y rendimiento

| Readout | Top-1 accuracy (%) | Epoch | Semilla |
|---|---:|---:|---:|
| LP (linear probe) | 56.56 | 100 | 0 |
| AP (attentive probe) | 97.75 | 100 | 0 |

No se han publicado en la información disponible resultados comparativos con otros modelos sobre Kuzushiji-MNIST ni métricas adicionales (top-5, F1, latencia).

## Requisitos de hardware

- Los ficheros de pesos de las sondas son de tamaño despreciable (repositorio de 0.0 GB); el requisito real lo impone el encoder V-JEPA 2.1 ViT-g/16 (1B) a 384 px, que debe cargarse por separado.
- VRAM estimada para el encoder en precisión completa: del orden de varios GB, dependiendo del dtype y del tamaño de lote; no se dispone de cifras oficiales en la información proporcionada.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño del encoder (1B parámetros) se requiere una GPU con memoria suficiente para cargar el backbone, aunque no se documentan modelos concretos.
- Viabilidad en GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: no se documentan frameworks de servicio (vLLM, llama.cpp, Ollama, TGI) por tratarse de un modelo de visión; el autor remite al repositorio de GitHub de V-JEPA 2 para la carga del encoder.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (sondas sobre encoders de visión) ni resultados de otros backbones sobre Kuzushiji-MNIST.

## Limitaciones y advertencias

- El repositorio no contiene el encoder V-JEPA 2.1, el predictor, los readouts preentrenados de Meta, el código fuente, el estado del optimizador, los registros de anotación ni ejemplos del dataset; solo se distribuyen los parámetros de tarea entrenados por el equipo y la documentación.
- El uso requiere descargar por separado el checkpoint congelado desde el repositorio oficial de Meta y construir un readout de evaluación extendido que coincida, comprobando claves y formas antes de cargar los tensores.
- La sonda lineal obtiene solo 56.56 % de top-1, muy por debajo de la sonda atencional (97.75 %); usar LP en producción sobre esta tarea implicaría una tasa de error elevada.
- Solo se publica la semilla 0; no hay evidencia en la información disponible sobre la varianza entre semillas.
- Los datos de Kuzushiji-MNIST están bajo CC BY-SA 4.0, lo que impone obligaciones de atribución y compartición bajo la misma licencia para obras derivadas de los datos; los pesos de las sondas son MIT.
- No se documentan sesgos conocidos, riesgo de alucinación (no es un modelo generativo) ni limitaciones idiomáticas más allá del alcance de la tarea.
- No hay información sobre latencia, throughput ni validación en entornos de producción.

## Enlaces

- Hugging Face: https://huggingface.co/gatheluck/vjepa21-vitg-kmnist-probes
- Pesos sonda lineal: https://huggingface.co/gatheluck/vjepa21-vitg-kmnist-probes/blob/main/weights/lp-seed-0.safetensors
- Pesos sonda atencional: https://huggingface.co/gatheluck/vjepa21-vitg-kmnist-probes/blob/main/weights/ap-seed-0.safetensors
- Configuración y checksums: https://huggingface.co/gatheluck/vjepa21-vitg-kmnist-probes/blob/main/task_config.json
- Términos del readout: https://huggingface.co/gatheluck/vjepa21-vitg-kmnist-probes/blob/main/LICENSE
- Atribución y fuentes de datos: https://huggingface.co/gatheluck/vjepa21-vitg-kmnist-probes/blob/main/NOTICE
- Artículo *Revisiting Vision Model Baselines in the Deep Learning Era*: https://arxiv.org/abs/2603.14482
- Figura 5 del artículo: https://gatheluck.github.io/VisionModelBaselines/#figure-five
- Checkpoints de V-JEPA 2.1 (Meta): https://github.com/facebookresearch/vjepa2#v-jepa-21-pretrained-checkpoints
- Dataset Kuzushiji-MNIST: https://github.com/rois-codh/kmnist
- Artículo KMNIST (Clanuwat et al., 2018): https://arxiv.org/abs/1812.01718
- DOI del dataset Kuzushiji: https://doi.org/10.20676/00000341
- Licencia de los datos (CC BY-SA 4.0): https://creativecommons.org/licenses/by-sa/4.0/
