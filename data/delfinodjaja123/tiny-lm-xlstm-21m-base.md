# delfinodjaja123/Tiny-LM-xLSTM-21M-base

## Resumen

Tiny-LM-xLSTM-21M-base es un modelo de lenguaje de aproximadamente 21,76 millones de parametros construido con una arquitectura xLSTM (bloques mLSTM) y entrenado desde cero por el usuario delfinodjaja123 sobre unos 1000 millones de tokens del corpus ecreeth/1b-smollm-corpus. Se trata de un experimento de escala muy pequena: cinco bloques, cuatro cabezas de atencion y un tamano de embedding de 512, con un vocabulario propio de 16 384 tokens y una ventana de contexto de solo 512 tokens. El entrenamiento se realizo en una unica GPU de portatil RTX 5050.

El modelo es de tipo base: no esta afinado para instrucciones ni para conversacion, por lo que su funcion es continuar texto a partir de un prompt. Su interes no reside en el rendimiento absoluto, sino en servir como referencia reproducible de una arquitectura recurrente-lineal (xLSTM) a escala minima, comparable con el modelo hermano de 50M del mismo autor que emplea identicos datos, tokenizador y configuracion de entrenamiento.

Es relevante ahora porque las arquitecturas xLSTM se presentan como alternativas a los transformers clasicos para modelado de secuencias, y disponer de un checkpoint abierto de 21M permite estudiar su comportamiento, coste y limitaciones en hardware de consumo sin grandes inversiones. La licencia Apache 2.0 facilita su reutilizacion y experimentacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | xLSTM (bloques mLSTM), 5 bloques, 4 cabezas, embedding de 512 |
| Parametros totales | 21,76 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo implementa una xLSTM con cinco bloques mLSTM, cuatro cabezas y una dimension de embedding de 512, con un vocabulario personalizado de 16 384 tokens mas uno. Se entrena desde cero, sin inicializacion a partir de otro modelo, sobre aproximadamente 1000 millones de tokens extraidos de ecreeth/1b-smollm-corpus. El autor indica que el 50M utiliza los mismos datos, tokenizador y configuracion de entrenamiento, lo que permite una comparacion controlada del efecto de la escala.

Un detalle tecnico importante es que el modelo no implementa cache KV: cada token nuevo reprocesa todo el contexto, lo que encarece la generacion y la hace notablemente lenta en comparacion con un transformer con cache. No se documentan fases de RLHF, DPO ni ajuste por instrucciones; es un modelo base puro. Tampoco se especifican detalles sobre la composicion exacta del dataset ni sobre el numero de pasos o la tasa de aprendizaje empleados.

## Capacidades

- Generacion de texto por continuacion de prompt (modelo base, no chat).
- Modelado de lenguaje en ingles con vocabulario propio de 16 384 tokens.
- Capacidad limitada de razonamiento linguistico basico, reflejada en tareas como BLiMP.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni razonamiento multi-paso.
- Multilingue: no; solo ingles.
- Sin modo thinking, vision ni audio.
- Sin cache KV, lo que condiciona su uso interactivo.

## Casos de uso

- Experimentacion academica con arquitecturas xLSTM: sirve para estudiar el comportamiento de bloques mLSTM a escala minima, comparando curvas de perdida y resultados con el modelo de 50M del mismo autor bajo identico setup.
- Pruebas de tokenizadores personalizados: al incluir un tokenizador propio de 16 384 tokens, permite evaluar el impacto del vocabulario en tareas de continuacion de texto en ingles.
- Generacion de texto de relleno en prototipos: util para poblar interfaces o pipelines de demostracion donde no se requiere calidad factual, dado su bajo coste de ejecucion.
- Benchmarking de infraestructura: su tamano reducido (repo de 0,1 GB) lo hace adecuado para validar flujos de `transformers` 5, carga con `trust_remote_code` y scripts de inferencia en entornos de CI.
- Educacion y divulgacion: ejemplo didactico de entrenamiento desde cero en una GPU de consumo (RTX 5050 de portatil) con 1000 millones de tokens.
- Investigacion sobre limitaciones de contexto: su ventana de 512 tokens y la ausencia de cache KV permiten medir el coste de reprocesar contexto en generacion autoregresiva.
- Comparacion controlada de escalado: junto al modelo de 50M, permite analizar como varian BLiMP, PIQA o LAMBADA al multiplicar por algo mas de dos los parametros.

