# HaomingLuo/AgentFEM-GINO-Bracket-128

## Resumen

AgentFEM-GINO-Bracket-128 es un operador neuronal (neural operator) basado en la arquitectura GINO (Geometry-Informed Neural Operator) que predice campos de desplazamiento estructural en una familia fija de soportes (brackets) de doble brazo simetricos. Lo desarrolla HaomingLuo en el contexto del proyecto AgentFEM, y resuelve el problema de sustituir costosas simulaciones de elementos finitos (FEM) por una aproximacion neuronal rapida: dado un conjunto de puntos de superficie y cuatro parametros geometricos, devuelve el desplazamiento en metros en cada punto.

El checkpoint combina un backbone GINO con una red residual MLP consciente de la simetria y una mascara de cara fija. Se entrena sobre 128 geometrias de bracket generadas con AgentFEM, con un dominio de aplicacion estrictamente delimitado (material E=70 GPa, nu=0.33, carga uniforme descendente en el asiento). No es un modelo de lenguaje: es un surrogate de simulacion fisica para diseno estructural, con licencia Apache-2.0 sobre codigo y pesos.

Es relevante ahora porque los operadores neuronales geometricos estan demostrando que pueden reducir errores de campo en PDEs 3D a pocos puntos porcentuales con conjuntos de entrenamiento pequenos (128 geometrias), lo que abre la puerta a bucles de diseno interactivos sin necesidad de un solver FEM en cada iteracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GINO (Geometry-Informed Neural Operator) + MLP residual con simetria y mascara de cara fija |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es modelo de lenguaje; opera sobre nubes de puntos de superficie) |
| Tipos de cuantizacion | no disponible (pesos en punto flotante PyTorch; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | en (documentacion y metadatos) |
| Licencia | Apache-2.0 (codigo y pesos); dataset CC BY 4.0 |
| Formato de pesos | PyTorch (`operator_state.pt`, `correction.pt`, `mlp_only.pt`) |

## Arquitectura y entrenamiento

La arquitectura es un operador neuronal geometrico GINO, tal como se describe en Li et al. (arXiv:2309.00583), implementado sobre la libreria NeuralOperator. El backbone procesa geometrias 3D mediante una representacion latente sobre malla, y sobre el se anade una red residual MLP que incorpora la simetria del bracket y una mascara de cara fija. El checkpoint liberado incluye ademas una red coordenada independiente (`mlp_only.pt`) como baseline alternativo.

El entrenamiento se realizo sobre 128 geometrias de bracket generadas con el pipeline AgentFEM, con conjuntos de validacion y test fijos y tres semillas. Segun la model card, la semilla liberada (2026) se selecciono por error de validacion, no de test. Se documentan curvas de aprendizaje comparando 32, 64 y 128 geometrias: el error de campo GINO bruto pasa de 30,74% (32 geometrias) a 24,86% (128), mientras que el modelo hibrido con correccion baja de 7,99% a 3,27%. No se detalla el numero de tokens ni el volumen de puntos de entrenamiento, ni si hubo tecnicas de aumento de datos.

## Capacidades

- Prediccion de campo de desplazamiento superficial 3D a partir de geometria y parametros de diseno.
- Parametrizacion de cuatro variables: `depth` y `radius` (semianchuras de referencia en metros), `waist` (adimensional) y `bow` (metros).
- Evaluacion rapida de variantes de diseno sin ejecutar un solver FEM.
- Modo hibrido (GINO + correccion residual) y modo backbone GINO bruto seleccionable mediante `kind="gino"`.
- Baseline de red coordenada independiente (`kind="mlp_only"`) para comparacion.
- Inferencia sobre nubes de puntos de superficie arbitrarias dentro del dominio entrenado.
- No soporta tool calling, agentes, vision generica, audio ni razonamiento multi-paso: es un surrogate de simulacion.

## Casos de uso

- Optimizacion de diseno estructural en bucle: evaluar cientos de combinaciones de `depth`, `radius`, `waist` y `bow` en segundos para filtrar candidatos antes de validar con FEM.
- Exploracion de sensibilidad de rigidez: estimar como varia la deflexion del asiento superior al modificar la geometria, usando el error medio documentado del 0,80% en esa metrica.
- Prototipado en laboratorio docente: el modelo permite a estudiantes visualizar el efecto de parametros geometricos sin instalar un solver de elementos finitos.
- Integracion en pipelines de diseno generativo: servir predicciones de desplazamiento como funcion objetivo barata en algoritmos de optimizacion topologica restringida a la familia de brackets.
- Pre-filtrado en simulacion multi-escala: descartar geometrias con desplazamientos excesivos antes de lanzar simulaciones FEM completas.
- Demostraciones interactivas: el Space y el demo de navegador muestran candidatos grabados para introducir el flujo de diseno; la inferencia local ejecuta el modelo hibrido real.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 32 geometrias nuevas no vistas:

| Metrica | Valor |
|---|---|
| Error medio de desplazamiento superficial | 3,08% |
| Error medio de deflexion del asiento superior | 0,80% |

Comparativa de error de campo por tamano de entrenamiento (media de tres semillas):

| Geometrias de entrenamiento | GINO bruto | GINO + correccion | MLP coordenada |
|---:|---:|---:|---:|
| 32 | 30,74% | 7,99% | 6,44% |
| 64 | 30,05% | 5,49% | 4,05% |
| 128 | 24,86% | 3,27% | 2,85% |

Los resultados de 3,08% y 0,80% corresponden al modelo hibrido, no al GINO bruto. Los detalles completos, registros por caso y variacion entre semillas estan en `evaluation.json` y `learning_curve.csv` del repositorio.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamano del repositorio es 0,0 GB segun Hugging Face, lo que sugiere pesos ligeros, pero no se publica el numero de parametros.
- GPU recomendadas: no disponible; al ser un modelo PyTorch pequeno, es probable que quepa en GPU de consumo, pero no se confirma en la informacion.
- Compatibilidad con GPU de consumo: no confirmada explicitamente; la inferencia se documenta en CPU/GPU via PyTorch sin requisitos especiales.
- Opciones de despliegue: inferencia local con PyTorch mediante `inference.py`; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AgentFEM-GINO-Bracket-128 | GINO + MLP residual | no disponible | no aplica | Apache-2.0 | Hugging Face |
| GINO original (Li et al.) | Operador neuronal geometrico | no disponible | no aplica | segun implementacion NeuralOperator | Codigo abierto en NeuralOperator |
| MLP coordenada (baseline incluido) | Red coordenada | no disponible | no aplica | Apache-2.0 | Incluido en el repo |
| DeepONet / FNO genericos | Operadores neuronales | no disponible | no aplica | variable | Multiples repos |

No se dispone de comparativas publicadas con otros surrogates especificos de brackets elasticos en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio estrictamente limitado: familia fija de brackets simetricos de doble brazo, base inferior fija, carga uniforme descendente y material E=70 GPa, nu=0.33. Fuera de ese rango las predicciones no son validas.
- Rangos de parametros acotados: `depth` 0,015–0,032 m; `radius` 0,010–0,023 m; `waist` 0,04–0,38; `bow` 0,005–0,030 m.
- Predice desplazamiento superficial, no tensiones ni un certificado de resistencia estructural.
- Materiales distintos, cambios de topologia, contacto o respuesta no lineal requieren otro modelo.
- La semilla liberada se selecciono por error de validacion, no de test, lo que puede introducir un sesgo optimista en las metricas reportadas.
- El error de 3,08% corresponde al modelo hibrido; el backbone GINO bruto presenta errores mucho mayores (24,86% con 128 geometrias).
- El Space de Hugging Face es una demo con candidatos grabados, no el checkpoint ejecutandose en un endpoint de inferencia.
- No se documentan sesgos eticos ni de idioma por tratarse de un modelo de simulacion fisica; el riesgo principal es el uso fuera de dominio.
- Licencia Apache-2.0 permite uso comercial de codigo y pesos; el dataset asociado es CC BY 4.0 y requiere atribucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HaomingLuo/AgentFEM-GINO-Bracket-128
- Dataset: https://huggingface.co/datasets/HaomingLuo/AgentFEM-Bracket-Elasticity
- Space interactivo: https://huggingface.co/spaces/HaomingLuo/AgentFEM-GINO-Structural-Design-Lab
- Repositorio AgentFEM-Learning: https://github.com/haoming-luo/agentfem-learning
- Demo en navegador: https://lab.haoming-luo.com/structural-design/
- Paper GINO: https://arxiv.org/abs/2309.00583
- Implementacion NeuralOperator: https://github.com/neuraloperator/neuraloperator
- Repositorio AgentFEM: https://github.com/haoming-luo/agentfem
