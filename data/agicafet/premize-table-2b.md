# AGIcafet/PreMize-Table-2B

## Resumen

PreMize Table 2B es un modelo de decisión de pequeno tamano desarrollado por AGICafet (AGICAFET) que selecciona la celda correcta de una tabla para una pregunta en tailandes, o responde NONE si ninguna celda candidata es adecuada. Se construye como un adaptador LoRA sobre el modelo base D3-nano 2B (vllm-sr/d3-nano) y se distribuye con un readout entrenado propio, por lo que no basta con cargar el adaptador PEFT aislado. El pipeline declarado es table-question-answering, con etiquetas especificas de decision-model y cell-selection.

El modelo recibe una pregunta, opcionalmente preguntas previas, y las etiquetas descriptivas de cuatro celdas candidatas (ambito, fila, periodo o ruta de columna, y unidad), y devuelve una de las opciones A, B, C, D o NONE. La propuesta es relevante porque aborda un problema concreto de documentos empresariales en tailandes: desambiguar celdas con periodos cercanos, filas de sucursales distintas o totales acumulados, sin exponer los valores numericos al modelo. El paquete pesa unos 0,1 GB (65 MB de descarga adicional sobre el base) y el pico de memoria medido es de 4,5 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer D3-nano 2B (implementacion custom de Transformers) con readout entrenado |
| Parametros totales | 2B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Tailandes (th) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA + readout); requiere el base D3-nano en revision 9d9b937f5f117f78c030ea7ba677c0b3d328ec58 |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre D3-nano 2B, un modelo base de 2B parametros con implementacion custom de Transformers que se carga con `trust_remote_code=True`. Ademas del adaptador PEFT, el paquete incluye un readout entrenado que forma parte del modelo; cargar solo el adaptador omite parte del comportamiento. El repositorio ocupa 0,1 GB, lo que corresponde a unos 65 MB de descarga adicional sobre el base.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card indica que el entrenamiento se evaluo con tablas sinteticas en tres pruebas en tailandes (examen independiente de 240 preguntas, prueba de estres de pregunta cambiada de 150 y seguimientos dificiles con periodos de 240 preguntas internas). El modelo solo consume etiquetas descriptivas de las celdas, nunca los valores numericos, y puede ejecutarse sin conexion de red.

## Capacidades

- Seleccion de celda en tablas: dado un conjunto de cuatro celdas candidatas descritas por ambito, fila, periodo o ruta de columna y unidad, devuelve A, B, C, D o NONE.
- Razonamiento sobre preguntas de seguimiento: acepta preguntas previas (`previous`) para resolver referencias como "y marzo del mismo ano".
- Manejo de periodos y agregados: distingue meses concretos, acumulados year-to-date y periodos cercanos en informes de oficina en tailandes.
- Abstención: capacidad de responder NONE cuando ninguna celda candidata coincide con la pregunta.
- Modo conservador por defecto: en el examen independiente reduce las respuestas erroneas en preguntas sin respuesta (de 23 a 4 de 90) a costa de mas respuestas NONE (45 de 150 frente a 12).
- Multilingue limitado: tailandes e ingles.
- No dispone de tool calling, capacidades de agente, vision, audio ni modo de razonamiento explicito segun la informacion disponible.

## Casos de uso

- Extraccion de cifras en informes de ventas en tailandes: el selector recibe la pregunta del usuario y las etiquetas de cuatro celdas candidatas (sucursal, cabecera de columna, periodo y unidad) y devuelve la celda probable; la aplicacion conserva los importes y verifica el valor en el documento fuente.
- Atencion al personal de contabilidad: permite que un asistente interno resuelva preguntas como "y marzo del mismo ano, solo el mes" sobre tablas de varias sucursales, con revision humana antes de aprobar cualquier importe.
- Desambiguacion de periodos en informes financieros: gracias a las preguntas previas y a las etiquetas de periodo, distingue entre un mes concreto, un acumulado y una fila de otra sucursal, escenario donde el modelo pasa de 126 a 176 aciertos de 240 en las pruebas internas.
- Pipelines de extraccion documental offline: el modelo funciona sin red y sin exponer los valores numericos, por lo que encaja en entornos con requisitos de confidencialidad donde solo se comparten descriptores de celda.
- Enrutado previo a un lector de PDF o indice de busqueda: el paquete no incluye lector de PDF ni indice, pero el selector puede actuar como primera etapa que decide que celda del documento resolver a continuacion.
- Control de calidad con abstención: en flujos donde un falso positivo es costoso, el modo conservador reduce las elecciones erroneas sobre preguntas sin respuesta, derivando a revision humana las respuestas NONE.
- Evaluacion de modelos de decision en tailandes: el repositorio incluye un diagnostico publico reproducible (`bench/README.md`) util para comparar el adaptador frente al base y frente a D3-mini 4B.

## Benchmarks y rendimiento

Resultados publicados en la model card, en numero de elecciones correctas sobre pruebas en tailandes:

