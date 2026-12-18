# dsmarinina/llm-course-hw3-lora

## Resumen

`dsmarinina/llm-course-hw3-lora` es un adaptador LoRA de caracter experimental publicado por el usuario dsmarinina como trabajo de un curso de LLM. No es un modelo base: se trata de un conjunto de matrices de bajo rango entrenadas sobre `OuteAI/Lite-Oute-1-300M-Instruct`, un modelo instruct de 300 millones de parametros de la familia Oute, para convertir la generacion de texto libre en una tarea de clasificacion de sentimiento sobre tuits en ingles con tres etiquetas textuales (`negative`, `neutral`, `positive`).

El adaptador se entreno con el subconjunto `sentiment` del dataset `cardiffnlp/tweet_eval` (45 615 ejemplos de entrenamiento, 2 000 de validacion y 12 284 de test), aplicando matrices LoRA de rango 8 y alpha 16 en las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj` de la atencion, con los pesos originales congelados. El total de parametros entrenables es de 1 003 520, aproximadamente el 0,33 % del modelo base.

Su relevancia es limitada fuera del ambito academico: se trata de una implementacion didactica de LoRA escrita a mano en PyTorch (no en formato PEFT estandar), con resultados modestos (Macro-F1 de 0,50 en test) y una metrica que no es directamente comparable con el Macro-F1 triclasico habitual. Resulta util como ejemplo reproducible de adaptacion eficiente en parametros de un modelo pequeno, no como componente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base OuteAI/Lite-Oute-1-300M-Instruct) con adaptadores LoRA en proyecciones de atencion |
| Parametros totales | No disponible (el modelo base tiene 300M; el adaptador anade 1 003 520 parametros entrenables) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan versiones GGUF ni cuantizadas) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | No disponible |
| Formato de pesos | safetensors, con modulos LoRA personalizados en PyTorch (no PEFT estandar) |

## Arquitectura y entrenamiento

El modelo parte de `OuteAI/Lite-Oute-1-300M-Instruct`, un transformer decoder-only de 300 millones de parametros orientado a instrucciones. Sobre el se insertan adaptadores LoRA en las cuatro proyecciones lineales de la atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`), con rango 8 y alpha 16. Los pesos originales permanecen congelados y solo se actualizan las matrices de bajo rango, lo que reduce el numero de parametros entrenables a 1 003 520 (aproximadamente el 0,33 % del total del modelo base).

El entrenamiento se realizo durante 3 epocas con batch size 8, optimizador AdamW y learning rate 1e-3 sobre el subconjunto `sentiment` de `cardiffnlp/tweet_eval`. La tarea se plantea como generacion de texto: el modelo produce una de las etiquetas `negative`, `neutral` o `positive` en lugar de usar una cabeza de clasificacion dedicada. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion adicionales, ni el numero total de tokens vistos durante el entrenamiento.

Una particularidad tecnica relevante es que los adaptadores se implementaron como modulos PyTorch propios, no en el formato estandar de PEFT, por lo que la carga con `AutoModelForCausalLM.from_pretrained()` no garantiza la reconstruccion correcta del checkpoint sin el codigo de dichos modulos.

## Capacidades

- Clasificacion de sentimiento en ingles sobre texto corto de tipo tuit, con salida en forma de etiqueta textual (`negative`, `neutral`, `positive`).
- Generacion de texto condicionada por instrucciones, heredada del modelo base instruct.
- Conversacion de un solo turno orientada a la tarea de clasificacion; no se documenta soporte multi-turno robusto.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento explicito (etiquetas think) ni capacidades de vision o audio.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Analisis de sentimiento en redes sociales: el adaptador clasifica tuits en ingles en tres categorias, aprovechando el entrenamiento directo sobre `tweet_eval` y su formato de salida textual facil de parsear.
- Prototipado academico de LoRA: sirve como referencia reproducible para estudiar el impacto de rango, alpha y proyecciones objetivo en un modelo de 300M, dado que el codigo de adaptadores es propio y esta documentado.
- Filtrado de menciones en cuadros de mando: se puede integrar en un pipeline que etiquete menciones de marca en ingles y agregue conteos por polaridad, siempre que se acepte la precision limitada del modelo.
- Experimentos de eficiencia en parametros: con 1 003 520 parametros entrenables (0,33 % del modelo), es un caso practico para comparar coste de entrenamiento frente a fine-tuning completo en entornos con recursos reducidos.
- Evaluacion comparativa de metodos de adaptacion: el autor publica un experimento paralelo DoRA-style (`dsmarinina/llm-course-hw3-dora`), lo que permite estudiar diferencias metodologicas aunque los datos de entrenamiento no sean identicos.
- Docencia y formacion: como ejemplo de implementacion manual de LoRA en PyTorch sin depender de PEFT, resulta util en cursos y talleres sobre adaptacion eficiente de LLM.

