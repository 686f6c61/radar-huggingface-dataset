# asm3515/Llama-3.2-1B-imdb-full

## Resumen

Llama-3.2-1B-imdb-full es un ajuste fino completo del modelo base meta-llama/Llama-3.2-1B, publicado por el autor asm3515 en Hugging Face. Su proposito es concreto: clasificar el sentimiento de resenas cinematograficas completas en ingles, devolviendo `LABEL_0` para negativo y `LABEL_1` para positivo. El modelo se ha entrenado sobre el dataset stanfordnlp/imdb y se distribuye como un modelo de text-classification listo para usar con la libreria transformers.

El interes de esta ficha no radica en el rendimiento bruto, sino en su contexto de investigacion. Este checkpoint proviene de una tesis de maestria en Purdue University y de un articulo presentado en IEEE SoutheastCon 2026 sobre si el ajuste fino con parametros eficientes (LoRA) hace a los modelos mas vulnerables a ataques adversarios. El modelo sirve como punto de comparacion de ajuste fino completo frente a variantes LoRA, y sus resultados de robustez adversarial (tasas de exito de ataque de TextBugger y BAE) son el dato mas relevante para investigadores de seguridad en NLP.

Con 1.235.818.496 parametros, una ventana de contexto que el autor recorta a 512 tokens en sus evaluaciones y una licencia Llama 3.2 Community, es un modelo ligero y facil de desplegar, pero su utilidad practica queda acotada a clasificacion binaria de sentimiento en ingles y a experimentos de robustez.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2, modelo base meta-llama/Llama-3.2-1B) |
| Parametros totales | 1.235.818.496 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; las evaluaciones del autor truncan el texto a 512 tokens |
| Tipos de cuantizacion | no disponible (los pesos se publican en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | ingles (en); entrenado solo con resenas en ingles |
| Licencia | Llama 3.2 Community License (llama3.2) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-1B, un transformer decoder-only de 1.235.818.496 parametros. Sobre esa base se ha realizado un ajuste fino completo (full fine-tuning) para la tarea de clasificacion de sentimiento, adaptando la cabeza de salida a dos etiquetas: `LABEL_0` (negativo) y `LABEL_1` (positivo). El autor indica que se trata de un entrenamiento de ajuste completo, no de un adaptador LoRA, y que el checkpoint forma parte del conjunto experimental de su tesis sobre robustez de metodos PEFT frente a ataques adversarios.

Los datos de entrenamiento proceden del dataset stanfordnlp/imdb. Los hiperparametros concretos no se guardaron con el modelo: el autor senala que su tesis lista 3 epocas, learning rate 3e-5, batch size 32, optimizador AdamW y weight decay 0.01 como ajustes compartidos, pero advierte que las ejecuciones individuales pueden diferir. No se documenta el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO (no disponibles). La innovacion tecnica del trabajo no esta en la arquitectura, sino en el protocolo de evaluacion adversarial: se ataca el modelo con TextBugger y BAE para medir la tasa de exito de los ataques sobre respuestas correctas.

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) sobre resenas de peliculas en ingles.
- Procesamiento de resenas completas, truncadas a 512 tokens en las evaluaciones del autor.
- Integracion directa con el pipeline `text-classification` de transformers.
- Compatibilidad con text-embeddings-inference y endpoints compatibles, segun los tags del Hub.
- No soporta generacion de texto abierta, tool calling, agentes ni razonamiento multi-paso: la cabeza esta ajustada a clasificacion.
- Sin capacidades multilingues declaradas: solo ingles.
- Sin capacidades de vision ni audio.
- Uso como objeto de estudio en evaluacion de robustez adversarial (ataques TextBugger y BAE).

## Casos de uso

- Analisis de sentimiento en resenas de peliculas: el modelo clasifica resenas largas en ingles con una accuracy reportada del 93,6% en el test de IMDB, por lo que es adecuado para moderacion o agregacion de opiniones en plataformas cinematograficas.
- Investigacion en robustez adversarial: es el punto de comparacion de ajuste fino completo frente a LoRA en el estudio del autor; se usaria como baseline para medir tasas de exito de ataques como TextBugger y BAE.
- Reproducibilidad de resultados academicos: al estar publicado el checkpoint y las tablas en GitHub, permite reproducir los experimentos de la tesis y del articulo de IEEE SoutheastCon 2026.
- Clasificacion por lotes de resenas en pipelines de datos: con 1,2B de parametros y safetensors, se puede cargar en transformers y ejecutar inferencia offline sobre el dataset IMDB completo (25.000 ejemplos de test) para validar metricas.
- Deteccion de sentimiento en prototipos de analisis de opinion en ingles: util como componente de un pipeline mayor donde solo se necesite una etiqueta binaria y no generacion de texto.
- Evaluacion de tecnicas de defensa adversarial: al conocer las tasas de exito de ataque del modelo, sirve como referencia para comparar defensas como preprocesado, deteccion de perturbaciones o entrenamiento adversarial aplicado a modelos PEFT.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo en el model-index de la model card:

