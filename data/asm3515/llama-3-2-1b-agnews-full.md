# asm3515/Llama-3.2-1B-agnews-full

## Resumen
Llama-3.2-1B-agnews-full es un modelo de clasificacion de texto obtenido mediante fine-tuning completo de meta-llama/Llama-3.2-1B sobre el dataset AG News (fancyzhx/ag_news). Lo desarrolla Ajinkya Shekhar More (usuario asm3515) en el marco de su tesis de master en Purdue University y de un articulo publicado en IEEE SoutheastCon 2026 sobre robustez adversarial en metodos de fine-tuning eficiente en parametros.

El modelo resuelve una tarea concreta: clasificar titulares y resumenes de noticias en cuatro categorias (World, Sports, Business, Sci/Tech). Sobre el conjunto de test de AG News (7.600 ejemplos, texto truncado a 512 tokens) declara un 94,74% de accuracy y un Macro F1 de 0,9473, medido en diciembre de 2026 sobre esta misma subida.

Su relevancia es de investigacion: sirve como referencia de fine-tuning completo frente a variantes LoRA en estudios de robustez adversarial. El autor concluye, en 54 comparaciones cara a cara, que el fine-tuning completo gano en 27, LoRA en 26 y hubo un empate, con ataques fuertes capaces de romper ambos enfoques.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 1B), con cabeza de clasificacion de 4 clases |
| Parametros totales | 1.235.822.592 (metadatos del Hub) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card; la evaluacion trunca el texto a 512 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar; el repo ocupa 5,0 GB) |
| Idiomas soportados | ingles (en) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento
El modelo parte del checkpoint base meta-llama/Llama-3.2-1B, un transformer decoder-only de aproximadamente 1,24 mil millones de parametros, y anade una cabeza de clasificacion para las cuatro etiquetas de AG News (LABEL_0 World, LABEL_1 Sports, LABEL_2 Business, LABEL_3 Sci/Tech). El ajuste es un fine-tuning completo de todos los pesos, no un adaptador PEFT, y el autor indica que la relacion con el modelo base es de tipo finetune.

Los datos de entrenamiento son exclusivamente AG News (titulares y resumenes de noticias en ingles). La model card advierte de que la configuracion exacta no se guardo con el modelo: la tesis recoge unos ajustes compartidos de 3 epocas, learning rate 3e-5, batch size 32, optimizador AdamW y weight decay 0,01, pero las ejecuciones individuales pueden diferir. No se documenta uso de RLHF, DPO ni otra fase de alineamiento posterior. La innovacion del trabajo no esta en la arquitectura sino en el protocolo de evaluacion: comparar la vulnerabilidad adversarial de LoRA frente a fine-tuning completo bajo ataques de sustitucion de texto.

## Capacidades
- Clasificacion de texto en 4 categorias de noticias: World, Sports, Business, Sci/Tech.
- Clasificacion de frases cortas al estilo de titulares y resumenes de noticias en ingles.
- Inferencia directa con `pipeline("text-classification")` de transformers y compatibilidad con Text Embeddings Inference y endpoints compatibles.
- No esta documentado el soporte de tool calling, function calling, agentes, razonamiento multi-paso, modo thinking, vision ni audio; la tarea declarada es exclusivamente text-classification.
- Capacidad multilingue no soportada: el modelo declara unicamente ingles.
- Resistencia parcial a perturbaciones: es el objeto de estudio del autor, no una garantia funcional.

## Casos de uso
- Clasificacion de titulares en un lector RSS o agregador: se pasa el titulo y el sumario a la pipeline y se etiqueta cada noticia en una de las cuatro categorias para alimentar la seccion correspondiente.
- Moderacion y enrutado de contenidos informativos: en un buzon de prensa se clasifican los envios entrantes antes de asignarlos aun equipo de redaccion (Internacional, Deportes, Economia, Tecnologia).
- Investigacion en robustez adversarial: laboratorio reproducible para medir la tasa de exito de ataques como TextBugger o BAE sobre un clasificador afinado a partir de Llama 3.2 1B.
- Banco de pruebas de fine-tuning eficiente: comparar esta referencia de fine-tuning completo con variantes LoRA o QLoRA en una misma tarea y mismo conjunto de datos.
- Analitica de tendencias tematicas: procesar en lote varios miles de titulares historicos y agregar la distribucion de temas por dia o por medio.
- Filtrado previo en pipelines de datos: etiquetar corpus de noticias antes de entrenar o evaluar otros modelos, por ejemplo para separar la cobertura de Ciencia y Tecnologia del resto.
- Docencia: ejemplo real de pipeline de transformers para un curso de NLP aplicada, con una tarea de cuatro clases y dependencias minimas.

