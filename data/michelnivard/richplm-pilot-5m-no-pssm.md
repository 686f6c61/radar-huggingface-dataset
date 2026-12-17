# MichelNivard/RichPLM-Pilot-5M-no-PSSM

## Resumen

RichPLM-Pilot-5M-no-PSSM es un checkpoint de investigacion de un modelo de lenguaje de proteinas (protein language model) desarrollado por Michel Nivard. Se trata de un encoder tipo transformer de solo aminoacidos, con 16 capas, 12 cabezas de atencion y anchura oculta de 768, entrenado con un objetivo de modelado de lenguaje enmascarado (MLM) junto con objetivos auxiliares de estructura y evolucion.

El modelo pertenece a la familia "RichPLM pilot" y esta configurado con seis objetivos de entrenamiento: MLM, 3Di observado, CS219, log-distancia global, log-distancia de largo alcance y error de distancia cuadratica de largo alcance en angstroms. En esta variante concreta ("no-PSSM") se omiten los dos objetivos de perfil evolutivo (PSSM). Todos los objetivos auxiliares se emplean unicamente durante el entrenamiento; en inferencia el modelo es un encoder de aminoacidos.

Es relevante como pieza de un estudio de ablacion sobre representaciones enriquecidas de proteinas: combina senales de estructura (3Di, distancias de C-alfa) y de familia evolutiva (CS219) en un unico encoder, lo que permite evaluar el efecto de cada objetivo sobre la calidad de las representaciones. El checkpoint publicado es el final de la ablacion "second" (sin objetivos de perfil), entrenado con semilla 7 sobre un millon de representantes y continuado con cuatro millones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (MLM) de solo aminoacidos |
| Parametros totales | no disponible (16 capas, 12 cabezas, hidden 768) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch `.pt`) |
| Idiomas soportados | no aplica (secuencias de proteinas) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`ablation/second/final.pt`); tamano del repo 13,3 GB |

## Arquitectura y entrenamiento

El modelo es un transformer encoder con 16 capas, 12 cabezas de atencion y dimension oculta 768, que procesa unicamente la secuencia de aminoacidos. El entrenamiento combina seis objetivos: MLM estandar sobre residuos, prediccion de 3Di observado (alfabeto estructural derivado de Foldseek), prediccion de CS219 (clusters de similitud de secuencia a nivel 219), log-distancia global, log-distancia de largo alcance y error de distancia cuadratica de largo alcance en angstroms. En esta variante se excluyen los dos objetivos de perfil evolutivo (PSSM).

Los datos provienen de los datasets UniRef30 con aminoacidos, 3Di, CS219 y coordenadas C-alfa, y de perfiles evolutivos, ambos publicados por el autor. El pipeline de preparacion muestrea y recorta proteinas, tokeniza residuos y alinea las etiquetas disponibles con las filas seleccionadas. El entrenamiento uso semilla 7, un millon de representantes y una continuacion sobre cuatro millones mas; esta extension no aplico un cribado adicional de similitud de secuencia. La validacion cubre 36.136 sitios enmascarados fijos en 1.302 proteinas.

## Capacidades

- Modelado de lenguaje enmascarado sobre secuencias de aminoacidos (rellenar residuos enmascarados).
- Representaciones contextuales por residuo y por proteina, utiles como features para tareas downstream.
- Prediccion auxiliar (solo durante entrenamiento) de etiquetas estructurales 3Di y de distancias C-alfa; en inferencia el modelo es un encoder de secuencia.
- No soporta tool calling, function calling ni agentes: es un modelo de dominio biologico, no un asistente conversacional.
- No tiene capacidades multilingues ni de vision/audio.
- No dispone de modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Prediccion de estructura auxiliar: usar las representaciones del encoder como entrada a cabezas de prediccion de contacto o distancia C-alfa para anotar proteinas sin estructura experimental, aprovechando que el modelo fue entrenado con objetivos de distancia global y de largo alcance.
- Anotacion funcional por transferencia: extraer embeddings por residuo y por proteina para entrenar clasificadores de familia o funcion sobre proteinas de UniRef30, con la ventaja de que el encoder incorpora senales de CS219 durante el entrenamiento.
- Estudio de ablacion metodologica: comparar este checkpoint "no-PSSM" frente a las variantes con objetivos de perfil evolutivo para cuantificar la contribucion de los perfiles PSSM a las representaciones, usando el panel fijo de 36.136 sitios enmascarados en 1.302 proteinas.
- Filtrado y priorizacion de candidatos: generar embeddings de proteinas candidatas en pipelines de descubrimiento y agruparlas por similitud en el espacio latente para priorizar experimentos.
- Rellenado de residuos en diseno de proteinas: emplear el objetivo MLM para proponer aminoacidos en posiciones enmascaradas de una secuencia dada, como paso inicial de diseno o reparacion de secuencias.
- Investigacion academica reproducible: el autor archiva el codigo fuente del entrenamiento en `source/` y el loader de PyTorch en `model.py`, lo que permite reproducir o extender el experimento con la semilla y los datos documentados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta el panel de validacion (36.136 sitios enmascarados en 1.302 proteinas) y advierte de que las comparaciones deben interpretarse como resultados de una unica semilla sobre ese panel.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo ocupa 13,3 GB y el checkpoint es PyTorch `.pt`, por lo que la huella en memoria depende del numero exacto de parametros (no publicado) y del precision de carga (fp32/fp16/bf16).
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano del checkpoint (13,3 GB de repo), es previsible que requiera GPU con al menos 16-24 GB de VRAM en precision reducida, aunque el dato no esta confirmado.
- Cabe en GPU consumer: no confirmado; el tamano del repo sugiere que podria cargar en GPUs de 24 GB (p. ej. RTX 3090/4090) en fp16, pero no hay dato oficial.
- Opciones de despliegue: el autor indica usar el loader de PyTorch en `model.py` del repositorio RichPLM-HF. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y al ser un encoder de proteinas no es un caso de uso tipico de esos servidores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos de lenguaje de proteinas (por ejemplo, ESM-2, ProtBERT o similares), ni datos de rendimiento que permitan una comparativa rigurosa.

## Limitaciones y advertencias

- Checkpoint de investigacion: el autor indica explicitamente que los checkpoints no han sido validados para uso clinico.
- Resultados de una unica semilla (semilla 7) sobre un panel de validacion fijo; las comparaciones con otras variantes deben interpretarse con esa cautela.
- La extension de entrenamiento sobre cuatro millones adicionales de representantes no aplico cribado adicional de similitud de secuencia, lo que puede introducir sesgos en la distribucion de datos.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Contexto maximo no documentado; secuencias muy largas pueden requerir truncado o estrategias de ventana.
- Modelo de dominio biologico: no es un asistente general, no soporta tool calling ni agentes, y no debe usarse para tareas fuera de proteinas.
- Riesgo de alucinacion en el sentido de predicciones estructurales o funcionales no verificadas: cualquier salida debe validarse experimentalmente o con herramientas independientes.

## Enlaces

- Hugging Face: https://huggingface.co/MichelNivard/RichPLM-Pilot-5M-no-PSSM
- Repositorio de codigo: https://github.com/MichelNivard/RichPLM-HF
- Dataset UniRef30 aminoacidos, 3Di, CS219 y C-alfa: https://huggingface.co/datasets/MichelNivard/uniref30-afdb-3di-cs219-ca
- Dataset de perfiles evolutivos: https://huggingface.co/datasets/MichelNivard/uniref30-evolutionary-profiles
