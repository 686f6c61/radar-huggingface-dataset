# ethz-vlg/scaffold3d

## Resumen

Scaffold3D es un modelo de reconstruccion 3D multi-vista presentado en NeurIPS 2026 por investigadores de ETH Zurich (Frano Rajič, Yutong Chen, Haofei Xu, Zador Pataki, Marc Pollefeys y Siyu Tang). Su propuesta consiste en condicionar un predictor de pointmaps de dos vistas con un andamiaje (scaffold) de Structure-from-Motion (SfM), de modo que la geometria estimada por el modelo quede anclada a una referencia global y la alineacion entre vistas resulte coherente. El resultado es un sistema que reconstruye una escena estatica a partir de fotografias con solapamiento.

El checkpoint publicado deriva de MASt3R (`naver/MASt3R_ViTLarge_BaseDecoder_512_catmlpdpt_metric`), del que hereda el backbone ViT-Large con decodificador base a resolucion 512. El fichero `scaffold3d.safetensors` contiene 1.106 tensores con nombre del checkpoint final del articulo, sin estado del optimizador, y ocupa 2.929.565.924 bytes (aproximadamente 2,93 GB; el repositorio completo suma 4,8 GB). No es un modelo de Transformers autonomo: debe usarse con los scripts de reconstruccion y evaluacion del proyecto.

Su relevancia radica en que aborda un cuello de botella clasico de los pipelines SfM: la deriva y la inconsistencia de escala entre pares de vistas. Al inyectar el scaffold SfM en la prediccion de pointmaps, Scaffold3D busca combinar la robustez de los emparejamientos aprendidos con la consistencia global de la geometria clasica. La resolucion de entrada evaluada es de 512 x 384 pixeles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-Large con decodificador base (heredada de MASt3R), predictor de pointmaps de dos vistas condicionado por SfM |
| Parametros totales | no disponible (el checkpoint contiene 1.106 tensores con nombre; no se indica el recuento de parametros) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de vision; resolucion de entrada evaluada de 512 x 384 pixeles) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin componente linguistico) |
| Licencia | CC BY-NC-SA 4.0 del checkpoint base, sujeta ademas a los terminos de los datos de entrenamiento y del checkpoint upstream de MASt3R |
| Formato de pesos | safetensors (`scaffold3d.safetensors`, SHA-256 `f6868d42c22838c7aeb8e8c88b98575f4d987a4524826ebfed969fb462653a98`) |

## Arquitectura y entrenamiento

Scaffold3D parte de MASt3R, un modelo que predice pointmaps metricos densos a partir de un par de imagenes mediante un backbone ViT-Large y un decodificador base que opera a 512 pixeles. Sobre esa base, Scaffold3D introduce un andamiaje SfM que guia al predictor de dos vistas y actua como ancla para la alineacion entre vistas. El checkpoint publicado es un ajuste fino del checkpoint metrico de MASt3R (`naver/MASt3R_ViTLarge_BaseDecoder_512_catmlpdpt_metric`).

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO (no aplicables, por otra parte, a un modelo de reconstruccion geometrica). Tampoco se describe el mecanismo exacto de condicionamiento por SfM ni innovaciones adicionales como decodificacion especulativa o atencion lineal. Los checkpoints del apendice, ajustados por separado, no se incluyen en este repositorio, ni tampoco los pesos de los metodos comparados en el articulo.

## Capacidades

- Reconstruccion 3D multi-vista de escenas estaticas a partir de fotografias con solapamiento.
- Prediccion de pointmaps metricos de dos vistas, heredada de MASt3R.
- Condicionamiento por un scaffold de Structure-from-Motion para anclar la alineacion global entre vistas.
- Estimacion de geometria densa a la resolucion evaluada de 512 x 384 pixeles.
- Integracion en pipelines SfM existentes mediante los scripts de reconstruccion del proyecto.
- Evaluacion reproducible con los scripts de benchmark y las tablas publicadas por escena.
- Visualizacion de resultados mediante ficheros de Rerun incluidos en el repositorio.
- No dispone de generacion de texto, razonamiento linguistico, codigo, tool calling, capacidades de agente ni soporte multilingue: es un modelo puramente visual-geometrico.

## Casos de uso

- Reconstruccion de escenas de interior para arquitectura y patrimonio: el modelo toma conjuntos de fotografias solapadas de una estancia o edificio y produce una geometria densa anclada a un scaffold SfM, lo que reduce la deriva entre vistas en recorridos largos.
- Fotogrametria de obra civil y mineria: a partir de vuelos o barridos fotograficos, el pipeline SfM + Scaffold3D genera nubes de puntos metricas utilizables para medicion de volumenes y seguimiento de avance, aprovechando la consistencia global que aporta el anclaje SfM.
- Digitalizacion de producto y e-commerce: con una secuencia de fotografias alrededor de un objeto, se obtiene una reconstruccion densa que puede alimentar visores 3D o renderizado novedoso de vistas, usando la resolucion de 512 x 384 para mantener los tiempos de inferencia acotados.
- Robotica y navegacion: el modelo puede actuar como modulo de percepcion 3D en un robot que captura pares de imagenes en movimiento, aportando pointmaps metricos alineados con la trayectoria estimada por SfM para mapeo local.
- Realidad aumentada y gemelos digitales: reconstruccion de entornos reales para superponer contenido virtual con coherencia geometrica, apoyandose en la alineacion global entre vistas que proporciona el scaffold.
- Investigacion en vision por computador: banco de pruebas reproducible para comparar metodos de reconstruccion multi-vista, con tablas y metricas por escena publicadas en el repositorio y visualizaciones Rerun para inspeccion cualitativa.
- Inspeccion industrial: captura de una pieza o instalacion desde varios angulos para detectar deformaciones o faltantes, comparando la reconstruccion densa frente a un modelo CAD de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a las tablas del articulo y a las metricas por escena del directorio `paper-results` del repositorio, pero no incluye cifras numericas en el texto proporcionado.