| Prueba | D3-nano 2B (base) | PreMize Table 2B | D3-mini 4B |
|---|---:|---:|---:|
| Examen independiente, 240 preguntas | 181 | 202 | 225 |
| Prueba de estres de pregunta cambiada, 150 | 94 | 115 | 134 |
| Seguimientos dificiles y periodos, 240 (interna) | 126 | 176 | 168 |
| Memoria pico del modelo | 4,4 GiB | 4,5 GiB | 8,8 GiB |

- Ganancia sobre el base: +8,8 puntos en el examen independiente (intervalo de confianza pareado al 95 %: +3,3 a +14,2) y +14,0 puntos en la prueba de estres (+6,7 a +21,3).
- En modo conservador por defecto, el examen independiente da 191 de 240 en total, con 4 de 90 respuestas erroneas en preguntas sin respuesta y 45 de 150 respuestas NONE en preguntas respondibles.
- En seguimientos internos, la diferencia de 8 aciertos frente a D3-mini 4B queda dentro de la incertidumbre.
- Sobre listas de candidatos construidas a partir de informes reales en tailandes el resultado es mas debil: las respuestas erroneas cuando ninguna celda coincide suben de 11 a 15 de 35 tras el entrenamiento, y con mejores listas de candidatos la ventaja sobre el base se reduce a una pregunta de 90 en un conjunto.

## Requisitos de hardware

- VRAM estimada: pico de memoria medido de 4,5 GiB para el modelo (frente a 4,4 GiB del base y 8,8 GiB de D3-mini 4B).
- GPU recomendadas: no se especifican modelos concretos; la model card menciona GPUs NVIDIA soportadas en Linux y el uso de `flash-linear-attention==0.5.2` para los kernels optimizados empleados en las mediciones.
- GPU de consumo: no disponible de forma explicita; con 4,5 GiB de pico el modelo entra en tarjetas de gama media con al menos 6 GB de VRAM, aunque no se ha validado en cada plataforma.
- Despliegue: el paquete incluye un punto de entrada Python (`premize_table.py`) con un paso `--fetch-only` que descarga los archivos fijados del base desde Hugging Face. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Requisitos de entorno: Python 3.12, entorno aislado con PyTorch y CUDA compatibles, `trust_remote_code=True` para la implementacion custom D3, verificacion con `sha256sum -c FROZEN.sha256` y varios GB de disco para el base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Memoria pico | Examen independiente (240) | Prueba de estres (150) | Seguimientos internos (240) | Licencia |
|---|---:|---:|---:|---:|---:|---|
| PreMize Table 2B | 2B (base) + LoRA | 4,5 GiB | 202 | 115 | 176 | Apache 2.0 |
| D3-nano 2B (base) | 2B | 4,4 GiB | 181 | 94 | 126 | No disponible |
| D3-mini 4B | 4B | 8,8 GiB | 225 | 134 | 168 | No disponible |

La model card recomienda PreMize Table 2B cuando la memoria es ajustada y hay revision humana; con el doble de memoria, D3-mini 4B obtiene mejores resultados en las dos pruebas independientes en tailandes.

## Limitaciones y advertencias

- Todas las pruebas publicadas usan tablas sinteticas y no se ha completado una revision por hablantes nativos.
- En listas de candidatos construidas a partir de informes reales en tailandes el rendimiento empeora: las respuestas erroneas cuando ninguna celda coincide pasan de 11 a 15 de 35 tras el entrenamiento.
- El modo conservador aumenta las respuestas NONE en preguntas respondibles (45 de 150 frente a 12), lo que puede requerir revision humana frecuente.
- Una puntuacion del modelo es una preferencia, no un hecho verificado: nunca debe aprobar un importe sin que una persona compruebe el documento fuente.
- Cargar solo el adaptador PEFT omite parte del modelo; es obligatorio usar el punto de entrada Python incluido.
- El paquete no incluye el base completo, el lector de PDF, el indice de busqueda, el resolvedor de documentos ni los datos de entrenamiento.
- Uso de `trust_remote_code=True`: conviene revisar el codigo upstream y ejecutar en un proceso aislado.
- No se ha validado en todas las plataformas ni con una descarga limpia en cada arquitectura.
- Cobertura linguistica limitada a tailandes e ingles; no se documentan sesgos especificos.
- Riesgo de alucinacion en el sentido de seleccionar una celda incorrecta cuando ninguna coincide, documentado en los resultados sobre informes reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AGIcafet/PreMize-Table-2B
- Modelo base D3-nano 2B: https://huggingface.co/vllm-sr/d3-nano
- Modelo D3-mini 4B: https://huggingface.co/vllm-sr/d3-mini
- Sitio del autor: https://agicafet.com
- Guia en tailandes: GUIDE-TH.md (en el repositorio del modelo)
- Diagnostico publico reproducible: bench/README.md (en el repositorio del modelo)
