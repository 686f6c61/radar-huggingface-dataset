# minagayid/ELLM1.5

## Resumen

ELLM1.5 (v0.3.1) es un prototipo de investigacion publicado por el usuario minagayid en Hugging Face. Propone una arquitectura recursiva de computo adaptativo con un controlador de tres checkpoints especializados por rol (solver, critic y verifier) y una politica de compuerta de cuatro acciones (`continue`, `accept`, `reject`, `escalate`). El objetivo declarado es explorar como un modelo puede decidir dinamicamente cuantos pasos de recurrencia necesita para resolver una tarea y cuando aceptar o escalar el resultado.

Es importante subrayar que el paquete no contiene pesos entrenados ni tokenizer. El repositorio incluye un wrapper causal-LM inicializado aleatoriamente, el controlador recurrente, utilidades de entrenamiento multiobjetivo, una interfaz de adaptadores independiente del backbone y un registro de evolucion offline. El autor declara explicitamente que no es un checkpoint de Qwen, que no hay evidencia de benchmarks y que no esta listo para despliegue.

La relevancia actual es metodologica mas que practica: documenta un contrato de adaptadores para preservar estado hibrido recurrente, cache KV o metadatos de routing MoE, y separa la adaptacion rapida dentro de tarea (controlador de recurrencia) del aprendizaje continuo lento y auditable (promocion de candidatos con validacion congelada y aprobacion explicita). No sirve como modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con bucle recurrente y computo adaptativo (controlador de tres checkpoints: solver, critic, verifier; router condicionado por tarea y compuerta de cuatro acciones) |
| Parametros totales | No disponible (el repositorio incluye un wrapper pequeno inicializado aleatoriamente; no se publica el recuento) |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (no hay pesos que cuantizar) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible: no se publican pesos; el formato previsto por la API de checkpoints es un directorio con `config.json` y `model.pt` (PyTorch) |

## Arquitectura y entrenamiento

La arquitectura es un LM causal recurrente que ejecuta un bucle de computo adaptativo. En la version 0.3.0 el bucle conserva un ancla de la entrada original para reducir la deriva recurrente. Tres checkpoints especializados por rol generan senales de calidad e incertidumbre, y un router condicionado por tarea pondera su evidencia. La compuerta decide entre cuatro acciones: continuar, aceptar, rechazar o escalar. No puede aceptar antes del numero minimo de iteraciones, bajo incertidumbre alta ni sin convergencia; si se agota el presupuesto de computo sin una aceptacion segura, escala.

El repositorio incluye un motor de entrenamiento multiobjetivo con perdida de salida intermedia, supervision opcional de checkpoints y compuerta, perdida de calibracion de incertidumbre, regularizacion de estabilidad y regularizacion de deriva del ancla. El contrato de adaptadores es independiente del backbone para permitir modulos especificos de Qwen que preserven estado recurrente hibrido, estado multimodal, cache KV o metadatos de routing MoE. El `SelfEvolutionController` registra resultados de tareas y genera candidatos de politica offline reproducibles; no actualiza pesos en inferencia y la promocion de candidatos exige comparacion con una validacion congelada, comprobaciones de regresion, nueva version/hash y aprobacion explicita.

No hay datos de entrenamiento: el modelo no esta entrenado. El autor precisa que iteraciones extra aumentan el computo, no crean parametros nuevos ni demuestran equivalencia con modelos de 2,7 billones de parametros.

## Capacidades

- No dispone de capacidades de generacion util: el wrapper causal-LM esta inicializado aleatoriamente y no hay checkpoint entrenado publicado.
- Inferencia por defecto solo para comprobaciones de forma: un forward con `torch.zeros((1, 8), dtype=torch.long)` devuelve logits de forma `(1, 8, 32000)` (vocabulario de 32000 tokens en la configuracion por defecto).
- API de serializacion y carga de checkpoints (`ELLM15Generator.save_checkpoint`) y CLI de despliegue `ellm15` con subcomandos de salud y generacion.
- Decodificacion greedy protegida: la generacion se niega a ejecutarse si no se carga explicitamente un checkpoint entrenado.
- Politica de control de computo con cuatro acciones (continuar, aceptar, rechazar, escalar) y reglas de seguridad (minimo de iteraciones, umbral de incertidumbre, convergencia).
- Registro de evolucion offline con candidatos de politica reproducibles y flujo de aprobacion.
- Interfaz de adaptadores independiente del backbone (contrato extensible a estado recurrente hibrido, multimodal, cache KV y routing MoE).
- Tool calling, function calling, agentes, razonamiento multi-paso y soporte multilingue: no disponibles, al no existir pesos entrenados.

## Casos de uso

