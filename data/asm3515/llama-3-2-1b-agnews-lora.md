# asm3515/Llama-3.2-1B-agnews-lora

## Resumen

Llama-3.2-1B-agnews-lora es un adaptador LoRA de rango 8 sobre el modelo base meta-llama/Llama-3.2-1B, desarrollado por asm3515 (Ajinkya Shekhar More) en el marco de su tesis de master en la Universidad de Purdue. Convierte el modelo generativo Llama 3.2 1B en un clasificador de texto de 4 clases para categorizar titulares y resumenes de noticias segun el dataset AG News (World, Sports, Business, Sci/Tech).

El adaptador resuelve una tarea concreta de clasificacion de noticias en ingles con un coste de entrenamiento minimo gracias a PEFT, y se publica como material reproducible de una investigacion sobre si el ajuste fino barato (LoRA) incrementa la vulnerabilidad adversarial frente al ajuste completo. Su relevancia actual es doble: por un lado ofrece un clasificador ligero con un 94,54 % de accuracy y un Macro F1 de 0,9453 en el split de test de AG News; por otro, documenta tasas de exito de ataque (BAE del 10,4 %) y una comparativa de 54 pruebas frente a ajuste completo, lo que lo hace util como referencia para estudiar robustez adversarial en modelos PEFT.

Es un modelo de investigacion en ingles, sin verificacion de sesgos, cuyo uso queda sujeto a la licencia Llama 3.2 Community License y que requiere acceso previo al modelo base en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 1B) con adaptador LoRA (rango 8, alpha 32, dropout 0,1) sobre las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj`; cabecera de clasificacion de secuencia con 4 etiquetas |
| Parametros totales | No disponible (adaptador LoRA de rango 8 sobre un base de 1.000 millones de parametros; el tamano exacto del adaptador no se declara) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; la evaluacion se realizo truncando el texto a 512 tokens |
| Tipos de cuantizacion | No disponible (los pesos se publican en safetensors en precision de entrenamiento; no se documentan versiones cuantizadas) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, libreria `peft`); convertible a modelo autonomo mediante `merge_and_unload()` |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-1B, un transformer decoder-only de 1.000 millones de parametros, y le anade un adaptador LoRA de rango 8 con alpha 32 y dropout 0,1 aplicado a las matrices de proyeccion de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`). Sobre el modelo base se instancia una cabecera `AutoModelForSequenceClassification` con `num_labels=4`, lo que transforma el modelo generativo en un clasificador supervisado de 4 clases. El adaptador pesa lo justo para que el repositorio ocupe 0,0 GB en Hugging Face, lo que permite cargarlo sobre el base sin duplicar pesos.

El entrenamiento se realizo sobre el dataset fancyzhx/ag_news (titulares y resumenes de noticias en ingles). Las hiperparametros compartidos de la tesis son 3 epocas, learning rate 3e-5, batch size 32, optimizador AdamW y weight decay 0,01, aunque el autor advierte que las ejecuciones individuales pueden diferir y que estos ajustes no se guardaron con el modelo. No se documenta el volumen exacto de tokens de entrenamiento ni el uso de RLHF o DPO; al tratarse de un adaptador de clasificacion supervisada, el entrenamiento es de tipo supervisado con etiquetas de AG News. La innovacion tecnica principal no esta en la arquitectura sino en el estudio experimental que acompana al modelo: se comparo la robustez adversarial de LoRA frente a ajuste fino completo en 54 pruebas cara a cara, con un resultado de 27 victorias para el ajuste completo, 26 para LoRA y un empate.

## Capacidades

- Clasificacion de texto en 4 clases: `LABEL_0` = World, `LABEL_1` = Sports, `LABEL_2` = Business, `LABEL_3` = Sci/Tech.
- Entrada de titulares y resumenes de noticias en ingles, con truncado a 512 tokens en la evaluacion publicada.
- Salida mediante logits de `AutoModelForSequenceClassification`; la etiqueta predicha es el argmax de los logits.
- Fusion del adaptador en un modelo autonomo mediante `PeftModel.merge_and_unload()`, util para despliegue sin dependencia de PEFT en inferencia.
- Uso como objeto de estudio de robustez adversarial: permite reproducir ataques (por ejemplo BAE) y medir tasas de exito frente a un modelo con ajuste completo.
- No soporta generacion de texto libre, tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento: es exclusivamente un clasificador.
- Capacidad multilingue limitada al ingles; no se declaran otros idiomas.

## Casos de uso

