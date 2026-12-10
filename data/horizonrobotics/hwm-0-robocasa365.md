# HorizonRobotics/HWM-0-Robocasa365

## Resumen

HWM-0-Robocasa365 es un conjunto de pesos publicado por HorizonRobotics para la evaluacion del modelo HWM-0 en el benchmark de manipulacion robotica RoboCasa365. No se trata de un modelo de lenguaje al uso, sino de un bundle de inferencia orientado a robotica que combina un checkpoint principal (`final_ema.pt`, presumiblemente una politica visuomotora entrenada con media exponencial de pesos), un VLM congelado (`frozen_vlm/`) y un autoencoder variacional (`vae/`), empaquetados con sumas de verificacion SHA256.

El repositorio tiene un tamano de 27,4 GB y se distribuye bajo la libreria `hwm` con pipeline `robotics`, lo que indica que su consumo esta pensado a traves del launcher de evaluacion del proyecto HWM en GitHub, no mediante APIs genericas de Hugging Face. La model card es minima y remite exclusivamente al repositorio de codigo para instrucciones de instalacion manual y verificacion de integridad.

Su relevancia es acotada pero concreta: sirve como artefacto reproducible para replicar resultados del modelo HWM-0 sobre RoboCasa365, un benchmark de tareas de manipulacion en entornos de cocina simulados. La ausencia de informacion publica sobre arquitectura, datos de entrenamiento, licencia o benchmarks en la propia ficha limita seriamente cualquier evaluacion independiente sin consultar el repositorio de codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (bundle compuesto por politica `final_ema.pt`, VLM congelado y VAE) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en formato PyTorch `.pt` y safetensors en el repo) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`final_ema.pt`), directorios `frozen_vlm/` y `vae/`, sumas SHA256 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo. Por la estructura del bundle se puede inferir una composicion tipica en politicas visuomotoras modernas: un backbone VLM congelado que procesa observaciones visuales e instrucciones, un VAE que probablemente codifica acciones o representaciones latentes, y una cabeza o politica principal entrenada sobre el benchmark RoboCasa365, guardada como `final_ema.pt` (media exponencial de pesos, practica habitual para estabilizar el entrenamiento en robotica por imitacion o RL).

No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o aprendizaje por imitacion. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal. Cualquier afirmacion adicional sobre el proceso de entrenamiento requeriria consultar el repositorio `HorizonRobotics/HWM` en la rama `hwm-robocasa365`.

## Capacidades

- Ejecucion de tareas de manipulacion robotica en el entorno simulado RoboCasa365.
- Procesamiento visuomotor: integracion de observaciones visuales con el VLM congelado incluido en el bundle.
- Generacion de acciones o representaciones latentes a traves del VAE y la politica principal.
- Reproduccion de la evaluacion oficial del modelo HWM-0 sobre RoboCasa365 mediante el launcher del repositorio.
- Verificacion de integridad de pesos mediante `sha256sum -c SHA256SUMS`.
- No se documentan capacidades de generacion de texto, codigo, matematicas, tool calling, agentes genericos ni multilingueismo.

## Casos de uso

- Replicacion de resultados de investigacion: cargar el bundle en el checkout de evaluacion de HWM para reproducir las metricas publicadas de HWM-0 sobre RoboCasa365 y comparar con variantes del modelo.
- Desarrollo de politicas de manipulacion en simulacion: usar el checkpoint como punto de partida o baseline para experimentar con tecnicas de imitation learning en tareas de cocina simuladas.
- Benchmarking de infraestructura robotica: medir latencia y throughput de inferencia visuomotora en GPUs concretas antes de trasladar pipelines a hardware real.
- Validacion de pipelines de despliegue: comprobar la integracion del VLM congelado y el VAE en stacks de inferencia propios, verificando coherencia de pesos con las sumas SHA256.
- Fine-tuning sobre tareas derivadas: emplear `final_ema.pt` como inicializacion para nuevos conjuntos de tareas dentro del ecosistema RoboCasa.
- Auditoria de reproducibilidad: verificar la cadena de custodia de los pesos (hash, estructura de directorios) en entornos de investigacion con requisitos estrictos de trazabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de exito en tareas, tasas de finalizacion ni comparaciones con otras politicas sobre RoboCasa365.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repo ocupa 27,4 GB, por lo que se requiere al menos una GPU con 24-32 GB de VRAM para cargar el bundle completo en precision original.
- GPU recomendadas: no especificadas por el autor. Por tamano del bundle, encajan A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) si se aplica carga parcial o cuantizacion.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) solo con optimizaciones o carga selectiva; no confirmado.
- Opciones de despliegue: el launcher oficial del repositorio `HorizonRobotics/HWM` (rama `hwm-robocasa365`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (politicas visuomotoras para RoboCasa365) ni datos de rendimiento que permitan una comparacion fundamentada.

## Limitaciones y advertencias

- La model card no documenta licencia, lo que impide determinar si el uso comercial esta permitido; debe consultarse el repositorio de codigo o contactar con HorizonRobotics.
- No se especifican sesgos conocidos ni riesgos de alucinacion en el sentido de modelos de lenguaje; al ser una politica robotica, el riesgo principal es el fallo en tareas de manipulacion y la transferencia limitada del simulador al mundo real.
- El modelo esta disenado y validado exclusivamente para el benchmark RoboCasa365; su uso fuera de ese entorno no esta respaldado por documentacion.
- No se detallan limitaciones de contexto ni de idioma porque no aplican al formato del artefacto.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que sugiere ausencia de validacion comunitaria independiente.
- La instalacion manual exige respetar la estructura de directorios (`assets/weights/`) y verificar los hashes; omitir este paso puede provocar fallos silenciosos en la evaluacion.
- No hay garantias documentadas de soporte, mantenimiento ni actualizaciones del bundle.

## Enlaces

- Hugging Face: https://huggingface.co/HorizonRobotics/HWM-0-Robocasa365
- Repositorio de codigo (rama de evaluacion): https://github.com/HorizonRobotics/HWM/tree/hwm-robocasa365
- Repositorio principal HWM: https://github.com/HorizonRobotics/HWM
- Benchmark RoboCasa365: no disponible en la informacion proporcionada.
