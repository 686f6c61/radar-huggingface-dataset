# gatheluck/siglip2-giant-nyuv2-attentive-probe

## Resumen

SigLIP 2 Giant attentive probe para profundidad en NYUv2 es un cabezal de prediccion de profundidad (depth estimation) entrenado sobre el codificador visual congelado de Google SigLIP 2 Giant, en su variante `siglip2-giant-opt-patch16-384`. Lo publica el equipo Vision Model Baselines del usuario gatheluck como parte del experimento NYUv2 de la Figura 3 del articulo *Revisiting Vision Model Baselines in the Deep Learning Era*. No es un modelo generativo ni un modelo de lenguaje: es una sonda (probe) ligera que transforma las caracteristicas espaciales congeladas del backbone en mapas de profundidad a partir de una unica imagen RGB.

El problema que resuelve es acotado pero util: ofrecer una linea base reproducible y verificable de estimacion de profundidad monoculo sobre el dataset NYUv2, con tres semillas independientes y resultados auditados. La sonda contiene un adaptador de cuello de botella espacial (spatial bottleneck adapter) y una cabeza de profundidad; el backbone SigLIP 2 Giant no se distribuye con la sonda y debe obtenerse por separado de Google.

Su relevancia es metodologica: sirve como referencia controlada para comparar backbones visuales modernos en tareas densas de vision, y como ejemplo de evaluacion rigurosa (tres semillas, alineacion de escala por mediana por imagen, hashes y tamanos de fichero declarados en la configuracion de tarea). El repositorio pesa 0,0 GB porque solo incluye los pesos de la sonda, no el backbone.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Probe sobre backbone ViT congelado (SigLIP 2 Giant, patch 16); adaptador de cuello de botella espacial + cabeza de profundidad |
| Parametros totales | no disponible (la sonda no declara recuento; el backbone es google/siglip2-giant-opt-patch16-384) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen unica; el modelo nativo redimensiona RGB a 224 x 224 y lee caracteristicas espaciales nativas de 14 x 14) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (tarea de vision, sin procesamiento de lenguaje) |
| Licencia | MIT (parametros entrenados por el equipo); el backbone SigLIP 2 se obtiene por separado de Google |
| Formato de pesos | safetensors (tres ficheros, uno por semilla: seed-0, seed-1, seed-2) |

## Arquitectura y entrenamiento

La sonda opera sobre el codificador visual de SigLIP 2 Giant en su variante con patch de 16 y resolucion de 384, pero el modelo de tarea nativo redimensiona la imagen de entrada RGB a 224 x 224 y consume la rejilla espacial nativa de 14 x 14. Sobre esa rejilla congelada se aplica un adaptador de cuello de botella espacial seguido de una cabeza de profundidad que produce el mapa denso. El checkpoint de entrenamiento nativo contiene el backbone congelado; la sonda distribuida lo excluye deliberadamente, de modo que el usuario debe construir el modelo de tarea con la torre de vision oficial de Google (revision fijada `1c8015dd461630ba471a9e1a382c80dbb8d3a0a0`) y cargar encima los pesos de la sonda.

El entrenamiento se realizo sobre el dataset NYUv2 (interiores, profundidad RGB-D) y se repitio con tres semillas. Cada checkpoint guardado y su metadato de reanudacion identifican de forma independiente la epoca 30 y la actualizacion 3.000. La evaluacion emplea alineacion de escala por mediana por imagen y los resultados proceden de una auditoria de evaluacion archivada por semilla con cuatro decimales. El autor advierte de que este experimento usa el cargador historico Basic Five de NYUv2, cuyos tensores siguen el orden espacial almacenado en los arrays MAT etiquetados antes del redimensionado, lo que difiere del cargador lineal de control B5X.

## Capacidades

- Estimacion de profundidad monoculo a partir de una unica imagen RGB de interiores.
- Prediccion densa sobre la rejilla espacial de 14 x 14 caracteristicas del backbone congelado.
- Reproducibilidad por semilla: tres variantes independientes con resultados auditados.
- Verificacion de integridad: la configuracion de tarea declara nombres de parametros, hashes especificos por semilla y tamanos de fichero.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni procesamiento de texto.
- No dispone de modo de pensamiento (thinking mode), vision generativa, audio ni otras modalidades.

## Casos de uso

