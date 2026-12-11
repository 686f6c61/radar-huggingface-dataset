# DAGroup-PKU/HumanWAM-Vanilla-Base

## Resumen

HumanWAM-Vanilla-Base es un punto de control de preentrenamiento para un modelo de mundo y accion (world-action model) orientado a robotica, desarrollado por el grupo DAGroup de la Universidad de Pekin (PKU). El modelo se entrena primero sobre 50.000 horas de video egocentrico humano del dataset Open-HumanScale-50K y despues se somete a una fase de adaptacion multivista denominada EgoPro. El resultado es una inicializacion que pretende transferir la experiencia motora y perceptiva humana al post-entrenamiento de politicas roboticas.

La relevancia de este lanzamiento reside en su planteamiento de "weights-first": se publican unicamente los pesos de las dos etapas (preentrenamiento humano y mid-training multivista), sin las estadisticas de normalizacion, configuraciones ni recursos de ejecucion necesarios para una inferencia completa. Por tanto, no es un modelo listo para usar, sino un material de partida para investigadores que quieran reproducir o extender el pipeline de HumanWAM.

El repositorio ocupa 24,1 GB y contiene dos ficheros PyTorch de aproximadamente 12 GB cada uno (unos 12.041.838.137 bytes), lo que sugiere un modelo de escala media-alta, aunque la model card no detalla el numero de parametros ni la arquitectura interna mas alla de la etiqueta generica de world-action-model.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World-action model para robotica (detalle interno no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos en precision original `.pt`) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | PyTorch `.pt` (checkpoints de entrenamiento, no safetensors ni GGUF) |

## Arquitectura y entrenamiento

La informacion disponible describe un pipeline de dos etapas. La primera es un preentrenamiento egocentrico humano sobre 50.000 horas de video del dataset Open-HumanScale-50K, cuyo checkpoint seleccionado es `pretrained/step_040000.pt` (paso 40.000 de esa etapa). La segunda es un mid-training de adaptacion multivista llamado EgoPro, en el ajuste W0, que parte del checkpoint anterior y cuyo resultado es `midtrained/step_010000.pt` (paso 10.000 local de esa etapa). Este ultimo inicializa la politica post-entrenada HumanWAM-Vanilla-RoboTwin.

No se especifica en la model card el tipo de arquitectura (transformer, MoE, hibrida u otra), el numero de tokens de entrenamiento, la composicion exacta del dataset mas alla del nombre, ni si se emplearon tecnicas de RLHF, DPO o aprendizaje por imitacion en estas etapas. Tampoco se detallan innovaciones tecnicas como atencion lineal o decodificacion especulativa. Los numeros de paso son locales a cada etapa y no comparables entre si.

## Capacidades

- Modelo de mundo y accion para robotica: aprende representaciones de dinamica visual y accion a partir de video egocentrico humano.
- Preentrenamiento a gran escala sobre 50.000 horas de experiencia humana, pensado como inicializacion para post-entrenamiento robotico.
- Adaptacion multivista (EgoPro) que prepara el modelo para entradas de multiples camaras, tipicas en plataformas roboticas.
- Base para politicas downstream: el checkpoint mid-trained inicializa HumanWAM-Vanilla-RoboTwin y, por extension, otros entornos como RoboDojo.
- Idioma de trabajo: ingles (segun la etiqueta de la model card).
- No se documentan capacidades de generacion de texto, codigo, matematicas, tool calling, agentes ni modo thinking; no es un modelo de lenguaje conversacional.

## Casos de uso