| Tarea | Dataset | Split | Metrica | Valor |
|---|---|---|---|---|
| text-classification | IMDB (stanfordnlp/imdb) | test | Accuracy | 0,936 |
| text-classification | IMDB (stanfordnlp/imdb) | test | Macro F1 | 0,9359 |

El autor indica que la medicion se realizo en diciembre de 2026 sobre este mismo upload, con el conjunto completo de 25.000 ejemplos de test y el texto truncado a 512 tokens.

Resultados de robustez adversarial declarados en la tesis (no re-ejecutados sobre este upload):

| Ataque | Tasa de exito (cambio de respuesta correcta) |
|---|---|
| TextBugger | 96,8 % |
| BAE | 67,8 % |

Hallazgo principal del trabajo: en 54 comparaciones directas entre ajuste fino completo y LoRA, el primero fue mejor en 27, LoRA en 26 y hubo un empate; los ataques fuertes rompen ambos tipos de modelo. No hay otros benchmarks publicados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en safetensors de 1.235.818.496 parametros, aproximadamente 2,5 GB en fp16 y alrededor de 5 GB en fp32; el tamano del repositorio es de 5,0 GB, lo que sugiere pesos en fp32 o la inclusion de ficheros adicionales.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM (RTX 3060/4060, RTX 4090) para fp16 con margen; en fp32 caben en tarjetas de 16 GB o superiores. Para inferencia por lotes de resenas de 512 tokens en produccion se recomienda A100 o H100.
- Compatibilidad con GPU de consumo: si, cabe en GPU de consumo; en codificacion de 8 bits o cuantizacion no documentada (no disponible), bastaria una GPU de 4-6 GB. No hay pruebas documentadas para CPU, aunque el modelo es lo bastante pequeno para ejecutarse en CPU con latencias mayores.
- Opciones de despliegue: transformers (pipeline `text-classification`), text-embeddings-inference y endpoints compatibles segun los tags del Hub; no se documentan configuraciones para vLLM, llama.cpp, Ollama ni TGI, aunque el formato safetensors es compatible con vLLM y TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-1B-imdb-full | 1.235.818.496 | no disponible; 512 tokens en evaluacion | IMDB test: accuracy 0,936, Macro F1 0,9359 | Llama 3.2 Community | Hugging Face, publico |
| meta-llama/Llama-3.2-1B (base) | 1.235.818.496 | contexto nativo de Llama 3.2 (no detallado en la ficha) | No clasificador; sin ajuste en IMDB | Llama 3.2 Community | Hugging Face |
| Variantes LoRA de Llama 3.2 1B en IMDB | 1,2B mas adaptadores | no disponible | En el estudio del autor, 26 victorias LoRA frente a 27 de full fine-tuning en 54 tests | Diversas | No disponibles en la informacion proporcionada |

No se dispone de datos de otros modelos de clasificacion de sentimiento como referencia en la informacion proporcionada.

## Limitaciones y advertencias

- Vulnerabilidad adversarial documentada: TextBugger consigue cambiar la respuesta correcta en el 96,8% de los casos y BAE en el 67,8%. El autor advierte explicitamente que no debe usarse donde alguien pueda intentar enganarlo sin proteccion adicional.
- Sesgos: el autor indica que el modelo se construyo para investigacion y no se ha comprobado si presenta sesgos.
- Riesgo de alucinacion: limitado para una cabeza de clasificacion binaria, pero al ser un ajuste sobre un modelo generativo no se descarta un comportamiento inestable fuera de la distribucion de resenas de IMDB.
- Alcance de dominio: entrenado solo con resenas de peliculas en ingles; se espera un rendimiento inferior en otros textos, otros dominios u otros idiomas.
- Truncado a 512 tokens: las evaluaciones del autor cortan el texto en 512 tokens, por lo que resenas mas largas pueden perder informacion relevante.
- Licencia: Llama 3.2 Community License; cualquier uso comercial debe cumplir sus condiciones, que no se detallan en la informacion disponible.
- Checkpoint de investigacion con 7 descargas y 0 likes; no hay validacion de terceros (los resultados de benchmark estan marcados como no verificados).
- Hiperparametros de entrenamiento no guardados con el modelo; los datos de la tesis son compartidos y pueden no coincidir con esta ejecucion exacta.
- Las tasas de ataque provienen de la tesis y no se han re-ejecutado sobre este upload concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asm3515/Llama-3.2-1B-imdb-full
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B
- Dataset: https://huggingface.co/datasets/stanfordnlp/imdb
- Licencia Llama 3.2 Community: https://www.llama.com/llama3_2/license/
- Articulo IEEE SoutheastCon 2026: https://doi.org/10.1109/SoutheastCon63549.2026.11476532
- Tesis (Purdue University, 2025): https://doi.org/10.25394/PGS.29661128.v1
- Tablas de resultados (GitHub): https://github.com/Asm3515/masters-thesis-peft-adversarial-robustness
- Perfil del autor: https://github.com/Asm3515
- Web del autor: https://www.theasmtheory.com
- LinkedIn del autor: https://linkedin.com/in/ajinkyasmore
