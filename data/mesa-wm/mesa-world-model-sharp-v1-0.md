# mesa-wm/mesa-world-model-sharp-v1.0

## Resumen

MESA World Model Sharp v1.0 es un modelo de mundo (world model) condicionado por acciones, desarrollado por mesa-wm, que aprende a predecir lo que ve un residente de la simulacion urbana MESA al desplazarse por ella. Dado un historial de fotogramas en primera persona y una accion discreta (avanzar, girar a la izquierda, girar a la derecha, retroceder), el modelo predice el siguiente estado visual en el espacio de caracteristicas de un codificador DINOv2 congelado, siguiendo la receta DINO-WM. No es un modelo de lenguaje: es un simulador aprendido de dinamica visual orientado a planificacion basada en modelo.

El modelo es deliberadamente pequeno: unos 11 millones de parametros entrenables en el Transformer de dinamica directa, sobre un codificador DINOv2 ViT-S/14 congelado de 21 millones. Trabaja con un contexto de 3 fotogramas (768 tokens de 384 dimensiones) y predice el siguiente conjunto de tokens de parche como residuo sobre la entrada. Incluye ademas una cabeza de dinamica inversa que recupera la accion entre dos fotogramas y un decodificador que convierte caracteristicas predichas en imagenes de 128x128, solo para visualizar la "imaginacion" del modelo.

