# melmass/flowhmr-0.46b-mlx

## Resumen

FlowHMR 0.46B es un modelo de captura de movimiento humano (motion capture) que convierte tokens por fotograma de SAM 3D Body (cuerpo y ambas manos, 3072 numeros por fotograma) junto con las rotaciones de camara en movimiento SMPL-H a 30 fotogramas por segundo. Produce rotaciones locales para 52 articulaciones, 16 valores de forma, la trayectoria de la pelvis en el mundo, 52 articulaciones en coordenadas globales y 4 contactos de pie. Lo desarrolla el autor fafsaf1 y esta construido como un transformer de flow matching de 0,46 mil millones de parametros que se muestrea con 20 pasos de Euler, procesando el clip completo en una sola pasada.

Esta ficha describe la conversion a MLX realizada por melmass, que preserva los pesos originales sin cambios de valor para el port en Swift `FlowHMRKit` sobre MLX. El modelo es relevante porque ofrece una via eficiente de reconstruccion de movimiento humano 3D a partir de senales de tracking ya extraidas, con un tamano que cabe en memoria unificada de equipos Apple Silicon y con paridad numerica verificada frente a la implementacion original en PyTorch.

La relevancia practica esta en pipelines de animacion, analisis biomecanico y prototipado rapido en ecosistema Apple, donde la inferencia local con MLX evita depender de GPUs dedicadas. No es un modelo de lenguaje: no genera texto ni soporta conversacion, y su alcance se limita a la prediccion de movimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de flow matching (prediccion de movimiento SMPL-H) |
| Parametros totales | 460.399.159 (460.397.547 segun conversion.json) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa clips completos; probado hasta 400 fotogramas) |
| Tipos de cuantizacion | no disponible (pesos en float32) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | flowhmr-license (other) |
| Formato de pesos | safetensors (float32, 1,84 GB) |

## Arquitectura y entrenamiento

FlowHMR es un transformer de flow matching que modela la distribucion de movimiento SMPL-H condicionada a los tokens de SAM 3D Body y a las rotaciones de camara. El muestreo se realiza con 20 pasos de Euler, generando el clip completo en una sola pasada en lugar de fotograma a fotograma. La salida cubre 52 articulaciones con rotaciones locales, 16 parametros de forma, trayectoria global de la pelvis, 52 articulaciones en coordenadas de mundo y 4 contactos de pie, a una tasa de 30 fps.

El checkpoint convertido corresponde al paso global 20000 del repositorio original `fafsaf1/flowhmr-0.46B` (sha256 `b7eb06b119feaf5ad7287bafdb2fff38d42dfc22ea9d256f8cdd2ada26dfc53a`), generado con el codigo de `flowhmr/flowhmr` en el commit `269e76caad020bd0c02ac6f4eec82ea7a5f3f985`. La conversion incluye 318 tensores y verifica que las estadisticas latentes del checkpoint coinciden exactamente con el `motion_stats.json` original. No se dispone de informacion sobre el volumen de datos de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

La innovacion tecnica destacable es la paridad numerica del port MLX frente a PyTorch: con el mismo ruido inyectado y TF32 desactivado, el latente final difiere como maximo 1,5e-5 (sobre 6,3), las rotaciones 2,5e-6 y las articulaciones 1,2e-6 m, verificado sobre tres clips (48, 151 y 400 fotogramas).

## Capacidades

