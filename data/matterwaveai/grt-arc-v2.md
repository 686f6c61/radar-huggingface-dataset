# MatterWaveAI/GRT-ARC-v2

## Resumen

GRT-ARC-v2 es una familia de modelos desarrollada por MatterWave AI orientada especificamente a la resolucion de tareas del benchmark ARC-AGI (Abstraction and Reasoning Corpus), que evalua la capacidad de inducir reglas de transformacion abstractas a partir de muy pocos ejemplos visuales (2 a 5 pares entrada-salida). Frente al enfoque dominante de usar modelos de lenguaje autoregresivos de miles de millones de parametros que aplanan las rejillas 2D en secuencias de texto, esta familia explora el extremo opuesto: modelos extremadamente compactos, de entre 114 KB y 1,49 MB, construidos sin capas densas ni convoluciones.

La arquitectura se denomina "transductor de rejilla 2D puramente rotacional" y se apoya en un modelo de mundo topologico. Todas las transformaciones se realizan mediante rotaciones planas 2x2 (rotaciones de Givens) sobre pares de canales, lo que preserva la norma de las activaciones a lo largo de toda la profundidad de la red. Incorpora ademas un campo de caracteristicas topologicas libre de parametros que codifica propiedades como el encierro de regiones, el numero de cavidades internas de un componente conexo y su area, informacion que modula los angulos de rotacion locales.

La familia se presenta como una escalera de escalado con tres variantes (Smol, Large y XL) y se distribuye bajo licencia Apache 2.0. Es relevante ahora porque propone una via alternativa, de bajo coste computacional y ejecucion totalmente offline, al paradigma de escalar parametros para el razonamiento abstracto. No obstante, los pesos publicos son exclusivamente de referencia arquitectonica: no constituyen un solver funcional completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transductor de rejilla 2D puramente rotacional con solver topologico composicional (0 nn.Linear, 0 nn.Conv1d, 0 nn.Conv2d) |
| Parametros totales | Smol: 26.950; Large: 139.906; XL: 369.578 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo orientado a rejillas visuales 2D, no a texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sustituye las multiplicaciones matriciales densas por rotaciones planas estructuradas de 2x2 aplicadas sobre d_model/2 pares de canales. Cada celda de la rejilla, con coordenadas (r, c) y un simbolo de color discreto k en {0,...,9}, se embebe en la circunferencia unidad como un vector de fase z(r, c) = (u, v) y se transforma mediante rotaciones de Givens de bloque diagonal R(theta). Dado que la norma se preserva para cualquier angulo, la senal no explota ni se desvanece en pilas profundas, y las traslaciones espaciales 2D se reducen a una simple suma de angulos en lugar de matrices de posicion aprendidas.

Antes del paso de mensajes rotacional, el modelo calcula un campo de caracteristicas topologicas Phi(r, c) sin parametros a partir de los componentes conexos de la rejilla: si una celda esta encerrada (mediante relleno por inundacion desde el borde del lienzo), el numero de cavidades internas beta_1 de cada componente y su area. Estos invariantes topologicos modulan directamente los angulos de rotacion locales. La adaptacion se realiza en tiempo de test mediante un esquema leave-one-out sobre las demostraciones, con consenso de simetria 2D y verificacion del 100% de los ejemplos de demostracion, generando dos predicciones (attempt_1 y attempt_2). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Induccion de reglas de transformacion abstractas a partir de 2 a 5 pares de demostracion entrada-salida sobre rejillas 2D.
- Razonamiento geometrico y topologico nativo: deteccion de regiones encerradas, contornos cerrados, cavidades internas y jerarquia de componentes conexos.
- Equivariancia a rotaciones, reflexiones, reescalados del lienzo y reetiquetado de colores gracias a la representacion en espacio de fase.
- Adaptacion geometrica en tiempo de test (test-time training) con validacion leave-one-out sobre las demostraciones.
- Generacion de dos intentos de solucion por tarea (attempt_1, attempt_2) mediante consenso de simetria 2D.
- Ejecucion totalmente offline, sin acceso a internet.
- No dispone de soporte de tool calling, function calling, agentes multi-paso, capacidades multilingues ni modos de razonamiento tipo etiquetas think.

