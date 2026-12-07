# ConstantQJ/finsense-v6

## Resumen

FinSense v6 es un clasificador de sentimiento financiero en ingles publicado por James Kerr (Constant Systems) bajo el identificador ConstantQJ/finsense-v6. Se trata de un ajuste fino de microsoft/deberta-v3-base, un transformer encoder de 184.424.451 parametros, especializado en etiquetar texto financiero corto (titulares de mercado, frases de noticias y publicaciones) en tres clases: negative, neutral y positive.

El modelo resuelve el problema del analisis de sentimiento en dominio financiero, donde los lexicos genericos fallan por la polaridad especifica del vocabulario bursatil. Frente a FinBERT, el ajuste fino reporta mejoras muy marcadas en conjuntos en dominio (98,3 % de accuracy en el split de validacion de noticias financieras de Twitter y 86,7 % en FiQA 2018 task 1), aunque empeora en Financial PhraseBank sobre frases no vistas.

Es relevante por su doble formato de pesos (safetensors y ONNX con logits equivalentes), su firma con ModelSign y su evaluacion reproducible con intervalos bootstrap, lo que facilita su integracion en pipelines de clasificacion de noticias. Su contexto efectivo es limitado: truncamiento a 512 tokens, con evaluacion a 256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-base), ajuste fino para clasificacion de secuencias en 3 clases |
| Parametros totales | 184.424.451 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | truncamiento a 512 tokens; evaluacion realizada a 256 tokens |
| Tipos de cuantizacion | no se incluye fichero cuantizado; el autor menciona un export int8 dinamico con resultados dependientes del runtime |
| Idiomas soportados | en (solo ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors y ONNX (onnx/model.onnx) |

## Arquitectura y entrenamiento

El modelo parte de microsoft/deberta-v3-base, un encoder transformer con atencion desacoplada y embeddings de posicion relativos, y se ajusta como cabecera de clasificacion de tres clases. El entrenamiento uso label smoothing de 0,1. El conjunto de entrenamiento incluyo el subconjunto de acuerdo total de Financial PhraseBank (2.264 frases); el resto de la composicion del dataset no fue registrado por el autor.

No se documenta el uso de RLHF ni DPO, algo esperable en un encoder de clasificacion. La innovacion practica destacable es la equivalencia verificada entre los pesos safetensors y el export ONNX: sobre 604 frases de test, los logits difieren como maximo 0,00002 y todas las etiquetas coinciden (eval/conversion_check.json). El repositorio esta firmado con ModelSign.

## Capacidades

- Clasificacion de sentimiento financiero en tres clases (negative, neutral, positive) sobre texto en ingles.
- Etiquetado de titulares de mercado, frases sueltas de noticias y publicaciones cortas de caracter financiero.
- Inferencia con PyTorch via transformers pipeline o con ONNX Runtime sin dependencia de torch.
- Compatible con text-embeddings-inference y endpoints compatibles segun los tags del repositorio.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un clasificador, no un modelo generativo.
- No dispone de modo thinking, vision ni audio.
- Multilingue: no; solo ingles.

## Casos de uso

- Monitorizacion de titulares bursatiles en tiempo real: clasificar cada titular entrante de un feed RSS o API de noticias en negative/neutral/positive para alimentar un panel de sentimiento de mercado; el modelo esta entrenado para frases cortas como las de los titulares.
- Filtrado previo en pipelines de analisis: descartar o priorizar noticias segun polaridad antes de pasarlas a un LLM generativo, reduciendo coste de inferencia en las noticias neutras.
- Analisis de publicaciones en redes sociales financieras: el modelo rinde especialmente bien en el tipo de texto del split de validacion de noticias financieras de Twitter (98,3 % de accuracy), adecuado para monitorizar foros y cuentas de inversion.
- Clasificacion por lotes de archivos historicos de noticias: al ser un encoder de 184 M de parametros, permite procesar grandes volumenes en CPU o GPU modesta; el export ONNX facilita el despliegue en entornos sin PyTorch.
- Enriquecimiento de datasets para investigacion: etiquetar corpus financieros en ingles para construir conjuntos de entrenamiento o validacion de otros modelos, con la cautela de que el modelo tiende a neutral en prosa larga.
- Alertas operativas en mesa de trading: generar senales de polaridad sobre comunicados y notas de prensa para revision humana, nunca como recomendacion automatica de inversion.
- Clasificacion en entornos edge o sin GPU: el fichero ONNX y el tamano contenido permiten ejecucion en CPU con onnxruntime, util para servicios ligeros de clasificacion.

## Benchmarks y rendimiento

Datos reportados por el autor (accuracy / macro-F1 en porcentaje). FinBERT se evalua sobre las mismas frases como referencia.

| Conjunto de test | Frases | FinSense v6 | FinBERT |
|---|---:|---:|---:|
| Twitter financial news, validation split | 2.388 | 98,3 / 97,9 | 72,5 / 66,8 |
| FiQA 2018 task 1, test split | 150 | 86,7 / 86,9 | 56,7 / 56,2 |
| Financial sentiment eval, 7 idiomas: filas en ingles | 780 | 72,6 / 70,5 | 72,2 / 72,1 |
| Financial PhraseBank, 75 % de acuerdo, frases no vistas | 174 | 88,5 / 85,9 | 93,7 / 92,3 |
| Financial PhraseBank, 66 % de acuerdo, frases no vistas | 293 | 75,1 / 72,5 | 84,3 / 81,1 |
| Financial PhraseBank, 50 % de acuerdo, frases no vistas | 383 | 76,5 / 74,9 | 80,9 / 79,6 |

Notas del autor: las filas de Twitter y FiQA son en dominio (parte del texto pudo estar en el entrenamiento no registrado); de las 2.388 frases de Twitter, 243 comparten un 8-grama con el split de entrenamiento de ese dataset, y sobre las otras 2.145 la accuracy es 98,4. El conjunto de 7 idiomas (Kenpache/financial-sentiment-eval-7lang) es el test independiente, publicado en agosto de 2026, posterior a la construccion del modelo en marzo de 2026. En ese conjunto los errores son mayoritariamente cautos: 87 de 200 negativas y 109 de 223 positivas se etiquetaron como neutral, frente a solo 3 negativas clasificadas como positivas y ninguna positiva como negativa.

## Requisitos de hardware

- VRAM estimada: un encoder de 184 M de parametros en fp32 ocupa aproximadamente 0,75 GB de pesos; en fp16 unos 0,37 GB. Con overhead de activaciones y batch pequeno, la inferencia cabe holgadamente en 2-4 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090, etc.); para alto throughput en servidor, A100 o H100 con lotes grandes.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas; tambien en CPU gracias al export ONNX.
- Opciones de despliegue: transformers pipeline (torch), ONNX Runtime, text-embeddings-inference y endpoints compatibles segun los tags; no se documenta soporte explicito de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor solo reporta que la evaluacion se repitio en Linux aarch64 (onnxruntime 1.24.4) y macOS arm64 (onnxruntime 1.32.0) con resultados identicos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento (referencia) | Disponibilidad |
|---|---|---|---|---|---|
| FinSense v6 | 184,4 M | 512 tokens (eval a 256) | apache-2.0 | 98,3 % Twitter val; 72,6 % eval 7 idiomas (ingles); 88,5 % PhraseBank 75 % no visto | Hugging Face, safetensors y ONNX |
| ProsusAI/finbert | no disponible en la informacion | no disponible | no disponible en la informacion | 72,5 % Twitter val; 72,2 % eval 7 idiomas; 93,7 % PhraseBank 75 % no visto | Hugging Face |
| microsoft/deberta-v3-base | 184,4 M (aprox.) | 512 tokens | no disponible en la informacion | modelo base sin ajuste de sentimiento | Hugging Face |