- Reconstruccion de movimiento humano 3D en formato SMPL-H a 30 fps a partir de tokens de SAM 3D Body y rotaciones de camara.
- Prediccion de rotaciones locales para 52 articulaciones, incluidos cuerpo y ambas manos.
- Estimacion de 16 valores de forma corporal (parametros beta de SMPL-H).
- Prediccion de la trayectoria global de la pelvis en el mundo.
- Salida de 52 articulaciones en coordenadas globales sin necesidad del modelo corporal SMPL-H para su uso basico.
- Prediccion de 4 contactos de pie.
- Procesamiento de clips completos en una sola pasada, con soporte verificado hasta 400 fotogramas y camara en movimiento.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Animacion de personajes para videojuegos y produccion audiovisual: el modelo reconstruye el movimiento completo de un actor a partir de su tracking, generando rotaciones por articulacion directamente aplicables a un rig SMPL-H.
- Analisis biomecanico y deportivo: la salida de articulaciones globales y contactos de pie permite estudiar la marcha, el equilibrio y la postura a 30 fps en clips de hasta 400 fotogramas.
- Captura de movimiento sin marcadores en produccion de bajo coste: combinado con SAM 3D Body sobre MLX, todo el pipeline puede ejecutarse en local en equipos Apple Silicon sin GPU dedicada.
- Prototipado de interfaces de realidad aumentada y virtual: la trayectoria global de la pelvis y las articulaciones en mundo facilitan el anclaje de avatares en escenas capturadas con camara en movimiento.
- Investigacion en vision por computador: el repositorio incluye datos de paridad (entradas, ruido y salidas por etapa) que permiten validar reimplementaciones y estudiar el comportamiento del flow matching.
- Teleoperacion y robotica blanda: la prediccion de contactos de pie y la trayectoria de la pelvis sirven como referencia para el control de humanoides o exoesqueletos.
- Postproduccion y limpieza de capturas: el procesamiento del clip completo en una pasada reduce el ruido temporal respecto a metodos fotograma a fotograma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la paridad numerica frente a la implementacion en PyTorch (diferencia maxima de 1,5e-5 en el latente final, 2,5e-6 en rotaciones y 1,2e-6 m en articulaciones sobre tres clips de prueba).

## Requisitos de hardware

- VRAM estimada: los pesos en float32 ocupan 1,84 GB; el repo completo pesa 1,9 GB. La memoria adicional depende de la longitud del clip (hasta 400 fotogramas probados).
- GPU recomendadas: no disponible de forma especifica; el modelo esta pensado para MLX sobre Apple Silicon (memoria unificada).
- Cabe en consumer GPU: si, en cualquier GPU con al menos 4-6 GB de memoria para clips cortos en float32; no se han publicado requisitos oficiales.
- Opciones de despliegue: MLX (libreria declarada) y el port Swift `FlowHMRKit` sobre mlx-swift. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de captura de movimiento SMPL-H con los que contrastar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde a prompts conversacionales y no soporta tool calling ni agentes.
- Requiere como entrada tokens de SAM 3D Body y rotaciones de camara; no procesa video directamente.
- El modelo corporal SMPL-H no esta incluido: la cinematica directa con la plantilla requiere obtenerlo de su fuente original.
- El extractor de tokens original (YOLOX, ByteTrack, SAM 3D Body en PyTorch) queda fuera del repo; el port asume SAM 3D Body sobre MLX.
- Solo se incluye el checkpoint `flowhmr_latest`; el checkpoint menor `flowhmr_base` no esta disponible en esta conversion.
- Licencia `flowhmr-license` (other): es necesario revisar el enlace de licencia antes de cualquier uso comercial.
- No se han publicado datos sobre sesgos, tasas de alucinacion (aplicable aqui como artefactos de movimiento) ni limitaciones por idioma.
- El modelo tiene solo 10 descargas y 0 likes, por lo que la validacion comunitaria es practicamente inexistente.
- La paridad se ha verificado con TF32 desactivado; diferencias de configuracion en el hardware pueden alterar los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/melmass/flowhmr-0.46b-mlx
- Modelo base: https://huggingface.co/fafsaf1/flowhmr-0.46B
- Licencia: https://huggingface.co/fafsaf1/flowhmr-0.46B/blob/main/LICENSE
- Codigo original: https://github.com/flowhmr/flowhmr
- MLX: https://github.com/ml-explore/mlx-swift
