# kvenanzi/payapp-reader-0.8b-rewards

## Resumen

`payapp-reader-0.8b-rewards` es un conjunto de nueve adaptadores LoRA publicados por el usuario kvenanzi sobre el modelo base `kvenanzi/payapp-reader-0.8b`, un modelo multimodal de 0,8B de parámetros orientado a la lectura de paginas de justificacion de pagos (pay applications) del sector de la construccion. No es un modelo autonomo: requiere cargar el modelo base y aplicar el adaptador mediante PEFT. La model card indica explicitamente que el modelo base necesario es el de kvenanzi y no el Qwen original del que deriva.

El experimento compara tres funciones de recompensa entrenadas con GRPO durante 200 pasos sobre 178 paginas publicas reales sin etiquetas: recompensar que las cuatro sumas de la pagina cuadren en la respuesta (runs C0, C1, C2), la misma recompensa ponderada por la proporcion de cifras que Tesseract tambien leyo en la pagina (runs D0, D1, D2), y un control que solo premia JSON valido con nueve cifras (runs E0, E1, E2). El digito del sufijo es la semilla. La pregunta de investigacion es si recompensar aritmetica consistente mejora la lectura real o solo la invencion de cifras plausibles; la evaluacion sobre 77 paginas de 44 contratistas no permite distinguir claramente los runs C del modelo antes del entrenamiento por recompensa.

El interes practico es acotado pero real: muestra el efecto medible de recompensas verificables sobre la extraccion estructurada de documentos financieros, y advierte de que un premio de coherencia aritmetica no garantiza fidelidad al documento (los runs E, que no premian sumas, degradan la lectura exacta hasta un 94,2% en la semilla 2).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (PEFT) sobre el modelo base multimodal `kvenanzi/payapp-reader-0.8b`; arquitectura interna del base no disponible |
| Parametros totales | 0,8B en el modelo base; rango y numero de matrices LoRA no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el repo aporta bfloat16 como tipo de carga en el ejemplo) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT, libreria `peft`); tamano del repo 0,5 GB |

## Arquitectura y entrenamiento

El artefacto publicado no son pesos completos sino nueve subcarpetas de adaptadores LoRA (C0–C2, D0–D2, E0–E2) sobre `kvenanzi/payapp-reader-0.8b`, cargado con `AutoModelForImageTextToText` en bfloat16 y envuelto con `PeftModel`. La parte ligada al entrenamiento es GRPO (Group Relative Policy Optimization) implementado con TRL: 200 pasos por run, sin datos etiquetados, sobre 178 paginas publicas reales. Cada sufijo numerico corresponde a una semilla distinta, y los ajustes e historial de cada ejecucion estan en `training_log.json`, que no aparece listado en los metadatos disponibles.

Las tres funciones de recompensa definen el diseno experimental. La familia C premia la proporcion de las cuatro sumas de la pagina que se mantienen consistentes en la respuesta extraida. La familia D aplica la misma recompensa multiplicada por la proporcion de cifras que Tesseract tambien reconocio en la pagina, es decir, ancla la recompensa a una segunda fuente de lectura. La familia E es un control que solo exige JSON valido con nueve cifras. No se menciona en la informacion disponible si el entrenamiento empleo vision, audio u otra modalidad, ni la composicion del dataset mas alla del numero de paginas y contratistas.

## Capacidades

- Extraccion de datos estructurados de paginas de justificacion de pagos: la salida esperada es JSON con nueve cifras.
- Lectura multimodal de documentos de obra (a traves del modelo base `payapp-reader-0.8b`; tipos de entrada exactos no disponibles).
- Razonamiento aritmetico restringido a la verificacion de las cuatro sumas de la pagina.
- Capacidad de comparacion de su salida frente a Tesseract (relevante en la familia D, donde la recompensa depende de esa coincidencia).
- Soporte de tool calling, agentes, modo de razonamiento explicito y audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Licencia Apache 2.0, que permite uso comercial y modificacion con atribucion.

## Casos de uso

