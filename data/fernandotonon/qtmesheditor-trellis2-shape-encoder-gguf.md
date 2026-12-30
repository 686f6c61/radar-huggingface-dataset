# fernandotonon/QtMeshEditor-trellis2-shape-encoder-gguf

## Resumen

`fernandotonon/QtMeshEditor-trellis2-shape-encoder-gguf` es una conversión a formato GGUF del codificador de forma SLAT (`shape_enc_next_dc_f16c32_fp16`) del modelo microsoft/TRELLIS.2-4B, realizada por el autor fernandotonon mediante la herramienta `tools/convert.py` del proyecto trellis.cpp. No es un modelo generativo completo, sino un componente especializado: transforma una malla 3D existente en latentes de forma (shape latents) que después pueden editarse de forma localizada.

Su relevancia radica en que las demás conversiones GGUF de TRELLIS.2 solo decodifican formas, mientras que este codificador habilita la edición localizada de mallas: los latentes fuera de la región editada se fijan al estilo RePaint y la región seleccionada se regenera a partir de una imagen de referencia. Está pensado para integrarse en el编辑器 QtMeshEditor, que lo invoca a través de los flags `--edit-mesh` y `--edit-region` de un fork de trellis.cpp.

El artefacto ocupa aproximadamente 0,71 GB, contiene 354.385.392 parámetros (metadatos del Hub), se publica bajo licencia MIT y el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (codificador SLAT del modelo TRELLIS.2-4B; la model card no detalla la arquitectura interna) |
| Parametros totales | 354.385.392 (metadatos de pesos completos del Hub) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible (modelo de imagen a 3D, no de texto) |
| Tipos de cuantizacion | GGUF; el tensor de origen se identifica como f16c32_fp16, sin detalle de cuantizaciones alternativas en la informacion disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (~0,71 GB; SHA-256 `0e90f05b02021f82e1998339d250b362871f667a66362164f2898bc4b35e101f`) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del codificador: solo se indica que corresponde al componente `shape_enc_next_dc_f16c32_fp16` de microsoft/TRELLIS.2-4B y que en el nombre del tensor aparece f16c32_fp16, lo que apunta a una representacion en fp16. Se trata de un conversor de mallas 3D a latentes de forma (SLAT), no de un modelo de lenguaje ni de un generador completo.

No hay datos en la model card sobre volumen de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones de entrenamiento. La contribución del autor es exclusivamente la conversión a GGUF mediante `tools/convert.py` de trellis.cpp; los pesos originales y su entrenamiento son obra de Microsoft bajo licencia MIT.

## Capacidades

- Codificación de mallas 3D existentes en latentes de forma (shape latents) a partir de una imagen de guía.
- Edición localizada de mallas: fija los latentes fuera de la región editada (patrón RePaint) y regenera únicamente la región indicada por `--edit-region` (por ejemplo `top:0.25`).
- Integración con la interfaz de línea de comandos de QtMeshEditor mediante `qtmesh generate3d --backend trellis2 --guide <malla> --edit-region <región>`.
- Integración con la interfaz gráfica de QtMeshEditor a través del desplegable "Change only" de la sección Image to 3D.
- Uso como pieza complementaria de los decodificadores GGUF de TRELLIS.2, que se colocan junto a él como `shape_enc.gguf`.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni multilingüismo.

## Casos de uso

- Edición localizada de personajes 3D: partiendo de una malla existente (por ejemplo `character.obj`) y una imagen de referencia, se regenera solo la parte superior (`top:0.25`) manteniendo intacto el resto de la geometría gracias a los latentes fijados.
- Iteración de assets en pipelines de videojuego: modificar una pieza concreta de una malla ya validada sin rehacer el modelo completo, reduciendo el trabajo de retexturizado y reaplicación de materiales.
- Flujos de trabajo en QtMeshEditor: usar el desplegable "Change only" en la sección Image to 3D para aplicar cambios guiados por imagen sobre una malla cargada en el editor.
- Automatización por línea de comandos en CI o scripts: invocar `qtmesh generate3d` con `--backend trellis2 --guide` y `--edit-region` para producir variantes de mallas de forma reproducible.
- Prototipado rápido de modificaciones de diseño industrial o arquitectónico: cambiar una región concreta de una malla CAD convertida a formato de malla y comparar variantes generadas desde distintas imágenes de guía.
- Investigación en edición generativa 3D: servir como codificador de referencia para experimentos de inpainting de mallas con fijación de latentes al estilo RePaint.
- Despliegue local con trellis.cpp: al ser un GGUF de ~0,71 GB, puede ejecutarse en entornos locales sin depender de los pesos completos de TRELLIS.2-4B para la fase de codificación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el fichero GGUF ocupa ~0,71 GB y el tensor de origen es fp16, por lo que la huella en memoria del codificador es del orden de 1 GB, sin contar los decodificadores de TRELLIS.2 ni el resto del pipeline.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; por tamano del fichero es previsible que quepa en GPU de consumo actuales, pero no hay dato que lo acredite.
- Opciones de despliegue: trellis.cpp (fork de fernandotonon con soporte para `--edit-mesh`/`--edit-region`); en la GUI, QtMeshEditor. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye modelos comparables directos. Como referencia interna del propio ecosistema, el resto de conversiones GGUF de TRELLIS.2 decodifican formas pero no codifican mallas existentes en latentes, por lo que no cubren esta función.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere los decodificadores GGUF de TRELLIS.2 y el fork de trellis.cpp (PR pwilkin/trellis.cpp#83) para funcionar en el flujo de edicion.
- La model card no documenta sesgos, calidad de reconstruccion ni metricas de fidelidad de la edicion.
- Riesgo de artefactos en la region editada: al regenerar solo el área indicada, pueden aparecer discontinuidades en la frontera con la geometria fijada; no hay datos de evaluacion al respecto.
- Sin datos de idiomas ni de contexto: cualquier expectativa de capacidades linguisticas queda fuera del alcance del artefacto.
- Licencia MIT para este GGUF y para los pesos originales (fichero `LICENSE-TRELLIS.txt`), sin restricciones comerciales adicionales documentadas.
- El repositorio tiene 0 descargas y 0 likes y se creo el 2026-12-30; no hay evidencia de uso en produccion.
- El fichero que descarga QtMeshEditor en tiempo de ejecucion vive en `fernandotonon/QtMeshEditor-models` bajo `trellis2/`; este repositorio es la model card independiente y el espejo.
- Conviene verificar el SHA-256 (`0e90f05b02021f82e1998339d250b362871f667a66362164f2898bc4b35e101f`) tras la descarga.

## Enlaces

- Hugging Face: https://huggingface.co/fernandotonon/QtMeshEditor-trellis2-shape-encoder-gguf
- Modelo base: https://huggingface.co/microsoft/TRELLIS.2-4B
- Repositorio de modelos compartidos: https://huggingface.co/fernandotonon/QtMeshEditor-models
- trellis.cpp: https://github.com/pwilkin/trellis.cpp
- Pull request upstream: pwilkin/trellis.cpp#83
- QtMeshEditor: https://github.com/fernandotonon/QtMeshEditor
