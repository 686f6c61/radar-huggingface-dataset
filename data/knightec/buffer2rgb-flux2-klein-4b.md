# KnighTec/Buffer2RGB-FLUX2-Klein-4B

## Resumen

Buffer2RGB-FLUX2-Klein-4B es un adaptador LoRA de rango 128 publicado por KnighTec sobre el modelo base black-forest-labs/FLUX.2-klein-base-4B. Su proposito es el re-renderizado neuronal (neural rendering) de capturas de pantalla de videojuegos: a partir de mapas de albedo, normales de superficie e irradiancia generados por un renderizador inverso basado en Marigold V2, el modelo realiza el renderizado directo (forward rendering) condicionado por una descripcion textual.

El flujo completo combina los predictores originales de Marigold V2 para albedo y normales, un modelo de irradiancia propio del autor (KnighTec/marigold-v2-irradiance) y el LoRA sobre FLUX.2 Klein Base 4B, que reconstruye la imagen final. Se trata de un prototipo de investigacion experimental, con inferencia offline sobre imagenes individuales, que puede alterar rasgos faciales, texto y detalles finos.

La relevancia actual radica en su enfoque de renderizado inverso seguido de renderizado neuronal: permite re-renderizar una captura con un prompt fotografico y cambiar la apariencia sin volver a renderizar la escena 3D original. El release corresponde a los pesos EMA del paso 10.000, entrenados con 10.000 fotografias y 882 capturas de videojuegos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 128) sobre FLUX.2 Klein Base 4B (modelo de difusion) |
| Parametros totales | No disponible (modelo base de 4B; el adaptador LoRA no declara recuento) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (inferencia documentada en BF16; mapas internos en FP16) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Pesos de diffusers (repo de 0,8 GB); no se especifica safetensors/GGUF |

## Arquitectura y entrenamiento

El componente principal es un adaptador LoRA de rango 128 acoplado a FLUX.2 Klein Base 4B, un modelo de difusion texto-a-imagen. El LoRA se usa como renderizador directo: recibe tres mapas alineados (albedo, normales e irradiancia) y un prompt de texto, y genera la imagen re-renderizada. El renderizador inverso que produce esos mapas emplea los predictores originales de Marigold V2 para albedo y normales, junto con el modelo de irradiancia de KnighTec (marigold-v2-irradiance).

El entrenamiento se realizo con 10.000 fotografias (dataset KnighTec/pexels-10k-manifest) y 882 capturas de videojuegos (dataset KnighTec/game-screenshots). El release publicado corresponde a los pesos EMA del paso 10.000. No se documenta en la model card el numero total de tokens, el uso de RLHF/DPO ni innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. El pipeline declarado en Hugging Face es image-to-image y la libreria es diffusers.

## Capacidades

- Re-renderizado neuronal de capturas de pantalla de videojuegos, offline y sobre imagenes individuales.
- Renderizado directo condicionado por mapas de albedo, normales e irradiancia mas un prompt de texto.
- Renderizado inverso via Marigold V2 (albedo y normales) y el modelo de irradiancia de KnighTec.
- Modificacion de rasgos faciales, texto y detalles finos de la imagen original.
- Captioning automatico opcional del prompt (se puede desactivar con `--prompt`).
- Control de fidelidad mediante CFG (por defecto 24; valores como 10 o 1 alteran el grado de guiado).
- Exportacion de artefactos: `result.png`, recorte de entrada, tres mapas y `settings.json`.
- Soporte de reutilizacion de mapas existentes (modo `--buffers-only`) con PNG de 1920 x 1072 en 8 bits RGB.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingues.

## Casos de uso

- Re-renderizado artistico de capturas de videojuegos: a partir de una captura (idealmente sin HUD), el pipeline genera mapas y produce una version fotografica de la escena con un prompt descriptivo, util para material de prensa o comparativas visuales.
- Prototipado de look fotografico en produccion de videojuegos: permite evaluar rapidamente una estetica fotografica sobre escenas existentes sin re-renderizar en el motor, ajustando el CFG para controlar cuanto se aleja del original.
- Investigacion en renderizado inverso y neural rendering: sirve como banco de pruebas para comparar predictores de albedo, normales e irradiancia y su efecto en el renderizado directo.
- Reutilizacion de buffers propios: equipos que ya dispongan de mapas de albedo, normales e irradiancia pueden saltarse el renderizador inverso con `--buffers-only` y usar solo el LoRA como renderizador directo.
- Generacion de variantes de una misma escena: cambiando el prompt positivo (por ejemplo, descripciones fotograficas distintas) se obtienen re-renders alternativos de la misma captura manteniendo la estructura de los mapas.
- Evaluacion de robustez de modelos de difusion ante texto y rostros: el propio autor advierte que el modelo puede alterar rasgos faciales y texto, lo que lo hace util para estudiar esos fallos en un contexto controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Entorno documentado: Linux, Git, uv y GPU NVIDIA con soporte BF16 y driver compatible con CUDA 13.
- Probado en una unica H200; no se indican tiempos de latencia ni throughput.
- La primera ejecucion descarga aproximadamente 80 GB de pesos (incluye el modelo base y los componentes del renderizador inverso).
- No se documenta si cabe en GPU de consumo (RTX 4090 u otras); el requisito de BF16 y el volumen de pesos sugieren hardware de datacenter, pero no esta confirmado.
- Opciones de despliegue: script `inference.py` con entorno uv (`setup.sh` o `setup.sh --buffers-only`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Parametros de inferencia por defecto: CFG 24, 50 pasos Euler, shift 4,63 y semilla 42.
- Resolucion de trabajo: recorte central a 1920 x 1072; entradas menores requieren `--allow-upscale`.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (LoRA de renderizado neuronal sobre FLUX.2) ni datos de rendimiento para establecer comparacion.

## Limitaciones y advertencias

- Es un prototipo de investigacion experimental (tag `experimental`) y la model card indica `inference: false` en metadatos; no debe tratarse como modelo listo para produccion.
- El modelo puede alterar rasgos faciales, texto y detalles finos; el autor sugiere bajar el CFG (por ejemplo a 10) si los cambios son excesivos.
- Los resultados dependen de la calidad de los mapas: reutilizar los PNG exportados en 8 bits puede cambiar el resultado respecto al flujo interno en FP16.
- Requiere resolucion exacta de 1920 x 1072 (o `--allow-upscale`) y mapas alineados; el flujo de capturas recomienda ocultar el HUD para mejores resultados.
- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones del adaptador ni del modelo base.
- Idiomas no disponibles: el comportamiento multilingue del prompt no esta documentado.
- No hay datos de sesgos, tasas de alucinacion ni evaluaciones cuantitativas publicadas.
- El coste de puesta en marcha es alto: unos 80 GB de descarga y GPU NVIDIA con BF16 y CUDA 13.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KnighTec/Buffer2RGB-FLUX2-Klein-4B
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
- Modelo de irradiancia: https://huggingface.co/KnighTec/marigold-v2-irradiance
- Dataset de fotografias: https://huggingface.co/datasets/KnighTec/pexels-10k-manifest
- Dataset de capturas de juegos: https://huggingface.co/datasets/KnighTec/game-screenshots
- Repositorio Marigold V2: https://github.com/huawei-bayerlab/marigold-v2
- Paquete de inferencia citado en la model card: https://huggingface.co/KnighTec/FLUX.2-Neural-Rendering-v0.1