## Benchmarks y rendimiento
Resultados declarados por el autor en el model-index y en la model card (no verificados por el Hub).

| Conjunto | Ejemplos | Accuracy | Macro F1 |
|---|---|---|---|
| AG News test | 7.600 | 0,9474 | 0,9473 |

Truncado a 512 tokens, medido en diciembre de 2026 sobre esta subida concreta.

Robustez bajo ataque (resultados de la tesis, no reevaluados sobre esta subida; se mide la tasa con la que el ataque consigue cambiar una respuesta correcta, cuanto menor mejor):

| Ataque | Tasa de exito |
|---|---|
| TextBugger | 57,6% |
| BAE | 14,9% |

No hay en la informacion disponible resultados comparativos con otros clasificadores (por ejemplo BERT-base o DeBERTa sobre AG News) ni cifras de MMLU, HumanEval o GSM8K, que no aplican a esta tarea.

## Requisitos de hardware
- Precision completa (fp32): unos 4,9 GB de pesos. En bf16/fp16: unos 2,5 GB.
- En cuantizacion de 8 bits: entorno a 1,3 GB de pesos; en 4 bits, entorno a 0,7-0,8 GB (estimacion a partir del numero de parametros; el autor no publica versiones cuantizadas).
- GPUs recomendadas: una A100, H100, L40S o A10 funciona sin restricciones; en consumer, una RTX 4090 o RTX 3090 lo mueve con holgura en bf16 con batch alto.
- Cabe en GPUs consumer de gama media y baja: RTX 3060 de 12 GB, RTX 4060 de 8 GB e incluso 4-6 GB en 8 bits o 4 bits, para inferencia de un solo ejemplo o lotes pequenos.
- Despliegue: transformers (metodo documentado por el autor), Text Embeddings Inference (el repo incluye el tag `text-embeddings-inference`), endpoints_compatible; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI ni pesos GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se han publicado en la informacion disponible comparaciones numericas de este modelo frente a alternativas. Como referencia contextual de la misma categoria:

| Modelo | Parametros | Contexto | Accuracy en AG News | Licencia |
|---|---|---|---|---|
| Llama-3.2-1B-agnews-full (este) | 1,24 B | no disponible (truncado a 512 tokens) | 94,74% (declarado) | Llama 3.2 Community |
| meta-llama/Llama-3.2-1B (base) | 1,24 B | 128.000 tokens (segun la documentacion de Llama 3.2) | no disponible | Llama 3.2 Community |
| Clasificadores BERT/DeBERTa afinados en AG News | ~0,1-0,4 B | 512 tokens | no disponible en la busqueda | MIT/Apache/varia |

La comparativa de rendimiento frente a clasificadores encoder solo o variantes LoRA no esta disponible en los datos entregados, salvo la conclusion cualitativa del autor: en 54 pruebas, el fine-tuning completo gano en 27, LoRA en 26 y hubo un empate.

## Limitaciones y advertencias
- Vulnerabilidad adversarial documentada: TextBugger consigue invertir el 57,6% de las predicciones correctas y BAE el 14,9%. No debe usarse en entornos donde el texto de entrada pueda ser manipulado a proposito sin capas adicionales de proteccion o deteccion.
- El propio autor advierte de que el modelo se puede enganar con pequenos cambios de redaccion y recomienda no desplegarlo en produccion expuesta sin proteccion extra.
- Entrenado solo con titulares y resumenes de noticias en ingles; el rendimiento caera en otros idiomas, en textos largos de otra naturaleza o en dominios distintos.
- No ha sido auditado para sesgos. Uso previsto por el autor: investigacion.
- Licencia llama3.2: el uso esta cubierto por la Llama 3.2 Community License, con sus condiciones y restricciones (incluida la obligacion de mostrar "Built with Llama"); hay que revisarla antes de cualquier uso comercial.
- La configuracion exacta de entrenamiento no se guardo con el modelo, lo que dificulta reproducir la subida.
- Los resultados de ataques provienen de la tesis y no se han recalculado sobre esta misma subida.
- El numero de descargas (84) y de likes (0) indica un uso muy marginal; no hay soporte comunitario ni mantenimiento garantizado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/asm3515/Llama-3.2-1B-agnews-full
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B
- Dataset AG News: https://huggingface.co/datasets/fancyzhx/ag_news
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Articulo (IEEE SoutheastCon 2026): https://doi.org/10.1109/SoutheastCon63549.2026.11476532
- Tesis (Purdue University): https://doi.org/10.25394/PGS.29661128.v1
- Tablas de resultados (GitHub): https://github.com/Asm3515/masters-thesis-peft-adversarial-robustness
- Perfil del autor: https://www.theasmtheory.com/ · https://github.com/Asm3515 · https://linkedin.com/in/ajinkyasmore
