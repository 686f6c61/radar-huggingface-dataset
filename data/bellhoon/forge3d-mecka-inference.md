# bellhoon/forge3d-mecka-inference

## Resumen

FORGE3D inference on Mecka-format captures es un paquete de codigo y checkpoints publicado por el usuario bellhoon en Hugging Face que adapta el modelo FORGE3D de reconstruccion 3D a un formato de captura concreto denominado Mecka. El repositorio no contiene un modelo de lenguaje ni un modelo generativo de proposito general, sino un pipeline de inferencia que transforma un directorio de capturas (vistas RGB exocamara calibradas, una vista ego con profundidad estereo y mascara, y opcionalmente puntos de objeto multivista) en una malla texturizada por fotograma. El repositorio ocupa 11,6 GB e incluye codigo de modelo, entrenamiento y evaluacion, ademas de checkpoints de dos etapas.

La relevancia de esta ficha es limitada para el publico habitual de fichas de modelos de IA generativa: no hay informacion sobre arquitectura de red neuronal concreta, numero de parametros, longitud de contexto ni idiomas. La model card describe exclusivamente la organizacion del repositorio, los comandos de inferencia y la dependencia de componentes externos (SAM 3D Objects de Meta, entornos conda, scripts de preprocesado). Los checkpoints incluidos son `step_0050000{,_ema}.pt` para la etapa 1 (flujo SS, ejecucion de noviembre de 2026, paso 50k) y `step_0060000_ema.pt` para la etapa 2 (flujo SLAT, 60k pasos, EMA, ventana de mascara suave 3, sesgo -10).

No se dispone de informacion sobre el desarrollador original de FORGE3D, el paper asociado, el dataset de entrenamiento ni los resultados de benchmarks. Esta ficha documenta lo que el repositorio declara explicitamente y marca como "no disponible" todo lo demas, sin inferir datos no presentes en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card menciona flujos SS y SLAT, sin especificar la red subyacente) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (sin texto de licencia en la informacion proporcionada) |
| Formato de pesos | checkpoints PyTorch (`.pt`); mallas de salida en `.glb` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura de red de FORGE3D. Menciona dos etapas de entrenamiento: una etapa 1 basada en un flujo SS (con checkpoint `step_0050000{,_ema}.pt`, ejecucion de noviembre de 2026, paso 50k y su EMA) y una etapa 2 basada en un flujo SLAT (checkpoint `step_0060000_ema.pt`, 60k pasos, EMA, con ventana de mascara suave 3 y sesgo -10). El codigo de modelo, entrenamiento y evaluacion se encuentra en la rama `ssflow` bajo `slat_dev/`. No se especifican el numero de tokens, la composicion del dataset, ni si se emplearon RLHF o DPO; tampoco se detalla ninguna innovacion tecnica mas alla de la organizacion en dos etapas y el uso de EMA.

El pipeline de inferencia depende de componentes externos: el codigo de SAM 3D Objects de `facebookresearch/sam-3d-objects` en el commit `81a8237` y sus pesos (encoder/decoder SS, decoder SLAT, generadores base), que deben descargarse por separado desde el repositorio `facebook/sam-3d-objects`. Tambien requiere entornos conda `forge3d` y, opcionalmente, `sam3d` para la etapa 1 con `--stage1 sam3d`, y un entorno SAM 3 para el preprocesado opcional de mascaras exocamara. El punto de entrada es `slat_dev/mecka/infer.sh`, que toma el directorio raiz del propio repositorio y permite sobrescribir los interpretes de Python mediante las variables `FORGE3D_PY` y `SAM3D_PY`.

## Capacidades

- Reconstruccion 3D a partir de capturas multivista: convierte un directorio de entrada en una malla texturizada por fotograma.
- Soporte de vistas exocamara RGB calibradas y de una vista ego con profundidad estereo y mascara.
- Soporte opcional de puntos de objeto multivista entregados como entrada.
- Dos modos de inferencia documentados: vista ego unica (`out/single`) y seis vistas con puntos de objeto entregados (`out/multiview`).
- Tres pasadas de etapa 1 documentadas: `dump_seed.py`, `ssflow_coords_batched.py` y `finish_cache.py`.
- Preprocesado opcional de mascaras exocamara mediante SAM 3.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling, agentes ni multilingues.

## Casos de uso