- Extraccion de cifras de pay applications en flujos de control de costes: cargar el modelo base y el adaptador D0 o D1, que obtuvieron 98,6% de lecturas exactas en la evaluacion, para convertir paginas escaneadas en JSON con nueve importes; la coincidencia con Tesseract actua como señal de confianza.
- Validacion de coherencia aritmetica en facturacion de obra: usar los runs C para comprobar que las cuatro sumas del documento cuadran en la salida generada antes de pasar los importes a un ERP.
- Investigacion sobre recompensas verificables en RL: reproducir el diseno experimental (C frente a D frente a E, tres semillas) con `training_log.json` para medir si las recompensas de plausibilidad aritmetica inducen invencion de cifras.
- Filtrado de paginas con OCR deficiente: emplear la familia D como discriminador indirecto de calidad de OCR, ya que puntua la coincidencia entre la lectura del modelo y la de Tesseract.
- Generacion de datos sinteticos supervisados: usar E0/E1/E2 para producir JSON valido con nueve cifras que sirva de base a un conjunto con anotacion humana posterior.
- Evaluacion comparativa de adaptadores: el diseno con semillas permite estimar varianza entre ejecuciones, util para decidir si la mejora de un adaptador supera el ruido (la model card reporta una desviacion relevante en E, con 94,2% en la semilla 2).

## Benchmarks y rendimiento

Evaluacion propia publicada en la model card sobre 77 paginas publicas reales de 44 contratistas, promediando tres semillas:

| Configuracion | Cifras leidas exactamente | Rango al 95% |
|---|---|---|
| Antes del entrenamiento por recompensa (modelo base) | 97,8% | 96,6% a 98,9% |
| C (recompensa de sumas) | 98,2% | 97,3% a 99,0% |
| D (sumas ponderadas por coincidencia con Tesseract) | 98,6% | 97,6% a 99,3% |
| E (control: JSON valido con nueve cifras) | 96,5% | 94,9% a 97,9% |

La model card indica que C no se distingue estadisticamente del modelo antes del entrenamiento por recompensa, y que los runs E presentan gran dispersion entre semillas (la semilla 2 lee un 94,2% exacto).

Resultados de MMLU, HumanEval, GSM8K u otros benchmarks estandar: no se han publicado en la informacion disponible.

## Requisitos de hardware

- Inferencia con el adaptador en bfloat16: el tamano del repo es 0,5 GB y el modelo base tiene 0,8B de parametros, de modo que la inferencia cabe holgadamente en una GPU de consumo; los requisitos exactos de VRAM dependen del modelo base y no estan disponibles.
- GPU sugeridas: cualquier GPU de consumo moderna con al menos 8 GB de VRAM es candidata razonable para un modelo de 0,8B en bfloat16, aunque la cifra no se confirma en la informacion disponible.
- Opciones de despliegue: `transformers` con `AutoModelForImageTextToText` y `peft` (`PeftModel.from_pretrained` con `subfolder`); despliegue en vLLM, llama.cpp, Ollama o TGI: no disponible para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `kvenanzi/payapp-reader-0.8b` (base) | 0,8B | no disponible | 97,8% de cifras exactas en el conjunto propio | no disponible | Hugging Face |
| `payapp-reader-0.8b-rewards` (D) | 0,8B + LoRA | no disponible | 98,6% (97,6%–99,3%) | Apache 2.0 | Hugging Face |
| `payapp-reader-0.8b-rewards` (C) | 0,8B + LoRA | no disponible | 98,2% (97,3%–99,0%) | Apache 2.0 | Hugging Face |
| `payapp-reader-0.8b-rewards` (E) | 0,8B + LoRA | no disponible | 96,5% (94,9%–97,9%) | Apache 2.0 | Hugging Face |

Otros modelos comparables de extraccion documental o similares al Qwen original no se detallan en la informacion disponible.

## Limitaciones y advertencias

- El adaptador no funciona sin el modelo base `kvenanzi/payapp-reader-0.8b`; la model card advierte de que no valido con el Qwen original.
- No se demostro que la recompensa de coherencia aritmetica mejore la lectura: C es indistinguible del modelo previo al entrenamiento, y el autor plantea como cuestion abierta si la recompensa induce invencion de cifras en lugar de lectura fiel.
- La evaluacion se limita a 77 paginas de 44 contratistas y 178 paginas de entrenamiento: muestra pequena para generalizar a otros formatos de documento o a otros sectores.
- Solo se declara ingles; el rendimiento en documentos en castellano no esta evaluado.
- El repo no registra descargas ni likes y no tiene pipeline asignado, por lo que no hay validacion de terceros.
- Licencia Apache 2.0 sin restricciones de uso comercial, pero el modelo base debe verificarse por separado.
- Riesgo de alucinacion en cifras no cuantificado; el rango del 95% de las metricas ronda dos puntos porcentuales, de modo que las diferencias entre variantes pueden estar dentro del ruido.
- No se proporcionan datos de contexto maximo, cuantizaciones ni despliegue en servidores de inferencia de alto rendimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kvenanzi/payapp-reader-0.8b-rewards
- Modelo base: https://huggingface.co/kvenanzi/payapp-reader-0.8b
- Papers, blogs, repositorios de codigo o demos adicionales: no disponibles en la informacion proporcionada.
