# mradermacher/Mako-Speed-Qwen4-35B-A3B-BF16-i1-GGUF

## Resumen

Mako-Speed-Qwen4-35B-A3B-BF16-i1-GGUF es una coleccion de cuantizaciones GGUF con calibracion imatrix (metodo i1) generada por mradermacher a partir del modelo SharkQuant/Mako-Speed-Qwen4-35B-A3B-BF16. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) etiquetado como Qwen4, con 35B de parametros nominales y 3B activos por token, distribuido originalmente en BF16 y safetensors. El repositorio ofrece desde cuantizaciones agresivas de ~20 GB (IQ1_S) hasta Q6_K de ~51,8 GB, cubriendo un rango amplio de presupuestos de memoria.

La relevancia de esta publicacion es practica: permite ejecutar un MoE de 35B en hardware de consumo o en servidores con VRAM limitada mediante llama.cpp y derivados, manteniendo un coste de computo por token equivalente al de un modelo de 3B activos. El repositorio incluye ademas el fichero imatrix empleado para calibrar las cuantizaciones, lo que facilita reproducir o generar cuantizaciones propias.

El modelo se publica bajo licencia Apache 2.0, esta orientado a conversacion en ingles y se marca como experimental. Los metadatos del Hub indican 56.376.690.560 parametros totales en los pesos completos del modelo base, un tamano de repositorio de 687,6 GB y un pipeline no especificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), familia Qwen4 (segun etiquetas del autor) |
| Parametros totales | 56.376.690.560 (metadatos del Hub); 35B nominales segun el nombre del modelo |
| Parametros activos | 3B (segun el sufijo A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K; fichero imatrix incluido |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base esta en safetensors/BF16 |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture-of-Experts de la familia Qwen4, con 35B de parametros nominales y aproximadamente 3B activos por token. Esta configuracion reduce el coste de inferencia frente a un modelo denso de tamano equivalente, ya que solo se activa una fraccion de los expertos en cada paso. Los metadatos del Hub reportan 56.376.690.560 parametros en los pesos completos almacenados, cifra superior a los 35B del nombre, lo que sugiere pesos adicionales o un empaquetado con mas tensores de los nominales; no hay informacion disponible que explique la discrepancia.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineamiento. El autor etiqueta el modelo como experimental y conversacional. La model card de esta publicacion no describe innovaciones tecnicas del modelo base, solo el proceso de cuantizacion: cuantizaciones ponderadas con imatrix (metodo i1), generadas a partir del BF16 original. El autor indica que el modelo es de vision y que los ficheros mmproj, si existen, se encuentran en el repositorio estatico enlazado.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta conversational y el campo language del modelo.
- Razonamiento y generacion de codigo: no confirmado explicitamente en la informacion disponible; el etiquetado como Qwen4 sugiere capacidades generales de la familia, pero no hay datos verificables en esta ficha.
- Capacidad multimodal: el autor indica que es un modelo de vision y que los ficheros mmproj estan en el repositorio de cuantizaciones estaticas, aunque no se detalla que tareas visuales soporta.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Modo thinking o etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Ejecucion local en estaciones de trabajo con GPU de consumo: las cuantizaciones i1-Q4_K_M (~36,7 GB) o i1-Q4_K_S (~35,3 GB) permiten cargar el modelo en GPUs de 48 GB o en configuraciones multi-GPU, manteniendo calidad cercana al BF16 con un coste de computo de 3B activos por token.
- Servidores con VRAM muy limitada: las variantes IQ2/IQ3 (22-31 GB) permiten desplegar el modelo en una unica GPU de 24 GB o en CPU con RAM suficiente, a cambio de perdida de calidad; el autor marca IQ1 como opcion "desesperada".
- Prototipado de asistentes conversacionales en ingles: el modelo esta etiquetado como conversacional y su licencia Apache 2.0 permite integrarlo en productos sin restricciones de uso comercial.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye el fichero imatrix y un rango completo de cuantizaciones, lo que permite medir el impacto de cada nivel de cuantizacion en la calidad de salida sobre el mismo modelo base.
- Despliegue en pipelines de inferencia con llama.cpp u Ollama: el formato GGUF es directamente compatible con estas herramientas, lo que simplifica la integracion en entornos de desarrollo y pruebas.
- Experimentacion en investigacion sobre MoE: al tratarse de un modelo experimental con 3B activos, sirve para estudiar el comportamiento de arquitecturas MoE cuantizadas en tareas de generacion de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~20 GB (i1-IQ1_S) y ~52 GB (i1-Q6_K), segun la cuantizacion elegida. La recomendada por el autor, i1-Q4_K_M, ocupa ~36,7 GB.
- GPU recomendadas: para las cuantizaciones Q4/Q5, GPUs de 48 GB (A6000, L40S) o configuraciones multi-GPU; para IQ2/IQ3, una RTX 4090 de 24 GB o una A100 de 40 GB con margen.
- Cabe en GPU de consumo: si, en cuantizaciones IQ2/IQ3 (22-31 GB) en GPUs de 24 GB; las cuantizaciones Q4 o superiores requieren 48 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF; el modelo base en safetensors puede servirse con vLLM o TGI si se dispone de VRAM para BF16.
- Latencia y throughput estimados: no disponible. Al ser un MoE con 3B activos, se espera un throughput superior al de un modelo denso de 35B, pero no hay mediciones publicadas en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mako-Speed-Qwen4-35B-A3B (esta ficha) | 35B nominales, 3B activos | no disponible | Apache 2.0 | GGUF (i1 y estatico) y BF16 |
| Mako-Speed-Qwen4-35B-A3B-BF16-GGUF (cuantizaciones estaticas de mradermacher) | 35B nominales, 3B activos | no disponible | Apache 2.0 | GGUF estatico |
| SharkQuant/Mako-Speed-Qwen4-35B-A3B-BF16 (modelo base) | 35B nominales, 3B activos | no disponible | Apache 2.0 | safetensors BF16 |

No se dispone de datos de rendimiento ni de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo marcado como experimental por el autor: no se garantiza estabilidad ni calidad en produccion.
- Solo soporta ingles segun los metadatos; no hay evidencia de capacidades multilingues.
- Las cuantizaciones IQ1 e IQ2 tienen perdida de calidad significativa; el propio autor las describe como "for the desperate" y "mostly desperate".
- Riesgo de alucinacion: no evaluado en la informacion disponible; al no haber benchmarks publicados, no se puede estimar su fiabilidad.
- La discrepancia entre los 35B nominales y los 56,4B de parametros reportados por el Hub no esta explicada; conviene verificar el modelo base antes de desplegarlo.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es experimental y no se detallan restricciones adicionales del autor original.
- El repositorio ocupa 687,6 GB en total; descargar todas las cuantizaciones no es practico, conviene seleccionar solo la variante necesaria.
- No hay informacion sobre la longitud de contexto soportada, lo que impide planificar casos de uso con ventanas largas.

## Enlaces

- Repositorio GGUF i1: https://huggingface.co/mradermacher/Mako-Speed-Qwen4-35B-A3B-BF16-i1-GGUF
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Mako-Speed-Qwen4-35B-A3B-BF16-GGUF
- Modelo base: https://huggingface.co/SharkQuant/Mako-Speed-Qwen4-35B-A3B-BF16
- Pagina de resumen del autor: https://hf.tst.eu/model#Mako-Speed-Qwen4-35B-A3B-BF16-i1-GGUF
- README de referencia sobre uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