- Reconstruccion de objetos a partir de una unica vista ego con profundidad estereo: el comando `infer.sh 0 slat_dev/mecka/examples/toycar out/single` genera una malla texturizada por fotograma usando solo la vista ego, adecuado para capturas donde no hay exovistas disponibles.
- Reconstruccion multivista con puntos de objeto: el comando `infer.sh 0 slat_dev/mecka/examples/toycar_preprocessed out/multiview` emplea seis vistas y puntos de objeto entregados, indicado para capturas con cobertura completa y mayor fidelidad geometrica.
- Digitalizacion de activos fisicos para catalogos: el pipeline permite procesar lotes de capturas y obtener mallas `.glb` listas para visores web o motores de render, segun se observa en las salidas `runs_v3/**/**.glb` del ejemplo del coche de juguete.
- Evaluacion comparativa de metodos de reconstruccion: el repositorio incluye `hf_release/baselines/sam3d_naive/` y `hf_release/eval/metrics/`, lo que permite reproducir la linea base ingenua de SAM 3D y calcular metricas sobre las mallas generadas.
- Investigacion sobre flujos de reconstruccion en dos etapas: los checkpoints de etapa 1 (SS) y etapa 2 (SLAT) con EMA permiten estudiar el efecto del numero de pasos y de la ventana de mascara suave en la calidad final.
- Integracion en pipelines de captura con camaras calibradas: al aceptar vistas exocamara calibradas y una vista ego con profundidad, el pipeline encaja en montajes de captura tipo estudio con calibracion conocida.
- Reproduccion de resultados publicados: la pagina `mecka_toycar/report/index.html` y sus scripts generadores permiten replicar los resultados del ejemplo del coche de juguete y compararlos con nuevas capturas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 11,6 GB, pero no se desglosa el tamano de los checkpoints ni el consumo en GPU.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI; el despliegue se realiza mediante los scripts `infer.sh` y los entornos conda `forge3d` y `sam3d`.
- Latencia y throughput: no disponible.
- Dependencias de hardware y software: se requiere clonar SAM 3D Objects en el commit `81a8237`, descargar sus pesos y disponer de los entornos conda indicados en `INSTALL.md` y `env_setup/`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FORGE3D (Mecka inference, bellhoon) | no disponible | no aplica | no disponible | other | Hugging Face, repo de 11,6 GB |
| SAM 3D Objects (facebookresearch) | no disponible | no aplica | no disponible | no disponible en la informacion proporcionada | GitHub y Hugging Face (`facebook/sam-3d-objects`) |

No se dispone de datos de benchmarks ni de especificaciones de parametros para establecer una comparativa cuantitativa con alternativas de la misma categoria. La unica referencia cruzada documentada es SAM 3D Objects, usado como dependencia y como linea base (`sam3d_naive`).

## Limitaciones y advertencias

- La licencia es "other" y no se incluye el texto de la licencia en la informacion proporcionada; no se puede confirmar si el uso comercial esta permitido.
- El repositorio no incluye el codigo ni los pesos de SAM 3D Objects; sin descargarlos por separado el pipeline no funciona.
- Los scripts de preprocesado opcional conservan rutas absolutas del servidor del autor para el entorno SAM 3 y su checkpoint, por lo que requieren adaptacion manual.
- Los interpretes de Python por defecto apuntan a los entornos conda del servidor del autor; es necesario sobrescribirlos con `FORGE3D_PY` y `SAM3D_PY`.
- La model card advierte sobre observaciones parciales o truncadas en relacion con la profundidad y la escala (`slat_dev/mecka/DEPTH.md`), lo que puede afectar a la fidelidad de la reconstruccion.
- No hay informacion sobre sesgos, riesgo de alucinacion, limitaciones de idioma ni comportamiento en produccion, al no tratarse de un modelo de lenguaje.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-09, por lo que no existe validacion externa de la comunidad.
- No se especifican los requisitos de VRAM ni las GPU compatibles, lo que impide planificar el despliegue sin pruebas previas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bellhoon/forge3d-mecka-inference
- SAM 3D Objects (codigo): https://github.com/facebookresearch/sam-3d-objects
- SAM 3D Objects (pesos): https://huggingface.co/facebook/sam-3d-objects
- Documentacion de instalacion: `INSTALL.md` (dentro del repositorio)
- Documentacion de inferencia Mecka: `slat_dev/mecka/README.md` (dentro del repositorio)
- Notas sobre profundidad y escala: `slat_dev/mecka/DEPTH.md` (dentro del repositorio)
- Resultados del ejemplo del coche de juguete: `mecka_toycar/report/index.html` (dentro del repositorio)
