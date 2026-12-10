# Algorineko/SeGo-WAM-LeRobot-RoboTwin

## Resumen

SeGo-WAM (Semantics and Geometry World-Action Model) es un modelo de politica robotica (vision-language-action, VLA) desarrollado por el equipo RainyRobo, cuyo checkpoint base RoboTwin ha sido convertido al formato LeRobot por el usuario Algorineko. El modelo resuelve el problema de control de manipulacion robotica a partir de observaciones RGB-D y una instruccion en lenguaje natural, generando trozos de acciones (action chunks) de 32x14 articulaciones absolutas. Su tesis central, reflejada en el titulo del paper, es que para la accion no se necesita apariencia: bastan semantica (via un encoder de vision como DINOv3) y geometria (via un VAE de profundidad de PrismWAM).

El checkpoint cuenta con 14.475.852.653 parametros (unos 14,5 mil millones) y se distribuye como un repositorio de 30,6 GB en safetensors con 2.449 tensores originales preservados tras el renombrado de claves. Es relevante ahora porque demuestra que un world-action model de escala grande puede integrarse en el ecosistema LeRobot con un plugin de politica estandar, sin necesidad de descargas adicionales ni de codigo remoto no confiable, y porque separa explicitamente la semantica de la apariencia en el diseno del modelo.

La ficha describe el checkpoint convertido, no un modelo nuevo: se trata de una conversion de formato e interfaz del checkpoint original RoboTwin (variante Clean2Random), no de un reentrenamiento ni de un adaptador LoRA. El modelo solo soporta ingles como idioma de instruccion y su licencia es compuesta (no MIT ni Apache-2.0 en bloque).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World-action model (SeGo-WAM) con encoder de vision DINOv3, VAE de profundidad PrismWAM y cabeza de accion tipo MoE; politica LeRobot |
| Parametros totales | 14.475.852.653 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ventana de observacion: offset RGB-D 0,4,...,32; 32 objetivos de accion) |
| Tipos de cuantizacion | no disponible (inferencia por defecto en bfloat16) |
| Idiomas soportados | en (ingles) |
| Licencia | segowam-component-licenses (licencia compuesta: SeGo-WAM MIT, Wan/S-VAE Apache-2.0, licencia propia de DINOv3 y terminos por componente) |
| Formato de pesos | safetensors (libreria lerobot) |
| Salida | chunk 32x14 de articulaciones absolutas |
| Entradas | RGB de camara head, muneca izquierda y derecha; profundidad metrica en mm; estado articular 14-D; instruccion de tarea en ingles |
| Resolucion de imagen validada | 240x320 por camara |
| Pasos de denoising por defecto | 10 |
| Semilla por defecto | 42 |

## Arquitectura y entrenamiento

SeGo-WAM es un world-action model que combina un encoder de vision semantico (DINOv3) con un VAE de profundidad (PrismWAM) para construir una representacion que separa semantica y geometria de la apariencia visual. La cabeza de accion emplea un mecanismo de mezcla de expertos (MoE), segun se deduce de la mencion a un contador persistente de MoE restaurado correctamente en las pruebas de guardado y recarga. El modelo procesa tres vistas RGB mas mapas de profundidad alineados en milimetros y emite un chunk de 32x14 objetivos articulares absolutos en coordenadas de origen.

El entrenamiento original corresponde al checkpoint RoboTwin (variante Clean2Random) publicado por RainyBot; el entrenamiento muestrea offsets RGB-D de 0,4,...,32 junto con un estado actual y 32 objetivos de accion. No se dispone del numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. La innovacion tecnica destacable es la premisa de que la accion no requiere apariencia, sino solo semantica y geometria, lo que reduce la dependencia de texturas y detalles visuales irrelevantes para el control. La conversion a LeRobot preserva los 2.449 tensores originales en valor, forma y dtype, e incluye el backend de tokenizer y el estado del procesador de normalizacion, de modo que no hace falta descargar PrismWAM por separado ni definir variables de entorno en inferencia.

## Capacidades

- Generacion de acciones roboticas: produce chunks de 32x14 articulaciones absolutas a partir de RGB-D y una instruccion de tarea.
- Percepcion multimodal: consume tres vistas RGB (camara de cabeza y ambas munecas) mas mapas de profundidad metrica alineados en milimetros.
- Integracion con LeRobot: se carga como politica estandar `SeGoWAMPolicy` con `from_pretrained`, sin `trust_remote_code`.
- Entrenamiento y ajuste fino: soporta entrenamiento con `lerobot-train` no modificado, guardado de adaptadores y recarga en proceso nuevo (validado con un paso de LoRA sobre una demostracion real de RoboTwin).
- Inferencia en linea de acciones (inline action inference) soportada.
- Instrucciones en lenguaje natural en ingles para condicionar la tarea.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision general, audio ni modo de razonamiento explicito; el modelo esta orientado exclusivamente al control robotico.

## Casos de uso

