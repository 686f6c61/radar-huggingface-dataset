# mesa-wm/mesa-world-model-sharp-v01

## Resumen

MESA World Model Sharp v01 es un modelo de mundo (world model) condicionado por acciones, desarrollado por mesa-wm, que aprende a predecir la vista en primera persona de un residente que camina por una ciudad generada proceduralmente. El modelo no genera pixeles directamente: opera en el espacio de características de un codificador DINOv2 ViT-S/14 congelado, siguiendo la receta DINO-WM, y predice el siguiente conjunto de tokens visuales a partir de los últimos fotogramas y una acción discreta (avanzar, girar a la izquierda, girar a la derecha, retroceder). Un decodificador separado convierte esas características en imágenes de 128×128 para inspeccionar visualmente la "imaginación" del modelo.

El modelo es deliberadamente pequeno: unos 11 millones de parametros entrenables en el Transformer de dinamica directa, sobre los 21 millones del codificador DINOv2 congelado. Esto permite entrenarlo desde cero en una única notebook de Colab en 40-60 minutos sobre una A100 y ejecutarlo en un Space de CPU gratuito. Se entrena con 64 ciudades generadas proceduralmente y se evalua en 16 ciudades no vistas, lo que demuestra que aprende como se mueve la vista al caminar o girar, no un mapa memorizado.

