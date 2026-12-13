# easyminnn/univtac-grasp-classify-preserve-s4-bs256-5k

## Resumen
El repositorio `easyminnn/univtac-grasp-classify-preserve-s4-bs256-5k` contiene los pesos finales de una politica entrenada dentro del framework Cosmos, aparentemente orientada a tareas de manipulacion robotica con percepcion tactil (el prefijo "univtac" sugiere "universal tactile" y "grasp-classify-preserve" apunta a clasificacion de agarres). El autor publica unicamente los pesos EMA finales (iteracion 5.000) en formato bf16 y torch DCP, sin estado del optimizador ni codigo de inferencia empaquetado en el repositorio.

No se trata de un modelo de lenguaje: la model card no declara pipeline, licencia ni idiomas, y el contenido apunta a un world model o politica de accion para robotica (la ruta interna menciona `cosmos3-tactile-wam`, es decir, un "world action model" tactil). El repositorio pesa 32 GB, lo que es coherente con pesos de un modelo de gran tamano en bf16.

La relevancia es acotada: es un artefacto de investigacion reproducible (incluye `config.yaml` y `launch_info.yaml`, y referencia un commit concreto del codigo en GitHub), pero no es un modelo listo para uso general ni documentado para el publico. Cualquier evaluacion practica exige clonar el framework en el commit indicado y reconstruir el pipeline de entrenamiento e inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la ruta interna sugiere un world action model tactil, `cosmos3-tactile-wam`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | torch DCP (checkpoint distribuido de PyTorch), bf16; solo pesos EMA de politica |

## Arquitectura y entrenamiento
La informacion disponible no describe la arquitectura interna. Lo unico verificable es que los pesos corresponden a una politica entrenada con el framework Cosmos (repositorio `github.com/jiminlx/cosmos-framework`, rama `alin-dev`, commit `b903e790b5e76ecc11e06003b60994137860e930`). La ruta del run (`cosmos3-tactile-wam/univtac/univtac_grasp_classify_preserve_s4_bs256_5k`) indica un modelo de la familia Cosmos 3 orientado a world action modeling con senal tactil.

El entrenamiento se ejecuto hasta la iteracion 5.000 con un batch size aparente de 256 (sufijo `bs256` en el nombre), y el artefacto publicado son exclusivamente los pesos EMA finales escritos por el componente `FinalEMAWeights`. No se publica estado del optimizador, ni curvas de entrenamiento, ni composicion del dataset, ni si hubo RLHF/DPO (categorias que, por otra parte, no aplican de forma estandar a politicas roboticas). La configuracion exacta esta en `config.yaml` y el comando de lanzamiento en `launch_info.yaml`, ambos dentro del repositorio.

## Capacidades
- Politica de manipulacion robotica: el nombre del run sugiere clasificacion de agarres ("grasp-classify") con posible criterio de preservacion ("preserve"), aunque la model card no detalla la tarea exacta ni las observaciones de entrada.
- Percepcion tactil: la ruta interna (`tactile-wam`) apunta a que el modelo consume senales tactiles ademas de, presumiblemente, vision y propiocepcion.
- Generacion de acciones: al ser una politica, su salida esperada son acciones motoras, no texto.
- Generacion de texto: no disponible; no hay evidencia de que sea un modelo de lenguaje.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no aplica segun la informacion disponible.
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso
- Investigacion en manipulacion tactil: cargar los pesos en el framework Cosmos en el commit indicado para reproducir o extender experimentos de agarre con realimentacion tactil. Es adecuado porque el repositorio incluye la configuracion y el comando de lanzamiento originales.
- Clasificacion de agarres en entornos simulados: usar la politica como componente de un pipeline de evaluacion en simulador para medir tasas de exito de agarre antes de transferir a un robot real.
- Benchmarking de world action models: comparar esta politica (5.000 iteraciones, batch 256) con otros checkpoints de la misma familia para estudiar el efecto del presupuesto de entrenamiento.
- Base para fine-tuning: partir de los pesos EMA como inicializacion en tareas de agarre relacionadas, dado que los pesos EMA suelen ofrecer un punto de partida mas estable que los pesos crudos.
- Analisis de robustez tactil: evaluar como responde la politica ante perturbaciones en las senales de contacto en un banco de pruebas controlado.
- Docencia y divulgacion tecnica: ilustrar el flujo completo de un entrenamiento de politica robotica con Cosmos (config, lanzamiento y checkpoint final) en cursos o talleres.
- Despliegue en robot real: solo viable tras reconstruir el pipeline de inferencia del framework y validar en hardware; no es un caso de uso directo con el repositorio tal cual.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible con precision; el repositorio ocupa 32 GB en bf16, por lo que la carga completa de pesos requiere al menos ese orden de memoria, mas el overhead de activaciones y del entorno de simulacion o robot.
- GPU recomendadas: no disponibles en la documentacion; por el volumen de pesos, se situa en el rango de GPU de datacenter (A100 80 GB, H100) para carga holgada, y posiblemente en GPUs de 48 GB con tecnicas de descarga parcial.
- GPU de consumo: no confirmado; una RTX 4090 (24 GB) no podria alojar los pesos completos en bf16 sin cuantizacion o sharding, y no se documentan formatos cuantizados.
- Opciones de despliegue: el framework Cosmos (commit indicado); no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, que ademas estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No disponible. La informacion proporcionada no incluye modelos comparables de la misma familia ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias
- Documentacion minima: la model card solo describe el artefacto de pesos; no hay guia de uso, entradas/salidas esperadas ni ejemplo de inferencia.
- Licencia no declarada: no se puede asumir uso comercial; hay que contactar con el autor o revisar el repositorio de codigo antes de cualquier despliegue productivo.
- Dependencia estricta del codigo: los pesos son torch DCP y requieren el framework Cosmos en el commit `b903e790b5e76ecc11e06003b60994137860e930` (rama `alin-dev`), lo que limita la portabilidad y la reproducibilidad a largo plazo.
- Solo pesos EMA de politica: no hay estado del optimizador, por lo que reanudar el entrenamiento exacto no es posible con este artefacto.
- Sesgos conocidos: no documentados; en politicas roboticas, los sesgos suelen manifestarse como sobreajuste a las condiciones fisicas y objetos del dataset de entrenamiento.
- Riesgo de alucinacion: no aplica en el sentido de modelos de lenguaje, pero si existe riesgo de acciones incorrectas o inseguras fuera de la distribucion de entrenamiento.
- Limitaciones de contexto e idioma: no aplican segun la informacion disponible.
- Uso en produccion: sin validacion externa, sin benchmarks y sin licencia clara, no es recomendable para sistemas criticos.

## Enlaces
- Hugging Face: https://huggingface.co/easyminnn/univtac-grasp-classify-preserve-s4-bs256-5k
- Codigo del framework: https://github.com/jiminlx/cosmos-framework (commit `b903e790b5e76ecc11e06003b60994137860e930`, rama `alin-dev`)