## Casos de uso

- Investigacion en razonamiento abstracto: servir como banco de pruebas arquitectonico para estudiar si las representaciones rotacionales y topologicas pueden inducir reglas a partir de pocos ejemplos, comparandolas con enfoques autoregresivos masivos.
- Verificacion de arquitectura: los pesos publicos permiten comprobar el diseno de parametros (ausencia de nn.Linear y nn.Conv2d), la pasada forward y la interfaz de adaptacion en tiempo de test antes de integrar pesos privados.
- Evaluacion de benchmarks ARC-AGI: ejecutar la variante XL sobre las 400 tareas oficiales en CPU o GPU unica con un coste de 24 a 36 segundos en total, lo que facilita iteraciones rapidas de evaluacion.
- Educacion y divulgacion: ilustrar conceptos de aprendizaje geometrico profundo, rotaciones de Givens y preservacion de norma con un modelo lo bastante pequeno para inspeccionar manualmente.
- Prototipado de solvers topologicos: reutilizar el campo de caracteristicas topologicas (encierro, cavidades, area) como modulo previo en pipelines propios de vision artificial sobre rejillas.
- Despliegue en entornos con recursos minimos: al ocupar entre 114 KB y 1,49 MB, el modelo puede ejecutarse en dispositivos embebidos o entornos aislados sin GPU dedicada, algo inviable para los modelos de lenguaje usados habitualmente en ARC-AGI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un regimen de inferencia de aproximadamente 24 a 36 segundos sobre las 400 tareas oficiales de evaluacion, pero no incluye cifras de precision ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en todas las variantes; el checkpoint mayor (XL) ocupa 1,49 MB en safetensors.
- GPU recomendadas: no se requieren; el modelo esta disenado para inferencia en CPU unica o GPU unica.
- Cabe holgadamente en cualquier GPU de consumo e incluso en dispositivos embebidos.
- Opciones de despliegue: no se especifican en la informacion disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a esta arquitectura).
- Latencia y throughput: aproximadamente 24 a 36 segundos para el conjunto completo de 400 tareas oficiales, segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GRT-ARC-v2 (Smol/Large/XL) | 26.950 / 139.906 / 369.578 | no disponible | Rotacional 2D + topologico, test-time adaptation | Apache 2.0 | Pesos de referencia arquitectonica; solver completo privado |
| LLM autoregresivos para ARC-AGI (7B-70B+) | 7.000 M a 70.000 M+ | decenas de miles de tokens | Aplanado de rejillas a texto y muestreo masivo | variable | Pesos completos publicos en muchos casos |

No se dispone de datos de rendimiento comparativo entre GRT-ARC-v2 y los enfoques autoregresivos en la informacion proporcionada.

## Limitaciones y advertencias

- Los pesos publicos son exclusivamente de referencia arquitectonica: no constituyen un solver funcional y no deben usarse en produccion para resolver tareas ARC-AGI.
- Los pesos entrenados completos, de uso comercial, se mantienen privados, por lo que no es posible reproducir los resultados del autor con este repositorio.
- No hay informacion sobre sesgos, tasas de alucinacion ni robustez fuera del dominio de rejillas 2D.
- El modelo no procesa lenguaje natural ni texto; su ambito se limita a rejillas visuales discretas.
- No se documentan limitaciones de contexto ni de idioma porque el modelo no opera sobre secuencias de texto.
- La licencia Apache 2.0 permite uso comercial de los pesos publicados, pero estos no tienen utilidad practica mas alla de la verificacion.
- El repositorio registra 0 descargas y 0 likes, sin evidencia externa de validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/MatterWaveAI/GRT-ARC-v2