## Benchmarks y rendimiento

Resultados zero-shot con lm-eval y un wrapper personalizado, comparando el modelo de 21M con el de 50M del mismo autor (precision en %):

| Tarea | 21M | 50M |
|---|---|---|
| BLiMP | 72,0 | 75,0 |
| HellaSwag | 27,5 | 27,7 |
| PIQA | 57,8 | 60,7 |
| ARC-Easy | 41,1 | 47,1 |
| WinoGrande | 50,2 | 50,8 |
| LAMBADA | 12,7 | 20,1 |
| BoolQ | 49,4 | 56,7 |
| SciQ | 67,0 | 73,4 |

| Metrica adicional | 21M | 50M |
|---|---|---|
| HellaSwag acc_norm | 27,8 | 29,2 |
| PIQA acc_norm | 57,9 | 60,0 |
| ARC-Easy acc_norm | 38,0 | 41,7 |
| SciQ acc_norm | 58,2 | 62,7 |
| LAMBADA perplejidad (menor es mejor) | 420,0 | 148,4 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 21,76M de parametros (unos 87 MB de pesos); el repo completo ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU moderna con al menos 1-2 GB de VRAM; el propio autor lo entreno en una RTX 5050 de portatil.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo actual e incluso en CPU para pruebas.
- Opciones de despliegue: `transformers` 5 con `AutoModelForCausalLM` y `trust_remote_code=True`, o el `inference.py` incluido en el repo. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al no haber pesos GGUF no es directamente compatible con llama.cpp/Ollama.
- Latencia y throughput: no disponibles de forma numerica; el autor advierte que la generacion es lenta por la ausencia de cache KV, ya que cada token reprocesa el contexto completo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Notas |
|---|---|---|---|---|---|
| Tiny-LM-xLSTM-21M-base | 21,76 M | 512 | xLSTM (mLSTM) | Apache 2.0 | Modelo base en ingles, sin cache KV |
| Tiny-LM-xLSTM-50M-base | no disponible (aprox. 50 M por el nombre) | no disponible | xLSTM | Apache 2.0 | Mismo autor, datos y setup; mejores resultados en todas las tareas reportadas |
| Alternativas de tamano similar (p. ej. modelos tipo TinyStories o SmolLM de escala reducida) | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

## Limitaciones y advertencias

- Alucinacion frecuente: el autor advierte que a menudo afirma cosas falsas y no debe usarse para datos factuales.
- Bucles repetitivos, especialmente con decodificacion greedy.
- Rendimiento cercano al azar en HellaSwag y WinoGrande, y BoolQ por debajo de la linea base de responder siempre "si".
- Solo ingles, sin ajuste por instrucciones y sin evaluacion de seguridad.
- Sin cache KV: la generacion es lenta y el coste crece con la longitud del contexto.
- Contexto muy corto (512 tokens); `model.generate()` no lo limita, por lo que hay que controlar manualmente prompt mas tokens nuevos.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio; conviene revisarlo antes en produccion.
- Licencia Apache 2.0 permite uso comercial, pero la calidad del modelo hace inviable su uso en produccion real sin un afinado sustancial.
- No hay cuantizaciones oficiales ni pesos GGUF publicados.

## Enlaces

- Hugging Face: https://huggingface.co/delfinodjaja123/Tiny-LM-xLSTM-21M-base
- Dataset de entrenamiento: https://huggingface.co/datasets/ecreeth/1b-smollm-corpus
- Modelo hermano de 50M (referenciado en la model card): https://huggingface.co/delfinodjaja123/Tiny-LM-xLSTM-50M-base