FinSense v6 supera claramente a FinBERT en texto en dominio (Twitter y FiQA) y practicamente empata en el test independiente de 7 idiomas, pero queda por debajo en Financial PhraseBank sobre frases no vistas, especialmente con umbrales de acuerdo bajos.

## Limitaciones y advertencias

- Solo ingles; cualquier texto en otro idioma no esta soportado.
- Entrada truncada a 512 tokens (la evaluacion uso 256); textos mas largos pierden informacion.
- Entrenado con titulares, frases sueltas y posts cortos: en prosa periodistica larga tiende a clasificar como neutral, como muestra el test independiente.
- El conjunto de entrenamiento mas alla de Financial PhraseBank no fue registrado, por lo que no puede descartarse contaminacion en los resultados en dominio (Twitter, FiQA).
- El conjunto independiente de 7 idiomas no documenta como se asignaron sus etiquetas, lo que limita la interpretacion de esa fila.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de clasificacion erronea; el sesgo hacia neutral puede ocultar senales negativas o positivas reales.
- No proporciona recomendaciones de inversion ni asesoramiento financiero; su uso debe limitarse a clasificacion de polaridad.
- No se incluye fichero cuantizado; el export int8 dinamico mencionado por el autor muestra resultados dependientes del runtime (78,0-78,6 % en algunas combinaciones frente a 98,4 % en otras), por lo que para resultados estables debe usarse el modelo a precision completa.
- Licencia apache-2.0: permite uso comercial, pero debe conservarse la atribucion correspondiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ConstantQJ/finsense-v6
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- FinBERT de referencia: https://huggingface.co/ProsusAI/finbert
- Dataset Financial PhraseBank: https://huggingface.co/datasets/takala/financial_phrasebank
- Dataset de evaluacion independiente: https://huggingface.co/datasets/Kenpache/financial-sentiment-eval-7lang
- Paquete ModelSign: https://pypi.org/project/modelsign/
