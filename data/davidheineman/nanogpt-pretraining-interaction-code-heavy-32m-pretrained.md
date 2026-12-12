# davidheineman/nanogpt-pretraining-interaction-code-heavy-32m-pretrained

## Resumen

NanoGPT code-heavy pretrained es un checkpoint de un modelo de lenguaje de 32 millones de parametros, entrenado con la arquitectura NanoGPT sobre una mezcla de datos con alta proporcion de codigo. Lo publica davidheineman como el inicializador exacto (32M de parametros, 30 TPP, tokens por parametro) utilizado en una comparativa de cuatro tareas downstream dentro de un estudio sobre interaccion entre preentrenamiento y aprendizaje por refuerzo. No es un modelo pensado para uso general, sino un artefacto de investigacion reproducible.

El modelo se distribuye en formato PyTorch (checkpoint con las claves `config` y `model`) y debe cargarse con el `model.py` incluido en el repositorio o mediante la funcion `tiny_rl.training.sampling.load_model` del paquete de entrenamiento congelado. Su relevancia es metodologica: permite reproducir exactamente el punto de partida de los experimentos del autor y auditar las curvas de entrenamiento y los paneles de evaluacion fijos publicados junto con el dataset asociado.

La informacion disponible es muy limitada: la model card no detalla composicion del dataset, licencia, idiomas ni resultados de benchmarks. El repositorio ocupa 0,1 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo NanoGPT (GPT-2) |
| Parametros totales | 32 millones (32M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en precision de entrenamiento, presumiblemente fp32/fp16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | checkpoint PyTorch (claves `config` y `model`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de tipo GPT, siguiendo la implementacion NanoGPT de Andrej Karpathy. El modelo tiene 32 millones de parametros y fue preentrenado con un presupuesto de 30 tokens por parametro (TPP), lo que situa el volumen de entrenamiento en aproximadamente 960 millones de tokens, coherente con la practica habitual en modelos de este tamano. La model card lo describe como "code-heavy", es decir, con una mezcla de datos sesgada hacia codigo, aunque no se especifica la composicion exacta del corpus ni si hubo fases de RLHF, DPO o ajuste supervisado.

El checkpoint es el inicializador congelado de una comparativa de cuatro tareas downstream en un estudio sobre la interaccion entre preentrenamiento y aprendizaje por refuerzo. El autor publica el trainer congelado, los paneles de evaluacion fijos y las curvas crudas en el dataset `davidheineman/nanogpt-pretraining-interaction`, lo que permite reproducir el entrenamiento y las evaluaciones. No se documentan innovaciones tecnicas adicionales (atencion lineal, decodificacion especulativa, etc.).

## Capacidades

- Generacion de texto autoregresiva basica, limitada por el tamano de 32M de parametros.
- Generacion de codigo, favorecida por el sesgo "code-heavy" del corpus de preentrenamiento.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles.
- No se documentan modos especiales (thinking, vision, audio).
- Uso previsto como inicializador para experimentos de investigacion y fine-tuning, no como modelo de proposito general.

## Casos de uso

- Reproduccion de experimentos: cargar el checkpoint con el `model.py` incluido o con `tiny_rl.training.sampling.load_model` para replicar exactamente el punto de partida de la comparativa de cuatro tareas downstream del autor.
- Investigacion sobre preentrenamiento y RL: usar el modelo como inicializador congelado en estudios que analicen como la mezcla de datos (code-heavy frente a otras) afecta al aprendizaje por refuerzo posterior.
- Fine-tuning en tareas de codigo a pequena escala: al estar sesgado hacia codigo, sirve como base para experimentos de ajuste en tareas de generacion o completado de codigo con recursos minimos.
- Docencia y formacion: modelo de 32M de parametros que cabe en cualquier GPU consumer y permite ensenar el ciclo completo de preentrenamiento, evaluacion y ajuste sin infraestructura costosa.
- Auditoria de curvas de entrenamiento: combinado con el dataset asociado, permite verificar las curvas crudas y los paneles de evaluacion fijos publicados por el autor.
- Baseline en comparativas academicas: punto de referencia reproducible para medir el efecto de cambios en datos o en el algoritmo de entrenamiento sobre un modelo pequeno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (32M de parametros ocupan unos 128 MB en fp32 y unos 64 MB en fp16), sin contar activaciones ni cache KV.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es suficiente; tambien es viable en CPU para inferencia.
- Cabe holgadamente en GPU consumer.
- Opciones de despliegue: carga directa con PyTorch usando el `model.py` del repositorio o el paquete `tiny_rl`; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, y al no publicarse pesos en GGUF no es directamente compatible con llama.cpp sin conversion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NanoGPT code-heavy 32M pretrained | 32M | no disponible | no disponible | Hugging Face (checkpoint PyTorch) |
| GPT-2 small (OpenAI) | 124M | 1024 tokens | MIT | Hugging Face, ampliamente soportado |
| NanoGPT (Karpathy, referencia) | configurable (~10M-124M) | configurable | MIT (codigo) | GitHub, requiere entrenamiento propio |
| SmolLM-135M (Hugging Face) | 135M | 2048 tokens | Apache 2.0 | Hugging Face, formatos multiples |

La comparativa es orientativa: el checkpoint de davidheineman es un artefacto de investigacion sin licencia declarada ni soporte de ecosistema, mientras que las alternativas son modelos con licencia clara y herramientas de despliegue consolidadas. No se dispone de datos de rendimiento para comparar calidad.

## Limitaciones y advertencias

- La licencia no esta declarada, lo que impide determinar si el uso comercial esta permitido; debe contactarse con el autor antes de cualquier uso en produccion.
- Modelo de 32M de parametros: la calidad de generacion sera muy inferior a la de modelos actuales y no es adecuado para tareas de usuario final.
- Riesgo elevado de alucinacion y de generar codigo incorrecto o inseguro, dado el tamano y la falta de evaluaciones publicadas.
- No se documentan sesgos, idiomas soportados ni composicion del dataset, por lo que no es posible evaluar riesgos de sesgo.
- Longitud de contexto no documentada; no debe asumirse una ventana larga.
- Formato de pesos no estandar (checkpoint PyTorch con claves `config` y `model`), lo que requiere el codigo del autor para cargarlo.
- Sin descargas ni validacion comunitaria en el momento de la consulta; no hay evidencia externa de su comportamiento.
- Uso previsto exclusivamente de investigacion y reproduccion; no apto para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davidheineman/nanogpt-pretraining-interaction-code-heavy-32m-pretrained
- Dataset asociado: https://huggingface.co/datasets/davidheineman/nanogpt-pretraining-interaction
- NanoGPT (implementacion de referencia de Andrej Karpathy): https://github.com/karpathy/nanoGPT