Su relevancia actual reside en que demuestra que un world model compacto, entrenable desde cero en una sola sesion de Colab (40-60 minutos en A100) y ejecutable en una CPU Space gratuita, generaliza a ciudades procedurales no vistas durante el entrenamiento y permite planificar con CEM + MPC en el espacio imaginado a partir de una imagen objetivo. El repositorio ocupa 0,3 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder pre-norm para dinamica directa sobre caracteristicas DINOv2 ViT-S/14 congelado |
| Parametros totales | 11,0M entrenables en el world model; 21M adicionales en el encoder congelado (no almacenado en el repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 3 fotogramas (768 tokens de 384 dimensiones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, ja (segun metadatos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

El pipeline se compone de cuatro piezas. Primero, un codificador DINOv2 ViT-S/14 congelado (`dinov2_vits14`, cargado via `torch.hub`) que transforma una imagen de 224x224 en 16x16 tokens de parche de 384 dimensiones. Segundo, el world model de dinamica directa: un Transformer encoder pre-norm de anchura 384, 6 capas y 8 cabezas, con 11,0M de parametros, que recibe un contexto de 3 fotogramas y una accion cuyo embedding se suma a cada token. Una mascara causal a nivel de fotograma permite que el fotograma i atienda solo a los fotogramas 0..i, y la salida se formula como residuo sobre la representacion de entrada. Tercero, una cabeza de dinamica inversa que, dados dos estados consecutivos, infiere la accion tomada (video a accion). Cuarto, un decodificador que reconstruye imagenes de 128x128 a partir de las caracteristicas, usado unicamente para inspeccion visual y nunca para planificacion.

El entrenamiento se realizo sobre 64 ciudades generadas proceduralmente con el mismo generador de mapas y el renderizador `mesa-clouds-renderer` que alimentan el directo de MESA en YouTube, y se evaluo en 16 ciudades nunca vistas, lo que mide la capacidad de generalizar el patron de movimiento de la vista y no un mapa memorizado. La model card no detalla el numero exacto de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO; al tratarse de un modelo de dinamica visual, no procede alineamiento por preferencias. La innovacion tecnica principal es la prediccion en el espacio latente de DINOv2 en lugar de en pixeles, lo que abarata el coste computacional y estabiliza el entrenamiento, junto con la planificacion en la imaginacion mediante busqueda de secuencias de acciones con CEM + MPC a partir de una imagen objetivo.

## Capacidades

- Prediccion de dinamica visual condicionada por accion: dado un historial de fotogramas en primera persona y una accion, genera el siguiente estado visual en el espacio de caracteristicas de DINOv2.
- Simulacion aprendida: encadenando predicciones permite recorrer la ciudad enteramente dentro del modelo, sin renderizador.
- Dinamica inversa: recupera la accion tomada entre dos fotogramas consecutivos (video a accion).
- Planificacion basada en modelo: busqueda de secuencias de acciones (CEM + MPC) en el espacio imaginado a partir de una imagen objetivo, ejecutables despues en el entorno real.
- Generalizacion a entornos no vistos: entrenado en 64 ciudades y evaluado en 16 ciudades nuevas.
- Reconstruccion visual: decodificador que convierte caracteristicas predichas en imagenes de 128x128 para inspeccion.
- Soporte multilingue en metadatos: en y ja (no aplica generacion de texto).
- No soporta tool calling, function calling ni razonamiento multi-paso en lenguaje natural.

## Casos de uso

- Investigacion en world models: reproduccion del pipeline DINO-WM completo para estudiar dinamica latente, con un coste de entrenamiento de 40-60 minutos en A100 y posibilidad de reentrenar desde cero en un notebook de Colab.
- Planificacion en entornos simulados: dado un objetivo visual, el agente busca secuencias de acciones con CEM + MPC dentro del modelo y las ejecuta despues en el renderizador real, util para estudiar control predictivo sin coste de simulacion fisica.
- Aprendizaje por refuerzo basado en modelo: el world model puede actuar como entorno sustituto para entrenar politicas de navegacion con muchas menos interacciones reales, aprovechando su bajo coste de inferencia en CPU.
- Demostracion educativa de imaginacion latente: el Space de Hugging Face compara lado a lado el renderizado real y la prediccion del modelo, permitiendo visualizar la acumulacion de error al encadenar predicciones sin reanclar a la observacion real.
- Aprendizaje de dinamica inversa: la cabeza inverse-dynamics permite etiquetar acciones a partir de pares de fotogramas, util para preentrenar politicas por imitacion sin registro explicito de acciones.
- Prototipado de agentes multi-entidad: la arquitectura MESA esta pensada para multiples residentes, por lo que sirve de base para estudiar coordinacion y simulacion de varios agentes en un mundo aprendido.
- Evaluacion de generalizacion visual: el conjunto de 16 ciudades no vistas permite medir de forma controlada como generaliza un world model a distribuciones de mapa distintas de las de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el world model (11M parametros) y el decodificador caben holgadamente en menos de 1 GB en FP32; el encoder DINOv2 ViT-S/14 congelado (21M) anade unos 84 MB en FP32. El total del pipeline se mantiene por debajo de 1-2 GB, incluyendo activaciones.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el entrenamiento desde cero se ha validado en una A100 en 40-60 minutos.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3050, RTX 4090, etc.).
- Opciones de despliegue: PyTorch nativo con `torch.hub` para cargar DINOv2; Gradio Space en CPU (el demo oficial funciona en CPU gratuita). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponible de forma numerica; la model card indica que el pipeline completo se ejecuta en una CPU Space gratuita, lo que implica latencias compatibles con uso interactivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MESA World Model Sharp v1.0 | 11M entrenables + 21M encoder congelado | 3 fotogramas | Dinamica visual en espacio DINOv2, acciones discretas | Apache 2.0 | Hugging Face, Space, GitHub |
| DINO-WM (referencia) | no disponible en la informacion | no disponible | World model sobre caracteristicas DINOv2, receta original | no disponible | Paper arXiv:2411.04983 |
| DINOv2 ViT-S/14 (encoder base) | 21M | no aplica | Vision transformer auto-supervisado | no disponible en la informacion | `facebookresearch/dinov2` |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: solo modela la vista en primera persona de un residente de MESA con cuatro acciones discretas; no es un modelo general de video ni de lenguaje.
- Error acumulativo: al encadenar predicciones sin reanclar a la observacion real, los errores se acumulan, como se muestra en el Space al desactivar la re-imaginacion.
- Contexto corto: 3 fotogramas (768 tokens) limitan la memoria temporal y la coherencia a largo plazo.
- Resolucion baja en la reconstruccion: el decodificador genera imagenes de 128x128, insuficientes para evaluacion visual fina.
- Sesgos conocidos: no se documentan sesgos especificos; el modelo hereda los del renderizador y del generador de mapas procedurales de MESA, con posibles artefactos en tipos de edificio o texturas poco representados.
- Riesgo de alucinacion: en el contexto de world models, la prediccion puede divergir de la realidad fisica del entorno, especialmente en configuraciones de mapa fuera de distribucion.
- Idiomas: los metadatos declaran en y ja, pero el modelo no procesa lenguaje; la anotacion refleja la documentacion del proyecto, no capacidades linguisticas.
- Licencia: Apache 2.0 permite uso comercial, pero el encoder DINOv2 se carga por separado desde `torch.hub` y su licencia debe verificarse de forma independiente.
- Para produccion: no se documentan procesos de alineamiento ni garantias de robustez; conviene tratar el modelo como componente de investigacion y validar su comportamiento en cada dominio de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/mesa-wm/mesa-world-model-sharp-v1.0
- Perfil del autor en Hugging Face: https://huggingface.co/oggata
- Demo (Space): https://huggingface.co/spaces/oggata/mesa-world-model-sim
- GitHub (mesa-clouds-renderer): https://github.com/oggata/mesa-clouds-renderer
- Blog: https://zenn.dev/oggata/books/fccaa80b4c38bb
- Video demo: https://www.youtube.com/watch?v=jidF7Oky-XU
- Directo 24/7 de MESA: https://www.youtube.com/live/MXz9-ZCeH6w
- Paper DINO-WM: https://arxiv.org/abs/2411.04983
- Paper DINOv2: https://arxiv.org/abs/2304.07193