- Banco de pruebas de investigacion sobre computo adaptativo: sirve para instrumentar el bucle recurrente, medir el numero de iteraciones frente a la tasa de aceptacion y estudiar el coste computacional de escalar frente a reintentar, usando el controlador ya implementado.
- Desarrollo de politicas de enrutado y compuerta: el contrato de tres checkpoints (solver, critic, verifier) mas router condicionado por tarea permite experimentar con ponderacion de evidencia y calibrar umbrales de incertidumbre antes de trasladar el diseno a un backbone entrenado.
- Aprendizaje continuo auditable: `SelfEvolutionController` registra resultados y propone candidatos de politica offline con validacion congelada, checks de regresion y hash de version, lo que permite disenar pipelines de mejora trazable sin modificar pesos durante la inferencia.
- Integracion con backbones Qwen: los adaptadores estan pensados para no aplanar estado hibrido recurrente, cache KV ni metadatos de routing MoE, de modo que se puede ensayar la integracion sobre Qwen3-8B o Qwen3-30B-A3B sin reescribir el contrato.
- Verificacion en integracion continua: `ellm15 health` devuelve `{"service": "ellm15", "status": "ok", "trained_weights_required": true}`, apto como sonda de disponibilidad en pipelines que deban distinguir entre paquete instalado y checkpoint entrenado cargado.
- Generacion protegida en pruebas de regresion: el comportamiento de rechazo explicito ("no trained checkpoint loaded") evita emitir tokens aleatorios y facilita tests de seguridad en empaquetado y despliegue.
- Estudio de deriva recurrente: la regularizacion de deriva del ancla y la comparacion de logits en iteraciones sucesivas permiten medir experimentalmente el efecto de las anclas sobre la estabilidad del bucle.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor declara explicitamente que el repositorio no contiene evidencia de benchmarks ni deteccion de correccion calibrada.

## Requisitos de hardware

- No hay estimacion de VRAM util: al no existir pesos entrenados publicados, no se puede calcular memoria de inferencia real.
- Un forward de prueba con la configuracion por defecto (lote 1, secuencia 8, vocabulario 32000) se ha verificado en CPU con PyTorch 2.14.1+cpu el 2026-12-16; cualquier CPU x86-64 moderna es suficiente para esa comprobacion.
- GPU recomendadas: no disponible. El paquete es PyTorch puro y podria ejecutarse en cualquier GPU compatible con PyTorch, pero no hay modelo entrenado que evaluar.
- Cabida en GPU de consumo (RTX 4090, RTX 3060, etc.): no aplica por ausencia de pesos.
- Opciones de despliegue: el paquete expone la CLI `ellm15` (`ellm15 health`, `ellm15 generate <checkpoint-dir> <token-id>`) e instalacion con `pip install -e .`; no hay integraciones con vLLM, llama.cpp, Ollama ni TGI, ni convertidores a GGUF.
- Latencia y throughput: no disponibles.
- El autor advierte que aumentar el numero de iteraciones del bucle incrementa el coste de computo sin anadir parametros aprendidos.

## Comparativa con modelos similares

No disponible. El autor indica explicitamente que ELLM1.5 no es un checkpoint de Qwen ni afirma equivalencia funcional con Qwen3-8B, Qwen3-30B-A3B u otros modelos de referencia; sin pesos entrenados ni benchmarks no existe una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El modelo no esta entrenado: los tags incluyen `not-trained`, `no-pretrained-weights` y `not-ready-for-deployment`.
- No se publican pesos ni tokenizer en el repositorio (tamano de repo 0.0 GB); `ellm15 generate` lanza `FileNotFoundError` sin un checkpoint y se niega a generar si no hay checkpoint entrenado cargado.
- No hay integraciones de capas ni de cache para Qwen3-8B, Qwen3-30B-A3B ni para el modelo "Qwen3.8-27B" mencionado en la model card; las compuertas no estan entrenadas y la deteccion de correccion no esta calibrada.
- No existe un estudiante destilado de 4-8 GB pese a mencionarse como trabajo futuro.
- El propio autor rechaza la equivalencia con modelos de 2,7 billones de parametros: las iteraciones extra anaden computo, no capacidad aprendida.
- Ausencia total de evaluacion en benchmarks, de idiomas declarados y de datos de entrenamiento.
- Riesgo de alucinacion: irrelevante en el estado actual porque no hay generacion funcional; en el momento en que se use con pesos entrenados, la calibracion de incertidumbre debera validarse antes de confiar en la compuerta.
- Licencia Apache-2.0: permisiva para uso comercial, aunque el estado no entrenado del paquete limita cualquier uso en produccion.
- Las senales de router y compuerta dependen de checkpoints especializados por rol no entrenados, por lo que los umbrales actuales son heuristicas sin validar.
- La "autoevolucion" no modifica pesos en inferencia; cualquier promocion de candidato exige validacion congelada, regresion, versionado y aprobacion, lo que implica un proceso manual adicional.

## Enlaces

- Hugging Face: https://huggingface.co/minagayid/ELLM1.5
- Documentacion de despliegue citada en la model card: `DEPLOYMENT.md` (dentro del repositorio de la model card)
- Licencia: `LICENSE` (Apache-2.0) dentro del repositorio de la model card
