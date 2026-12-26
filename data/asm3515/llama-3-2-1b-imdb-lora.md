# asm3515/Llama-3.2-1B-imdb-lora

## Resumen

Llama-3.2-1B-imdb-lora es un adaptador LoRA (rank 8) sobre el modelo base meta-llama/Llama-3.2-1B, publicado por el investigador Ajinkya Shekhar More (usuario asm3515). Resuelve una tarea concreta: clasificacion binaria de sentimiento (positivo/negativo) sobre resenas completas de peliculas del dataset IMDB. El adaptador se aplica sobre las proyecciones q_proj, k_proj, v_proj y o_proj del transformer.

El modelo es relevante como objeto de estudio academico, no como herramienta de produccion: forma parte de una investigacion sobre si el ajuste fino con parametros eficientes (PEFT) hace a los modelos mas vulnerables a ataques adversariales. Los resultados publicados muestran un 95,52% de accuracy y macro F1 en el conjunto de test de IMDB (25.000 ejemplos), pero tambien tasas de exito de ataque del 89,3% (TextBugger) y 56,6% (BAE), lo que evidencia una fragilidad severa ante variaciones minimas de redaccion.

El modelo se distribuye como adaptador PEFT en formato safetensors, requiere acceso al modelo base de Meta y hereda la licencia Llama 3.2 Community License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 1B) con adaptador LoRA rank 8, alpha 32, dropout 0,1 sobre q_proj, k_proj, v_proj y o_proj; cabeza de clasificacion de 2 clases |
| Parametros totales | No disponible (el adaptador LoRA rank 8 sobre 1B es de pequeno tamano; el modelo base tiene ~1.240 millones de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens en el modelo base; evaluado con truncado a 512 tokens |
| Tipos de cuantizacion | No disponible (formato safetensors en precision original del adaptador; admite cuantizacion via el modelo base) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (adaptador PEFT); el modelo base en safetensors |

## Arquitectura y entrenamiento

El adaptador se monta sobre Llama-3.2-1B, un transformer decoder-only denso de aproximadamente 1.240 millones de parametros. Se entrena como clasificador de secuencias con `AutoModelForSequenceClassification` y `num_labels=2`, donde `LABEL_0` corresponde a sentimiento negativo y `LABEL_1` a positivo. El adaptador LoRA tiene rango 8, alpha 32, dropout 0,1 y se aplica a las proyecciones `k_proj`, `o_proj`, `q_proj` y `v_proj`. Los hiperparametros del entrenamiento no se guardaron con el modelo; la tesis del autor cita como ajustes compartidos 3 epocas, tasa de aprendizaje 3e-5, tamano de batch 32, AdamW y weight decay 0,01, aunque los runs individuales pueden diferir.

Los datos de entrenamiento son el dataset stanfordnlp/imdb (resenas de peliculas en ingles etiquetadas como positivas o negativas). No se ha publicado informacion sobre RLHF, DPO ni composicion ampliada del dataset. La innovacion del trabajo no reside en la arquitectura sino en la evaluacion: el autor mide la robustez adversarial de modelos PEFT frente a ataques de perturbacion textual (TextBugger y BAE). La conclusion principal publicada es que los modelos con LoRA resisten de forma comparable al ajuste fino completo: en 54 pruebas cara a cara, el fine-tuning completo gano en 27, LoRA en 26 y hubo un empate; los ataques fuertes rompen ambos.

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) sobre resenas de peliculas en ingles.
- Procesamiento de resenas completas de longitud larga, evaluado con truncado a 512 tokens.
- Integracion via PEFT sobre el modelo base, con opcion de fusionar adaptador y base mediante `merge_and_unload()`.
- Salida en dos etiquetas: `LABEL_0` (negativo) y `LABEL_1` (positivo).
- No soporta tool calling, generacion de texto libre, agentes, razonamiento multi-paso, vision ni audio.
- No es multilingue: solo ingles.
- Sin modo thinking ni decodificacion especulativa.

## Casos de uso