Su relevancia actual reside en que sirve como simulador aprendido: encadenando predicciones se puede recorrer la ciudad enteramente dentro del modelo, y con una cabeza de dinamica inversa se recupera la accion entre dos fotogramas. Ademas, permite planificar en la imaginacion (CEM + MPC) a partir de una imagen objetivo y ejecutar luego la secuencia en el entorno real. Es una pieza de investigacion reproducible para estudiar model-based planning y world models ligeros, no un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder pre-norm para dinamica directa; codificador DINOv2 ViT-S/14 congelado; cabeza de dinamica inversa; decodificador de imagenes |
| Parametros totales | 11,0 M entrenables (world model) + 21 M del codificador DINOv2 congelado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 3 fotogramas (768 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | en, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, PyTorch |

## Arquitectura y entrenamiento

El pipeline se compone de cuatro piezas. Primero, un codificador DINOv2 ViT-S/14 congelado que convierte una imagen de 224×224 en una rejilla de 16×16 tokens de 384 dimensiones cada uno. Segundo, un Transformer encoder pre-norm de anchura 384, 6 capas y 8 cabezas de atencion que actua como modelo de dinamica directa: recibe un contexto de 3 fotogramas (768 tokens), suma un embedding de accion a cada token y emplea una mascara causal a nivel de fotograma, de modo que el fotograma i solo atiende a los fotogramas 0..i. Predice un residuo sobre las caracteristicas del siguiente fotograma. Tercero, una cabeza de dinamica inversa que, dados dos fotogramas consecutivos, recupera la accion tomada. Cuarto, un decodificador que transforma las caracteristicas predichas en imagenes de 128×128, usado solo para visualizacion y nunca para planificacion.

El entrenamiento se realiza desde cero sobre datos generados por el mismo generador de mapas y el renderizador mesa-clouds-renderer que alimentan la retransmision en directo de MESA. Se usan 64 ciudades procedurales para entrenamiento y 16 no vistas para evaluacion. No se especifica en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion detallada del dataset ni si se empleo RLHF o DPO (no aplica en este tipo de modelo). La innovacion principal es el uso de un espacio latente preentrenado (DINOv2) como sustrato de prediccion, lo que reduce drasticamente el coste frente a predecir pixeles, y la combinacion de dinamica directa e inversa en un mismo marco con planificacion CEM + MPC sobre las predicciones.

## Capacidades

- Prediccion de video en primera persona condicionada por accion: dado el estado visual actual y una accion discreta, genera el siguiente estado visual en el espacio latente de DINOv2.
- Simulacion aprendida: encadenando predicciones permite recorrer la ciudad dentro del modelo sin renderizador.
- Generalizacion a entornos no vistos: funciona en 16 ciudades nuevas no presentes en entrenamiento.
- Dinamica inversa: recupera la accion realizada entre dos fotogramas (video a accion).
- Planificacion en la imaginacion: busqueda de secuencias de acciones con CEM + MPC a partir de una imagen objetivo, ejecutables despues en el entorno real.
- Decodificacion visual: convierte caracteristicas latentes en imagenes de 128×128 para inspeccion.
- Soporte multiagente a nivel de simulacion (etiqueta multi-agent en el repositorio), aunque la model card no detalla el mecanismo.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los LLM; no es un modelo de lenguaje.

## Casos de uso

- Investigacion en world models: base reproducible para estudiar prediccion en espacio latente y planificacion basada en modelo, con un coste de entrenamiento de 40-60 minutos en A100.
- Planificacion basada en modelo: dado un objetivo visual, el agente busca secuencias de acciones con CEM + MPC dentro del modelo y las ejecuta en el entorno, util para estudiar control sin recompensa explicita.
- Navegacion en entornos simulados: entrenar o evaluar politicas de navegacion en primera persona usando el modelo como simulador barato antes de pasar al renderizador real.
- Aprendizaje por imitacion: la cabeza de dinamica inversa permite etiquetar acciones a partir de video, generando datos de entrenamiento para politicas.
- Prototipado rapido de agentes: el modelo cabe en un Space de CPU gratuito, lo que permite iterar sobre algoritmos de planificacion sin infraestructura GPU.
- Educacion y divulgacion: el Space muestra lado a lado el renderizador real y la imaginacion del modelo, ideal para explicar world models y el problema de la acumulacion de errores.
- Generacion de datos sinteticos de navegacion: encadenar predicciones para producir trayectorias visuales en ciudades nuevas sin coste de renderizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas numericas de metricas como error de prediccion, exito de planificacion o comparaciones cuantitativas con otros world models.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el world model tiene 11 M de parametros y el codificador DINOv2 congelado 21 M, por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: A100 para entrenamiento desde cero (40-60 minutos); cualquier GPU consumer (RTX 3060 o superior) para inferencia; CPU suficiente para el Space de demostracion.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas, y tambien en CPU.
- Opciones de despliegue: el Space oficial en Hugging Face Spaces, PyTorch nativo y torch.hub para cargar DINOv2. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MESA World Model Sharp v01 | 11 M (world model) + 21 M (encoder congelado) | 3 fotogramas | World model en espacio DINOv2, accion discreta, planificacion CEM+MPC | Apache 2.0 | Hugging Face, Space, GitHub |
| DINO-WM (receta de referencia) | No disponible | No disponible | World model en espacio DINOv2 | No disponible | Paper arXiv:2411.04983 |
| DINOv2 ViT-S/14 | 21 M | No aplica | Codificador visual autosupervisado | No disponible | torch.hub |

No se dispone de datos cuantitativos de rendimiento para establecer una comparacion numerica con alternativas; la comparativa anterior es estructural.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni responde a instrucciones; su unico dominio es la prediccion visual en primera persona.
- El espacio de acciones es discreto y muy reducido (avanzar, izquierda, derecha, retroceder); no cubre acciones continuas ni interacciones complejas.
- El contexto es de solo 3 fotogramas, lo que limita la coherencia a largo plazo.
- Acumulacion de errores: al encadenar predicciones sin re-imaginar desde lo realmente visible, los errores crecen con el tiempo, como se documenta en el Space.
- El decodificador solo se usa para visualizacion y produce imagenes de 128×128; no debe usarse para planificacion.
- Entrenado en un dominio muy especifico (ciudades procedurales de MESA); no se garantiza transferencia a otros entornos visuales.
- Idiomas declarados en/ja, pero el modelo no procesa lenguaje; la etiqueta refleja el idioma de la documentacion y la comunidad.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan garantias de robustez para produccion.
- Riesgo de alucinacion visual: el modelo puede predecir vistas plausibles pero incorrectas, especialmente en zonas no representadas en entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mesa-wm/mesa-world-model-sharp-v01
- Perfil del autor en Hugging Face: https://huggingface.co/oggata
- Demo (Space): https://huggingface.co/spaces/oggata/mesa-world-model-sim
- Repositorio GitHub (renderizador): https://github.com/oggata/mesa-clouds-renderer
- Blog: https://zenn.dev/oggata/books/fccaa80b4c38bb
- Video demo: https://www.youtube.com/watch?v=jidF7Oky-XU
- Retransmision en directo 24/7: https://www.youtube.com/live/MXz9-ZCeH6w
- Paper DINO-WM: https://arxiv.org/abs/2411.04983
- Paper DINOv2: https://arxiv.org/abs/2304.07193