## Benchmarks y rendimiento

| Evaluacion | Macro-F1 |
|---|---:|
| Modelo base, test | 0,12 |
| Modelo tras LoRA, test | 0,50 |
| Mejor valor en validation | 0,5026 |

Nota del autor: el evaluador del cuaderno asigna las etiquetas no reconocidas a una cuarta clase adicional, por lo que estos valores no equivalen a un Macro-F1 triclasico estandar. El experimento DoRA-style asociado uso un volumen distinto de datos de entrenamiento, por lo que la comparacion directa de F1 no es valida.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el modelo base tiene 300M de parametros, pero no se documentan requisitos concretos.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del modelo base de 300M, aunque no se aportan mediciones.
- Opciones de despliegue: la libreria indicada es `transformers`, pero los adaptadores no estan en formato PEFT estandar y requieren el codigo de modulos personalizados del autor; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dsmarinina/llm-course-hw3-lora | Adaptador de 1 003 520 parametros sobre base de 300M | No disponible | Macro-F1 0,50 en test (metrica no estandar) | No disponible | Hugging Face |
| OuteAI/Lite-Oute-1-300M-Instruct | 300M | No disponible | Macro-F1 0,12 en la misma evaluacion | No disponible | Hugging Face |
| dsmarinina/llm-course-hw3-dora | Adaptador DoRA-style sobre el mismo base | No disponible | No comparable (datos de entrenamiento distintos) | No disponible | Hugging Face |

No se dispone de comparativas con modelos de clasificacion de sentimiento especializados (por ejemplo, variantes de RoBERTa ajustadas sobre `tweet_eval`) en la informacion proporcionada.

## Limitaciones y advertencias

- El Macro-F1 reportado (0,50) no es directamente comparable con el Macro-F1 triclasico estandar, porque el evaluador introduce una cuarta clase para etiquetas no reconocidas.
- La licencia no esta declarada, lo que impide confirmar si se permite uso comercial del adaptador o del modelo base.
- Los adaptadores usan modulos PyTorch propios y no el formato PEFT estandar; cargar el checkpoint con `AutoModelForCausalLM.from_pretrained()` puede no reconstruir correctamente el modelo.
- El modelo esta entrenado unicamente en ingles y sobre texto corto de tipo tuit; su generalizacion a otros dominios o idiomas no esta evaluada.
- El modelo base tiene 300M de parametros, por lo que su capacidad de razonamiento y su robustez frente a entradas ambiguas son limitadas.
- Riesgo de alucinacion en generacion libre: aunque la tarea objetivo es la clasificacion, la salida es texto generado y puede producir etiquetas fuera de las tres esperadas.
- No se documentan sesgos especificos, pero el entrenamiento sobre `tweet_eval` puede heredar sesgos del corpus de tuits en ingles.
- No hay evidencia de soporte de tool calling, agentes ni contexto largo; no debe asumirse para integraciones en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/dsmarinina/llm-course-hw3-lora
- Modelo base: https://huggingface.co/OuteAI/Lite-Oute-1-300M-Instruct
- Dataset: https://huggingface.co/datasets/cardiffnlp/tweet_eval
- Experimento DoRA-style relacionado: https://huggingface.co/dsmarinina/llm-course-hw3-dora
