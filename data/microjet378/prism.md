# microjet378/PRISM

## Resumen

PRISM es un modelo de reconstrucción 3D a partir de una sola imagen, desarrollado por el usuario microjet378 y publicado en Hugging Face bajo el identificador `microjet378/PRISM`. Su propuesta técnica es la reconstrucción 3D feed-forward mediante modelado geométrico de tipo warp-residual: un codificador de residuos que corrige una deformación geométrica inicial para producir una representación 3D coherente. El modelo se asocia a la tarea `image-to-3d` y a técnicas de *gaussian splatting* para síntesis de vistas noveles.

El repositorio contiene únicamente los pesos del codificador de residuos (`prism_stage2.pt`, 26 millones de parámetros). El decodificador 3DGS congelado se descarga por separado desde NVIDIA bajo su propia licencia, por lo que el despliegue completo requiere ensamblar ambas piezas siguiendo las instrucciones del repositorio de GitHub. El tamaño total del repositorio es de aproximadamente 0,1 GB.

La relevancia del modelo radica en su enfoque feed-forward: a diferencia de métodos de optimización por escena, infiere una representación 3D en una sola pasada, lo que reduce drásticamente los tiempos de reconstrucción y facilita su integración en pipelines de producción. La licencia Apache 2.0 del codificador de residuos favorece su adopción comercial, aunque la dependencia del decodificador de NVIDIA introduce condiciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de residuos geométrico (warp-residual) sobre decodificador 3DGS congelado |
| Parametros totales | 26 M (solo el codificador de residuos incluido en el repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo lingüístico) |
| Licencia | Apache 2.0 (codificador); el decodificador 3DGS de NVIDIA tiene licencia propia |
| Formato de pesos | PyTorch (`prism_stage2.pt`) |

## Arquitectura y entrenamiento

PRISM se plantea como un modelo feed-forward para reconstrucción 3D monocular. El componente incluido en el repositorio es un codificador de residuos de 26 millones de parámetros que opera sobre una deformación geométrica inicial (warp) y predice una corrección residual. La salida se acopla a un decodificador de *gaussian splatting* 3D congelado, propiedad de NVIDIA, que convierte la representación intermedia en primitivas gaussianas utilizables para renderizado y síntesis de vistas noveles.

No se dispone de información sobre el número de tokens o imágenes de entrenamiento, la composición del dataset, ni si se emplearon técnicas de ajuste como RLHF o DPO (poco habituales en modelos de reconstrucción 3D). Tampoco se detallan innovaciones adicionales como decodificación especulativa o atención lineal, que no aplican a este tipo de arquitectura. La contribución técnica destacada es el esquema warp-residual, que descompone la reconstrucción en una transformación geométrica base más una corrección aprendida.

## Capacidades

- Reconstrucción 3D a partir de una única imagen (single-image 3D reconstruction).
- Síntesis de vistas noveles (novel-view synthesis) mediante representaciones de *gaussian splatting*.
- Predicción de correcciones residuales sobre una deformación geométrica inicial.
- Generación de representaciones 3DGS a partir de la salida del codificador acoplado al decodificador de NVIDIA.
- No dispone de capacidades de generación de texto, razonamiento lingüístico, código ni matemáticas.
- No se documenta soporte de tool calling, function calling ni agentes.
- No se documentan capacidades multilingües ni modos de razonamiento extendido (thinking).

## Casos de uso

- Digitalización de objetos para comercio electrónico: a partir de una fotografía de producto, PRISM genera una representación 3D que permite renderizar vistas adicionales y visores interactivos, reduciendo la necesidad de sesiones fotográficas multivista.
- Prototipado rápido en diseño industrial: el modelo permite convertir un boceto o render 2D en una malla o representación gaussiana preliminar para evaluar volumetría y proporciones antes de modelar en CAD.
- Realidad aumentada en móvil: la inferencia feed-forward en una sola pasada facilita la generación de activos 3D ligeros para superponer objetos virtuales sobre la cámara en aplicaciones de AR.
- Reconstrucción de patrimonio y escenas: con una sola imagen de archivo se pueden generar vistas noveles de objetos o espacios, útil cuando no es posible volver a capturar la escena.
- Generación de activos para videojuegos y simulación: la salida 3DGS puede integrarse en motores de renderizado para poblar escenas con objetos reconstruidos a bajo coste.
- Investigación en visión por computador: el esquema warp-residual sirve como base para experimentar con reconstrucción monocular feed-forward y comparar frente a métodos de optimización por escena.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 26 M de parámetros en el codificador de residuos, el peso en FP32 ronda los 100 MB, pero el decodificador 3DGS de NVIDIA y las representaciones gaussianas intermedias dominan el consumo real.
- GPU recomendadas: no disponible; por el tamaño del codificador, cualquier GPU con al menos 8 GB podría ser suficiente, pero el decodificador externo puede elevar los requisitos.
- Compatibilidad con GPU de consumo: probable en tarjetas tipo RTX 3060 o superiores, condicionada al decodificador 3DGS; no confirmado en la documentación.
- Opciones de despliegue: inferencia en PyTorch cargando `prism_stage2.pt` junto con el decodificador de NVIDIA; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos 3D).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PRISM | 26 M (codificador) + decodificador 3DGS externo | No aplica | No disponible | Apache 2.0 (codificador); decodificador con licencia NVIDIA | Hugging Face + GitHub |
| Alternativas de reconstrucción monocular feed-forward | No disponible | No aplica | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con modelos concretos de la misma categoría.

## Limitaciones y advertencias

- El repositorio solo contiene el codificador de residuos; el decodificador 3DGS debe descargarse por separado desde NVIDIA y está sujeto a su propia licencia, lo que puede restringir el uso comercial del pipeline completo.
- No hay información sobre sesgos del modelo ni sobre el dominio de entrenamiento, por lo que el rendimiento fuera de la distribución de entrenamiento es incierto.
- Riesgo de reconstrucciones geométricamente inconsistentes en imágenes con oclusiones severas, superficies especulares o iluminación compleja, algo habitual en métodos monoculares.
- La licencia Apache 2.0 cubre únicamente los pesos incluidos; cualquier uso en producción debe revisar también los términos del decodificador externo.
- No se documentan idiomas ni capacidades lingüísticas porque el modelo no es de lenguaje; no debe evaluarse con métricas de texto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no existe validación comunitaria ni soporte activo conocido.
- No se han publicado benchmarks, por lo que no es posible verificar afirmaciones de calidad frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/microjet378/PRISM
- Paper: https://huggingface.co/papers/2606.25430
- Código y configuración: https://github.com/microjie372/PRISM
