# matbee/ardy-hand-lab

## Resumen

ARDY Hand Lab es un prototipo de investigación de animación procedural centrado en la predicción de pose de mano. El modelo predice las 15 rotaciones locales de los dedos de una mano derecha SOMA77 a partir de una nube de puntos 3D de la superficie de un objeto y una transformación de muñeca (rotación y traslación). Lo desarrolla el usuario matbee como proyecto independiente, con pesos publicados en Hugging Face y código fuente en GitHub.

No se trata de un modelo de lenguaje ni de un transformer: el núcleo neuronal es un perceptrón multicapa (MLP) de 576 a 384 a 256 a 45, con activaciones SiLU en las capas ocultas, que se ejecuta en CPU. El paquete incluye además un solver geométrico en JavaScript que ajusta los dedos en tiempo de ejecución dentro de una demo WebGL autónoma. La relevancia es acotada: sirve para investigación de agarre y animación de manos, no para tareas generales de IA.

El entrenamiento se realizó sobre movimiento de OakInk2 retargetado a SOMA77, con 10.535 ejemplos de entrenamiento y 1.069 de validación. El checkpoint exportado corresponde al paso 350. El proyecto se distribuye como prototipo de investigación, sin garantías de contacto estable ni planificación automática de muñeca.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP (576 → 384 → 256 → 45) con activaciones SiLU, media de salida y rejilla de sondeo local a la muñeca |
| Parametros totales | 333.466 (según metadatos del Hub) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje; entrada de 576 dimensiones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de pose 3D) |
| Licencia | no disponible |
| Formato de pesos | safetensors (model.safetensors); geometría en web/geometry.json |
| Entrada | 576 dimensiones (nube de puntos de superficie + transformación de muñeca) |
| Salida | 45 valores (15 rotaciones locales 3x3, o 15 vectores eje-ángulo de 3 componentes) |
| Orden de articulaciones | índice, corazón, anular, meñique, pulgar; tres articulaciones por dedo |
| Umbral de validez | devuelve None si la muestra más cercana está a más de 21 cm de la muñeca |
| Ejecución | CPU (Python 3.10+) y navegador WebGL |

## Arquitectura y entrenamiento

El modelo neuronal es un perceptrón multicapa de cuatro capas con dimensiones 576, 384, 256 y 45. Las capas ocultas usan activaciones SiLU. La salida se complementa con una media de salida y una rejilla de sondeo local a la muñeca que permite seleccionar muestras cercanas a los contactos. La entrada son puntos de superficie muestreados cerca del pulgar y de los dedos, junto con la transformación de muñeca; internamente la conversión usa (points - wrist_t) @ wrist_R. El método `predict` devuelve un array de 15 por 3 de vectores eje-ángulo en radianes, y `matrices` devuelve las 15 rotaciones locales 3x3.

El entrenamiento se realizó sobre movimiento de OakInk2 retargetado a SOMA77, con una caché de 10.535 ejemplos de entrenamiento y 1.069 de validación, divididos por objeto. Se usó el optimizador AdamW, pérdida smooth L1 y tamaño de lote 192; el checkpoint exportado es el paso 350. El paquete excluye los datos crudos y el pipeline de entrenamiento original. La innovación técnica no está en la red neuronal, sino en el solver geométrico de `web/surface.js`, que ajusta los dedos en tiempo de ejecución usando la transformación relativa actual, distancias locales, un banco compartido de semillas de pose, penalizaciones de separación y búsqueda articular, y puede reutilizar una pose ajustada cuando el perfil de superficie coincide.

## Capacidades

- Predicción de 15 rotaciones locales de los dedos de una mano derecha SOMA77 a partir de una nube de puntos de superficie y una transformación de muñeca.
- Inferencia nativa en CPU mediante Python, sin GPU ni red.
- Demo WebGL autónoma que incluye el modelo, 12 objetos y una mano con skin; funciona sin servidor ni conexión tras la descarga.
- Ajuste de superficie en tiempo de ejecución con el solver geométrico (requiere el paquete de geometría).
- Tres modos de rotación y deslizamiento a lo largo del objeto en la demo interactiva.
- Soporte de nubes de puntos arbitrarias a través de Python para inferencia cruda.
- No incluye tool calling, agentes, capacidades multilingües, visión, audio ni modo de razonamiento.

