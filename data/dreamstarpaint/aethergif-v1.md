# DreamStarPaint/AetherGIF-V1

## Resumen

AetherGIF-V1 es un proyecto experimental de generacion de GIF animados desarrollado por DreamStarPaint, que explora una arquitectura neuronal "fisica" no basada en Transformer. El repositorio se encuentra en una fase muy temprana de investigacion y su propia model card advierte de que la calidad de generacion actual no es practica (PSNR de aproximadamente 17 dB y generalizacion L3 de aproximadamente el 11 %).

La arquitectura se articula en torno a un campo de osciladores y un codec GIF, con dos variantes internas: una version raiz en `src/` (denominada Scheme D) de 1,13 M y 2,02 M de parametros, y una version de producto en `v4200/src/` de 23,04 M de parametros con parametros aprendibles (gamma = 0,3 y mu = log(0,2)) y un modulo de inicializacion condicional `CondInitPC`. No se trata de un modelo de lenguaje ni de un modelo multimodal al uso: la unica tarea declarada es la generacion de GIF controlables.

Su relevancia es exclusivamente investigadora: propone una via alternativa a los Transformer para modelos generativos controlables, pero no ofrece pesos publicados en formatos estandar, ni pipeline de inferencia en Hugging Face, ni documentacion de entrenamiento reproducible fuera del entorno local del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal "fisica" no Transformer basada en campo de osciladores y codec GIF (Scheme D en raiz; producto en v4200) |
| Parametros totales | 23,04 M (version producto v4200); 1,13 M / 2,02 M en la version raiz Scheme D |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la model card menciona un entorno `int8_deps`, sin detallar esquema de cuantizacion del modelo) |
| Idiomas soportados | no disponible (la salida es visual, no textual) |
| Licencia | MIT (codigo experimental para investigacion y educacion) |
| Formato de pesos | no disponible (no se publican pesos en safetensors ni GGUF; el repositorio describe scripts y rutas locales) |

## Arquitectura y entrenamiento

La model card describe una "arquitectura fisica" no Transformer para generacion de GIF animados, organizada en dos fronteras de arquitectura incompatibles entre si: la version raiz `src/` (Scheme D), con 1,13 M y 2,02 M de parametros, `a_gamma_lvl` fijo en 0,5, `a_mu` igual a `log1p(0.05)` e inicializacion condicional mediante `CondInitModulator`; y la version de producto `v4200/src/`, con 23,04 M de parametros, gamma aprendible de 0,3, `a_mu` igual a `log(0.2)` e inicializacion condicional mediante `CondInitPC`. El autor advierte explicitamente de que los pesos de ambas variantes son incompatibles y no deben cruzarse.

El flujo de trabajo incluye un codec GIF que convierte entre GIF y campo de osciladores (`scripts/test_codec.py` verifica la fidelidad del round-trip), un script de entrenamiento guiado (`scripts/train_guided.py`) y un script de inferencia (`scripts/inference.py`) que acepta un prompt textual como `"Test"` y un flag `--device cpu`. No se documentan en la informacion disponible el numero de tokens o frames de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se detallan innovaciones como decodificacion especulativa o atencion lineal. El unico dato de rendimiento declarado es un PSNR de aproximadamente 17 dB y una generalizacion L3 de aproximadamente el 11 %, cifras que el propio autor califica de no practicas.

## Capacidades

- Generacion de GIF animados a partir de una entrada textual o condicionante, mediante un codec GIF acoplado a un campo de osciladores.
- Control condicional mediante modulos de inicializacion (`CondInitModulator` en la version raiz y `CondInitPC` en la version producto).
- Verificacion de integridad del proyecto mediante `audit_project.py` (comprobaciones de solo lectura).
- Comprobacion de entorno y dependencias mediante `scripts/env_probe.py`.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling, function calling, agentes, razonamiento multi-paso ni multilingue.
- No se documenta modo de pensamiento (etiquetas think), audio ni otras modalidades.

## Casos de uso

