# Dvaro/autochart-audio

## Resumen

Autochart audio analysis es un repositorio de componentes de analisis de audio que alimentan el pipeline de generacion automatica de tablaturas de Autochart, concretamente los modelos Fretformer 3 y los modelos de voces. No es un modelo generativo de texto ni un LLM: es un conjunto de artefactos de inferencia (mayoritariamente en formato ONNX) que se ejecutan en local en el ordenador del usuario antes de la fase de charting. Lo desarrolla Dvaro y se distribuye bajo la licencia propietaria Fretformer 3 Model License 1.0 para la mayoria de sus componentes.

El repositorio agrupa cuatro carpetas versionadas: `melsplit-1/` (separacion de la cancion en los espectrogramas mel de seis stems), `mel-80-1/` (las caracteristicas mel que consumen los modelos de charting), `md-beat-1/` (detector de beats y downbeats basado en difusion enmascarada, con builds de CPU y GPU) y `beat-this-ft4-1/` (un afinado de Beat This para deteccion de beats). El tamano total del repositorio es de 0,4 GB, lo que refleja que son pesos de inferencia compactos y no un modelo de gran escala.

Su relevancia es practica: documenta y empaqueta la capa de analisis de audio compartida de una aplicacion de charting musical, con un esquema de versionado por carpeta que permite que distintas versiones de la app fijen versiones concretas de cada componente. Es un ejemplo de distribucion de modelos de audio en produccion con atribucion y licencias heterogeneas por componente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (componentes de audio: separacion por destilacion, difusion enmascarada para beats y fine-tuning de Beat This) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a modelos de audio) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | no disponibles |
| Licencia | Fretformer 3 Model License 1.0 (melsplit-1, mel-80-1); CC BY-NC 4.0 (md-beat-1); MIT (beat-this-ft4-1) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El repositorio no es un unico modelo sino un conjunto de componentes con origenes distintos. `melsplit-1/` corresponde a Fretformer 3 Melsplit, un modelo de separacion de fuentes entrenado por destilacion a partir de BS-RoFormer SW (6 stems); el autor indica que la licencia original del profesor es desconocida y que no se incluyen sus pesos, mientras que el codigo de red sigue Music Source Separation Training de Roman Solovyev (ZFTurbo) bajo MIT. `mel-80-1/` contiene las caracteristicas mel que leen los modelos de charting.

Los detectores de beats tienen procedencias separadas. `md-beat-1/` es el rastreador de beats por difusion enmascarada `md_beat_this` de Francesco Foscarin, Filip Korzeniowski y Richard Vogl (Moises AI), convertido a ONNX y distribuido con builds de CPU y GPU. `beat-this-ft4-1/` es un afinado de Beat This! del Institute of Computational Perception (JKU Linz). No se detallan en la model card el numero de tokens, la composicion del dataset ni si hubo etapas de RLHF o DPO, por lo que esos datos no estan disponibles.

## Capacidades

- Separacion de una cancion en los espectrogramas mel de seis stems mediante `melsplit-1/`.
- Extraccion de las caracteristicas mel (`mel-80-1/`) que consumen los modelos de charting de Fretformer 3 y de voces.
- Deteccion de beats y downbeats con `md-beat-1/`, con builds separados para CPU y GPU.
- Deteccion de beats afinada con `beat-this-ft4-1/`.
- Inferencia local en el ordenador del usuario: la app descarga cada carpeta una vez y la reutiliza segun el modelo que la necesite.
- Versionado por carpeta: un cambio de fichero implica una nueva carpeta y la anterior se conserva para las versiones de la app que la fijan.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes.

## Casos de uso

