# alinalabaz/microduck-tug-rating-v117

## Resumen

`alinalabaz/microduck-tug-rating-v117` es una política de control para robótica publicada en Hugging Face dentro del ecosistema Microduck, orientado a competiciones simuladas de tipo "tug of war" (tira y afloja) en la Microduck Arena de Pollen Robotics. El modelo no es un modelo de lenguaje: es una política entrenada para el control de un robot cuadrúpedo pequeño en un entorno simulado, exportada en formato ONNX y etiquetada con el pipeline `robotics`.

La ficha corresponde a un refresco diario de la cadena de ratings de Microduck. Según la model card, esta versión obtiene un rating de 169,196204 cm en los combates de rating de las semillas 1 y 2, frente a 169,195908 cm de su versión anterior (`tug-rating-v116`) y 169,196200 cm del líder `tug-r741 search remix` de jrubiosainz en el momento de su construcción. Es relevante ahora porque muestra la dinámica de iteración competitiva por mezcla y búsqueda local que se ha establecido en la comunidad Microduck: cada entrada es un remix de docenas de políticas previas, con ganancias marginales medidas en centésimas de centímetro.

El autor es `alinalabaz`, la licencia no está declarada y el tamaño del repositorio es de 0,0 GB (los pesos no están presentes o son de tamaño ínfimo en el momento de la consulta).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (política de control para robótica, formato ONNX) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (no aplica: política de control, no modelo de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponibles (no aplica) |
| Licencia | no disponible |
| Formato de pesos | ONNX |
| Librería | `microduck` |
| Pipeline | `robotics` |
| Tamaño del repositorio | 0,0 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura de red subyacente. Lo que sí documenta es el procedimiento de entrenamiento: esta entrada es un remix (`base_model_relation: merge`) construido por la combinación de un número muy elevado de políticas anteriores (más de cien entradas `base_model` listadas en el encabezado), lo que sugiere una estrategia de mezcla de políticas y búsqueda local sobre un linaje evolutivo.

El documento distingue dos procedimientos. Por un lado, los cinco combates de rating provienen de combates publicados por jrubiosainz y han sido mejorados alternativamente por la búsqueda local del autor y por la de DenRakEiw, cada uno partiendo de las cintas publicadas por el otro; la ganancia declarada de la búsqueda local es de 0,00000 a 0,0006 cm. Por otro lado, para los combates de copa la política es una red ajustada por refuerzo (RL) contra el campo de la copa en siete ejecuciones secuenciales, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez es `DenRakEiw/microduck-songkran-duck-tug14` con su última capa modificada. La card afirma además que la red subyacente es idéntica a la de `tug-rating-v116` y que, por tanto, en un combate de copa esta política se comporta exactamente igual que aquella.

## Capacidades

- Control de locomoción y tracción de un robot cuadrúpedo en simulación para la prueba de tira y afloja de Microduck Arena.
- Ejecución de políticas de control en bucle cerrado a partir de observaciones del entorno simulado (detalle de observaciones y acciones: no disponible).
- Exportación en ONNX para inferencia numérica sobre CPU/GPU sin dependencias de frameworks de lenguaje.
- Mejora por mezcla de linajes: el modelo incorpora más de cien políticas anteriores como `base_model`, lo que permite reconstruir su genealogía.
- Ajuste por refuerzo específico contra el campo de la copa (`tug-cup7`), con siete ejecuciones secuenciales documentadas.
- Reproducibilidad de combates de rating a partir de cintas publicadas por terceros.
- No soporta tool calling, razonamiento multi-paso, generación de código, matemáticas, visión ni capacidades multilingües: no aplica a esta categoría de modelo.

## Casos de uso

- Evaluación de políticas en la Microduck Arena: enviar esta política a los combates de tira y afloja de las semillas 1 y 2 para comparar su rating de 169,196204 cm frente al líder `tug-r741 search remix` (169,196200 cm).
- Investigación en aprendizaje por refuerzo aplicado a robótica: usar el linaje documentado (más de cien `base_model`) para estudiar cómo la mezcla iterativa de políticas produce mejoras marginales medibles en centésimas de centímetro.
- Análisis de técnicas de búsqueda local sobre políticas de control: replicar el esquema en el que dos equipos (alinalabaz y DenRakEiw) refinan alternativamente las cintas publicadas del otro.
- Banco de pruebas de fusión de modelos (`merge`): comparar el rendimiento de una política fusionada frente a la red base `tug-rating-v116`, sabiendo que en combates de copa se comportan igual.
- Reproducción de experimentos RL contra un campo de competición: el procedimiento de siete ejecuciones contra `tug-cup7` sirve como protocolo reproducible de ajuste fino de políticas de control.
- Integración en pipelines de simulación con ONNX Runtime: desplegar la política en un simulador propio que consuma pesos ONNX sin necesidad de infraestructura de entrenamiento.
- Docencia en robótica y RL: ejemplo didáctico de ciclo de competición abierta con métricas cuantitativas y linaje auditable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que no es un modelo de lenguaje. Los únicos datos de rendimiento declarados son los ratings de la competición:

| Métrica | Valor |
|---|---|
| Rating en combates de semillas 1 y 2 | 169,196204 cm |
| Rating de `tug-rating-v116` (versión anterior) | 169,195908 cm |
| Rating de `tug-r741 search remix` (jrubiosainz) | 169,196200 cm |
| Ganancia de búsqueda local sobre combates heredados | 0,00000 a 0,0006 cm |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,0 GB y el formato es ONNX, por lo que el consumo debería ser muy reducido, pero no se publica el tamaño real de los pesos.
- GPU recomendadas: no disponible. Al ser una política de control pequeña en ONNX, previsiblemente puede ejecutarse en CPU, pero no hay datos confirmados.
- Cabida en GPU de consumo: no disponible (probablemente sí, por el tamaño del repositorio, sin confirmación en la documentación).
- Opciones de despliegue: ONNX Runtime como destino declarado por el formato. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v117` | Política robótica ONNX | no aplica | Rating 169,196204 cm | no disponible | Pública en HF |
| `jrubiosainz/microduck-tug-r741` (search remix) | Política robótica | no aplica | Rating 169,196200 cm | no disponible | Pública en HF |
| `DenRakEiw/microduck-songkran-duck-tug14` | Política robótica | no aplica | no disponible | no disponible | Pública en HF |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Política robótica | no aplica | no disponible | no disponible | Pública en HF |

## Limitaciones y advertencias

- La model card indica explícitamente que el modelo es solo para simulación ("Simulation only") y que no es un controlador para un robot real.
- La licencia no está declarada, por lo que no se puede asumir ningún permiso de uso comercial sin consultar al autor.
- No se especifican parámetros, arquitectura ni composición de los datos de entrenamiento, lo que impide evaluar sesgos o generalización fuera del entorno simulado.
- La red subyacente es idéntica a la de `tug-rating-v116`; en combates de copa esta política se comporta exactamente igual que aquella, así que la entrada aporta principalmente un refresco de rating en lugar de una mejora de red.
- El repositorio ocupa 0,0 GB, por lo que es posible que los archivos de peso no estén subidos; conviene verificar antes de intentar cargar la política.
- Cero descargas y cero likes: no hay evidencia comunitaria de uso ni validación independiente.
- Las mejoras declaradas son extremadamente pequeñas (hasta 0,0006 cm sobre los combates heredados), en el orden de la dispersión de la métrica; conviene no sobreinterpretar diferencias de centésimas de centímetro.
- La lista de `base_model` en el encabezado está truncada al límite de 100 entradas de la plataforma, por lo que la genealogía completa no es visible en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v117
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base destacado (rumezhak): https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base (DenRakEiw): https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Modelo citado (jrubiosainz): https://huggingface.co/jrubiosainz/microduck-tug-r741-12001b86
- Modelo citado (jrubiosainz): https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2