- Linea base de investigacion en estimacion de profundidad: permite comparar el rendimiento de SigLIP 2 Giant frente a otros backbones visuales sobre NYUv2 con una metodologia controlada y tres semillas, util para articulos que necesiten referencias reproducibles.
- Evaluacion de backbones congelados: al mantener el codificador fijo y entrenar solo la sonda, sirve para medir la calidad de las representaciones de SigLIP 2 Giant en tareas densas sin contaminar el backbone con ajuste fino.
- Reconstruccion 3D de interiores a pequena escala: el mapa de profundidad por imagen puede alimentar pipelines de fotogrametria o levantamiento de planos en escenas indoor, dado que NYUv2 cubre entornos domesticos.
- Robotica de interior y navegacion asistida: la prediccion de profundidad a partir de una sola camara RGB es aplicable a la percepcion de obstaculos en robots moviles en entornos domesticos, donde no siempre se dispone de sensor de profundidad.
- Realidad aumentada y sustitucion de fondo: la profundidad estimada permite segmentar planos y objetos en imagenes de interiores para composicion de capas.
- Docencia y validacion de pipelines: el ejemplo de carga incluido (verificacion de claves y formas antes de copiar los pesos) sirve como plantilla para integrar sondas sobre backbones congelados en flujos de evaluacion.
- Auditoria de metodologia: util para estudiar el efecto del orden espacial de los tensores (cargador Basic Five frente a B5X) en los resultados de profundidad, un detalle que el autor documenta explicitamente.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre NYUv2 con alineacion de escala por mediana por imagen (RMSE en metros, menor es mejor):

| Semilla | RMSE (m) | Fichero |
|---|---:|---|
| 0 | 0,6912 | weights/seed-0.safetensors |
| 1 | 0,6885 | weights/seed-1.safetensors |
| 2 | 0,6955 | weights/seed-2.safetensors |
| Media de tres semillas | 0,692 ± 0,004 | - |

No se han publicado en la informacion disponible resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otras metricas no aplican a esta tarea). El autor indica que la RMSE completa sobre las 654 imagenes de test no se recalculo en la comprobacion de exportacion; la verificacion se limito a tres imagenes reales (50.176 valores por imagen) con resultados identicos entre el checkpoint nativo y la sonda exportada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Depende del backbone SigLIP 2 Giant, que debe cargarse aparte; la sonda en si es ligera y anade un coste marginal.
- GPU recomendadas: no disponibles en la informacion proporcionada. El backbone SigLIP 2 Giant es un ViT de gran tamano, por lo que se recomienda hardware de datacenter (A100, H100) para inferencia comoda; no se confirma que quepa en GPU de consumo.
- Compatibilidad con GPU de consumo: no confirmada. No se documentan requisitos minimos.
- Opciones de despliegue: carga via `safetensors.torch.load_file` sobre el modelo de tarea nativo construido con la torre de vision oficial de Google. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a esta tarea de vision).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye resultados de otros modelos de estimacion de profundidad ni comparaciones con alternativas de la misma categoria, por lo que no es posible construir una tabla comparativa fiable sin inventar datos.

## Limitaciones y advertencias

- El backbone SigLIP 2 Giant no se incluye en el repositorio; hay que obtenerlo por separado de Google y respetar su licencia.
- El dataset NYUv2, las imagenes de origen, los mapas de profundidad objetivo y el modelo base no se distribuyen con la sonda.
- El experimento usa el cargador historico Basic Five de NYUv2, con un orden espacial de tensores distinto al del cargador B5X; usar el cargador equivocado invalida los resultados.
- La evaluacion se limita a interiores del dataset NYUv2; no hay evidencia de generalizacion a escenas exteriores u otras distribuciones.
- La RMSE completa sobre las 654 imagenes de test no se recalculo en la comprobacion de exportacion, por lo que la verificacion publicada es parcial (tres imagenes).
- La licencia MIT cubre solo los parametros entrenados por el equipo; el uso comercial del backbone queda sujeto a la licencia de Google.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de contexto o idioma porque el modelo no procesa lenguaje ni genera texto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de adopcion ni mantenimiento posterior.
- El autor solicita citar a Silberman, Kohli, Hoiem y Fergus (ECCV 2012) al usar el dataset NYUv2, segun la pagina oficial del dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gatheluck/siglip2-giant-nyuv2-attentive-probe
- Modelo base: https://huggingface.co/google/siglip2-giant-opt-patch16-384
- Revision fijada del backbone: https://huggingface.co/google/siglip2-giant-opt-patch16-384/tree/1c8015dd461630ba471a9e1a382c80dbb8d3a0a0
- Proyecto y leaderboard: https://gatheluck.github.io/VisionModelBaselines/
- Pagina oficial del dataset NYU Depth V2: https://cs.nyu.edu/~fergus/datasets/nyu_depth_v2.html