- Manipulacion robotica en simulacion RoboTwin: el modelo se usa como politica para generar acciones articulares en tareas de limpieza y aleatorizacion (Clean2Random), aprovechando la profundidad metrica para estimar distancias de agarre.
- Investigacion en world-action models: sirve como referencia reproducible para estudiar la hipotesis de que la semantica y la geometria bastan para la accion, comparando el rendimiento con y sin informacion de apariencia.
- Ajuste fino con LoRA sobre demostraciones reales: el flujo validado permite entrenar adaptadores ligeros sobre el checkpoint base con `lerobot-train` y desplegarlos sin tocar los pesos congelados.
- Benchmarking de politicas VLA en LeRobot: al estar en formato LeRobot estandar, se puede evaluar junto a otras politicas del ecosistema con el mismo pipeline de pre y postprocesado.
- Prototipado de control con multiples camaras: la entrada de tres vistas RGB mas profundidad permite experimentar con configuraciones de sensores en bancos de pruebas de robotica.
- Docencia y divulgacion: el checkpoint y su plugin permiten montar un ejemplo completo de politica robotica multimodal sin infraestructura propietaria, aunque requiere GPU de alta gama.
- Validacion de integracion en produccion: las pruebas de error maximo absoluto 0.0 en acciones sinteticas y en guardado/recarga sirven como base para verificar pipelines de despliegue antes de pasar a hardware real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las cifras aportadas por el autor son pruebas de integracion, no puntuaciones reproducidas de simulador:

| Prueba | Resultado |
|---|---|
| Tests de plugin y regresion LeRobot | 107 superados |
| Tests de plugin en entorno independiente | 23 superados |
| Error maximo absoluto de accion original vs. plugin (RGB-D sintetico, 32x14, 10 pasos, semilla 42) | 0.0 |
| Error maximo absoluto de accion tras guardado/recarga estandar | 0.0 |
| Restauracion del contador persistente de MoE | correcta (valor 3) |
| Paso de entrenamiento LoRA sobre demostracion real RoboTwin | completado con exito |
| Memoria GPU del smoke test LoRA (un paso) | ~30,26 GiB |

No se reclaman rollouts de simulador, entrenamiento de parametros completos, entrenamiento desde cero, FSDP, RTC ni ejecucion asincrona validada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 14,5 mil millones de parametros en bfloat16, los pesos ocupan aproximadamente 29 GB, por lo que se requiere una GPU con al menos 32 GB de memoria para inferencia comoda.
- GPU recomendadas: A100 (40 o 80 GB), H100, o GPUs profesionales con 48 GB o mas; una RTX 4090 de 24 GB no cabe en bfloat16 sin cuantizacion, y no se documentan formatos cuantizados.
- Entrenamiento: el smoke test de un paso de LoRA consumio unos 30,26 GiB; el entrenamiento completo con AdamW excede el presupuesto de memoria de una unica GPU de 48 GB.
- Cabe en GPU de consumo: no en bfloat16; no se ofrecen pesos GGUF ni cuantizaciones alternativas en el repositorio.
- Opciones de despliegue: LeRobot con el plugin `lerobot_policy_segowam` (Python 3.12, PyTorch 2.10.0, commit de LeRobot `3ac057e58c993a2def47275c3aed4ae58bf676d6`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al tratarse de una politica robotica y no de un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SeGo-WAM LeRobot RoboTwin (este) | 14,5 B | offsets 0-32, chunk 32x14 | RGB-D triple + estado 14-D + instruccion | compuesta (MIT + Apache-2.0 + DINOv3 + componentes) | Hugging Face, plugin LeRobot |
| RainyBot/SeGo-WAM (original) | 14,5 B | igual | igual | compuesta | Hugging Face, codigo en GitHub |
| Otras politicas LeRobot (p. ej. ACT, Diffusion Policy) | no disponible | no disponible | vision + estado | no disponible | ecosistema LeRobot |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El checkpoint es una conversion de formato e interfaz, no un modelo reentrenado ni un adaptador LoRA; no incluye la variante RoboTwin-Full.
- Solo soporta instrucciones en ingles; no hay soporte multilingue documentado.
- No se han publicado puntuaciones de benchmarks ni rollouts de simulador; las cifras 0.0 son pruebas de integracion sobre entradas sinteticas.
- No se valido el entrenamiento de parametros completos, desde cero, con FSDP, RTC ni ejecucion asincrona; la continuacion exacta del warmup de MoE desde checkpoints solo de adaptador no esta validada.
- El entrenamiento completo con AdamW no cabe en una GPU de 48 GB.
- Licencia compuesta: no se ofrece bajo una licencia unica MIT o Apache-2.0; se aplican los terminos de SeGo-WAM (MIT), Wan/S-VAE (Apache-2.0), DINOv3 y componentes especificos. El snapshot de PrismWAM en el Hub no declara licencia de pesos independiente, y su licencia de software MIT no sustituye a aquella.
- La redistribucion de componentes incluidos, como el VAE de profundidad PrismWAM, fue confirmada por el equipo publicador, pero conviene revisar `LICENSE`, `NOTICE` y los archivos de `licenses/` antes de uso comercial.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; al ser un modelo de accion, el riesgo se traduce en acciones fisicas incorrectas, no en texto inventado.
- Requiere instalar el plugin de politica en Python; los pesos no incluyen codigo ejecutable del modelo.
- Resolucion de imagen validada limitada a 240x320 por camara; desviarse de ella puede degradar el rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Algorineko/SeGo-WAM-LeRobot-RoboTwin
- Paper: https://arxiv.org/abs/2611.35609
- Codigo original: https://github.com/RainyRobo/SeGo-WAM
- Pesos originales: https://huggingface.co/RainyBot/SeGo-WAM/tree/8abd22e211524d5fb6de2c891039031d9926cb1b/RoboTwin
- Plugin LeRobot: https://github.com/Algorineko/lerobot_policy_segowam/tree/74c6375a5ab85b93744290a7c4b860fd7fa6ff50
- VAE de profundidad PrismWAM: https://huggingface.co/THUSI-Lab/PrismWAM