## Requisitos de hardware

- Tamano del checkpoint: 2,93 GB en safetensors (1.106 tensores); el repositorio completo ocupa 4,8 GB, incluyendo resultados y visualizaciones.
- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia, un ViT-Large con decodificador a 512 x 384 en precision FP16 requiere del orden de 6-8 GB de VRAM solo para pesos y activaciones del par de imagenes; el dato no esta confirmado por el autor.
- GPU recomendadas: no disponible. Por tamano del backbone, cabria esperar ejecucion en GPU de gama alta consumer (RTX 3090/4090, 24 GB) y en GPU de datacenter (A100, H100) para procesar conjuntos de vistas en lote.
- Cabe en GPU consumer: previsiblemente si en tarjetas con 12-24 GB, aunque el autor no publica requisitos minimos.
- Opciones de despliegue: no es un modelo de Transformers autonomo; debe ejecutarse con los scripts de reconstruccion y benchmark del repositorio `ethz-vlg/scaffold3d`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de vision de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Scaffold3D | no disponible (checkpoint de 2,93 GB) | 512 x 384 pixeles | Reconstruccion multi-vista condicionada por SfM | CC BY-NC-SA 4.0 + terminos upstream | Hugging Face, codigo en GitHub |
| MASt3R (base) | no disponible | 512 pixeles | Pointmaps metricos de dos vistas | CC BY-NC-SA 4.0 + terminos upstream | Hugging Face (`naver/MASt3R_ViTLarge_BaseDecoder_512_catmlpdpt_metric`) |
| DUSt3R | no disponible | 512 pixeles | Pointmaps de dos vistas sin escala metrica | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada |
| Metodos SfM clasicos (COLMAP y similares) | no aplica | no aplica | SfM y MVS | codigo abierto (varia) | no disponible en la informacion proporcionada |

La comparacion cuantitativa con estos metodos no esta disponible en la informacion proporcionada; el articulo remite a las tablas del directorio `paper-results`.

## Limitaciones y advertencias

- Licencia restrictiva: el checkpoint base es CC BY-NC-SA 4.0 y arrastra los terminos de los datos de entrenamiento y del checkpoint upstream de MASt3R; el ajuste fino no otorga derechos comerciales. El uso comercial requiere revisar y negociar esas condiciones.
- No es un modelo autonomo de Transformers: usarlo fuera de los scripts del proyecto requiere implementar el pipeline de reconstruccion y el condicionamiento SfM.
- Resolucion de entrada fijada en 512 x 384 para las comparaciones con el articulo; el comportamiento a otras resoluciones no esta documentado.
- Solo reconstruye escenas estaticas; no se documenta manejo de objetos en movimiento ni escenas dinamicas.
- Riesgo de alucinacion geometrica: como todo predictor aprendido de pointmaps, puede generar geometria plausible pero incorrecta en regiones con poca textura, oclusiones o reflejos; el anclaje SfM mitiga la deriva global, no los errores locales.
- Sesgos de dominio: no se detalla la composicion del dataset de entrenamiento, por lo que se desconocen sesgos hacia ciertos tipos de escena (interior/exterior, iluminacion, materiales).
- No se incluyen los checkpoints del apendice ni los pesos de los metodos comparados, lo que limita la reproduccion completa del articulo.
- No dispone de capacidades linguisticas, de tool calling ni de agente; cualquier aplicacion que las necesite debe combinarlo con otro modelo.
- Ausencia de datos publicados de latencia, throughput y requisitos minimos de hardware en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ethz-vlg/scaffold3d
- Pagina del proyecto: https://ethz-vlg.github.io/scaffold3d/
- Codigo: https://github.com/ethz-vlg/scaffold3d
- Articulo (Hugging Face Papers): https://huggingface.co/papers/2611.41905
- Tablas y metricas por escena: https://huggingface.co/ethz-vlg/scaffold3d/tree/main/paper-results
- Visualizacion Rerun: https://huggingface.co/ethz-vlg/scaffold3d/tree/main/rerun
- Modelo base MASt3R: https://huggingface.co/naver/MASt3R_ViTLarge_BaseDecoder_512_catmlpdpt_metric
- Licencia del modelo base: https://huggingface.co/naver/MASt3R_ViTLarge_BaseDecoder_512_catmlpdpt_metric#license
