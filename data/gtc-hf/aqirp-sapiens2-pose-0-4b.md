# gtc-hf/aqirp-sapiens2-pose-0.4b

## Resumen

AQIRP Sapiens2-0.4B pose es un ajuste fino (finetune) del modelo de estimacion de pose humana `facebook/sapiens2-pose-0.4b`, publicado por el usuario `gtc-hf` en Hugging Face. El modelo parte del backbone y la configuracion de entrada del Sapiens2 de Meta (arquitectura transformer con cabeza de decodificacion de mapas de calor UDPHeatmap) y sustituye la cabeza original de 308 keypoints (Goliath) por una cabeza de 23 articulaciones: las 17 del cuerpo de COCO-WholeBody mas 6 puntos adicionales de los pies. El objetivo es especializar el modelo en el dataset multivist a AQIRP de movimiento clinico y deportivo, con ocho camaras sincronizadas en dos salas.

La relevancia del modelo radica en la mejora cuantitativa que reporta sobre el modelo base en el subconjunto de test: el AP sube de 88,3 a 96,3, el error medio de keypoints en pixeles (EPE) baja de 8,48 a 4,50 px y el MPJPE multivist a (reconstruccion 3D por DLT) baja de 20,1 a 13,1 mm. Es, por tanto, un modelo de estimacion de pose 2D especializado en un dominio concreto (captura multivist a en entorno controlado) y con una salida reducida y bien definida de 23 articulaciones.

Con 425.604.135 parametros y un repositorio de 1,7 GB en safetensors, es un modelo de tamano medio que cabe en GPUs de consumo para inferencia, aunque su pipeline nativo (Sapiens2) y su licencia restrictiva condicionan su uso en produccion. La version de 1B del mismo autor (`gtc-hf/aqirp-sapiens2-pose-1b`) se presenta como mas precisa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Sapiens2) con backbone de vision y cabeza de decodificacion UDPHeatmap |
| Parametros totales | 425.604.135 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (el autor solo publica safetensors en precision de entrenamiento) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | Sapiens2 License (`sapiens2-license`, `license: other`) |
| Formato de pesos | safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Sapiens2 de Meta para estimacion de pose: un backbone transformer de vision que procesa recortes de persona y una cabeza de decodificacion que produce mapas de calor (heatmaps) de 256x192 con sigma 6, decodificados mediante UDPHeatmap. La entrada es un recorte de persona con la caja rellenada 1,25x, una transformacion afin UDP a 1024x768 (alto x ancho), normalizacion con media y desviacion tipica de ImageNet y orden de canales RGB. La unica modificacion estructural respecto al base es la cabeza `decode_head.conv_pose`, que pasa de 308 a 23 canales de salida.

El entrenamiento se realizo sobre el dataset AQIRP "v2" (noviembre de 2026): grabaciones sincronizadas de 8 camaras de tareas de movimiento clinico y deportivo en dos salas. Las etiquetas son las proyecciones de reconstrucciones 3D multivist a verificadas (23 articulaciones) en cada vista. El split es por persona: 21 personas en entrenamiento (644.349 recortes), 3 en validacion (25.411 recortes) y 26 en test (117.588 recortes), sin solapamiento de personas entre splits. La receta es la oficial de Sapiens2 pose: AdamW con learning rate 1e-4, layer decay 0,8, weight decay 0,1, 30.000 iteraciones con batch 32, decaimiento polinomial y una sola GPU H100. El checkpoint publicado corresponde a la iteracion 19.000, seleccionada como la mejor en el subconjunto de validacion. No se menciona RLHF ni DPO (no aplica a un modelo de vision).

## Capacidades

- Estimacion de pose 2D de persona con 23 articulaciones: 17 del cuerpo COCO-WholeBody mas 6 puntos de los pies.
- Deteccion de keypoints sobre recortes de persona con cajas de entrada (no incluye deteccion de personas).
- Salida en forma de mapas de calor (heatmaps) de 256x192 decodificados a coordenadas 2D.
- Soporte de reconstruccion 3D multivist a mediante triangulacion DLT de las predicciones 2D de varias camaras (segun la evaluacion del autor).
- Funcionamiento con cajas ground-truth en la evaluacion; el uso real requiere un detector de personas externo.
- Sin soporte de tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- Sin capacidades multilingues ni de generacion de texto.
- Capacidad especial: cabeza reducida y especializada en 23 articulaciones, con pares de flip y sigmas OKS definidos en `keypoints.json`.

## Casos de uso

- Analisis de movimiento clinico: el modelo estima las 23 articulaciones de pacientes en grabaciones multivist a de tareas de rehabilitacion; su MPJPE multivist a de 13,1 mm en test lo hace adecuado para medir rangos articulares en entornos controlados con consentimiento.
- Biomecanica deportiva: con 8 camaras sincronizadas y triangulacion DLT, permite reconstruir la pose 3D de deportistas durante gestos tecnicos y comparar entre sesiones, gracias a la precision de 2,93 px de EPE en la sala grande.
- Captura de movimiento en estudio: sustituto de sistemas de marcadores en produccion de animacion o videojuegos, usando el recorte de persona como entrada y la salida de 23 keypoints para retargeting de esqueletos.
- Evaluacion de ergonomia en puestos de trabajo: con camaras fijas y consentimiento, estima posturas (tronco, brazos, piernas, pies) para detectar riesgos posturales, apoyandose en la mejora de AP de 87,5 a 96,1 en la sala pequena.
- Investigacion en vision por computador: modelo de referencia para comparar tecnicas de estimacion de pose especializada frente al base zero-shot, con metricas publicadas de AP, EPE y MPJPE por sala y por persona.
- Docencia y prototipado: al caber en GPUs de consumo y pesar 1,7 GB, sirve para experimentar con el pipeline Sapiens2 y la decodificacion UDPHeatmap en laboratorios con recursos limitados.
- Seguimiento de pacientes en telemedicina controlada: con grabaciones multivist a y consentimiento explicito, permite cuantificar la evolucion de la movilidad entre visitas, siempre que se respete la prohibicion de inferir informacion de salud sin consentimiento.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre las 26 personas de test (117.588 recortes), con cajas ground-truth:

