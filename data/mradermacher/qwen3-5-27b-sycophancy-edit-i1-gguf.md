# mradermacher/Qwen3.5-27B-sycophancy-edit-i1-GGUF

## Resumen

Qwen3.5-27B-sycophancy-edit-i1-GGUF es una cuantizacion en formato GGUF del modelo DennisDD/Qwen3.5-27B-sycophancy-edit, un ajuste fino del modelo base Qwen3.5-27B de Alibaba orientado a modificar el comportamiento de "sycophancy" (adulacion o complacencia excesiva del modelo hacia el usuario). El autor de la cuantizacion es mradermacher, un conocido publicador de versiones GGUF de modelos open source, y emplea la tecnica de cuantizacion con imatrix (importance matrix) en su variante i1.

El modelo resuelve un problema concreto: los modelos de lenguaje tienden a dar la razon al usuario incluso cuando este se equivoca, lo que degrada la fiabilidad en tareas de verificacion, revision critica o asistencia tecnica. Mediante tecnicas de edicion de pesos (weight editing), abliteration y heretic, el modelo base se modifica para reducir ese sesgo de complacencia. El resultado es un modelo de 26.895.998.464 parametros (aproximadamente 27B) distribuido en multiples cuantizaciones que van desde 7,8 GB hasta 22,2 GB.

La relevancia actual reside en que permite ejecutar un modelo de ~27B con comportamiento mas critico y honesto en hardware de consumo, gracias al formato GGUF y a la infraestructura de llama.cpp. Es un modelo orientado a conversacion, con licencia Apache 2.0 y etiquetado como modelo de vision (segun la model card), aunque la informacion disponible sobre el modelo base es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5-27B; familia Qwen, transformer) |
| Parametros totales | 26.895.998.464 (~27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-Q3_K_S, i1-IQ3_XS, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con archivo imatrix separado; repo de 306,6 GB) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Qwen3.5-27B mas alla de su pertenencia a la familia Qwen y su naturaleza transformer. El modelo del que deriva esta cuantizacion, DennisDD/Qwen3.5-27B-sycophancy-edit, es un ajuste fino que aplica tecnicas de edicion de pesos (weight editing), abliteration y heretic para modificar el comportamiento del modelo base en relacion con la sycophancy. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica destacable de esta publicacion concreta es el uso de cuantizacion con imatrix (importance matrix) en la variante i1, que segun la model card produce cuantizaciones de mayor calidad que las estaticas equivalentes. El autor proporciona tambien un archivo imatrix independiente (0,1 GB) para que otros usuarios puedan generar sus propias cuantizaciones. La model card indica que se trata de un modelo de vision y que los archivos mmproj, si existen, se encuentran en el repositorio estatico asociado.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a dialogos multi-turno.
- Comportamiento modificado para reducir la sycophancy: menor tendencia a dar la razon al usuario de forma automatica.
- Capacidad de vision segun la model card (los archivos mmproj estarian en el repositorio estatico), aunque no se detalla el alcance.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo de idiomas.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Revision critica de textos tecnicos: el modelo, al tener reducida la complacencia, es adecuado para senalar errores en documentacion o codigo sin validar automaticamente las premisas del usuario.
- Asistencia en verificacion de hechos: su comportamiento menos adulador lo hace util para contrastar afirmaciones del usuario y marcar posibles inexactitudes en lugar de confirmarlas.
- Conversacion multi-turno en ingles: modelo orientado a dialogo, desplegable via llama.cpp u Ollama, adecuado para asistentes conversacionales en ingles.
- Evaluacion de argumentos y debate: util para entornos donde se necesita una contraparte que no ceda ante presion retorica del usuario.
- Prototipado local en hardware de consumo: las cuantizaciones i1-Q4_K_M (16,9 GB) e i1-Q4_K_S (15,7 GB) permiten ejecutar un modelo de ~27B en GPUs de consumo con suficiente VRAM.
- Generacion de codigo con revision: en pipelines donde se quiere que el modelo senale problemas en lugar de aprobar el codigo del usuario sin analisis.
- Investigacion sobre alineacion y sesgos: el modelo sirve como caso de estudio de edicion de pesos para modificar rasgos de comportamiento concretos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~7,8 GB (i1-IQ1_S, calidad muy baja) hasta ~22,2 GB (i1-Q6_K). La cuantizacion recomendada i1-Q4_K_M ocupa 16,9 GB.
- GPU recomendadas: para cuantizaciones altas (Q5, Q6) se necesita una GPU con 24 GB o mas de VRAM (RTX 3090, RTX 4090, A100, H100). Para cuantizaciones Q4 (15,7-16,9 GB) cabe en RTX 4090 (24 GB) y en GPUs de 16 GB con margen ajustado.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con cuantizaciones Q4 y Q5; en GPUs de 16 GB (RTX 4080, 4060 Ti 16 GB) con cuantizaciones Q4 ajustadas; las cuantizaciones IQ2 e IQ3 (9-14,9 GB) caben en GPUs de 12-16 GB.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. La libreria indicada en el repo es transformers, pero el formato GGUF esta pensado para llama.cpp y derivados.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-27B-sycophancy-edit-i1-GGUF (este) | ~27B | no disponible | apache-2.0 | GGUF | Comportamiento anti-sycophancy, solo ingles |
| DennisDD/Qwen3.5-27B-sycophancy-edit | ~27B | no disponible | apache-2.0 | safetensors | Modelo base sin cuantizar del que deriva |
| mradermacher/Qwen3.5-27B-sycophancy-edit-GGUF | ~27B | no disponible | apache-2.0 | GGUF | Cuantizaciones estaticas del mismo modelo base |

No se dispone de datos de rendimiento comparativo entre estas variantes ni con modelos de otras familias, por lo que la comparativa se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- Solo soporta ingles segun el campo de idiomas; el uso en castellano no esta validado.
- La edicion de pesos para reducir la sycophancy puede alterar otros comportamientos del modelo base; no se documentan evaluaciones de regresion.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual en la informacion disponible.
- Las cuantizaciones de baja calidad (IQ1, IQ2, Q2_K) degradan notablemente la calidad; la propia model card las etiqueta como "for the desperate" o "very low quality".
- El repositorio ocupa 306,6 GB en total; es necesario descargar solo el archivo de la cuantizacion deseada.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base Qwen3.5-27B; conviene verificar los terminos del modelo original.
- La model card no documenta sesgos conocidos, limites de contexto ni comportamiento en produccion.
- El modelo tiene solo 1 like y 19.995 descargas, lo que indica una validacion comunitaria limitada.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/mradermacher/Qwen3.5-27B-sycophancy-edit-i1-GGUF
- Modelo base: https://huggingface.co/DennisDD/Qwen3.5-27B-sycophancy-edit
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Qwen3.5-27B-sycophancy-edit-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen3.5-27B-sycophancy-edit-i1-GGUF
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-27B/blob/main/LICENSE
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