- Clasificacion de noticias en un pipeline de agregacion de contenidos: el modelo recibe titular y resumen y devuelve una de las 4 categorias, con un 94,54 % de accuracy en AG News test. Es adecuado porque el coste de inferencia de un 1B subido con un adaptador de rango 8 es muy bajo y se puede fusionar para servir como modelo unico.
- Etiquetado rapido de corpus de noticias para entrenar o filtrar otros modelos: se usa como clasificador debil o de pre-etiquetado sobre grandes volumenes de articulos en ingles, aprovechando que la ventana de 512 tokens cubre titular y entradilla.
- Investigacion en seguridad de modelos: el adaptador sirve como linea base para reproducir experimentos de adversarial robustness, generar ejemplos adversarios con BAE y comparar tasas de exito frente a un modelo con ajuste completo del mismo base.
- Enrutado tematico en un sistema RAG de noticias: antes de recuperar documentos, el modelo decide si el contenido es World, Sports, Business o Sci/Tech para seleccionar el indice o la fuente adecuada.
- Monitorizacion de menciones de marca en prensa: filtrar articulos de Business y Sci/Tech para alimentar alertas o cuadros de mando, con umbrales de confianza calculados a partir de los logits.
- Docencia y practicas de PEFT: el repositorio y la model card ofrecen un ejemplo minimo y reproducible de como cargar un adaptador LoRA con PEFT y evaluarlo con `merge_and_unload()`, util en cursos de ajuste eficiente de parametros.
- Clasificacion de boletines y resumenes corporativos en ingles: si el texto comparte dominio con noticias (comunicados, notas de prensa), el modelo puede usarse como primera capa de categorizacion, siempre que se validen las tasas de error en el dominio objetivo.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados por terceros):

| Conjunto de test | Ejemplos | Metrica | Valor |
|---|---|---|---|
| AG News test | 7.600 | Accuracy | 94,54 % (0,9454) |
| AG News test | 7.600 | Macro F1 | 0,9453 |

La medicion se realizo en diciembre de 2026 sobre el conjunto completo de test de AG News, truncando el texto a 512 tokens. Segun la model card, los resultados se midieron sobre esta misma subida.

Resultados de robustez adversarial (procedentes de la tesis; el autor indica que no se han vuelto a ejecutar sobre esta subida exacta):

| Ataque | Tasa de exito del ataque (menor es mejor) |
|---|---|
| BAE | 10,4 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con un modelo base de 1.000 millones de parametros en fp16/bf16 se puede estimar aproximadamente 2 GB de pesos mas las activaciones, aunque la informacion proporcionada no incluye mediciones de VRAM.
- GPU recomendadas: no disponible; no se documentan pruebas en A100, H100, RTX 4090 ni otras GPU.
- Cabe en GPU de consumo: si, el modelo base es de 1.000 millones de parametros y el adaptador es de rango 8 (repo de 0,0 GB), por lo que en principio puede ejecutarse en GPU de consumo, aunque no se aportan cifras de VRAM ni nombres de tarjeta concretos.
- Opciones de despliegue: PEFT mas transformers (probado en la model card), fusion con `merge_and_unload()` para servir el modelo combinado; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI. Los pesos se publican como safetensors en PEFT, no como GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en AG News | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-1B-agnews-lora (este modelo) | 1.000 M base + adaptador LoRA rango 8 | No disponible (evaluado a 512 tokens) | 94,54 % accuracy, Macro F1 0,9453 | Llama 3.2 Community License | Hugging Face, requiere acceso al base |
| meta-llama/Llama-3.2-1B (base, sin adaptador) | 1.000 M | No disponible | No disponible | Llama 3.2 Community License | Hugging Face, requiere acceso |
| Clasificadores de texto de tipo encoder de ~100-300 M | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de resultados de clasificacion de AG News para el modelo base ni para modelos encoder comparables, por lo que no es posible establecer una comparativa numerica con alternativas. Cualquier cifra de terceros deberia verificarse externamente.

## Limitaciones y advertencias

- Vulnerabilidad adversarial: la propia investigacion mide un 10,4 % de exito del ataque BAE, es decir, que cambios pequenos de redaccion pueden alterar respuestas correctas. El autor advierte explicitamente de no usarlo donde alguien pueda intentar enganarlo sin proteccion adicional.
- Sesgos: el modelo se construyo para investigacion y no ha sido revisado en cuanto a sesgos.
- Dominio e idioma: entrenado solo con titulares y resumenes de noticias en ingles; se espera un rendimiento inferior en otros textos u otros idiomas.
- Riesgo de alucinacion: no aplica en su uso principal porque la tarea es de clasificacion con 4 etiquetas; sin embargo, la salida es una etiqueta de un modelo generativo adaptado y debe tratarse como una prediccion supervisada, no como un juicio explicado. No se documenta calibracion de la confianza.
- Restricciones de licencia: se rige por la Llama 3.2 Community License y requiere acceso aprobado al modelo base en Hugging Face; el uso comercial esta condicionado a dicha licencia.
- Caveat de reproducibilidad: los ajustes de entrenamiento no se guardaron con el modelo y los resultados de ataque adversario provienen de la tesis, no se han re-ejecutado sobre esta subida concreta.
- Metadatos incompletos: no se documentan longitud de contexto oficial, cuantizaciones soportadas, requisitos de hardware ni latencias. La evaluacion publicada usa truncado a 512 tokens, por lo que textos mas largos quedan fuera de esa medicion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asm3515/Llama-3.2-1B-agnews-lora
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B
- Dataset AG News: https://huggingface.co/datasets/fancyzhx/ag_news
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Paper: https://doi.org/10.1109/SoutheastCon63549.2026.11476532
- Tesis (Purdue University, 2025): https://doi.org/10.25394/PGS.29661128.v1
- Tablas de resultados (GitHub): https://github.com/Asm3515/masters-thesis-peft-adversarial-robustness
- Web del autor: https://www.theasmtheory.com
- GitHub del autor: https://github.com/Asm3515
- LinkedIn del autor: https://linkedin.com/in/ajinkyasmore