- Analisis de sentimiento de resenas de cine en investigacion: el modelo ofrece una linea base cuantificada (95,5% de accuracy en IMDB) para comparar tecnicas de ajuste fino o de defensa adversarial.
- Estudio de robustez adversarial: sirve como sujeto de prueba para medir tasas de exito de ataques TextBugger y BAE sobre adaptadores LoRA frente a fine-tuning completo.
- Docencia sobre PEFT: ejemplo minimo y reproducible de adaptacion de un LLM de 1B a una tarea de clasificacion con LoRA rank 8 en pocos pasos de codigo.
- Prototipado academico de clasificadores de texto: pipeline de `transformers` + `peft` en menos de 15 lineas para validar un flujo de clasificacion sobre el dataset IMDB.
- Benchmark interno de cuantizacion: al ejecutarse sobre Llama-3.2-1B, permite medir el impacto de cuantizar el modelo base en la precision del clasificador.
- Analisis de sensibilidad a truncado: util para comparar, sobre las mismas resenas, el efecto de recortar a 512 tokens frente a ventanas mayores del modelo base (hasta 128.000 tokens).
- No es adecuado para atencion al cliente, generacion de codigo, agentes ni aplicaciones de produccion general.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Dataset | Split | Metrica | Valor |
|---|---|---|---|
| IMDB (stanfordnlp/imdb) | test | Accuracy | 0,9552 |
| IMDB (stanfordnlp/imdb) | test | Macro F1 | 0,9552 |

Medido sobre el conjunto completo de 25.000 ejemplos en diciembre de 2026, con texto truncado a 512 tokens (segun la model card).

Robustez adversarial segun la tesis del autor (no re-ejecutado sobre esta subida):

| Ataque | Tasa de exito |
|---|---|
| TextBugger | 89,3% |
| BAE | 56,6% |

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un adaptador sobre Llama-3.2-1B, la huella dominante es el modelo base. En fp16/bf16 ronda los 2,5 GB de pesos mas activaciones; en cuantizacion de 4 bits (GGUF Q4) puede situarse en torno a 1 GB o menos. Datos exactos no disponibles.
- GPU recomendadas: cualquier NVIDIA con >=4 GB de VRAM en fp16; A100, H100, L40S o RTX 4090 son sobredimensionadas para esta carga.
- Cabe en GPU de consumo: si, en RTX 3060 8 GB, RTX 4060, RTX 4090 y similares; tambien en CPU via llama.cpp si se fusiona y cuantiza el modelo.
- Opciones de despliegue: `transformers` + `peft` (metodo oficial de la model card); tras `merge_and_unload()` puede servirse con vLLM, TGI, Ollama o llama.cpp segun formato. Para clasificacion en lote, `transformers` es la via mas directa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy IMDB | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| asm3515/Llama-3.2-1B-imdb-lora | adaptador sobre 1,24B | 128K (base), evaluado a 512 | 95,52% (declarado) | llama3.2 | HF, acceso al base requerido |
| Modelos de sentimiento IMDB clasicos (p. ej. distilbert-base-uncased fine-tuned en SST-2/IMDB) | ~66M | 512 | no disponible en esta ficha | Apache 2.0 / varias | publicos en HF |
| Otras variantes Llama-3.2-1B con LoRA para clasificacion de texto | ~1,24B + adaptador | 128K | no disponible | llama3.2 | varias en HF |

No se dispone de mas datos verificables de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion: aunque la tarea es clasificacion, el modelo puede producir etiquetas erróneas con alta confianza; no hay calibracion publicada.
- Vulnerabilidad adversarial severa: las tasas de exito de TextBugger (89,3%) y BAE (56,6%) indican que pequenos cambios de redaccion alteran la prediccion. No debe usarse en entornos donde un atacante pueda manipular el texto.
- Dominio restringido: entrenado solo con resenas de peliculas en ingles; el rendimiento fuera de ese genero o idioma se degrada.
- Sesgos no evaluados: el autor indica expresamente que no se ha revisado el sesgo del modelo.
- Licencia: Llama 3.2 Community License impone condiciones de uso comercial, umbrales de usuarios mensuales y obligaciones de atribucion; requiere acceso concedido al modelo base en Hugging Face. No es una licencia permisiva tipo Apache o MIT.
- Truncado a 512 tokens en la evaluacion: resenas mas largas pueden verse recortadas; el modelo base admite 128K pero el adaptador se ha evaluado con recortes.
- Modelo de investigacion: 0 descargas y 0 likes en Hugging Face; no hay evidencia de uso en produccion ni de mantenimiento continuado.
- No es un modelo generativo usable: la cabeza de clasificacion sustituye al decodificador de texto.

## Enlaces

- Hugging Face: https://huggingface.co/asm3515/Llama-3.2-1B-imdb-lora
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B
- Dataset IMDB: https://huggingface.co/datasets/stanfordnlp/imdb
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Paper (IEEE SoutheastCon 2026): https://doi.org/10.1109/SoutheastCon63549.2026.11476532
- Tesis (Purdue University, 2025): https://doi.org/10.25394/PGS.29661128.v1
- Repositorio con tablas de resultados: https://github.com/Asm3515/masters-thesis-peft-adversarial-robustness
- Perfil del autor: https://www.theasmtheory.com
- GitHub del autor: https://github.com/Asm3515
- LinkedIn del autor: https://linkedin.com/in/ajinkyasmore
