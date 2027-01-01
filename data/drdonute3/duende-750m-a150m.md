# DrDonute3/duende-750m-a150m

## Resumen

Duende-750M-A150M es un modelo de lenguaje de arquitectura Mixture of Experts (MoE) entrenado desde cero por el usuario DrDonute3 y publicado en Hugging Face bajo el identificador `DrDonute3/duende-750m-a150m`. El modelo se presenta como un experimento de preentrenamiento propio con etiquetas de razonamiento y soporte declarado de portugues e ingles, con 769,09 millones de parametros totales y 157,51 millones activos por token.

El modelo es relevante como caso de estudio de entrenamiento from-scratch y de arquitecturas MoE pequenas, pero la propia model card indica que el entrenamiento apenas alcanzo 10.354.688 tokens unicos de preentrenamiento frente al objetivo declarado de 1.000 millones, sin datos de SFT, y con una mejor loss de validacion de 44,193. Esto sitúa al modelo en una fase muy temprana de desarrollo, no en un estado util para aplicaciones de produccion.

El repositorio ocupa 6,2 GB y fue creado y actualizado el 31 de diciembre de 2026. No consta licencia especificada, no tiene descargas ni likes, y el pipeline de inferencia no esta declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer segun la etiqueta moe de la model card |
| Parametros totales | 769.090.560 (769,09M) |
| Parametros activos | 157.508.608 (157,51M) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Portugues (pt) e ingles (en) |
| Licencia | no disponible |
| Formato de pesos | no disponible (repo de 6,2 GB, sin formato declarado) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de tipo Mixture of Experts con 769,09 millones de parametros totales y 157,51 millones activos por token. La model card etiqueta el modelo como "moe" y "from-scratch", y menciona el soporte de "reasoning", aunque no se detalla la configuracion concreta de expertos, la funcion de enrutamiento ni el numero de capas.

El entrenamiento se realizo desde cero en una unica sesion, segun consta en la model card. Se registraron 10.354.688 tokens unicos de preentrenamiento frente a un objetivo de 1.000 millones, y 0 tokens de SFT (pensamiento y herramientas). La mejor loss de validacion en datos reservados fue de 44,193. No se documentan datos sobre RLHF, DPO, composicion del dataset ni innovaciones tecnicas adicionales.

## Capacidades

- Generacion de texto basica, sujeto al estado muy temprano del entrenamiento.
- Capacidades multilingues limitadas a portugues e ingles segun las etiquetas del repositorio.
- Soporte declarado de razonamiento mediante la etiqueta reasoning de la model card, aunque no hay evidencia de entrenamiento especifico para ello (0 tokens SFT).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documentan capacidades de vision, audio ni modo de pensamiento.

## Casos de uso

Dado el estado actual del modelo (loss de validacion de 44,193 y solo ~10 millones de tokens de preentrenamiento), los casos de uso practicos son muy limitados. Los escenarios realistas son de investigacion y experimentacion:

- Estudio de arquitecturas MoE pequenas: el modelo sirve como referencia para comparar tecnicas de enrutamiento y configuracion de expertos con 157,51 millones de parametros activos.
- Reproduccion de experimentos from-scratch: el autor documenta el proceso de entrenamiento desde cero, util para quienes investigan pipelines de preentrenamiento de bajo presupuesto.
- Exploracion de fallos de entrenamiento: la loss de 44,193 y la ausencia de SFT permiten estudiar curvas de aprendizaje incompletas y detectar problemas de convergencia.
- Base para experimentos de entrenamiento continuado: investigadores podrian reanudar el preentrenamiento con mas datos para evaluar el efecto de escalar el corpus hasta el objetivo de 1.000 millones de tokens.
- Analisis comparativo de eficiencia: los 6,2 GB del repositorio y los 157,51 millones de activos permiten medir requisitos de memoria de un MoE de este tamano.
- Evaluacion academica de multilingüismo pt/en: permite testear el comportamiento de un modelo entrenado desde cero con etiquetas declaradas en portugues e ingles.

No se recomienda su uso en atencion al cliente, generacion de codigo, agentes, tool calling ni ninguna aplicacion donde se espere texto coherente en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica publicada por el autor es la mejor loss de validacion en datos reservados (held-out): 44,193, junto con el registro de 10.354.688 tokens unicos de preentrenamiento y 0 tokens SFT.

## Requisitos de hardware

- VRAM estimada: no disponible por cuantizacion, pero con 769,09 millones de parametros totales se situa en torno a 1,5-3 GB en cuantizacion de 16 bits o 8 bits, y en torno a 0,5-1 GB en cuantizacion de 4 bits; los datos de precision de los pesos no se declaran.
- GPU recomendadas: no disponible; el tamano permitiria inferencia en GPU consumer como RTX 3060, RTX 4090 o similares en cuantizacion baja.
- Cabe en GPU consumer: probablemente si, en cuantizaciones de 8 o 4 bits, segun el tamano de parametros; no hay confirmacion oficial.
- Opciones de despliegue: no disponible; el formato de pesos no esta declarado, por lo que no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| Duende-750M-A150M | 769,09M | 157,51M | no disponible | no disponible | fases iniciales, loss 44,193 |
| Alternativas MoE pequenas tipo Mixtral/o equivalente | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible |
| Alternativas from-scratch de ~750M | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con modelos comparables. La informacion proporcionada no incluye resultados de benchmarks ni especificaciones de contexto y licencia que permitan contraste con alternativas.

## Limitaciones y advertencias

- Estado de entrenamiento muy temprano: 10.354.688 tokens unicos de preentrenamiento frente a un objetivo declarado de 1.000 millones, lo que representa aproximadamente el 1% del objetivo.
- Sin SFT: 0 tokens de SFT (pensamiento y herramientas), por lo que no hay alineacion demostrada ni capacidad de tool calling.
- Loss de validacion extremadamente alta (44,193), indicativa de un modelo no convergido y con generacion probablemente incoherente.
- Sesgos conocidos: no documentados, pero esperables en un modelo con corpus minimo y solo dos idiomas declarados.
- Riesgo de alucinacion: muy alto, dada la ausencia de entrenamiento con datos de calidad y de etapas de alineacion.
- Idiomas limitados a portugues e ingles; no hay soporte de castellano.
- Restricciones de licencia: licencia no disponible, por lo que no se puede asumir uso comercial.
- Formato de pesos no declarado: puede afectar la compatibilidad con frameworks de inferencia.
- Una unica sesion de entrenamiento documentada, sin garantias de reproducibilidad.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha; no hay evidencia de uso ni de validacion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/DrDonute3/duende-750m-a150m
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