- Investigacion academica sobre alternativas a Transformer: el modelo sirve como banco de pruebas para estudiar si un campo de osciladores con codec GIF puede aprender representaciones espacio-temporales sin atencion; su tamano de 23,04 M de parametros permite iterar en CPU.
- Validacion de codecs de video: `scripts/test_codec.py` permite medir la fidelidad del round-trip GIF a campo de osciladores, util para evaluar codecs de animacion en laboratorio.
- Reproducibilidad de experimentos: la separacion entre Scheme D y la version producto v4200, con hiperparametros documentados (gamma, mu), permite comparar configuraciones de inicializacion condicional en condiciones controladas.
- Docencia sobre arquitecturas generativas no Transformer: el codigo MIT y los scripts de entrenamiento e inferencia en CPU son adecuados para demostraciones en asignaturas de aprendizaje profundo.
- Auditoria de integridad de repositorios de investigacion: `audit_project.py` y `env_probe.py` sirven como plantilla para verificar entornos y ficheros en proyectos experimentales.
- Base para futuras lineas de generacion controlable de animaciones: el autor plantea el proyecto como punto de partida hacia modelos generativos controlables fuera de la familia Transformer, aunque la calidad actual (PSNR aproximado de 17 dB) no permite uso en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo declarado por el autor es un PSNR de aproximadamente 17 dB y una generalizacion L3 de aproximadamente el 11 %, que la propia model card describe como no practica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 23,04 M de parametros en la version producto, la huella en memoria es del orden de decenas de MB en precision completa, pero no se documenta el esquema de cuantizacion ni los tensores auxiliares del codec.
- GPU recomendadas: no disponible; el autor no menciona GPU concretas.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU de consumo e incluso en CPU, ya que el script de inferencia documentado se ejecuta con `--device cpu`.
- Opciones de despliegue: no se documenta integracion con vLLM, llama.cpp, Ollama ni TGI; el despliegue previsto es mediante `boot312.py scripts/inference.py` con Python 3.12.0 y rutas locales fijas (`D:/AetherGIF-V1`, `deps312`, `int8_deps`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se identifican en la informacion proporcionada modelos comparables de la misma categoria (generacion de GIF con arquitectura fisica no Transformer). Como referencia generica de la categoria de generacion de video/GIF, cabria citar familias como AnimateDiff o modelos de difusion para video, pero no se dispone de datos de parametros, contexto ni rendimiento en la informacion suministrada para establecer una comparativa rigurosa.

## Limitaciones y advertencias

- Proyecto experimental extremadamente temprano: la propia model card indica que la calidad de generacion no es practica (PSNR aproximado de 17 dB, generalizacion L3 aproximada del 11 %).
- No es un producto final: el autor lo describe como exploracion de investigacion, no como producto.
- Rutas hardcodeadas y hiperparametros experimentales: el codigo asume `C:\Python312\python.exe` y el montaje de `D:/AetherGIF-V1`, `deps312` e `int8_deps`, lo que dificulta su ejecucion fuera del entorno del autor.
- Incompatibilidad de pesos entre la version raiz (Scheme D) y la version producto v4200: no deben cruzarse ni sobrescribirse.
- Restricciones operativas documentadas: prohibido `rm`, `git clean`, `git reset --hard`, mover ficheros o sobrescribir ficheros existentes; el directorio `.workbuddy/` es memoria del proyecto y no debe borrarse.
- Licencia MIT: permite uso comercial, pero el autor la etiqueta como codigo experimental para investigacion y educacion, sin garantias de idoneidad para produccion.
- No se documentan sesgos conocidos, riesgo de alucinacion, limitaciones de contexto ni de idioma, ya que el modelo no es textual.
- No se publican pesos en formatos estandar (safetensors, GGUF) ni pipeline de Hugging Face, por lo que no es directamente desplegable desde la plataforma.
- Ausencia de benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/DreamStarPaint/AetherGIF-V1
- Documentacion citada en la model card (rutas locales del repositorio, no enlazables desde la web): `docs/仓库结构索引.md`, `docs/环境与依赖说明.md`, `docs/已知缺失清单.md`
- Scripts citados en la model card: `scripts/train_guided.py`, `scripts/inference.py`, `scripts/env_probe.py`, `scripts/test_codec.py`, `audit_project.py`, `boot312.py`
- No se han encontrado en la busqueda web papers, blogs, repositorios adicionales ni demos asociados al modelo.