- Investigacion en aprendizaje por imitacion robotico: usar `midtrained/step_010000.pt` como inicializacion para post-entrenar una politica en un entorno concreto (por ejemplo, RoboTwin), aprovechando la transferencia desde video humano.
- Reproduccion de experimentos de world-action models: el par de checkpoints permite replicar las dos etapas del pipeline y comparar el efecto del preentrenamiento humano frente al mid-training multivista.
- Estudio de transferencia humano-robot: analizar hasta que punto 50.000 horas de video egocentrico mejoran la sample efficiency en tareas de manipulacion, midiendo pasos de entrenamiento necesarios en cada caso.
- Desarrollo de entornos de evaluacion: integrar el checkpoint mid-trained en RoboDojo o RoboTwin para generar lineas base (baselines) frente a politicas entrenadas desde cero.
- Investigacion en representaciones multivista: la fase EgoPro permite estudiar como se adaptan las representaciones egocentricas a configuraciones de varias camaras.
- Fine-tuning con datos propios de robot: partir de los pesos publicados y anadir estadisticas de normalizacion y transformaciones de accion propias para un nuevo hardware, siempre que se disponga del codigo HumanWAM-Vanilla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Cada checkpoint pesa unos 12 GB en precision original, por lo que la carga en memoria requerira al menos esa cantidad mas el overhead del runtime; no se especifica la precision (fp32, bf16, fp16).
- GPU recomendadas: no disponibles en la model card. Por tamano de checkpoint, una GPU con 24 GB o mas (RTX 4090, A100 40/80 GB, H100) es un punto de partida razonable, pero no confirmado por el autor.
- Cabe en GPU de consumo: probablemente si en RTX 4090 (24 GB) para carga en solitario, aunque sin garantia documentada; no se indica cuantizacion disponible.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; el uso previsto es mediante el codigo HumanWAM-Vanilla del repositorio GitHub.
- Latencia y throughput: no disponibles.
- Nota critica: los ficheros descargados por si solos no constituyen un paquete ejecutable; faltan estadisticas de normalizacion, configuraciones y recursos de runtime.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros world-action models comparables ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Lanzamiento incompleto: es una release "weights-first"; faltan estadisticas de normalizacion, configuraciones y recursos de runtime, por lo que los pesos no son ejecutables de forma autonoma.
- Licencia no especificada: no se puede confirmar el uso comercial ni las restricciones de redistribucion.
- Solo ingles como idioma declarado; no hay evidencia de soporte multilingue.
- No es un modelo de lenguaje: no debe esperarse generacion de texto, codigo ni razonamiento simbolico.
- Riesgo de sobreajuste al dominio del dataset Open-HumanScale-50K y a la configuracion multivista EgoPro; el rendimiento en hardware o entornos distintos no esta documentado.
- Ausencia total de benchmarks publicos en la model card: cualquier afirmacion de rendimiento seria especulativa.
- Los numeros de paso son locales a cada etapa; no deben interpretarse como progreso absoluto del entrenamiento.
- Para inferencia robotica real se requiere la politica post-entrenada correspondiente (por ejemplo, HumanWAM-Vanilla-RoboTwin) junto con sus transformaciones de accion y estadisticas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DAGroup-PKU/HumanWAM-Vanilla-Base
- Dataset Open-HumanScale-50K: https://huggingface.co/datasets/DAGroup-PKU/Open-HumanScale-50K
- Paper (arXiv 2611.06817): https://arxiv.org/abs/2611.06817
- Codigo y documentacion (GitHub): https://github.com/DAGroup-PKU/HumanNet/tree/Open-HumanWAM/humanwam_vanilla
- Repositorio alternativo citado en badges: https://github.com/ucasmjc/OpenHumanScale
- Pagina del proyecto: https://dagroup-pku.github.io/open-humanscale/
- Coleccion Open-HumanScale: https://huggingface.co/collections/DAGroup-PKU/open-humanscale
- Politica post-entrenada RoboTwin: https://huggingface.co/DAGroup-PKU/HumanWAM-Vanilla-RoboTwin
- Politica post-entrenada RoboDojo: https://huggingface.co/DAGroup-PKU/HumanWAM-Vanilla-RoboDojo
- Variante con objetivos: https://huggingface.co/DAGroup-PKU/HumanWAM-Goal-RoboTwin