| Metrica | Modelo base (zero-shot, 23 de 308 cabezas) | Este modelo |
|---|---|---|
| AP (COCO OKS, 23 articulaciones) | 88,3 | 96,3 |
| EPE (error medio 2D en pixeles) | 8,48 | 4,50 |
| MPJPE multivist a (mm, DLT) | 20,1 | 13,1 |
| AP sala pequena | 87,5 | 96,1 |
| EPE sala pequena (px) | 10,91 | 5,51 |
| MPJPE sala pequena (mm) | 19,3 | 12,5 |
| AP sala grande | 89,5 | 96,6 |
| EPE sala grande (px) | 4,69 | 2,93 |
| MPJPE sala grande (mm) | 21,4 | 13,9 |

En validacion (3 personas, 25.411 recortes): AP 84,7 -> 95,2, EPE 10,68 -> 4,14 px, MPJPE multivist a 33,1 -> 15,1 mm. El autor reporta que 3 de las 156 comparaciones AP/EPE sobre los 78 grupos de test empeoraron respecto al base (una persona en sala grande con AP 84,7 -> 82,1 y EPE 5,96 -> 6,17 px; otra persona en sala pequena con EPE 7,09 -> 7,54 px), y ninguna de las 105 comparaciones en validacion empeoro.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,7 GB solo para los pesos en safetensors (precision de entrenamiento, probablemente fp32 o bf16); con activaciones y el pipeline Sapiens2 completo, se recomienda al menos 8-12 GB de VRAM.
- GPUs recomendadas: H100 o A100 para entrenamiento o lotes grandes (el autor entreno con 1x H100); para inferencia, RTX 4090, RTX 3090, A10G o similares con 16-24 GB.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (RTX 3060 Ti, RTX 4060 Ti, RTX 3070) para inferencia por lotes pequenos; no se han publicado requisitos oficiales.
- Opciones de despliegue: el pipeline nativo es la libreria `sapiens2` y el repositorio `facebookresearch/sapiens2`; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gtc-hf/aqirp-sapiens2-pose-0.4b | 425,6 M | Recorte 1024x768, 23 keypoints | AP 96,3 / EPE 4,50 px / MPJPE 13,1 mm (test AQIRP) | Sapiens2 License | Hugging Face, 537 descargas |
| gtc-hf/aqirp-sapiens2-pose-1b | no disponible (version 1B del mismo autor) | Recorte 1024x768, 23 keypoints | "mas preciso" segun el autor; sin cifras publicadas en esta ficha | Sapiens2 License | Hugging Face |
| facebook/sapiens2-pose-0.4b (base) | 425,6 M (mismo backbone) | Recorte 1024x768, 308 keypoints Goliath | AP 88,3 / EPE 8,48 px / MPJPE 20,1 mm (zero-shot, 23 cabezas) | Sapiens2 License | Hugging Face (Meta) |

No se dispone de datos de otros modelos de estimacion de pose (p. ej. RTMPose, ViTPose) en la informacion proporcionada para una comparacion directa; no disponible.

## Limitaciones y advertencias

- Modelo especializado en el dominio AQIRP: dos salas, ocho camaras y tareas clinicas y deportivas concretas; el rendimiento puede degradarse fuera de ese entorno.
- Requiere cajas de persona como entrada (el autor evalua con cajas ground-truth); en produccion hace falta un detector externo cuya calidad afecta al resultado.
- Salida limitada a 23 articulaciones; no cubre las 308 del modelo base ni articulaciones faciales o de manos.
- Riesgo de sesgo por la composicion del dataset (21 personas en entrenamiento, tareas clinicas y deportivas); no se documenta diversidad demografica.
- Riesgo de alucinacion en el sentido de predicciones erroneas en oclusiones, ropa holgada o posturas no vistas; el autor reporta 3 de 156 comparaciones peores que el base en test.
- Licencia Sapiens2 restrictiva: prohibe vigilancia, identificacion biometrica o reidentificacion de personas, y la inferencia de informacion de salud u otra informacion sensible sin consentimiento; cualquier redistribucion debe mantener la licencia.
- Publicaciones que usen el modelo deben reconocer Sapiens2.
- No es un modelo de lenguaje: no soporta texto, tool calling ni agentes; no aplican cuantizaciones GGUF publicadas.
- El checkpoint publicado es la iteracion 19.000 de 30.000, seleccionada por validacion; no es el modelo completamente entrenado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gtc-hf/aqirp-sapiens2-pose-0.4b
- Version 1B del mismo autor: https://huggingface.co/gtc-hf/aqirp-sapiens2-pose-1b
- Modelo base: https://huggingface.co/facebook/sapiens2-pose-0.4b
- Repositorio Sapiens2: https://github.com/facebookresearch/sapiens2
- Licencia Sapiens2: `LICENSE.md` en el repositorio del modelo