## Casos de uso

- Investigación de agarre y contacto: el modelo estima la pose de los dedos dada una superficie y una muñeca, útil para estudiar cómo responde la mano al mover un objeto en un entorno controlado.
- Animación de manos en prototipos 3D: la demo WebGL permite visualizar el ajuste de los dedos contra mallas de objetos sin infraestructura de servidor.
- Generación de poses iniciales para pipelines de animación: las 15 rotaciones locales pueden servir como semilla antes de un refinamiento manual o físico.
- Pruebas de retargeting mano-objeto: al estar entrenado sobre OakInk2 retargetado a SOMA77, sirve para validar la coherencia de un esquema de retargeting concreto.
- Docencia y demostraciones de cinemática de mano: la demo autónoma y el código Python permiten ilustrar la relación entre nube de puntos, muñeca y pose articular.
- Evaluación de solvers geométricos: el repositorio incluye comprobaciones estáticas y resultados guardados que permiten comparar el solver con el resultado neuronal puro.
- No es adecuado para planificación de agarre en producción ni para simulación de fuerzas, ya que no incluye planificación automática de muñeca ni simulación de contacto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar en la información disponible. El autor reporta comprobaciones de desarrollo del sistema integrado, no del modelo neuronal aislado:

| Prueba | Resultado |
|---|---|
| Colocaciones estáticas de referencia | 12 de 12 superadas |
| Colocaciones laterales del cartón (cuatro ángulos) | 24 de 32 superadas |
| Posiciones de deslizamiento muestreadas (ángulo lateral por defecto) | 8 de 8 superadas |
| Barrido de traslación vertical del cartón | 1 de 7 superadas (solo la posición original) |

El autor advierte que estas cifras corresponden al sistema combinado (red más solver con semillas ajustadas) y no a un benchmark de generalización ciego. El evaluador offline nativo exigía contactos opuestos, ausencia de cruce de dedos, penetración muestreada máxima de 3 mm y una comprobación adicional de normal de superficie; los resultados guardados incluyen fallos.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo se ejecuta en CPU.
- GPU recomendadas: ninguna necesaria; el MLP de 333.466 parámetros es trivial para cualquier CPU moderna.
- Cabe en cualquier equipo de consumo: el repositorio ocupa 0,0 GB y el HTML autónomo incluye modelo, objetos y mano.
- Opciones de despliegue: Python 3.10 o superior con `requirements.txt`, y navegador con WebGL para la demo `ARDY.html`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de predicción de pose de mano ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- La mano permanece fija durante la traslación: no hay planificación automática de muñeca.
- No hay generación de cuerpo, simulación de fuerzas ni garantía de contacto estable.
- El ajuste cercano es una estimación, no un agarre medido con capacidad de carga.
- El barrido de traslación vertical del cartón falló en 6 de 7 posiciones; mover la malla a través de una palma fija no puede resolverse solo curvando los dedos.
- Otros fallos documentados incluyen cruce de dedos y contacto opuesto insuficiente.
- Devuelve None cuando la muestra más cercana está a más de 21 cm de la muñeca.
- El navegador no ejecuta el evaluador completo; las cifras reportadas aplican al sistema combinado.
- El paquete excluye los datos crudos y el pipeline de entrenamiento original.
- Licencia no disponible: no se puede confirmar el uso comercial. El aviso NOTICE.md menciona términos upstream aplicables (skin ARDY modificado y procedencia OakInk2).
- Es un prototipo de investigación de animación, no un componente listo para producción.
- Riesgo de alucinación y sesgos: no aplica en el sentido de modelos de lenguaje, pero la salida puede ser geométricamente inválida en configuraciones no cubiertas por el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/matbee/ardy-hand-lab
- Demo autónoma (HTML): https://github.com/matbeedotcom/ardy-hand-lab/releases/download/v1.0.0/ARDY.html
- Código fuente: https://github.com/matbeedotcom/ardy-hand-lab
- Resultados de validación estática: validation/static.json (en el repositorio)
- Atribución y términos upstream: NOTICE.md (en el repositorio)
- Dataset de entrenamiento: https://huggingface.co/datasets/kelvin34501/OakInk-v2