- Generacion automatica de tablaturas: el pipeline usa `melsplit-1/` y `mel-80-1/` para producir las caracteristicas de audio que alimentan los modelos de charting de Fretformer 3 y de voces.
- Sincronizacion ritmica de charts: `md-beat-1/` y `beat-this-ft4-1/` aportan beats y downbeats para alinear las notas del chart con la rejilla ritmica de la cancion.
- Aplicacion de escritorio con inferencia local: al ejecutarse en el equipo del usuario, evita enviar audio a servidores y permite procesar canciones sin conexion una vez descargadas las carpetas.
- Versionado de dependencias en produccion: el esquema de carpetas versionadas permite que una release de la app fije una version concreta de cada componente sin romper instalaciones antiguas.
- Investigacion en separacion de fuentes y seguimiento de beats: los componentes ONNX sirven como referencia para reproducir separacion en seis stems y deteccion de beats en entornos con ONNX Runtime.
- Prototipado de herramientas musicales: un desarrollador puede reutilizar `beat-this-ft4-1/` (MIT) para tareas de beat tracking en sus propios proyectos con fines compatibles con la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 0,4 GB, por lo que el almacenamiento necesario para los pesos es modesto.
- `md-beat-1/` incluye builds separados para CPU y GPU, lo que indica soporte de inferencia sin GPU.
- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible, aunque la existencia de un build de CPU sugiere que el pipeline puede ejecutarse sin GPU dedicada.
- Opciones de despliegue: los pesos estan en formato ONNX, por lo que el despliegue se realiza con ONNX Runtime u otro runtime compatible con ONNX; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelos).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Autochart audio analysis (este repo) | Componentes de audio ONNX | no disponible | no aplica | Mixta: Fretformer 3 Model License 1.0, CC BY-NC 4.0, MIT | Hugging Face (Dvaro/autochart-audio) |
| BS-RoFormer SW | Separacion de fuentes | no disponible | no aplica | Desconocida segun el autor | Referenciado como profesor de destilacion, pesos no incluidos |
| Beat This! (CPJKU) | Beat tracking | no disponible | no aplica | MIT (segun el repo de origen) | GitHub CPJKU/beat_this |
| md_beat_this (Moises AI) | Beat tracking por difusion enmascarada | no disponible | no aplica | CC BY-NC 4.0 | GitHub fosfrancesco/md_beat_this |

## Limitaciones y advertencias

- Licencia heterogenea: `melsplit-1/` y `mel-80-1/` usan la Fretformer 3 Model License 1.0, `md-beat-1/` es CC BY-NC 4.0 (solo uso no comercial, incluidas predicciones y activaciones) y `beat-this-ft4-1/` es MIT. Cualquier uso comercial debe revisarse componente a componente.
- El autor advierte explicitamente de que no se debe ayudar a eliminar creditos, ocultar el origen de un modelo derivado ni usar estos ficheros en un producto comercial.
- La licencia original del modelo profesor de la destilacion (BS-RoFormer SW) es desconocida segun el autor, lo que introduce incertidumbre juridica sobre `melsplit-1/`.
- El componente `md-beat-1/` no permite uso comercial ni de sus salidas (predicciones y activaciones).
- No se documentan sesgos, tasas de alucinacion ni limitaciones de idioma porque no es un modelo de lenguaje; esos criterios no aplican.
- No hay informacion sobre precision, robustez por genero musical ni comportamiento con audio de baja calidad.
- El modelo tiene muy poca traccion en Hugging Face (6 descargas, 0 likes) y fue creado en diciembre de 2026, por lo que la validacion por parte de la comunidad es practicamente inexistente.
- No se especifican requisitos de version de ONNX Runtime ni compatibilidad con aceleradores concretos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Dvaro/autochart-audio
- Licencia de modelos: https://huggingface.co/Dvaro/autochart-audio/blob/main/LICENSE-MODELS.md
- md_beat_this (Moises AI): https://github.com/fosfrancesco/md_beat_this
- Beat This! (JKU Linz): https://github.com/CPJKU/beat_this
- Music Source Separation Training (ZFTurbo): no disponible como enlace en la informacion proporcionada
