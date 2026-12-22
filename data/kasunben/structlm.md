# kasunben/StructLM

## Resumen

StructLM (v0.1) es un modelo de lenguaje causal de tipo decoder-only, desarrollado por el usuario de Hugging Face kasunben, entrenado desde cero en PyTorch para traducir peticiones en lenguaje natural a comandos de Bash. Con aproximadamente 4,27 millones de parametros, se posiciona explicitamente como una linea base educativa y un artefacto de investigacion, no como un asistente de linea de comandos listo para produccion.

El modelo emplea una arquitectura propia denominada TinyGPT, con 4 capas, 4 cabezas de atencion, dimension de modelo de 256 y una longitud maxima de secuencia de 256 tokens. Se entreno sobre el conjunto de datos `jiacheng-ye/nl2bash` (9.304 pares unicos, divididos en 8.374 de entrenamiento, 465 de validacion y 465 de prueba) durante 10 epocas en Apple Silicon (MPS), alcanzando una perdida de validacion de 2,5513.

Su relevancia actual es limitada pero clara: sirve como ejemplo reproducible y ligero de un pipeline completo de entrenamiento from-scratch (tokenizador BPE a nivel de byte, arquitectura transformer minima, script de evaluacion y registro de compilacion) para tareas de traduccion de lenguaje natural a comandos. No compite con modelos fundacionales, sino que cubre el nicho de referencia didactica y punto de partida para mejoras iterativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal (TinyGPT, implementacion propia en PyTorch) |
| Parametros totales | ~4,27 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (`max_seq_len=256`) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch `best.pt`; no se documentan versiones GGUF ni cuantizadas) |
| Idiomas soportados | Ingles (prompts en ingles; salida en Bash) |
| Licencia | MIT |
| Formato de pesos | Checkpoint PyTorch (`best.pt`) con `config.json` y `structlm_tokenizer.json`; no es compatible con `transformers.AutoModelForCausalLM` |

Detalles adicionales de configuracion: `d_model=256`, `n_heads=4`, `n_layers=4`, `dropout=0.1`, embeddings atados (tied embeddings). Tokenizador BPE a nivel de byte con vocabulario de 4.096 tokens y 5 tokens especiales (`<|pad|>`, `<|format|>`, `<|input|>`, `<|output|>`, `<|end|>`).

## Arquitectura y entrenamiento

StructLM usa un transformer decoder-only causal de implementacion propia (TinyGPT), con atencion multi-cabeza estandar, 4 capas y dimension oculta de 256. El tokenizador es un BPE a nivel de byte con vocabulario de 4.096 tokens, disenado para cubrir texto en ingles y sintaxis de Bash sin fragmentar en exceso los comandos. La plantilla de prompt es `<|format|>bash<|input|>{nl}<|output|>{cmd}<|end|>`, lo que fija el formato de entrada y salida durante el entrenamiento.

El entrenamiento se realizo desde cero sobre el dataset `jiacheng-ye/nl2bash` (revision Parquet `refs/convert/parquet`), con 9.304 pares unicos divididos en 8.374 de entrenamiento, 465 de validacion y 465 de prueba. Se ejecutaron 10 epocas (2.620 pasos, batch size 32) en Apple Silicon (`mps:0`) durante aproximadamente 11,1 minutos (666,7 s). La perdida de validacion paso de una linea base aleatoria de ~8,38 a 2,5513 en el mejor checkpoint (`best.pt`). No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa; la evaluacion se realizo con decodificacion voraz (greedy).

## Capacidades

- Traduccion de peticiones en lenguaje natural (en ingles) a comandos de Bash de una sola linea.
- Generacion de texto autoregresiva con plantilla estructurada de prompt.
- Cobertura de comandos basicos de shell: se observa una tasa de acierto del 76,99 % en el comando base (primer binario o utilidad, como `find`, `grep` o `df`).
- Salida sintacticamente valida en Bash en el 92,90 % de los casos segun `bash -n` (comprobacion de sintaxis sin ejecucion).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso; no hay contexto multi-turno.
- No dispone de modo de razonamiento (thinking), vision, audio ni otras modalidades.
- Capacidad multilingue limitada al ingles como idioma de entrada.

## Casos de uso

- Linea base educativa para ensenar el ciclo completo de entrenamiento de un LLM: el repositorio incluye scripts de preparacion de datos, entrenamiento, evaluacion y registro de compilacion, lo que permite reproducir el pipeline en hardware modesto (Apple Silicon o una GPU consumer).
- Investigacion sobre traduccion de lenguaje natural a comandos (NL2Bash): sirve como punto de partida para comparar tecnicas de tokenizacion, plantillas de prompt o arquitecturas minimas antes de escalar a modelos mayores.
- Generacion de sugerencias de comandos en entornos de desarrollo con validacion humana obligatoria: dado que el 92,90 % de las salidas son sintacticamente validas, puede usarse como borrador que el desarrollador revisa antes de ejecutar.
- Pruebas de integracion de pipelines de evaluacion: los scripts `evaluate.py` y las metricas documentadas (Exact Match, Base Command Match, validez de sintaxis) permiten validar infraestructura de evaluacion de modelos de codigo.
- Experimentos de destilacion o ajuste fino: al ser un modelo de 4,27 M de parametros con licencia MIT, es viable reentrenarlo o ajustarlo en tareas especificas de shell sin coste de licencia.
- Demostraciones y talleres sobre seguridad en generacion de comandos: el aviso de seguridad de la model card (revisar comandos con `rm`, `chmod`, `chown`, `find -exec` o `| sh`) lo convierte en un caso practico para discutir riesgos de ejecucion automatica.

## Benchmarks y rendimiento

Evaluacion sobre `data/test.jsonl` (465 muestras, decodificacion voraz):

| Metrica | Resultado | Notas |
|---|---|---|
| Exact Match | 7/465 (1,51 %) | Igualdad estricta de cadena frente al comando de referencia |
| Base Command Match | 358/465 (76,99 %) | Coincidencia del primer binario o utilidad (p. ej. `find`, `grep`, `df`) |
| Bash Syntax Valid (`bash -n`) | 432/465 (92,90 %) | Comprobacion de sintaxis sin ejecucion |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La perdida de validacion final fue de 2,5513, frente a ~8,38 de linea base aleatoria.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en precision completa (4,27 M de parametros en float32 equivalen a ~17 MB de pesos, mas overhead de activaciones y tokenizador). El repositorio completo ocupa 0,1 GB.
- GPU recomendadas: no requiere GPU dedicada; el entrenamiento documentado se ejecuto en Apple Silicon (`mps:0`). Cualquier GPU consumer (RTX 3060 o superior) es sobrada; tambien funciona en CPU.
- Cabe en cualquier GPU consumer y en CPU; no es necesario disponer de A100, H100 ni similares.
- Opciones de despliegue: no es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el checkpoint es un `best.pt` de PyTorch con un cargador propio (`TinyGPT` y `TinyGPTConfig` del repositorio de GitHub). El despliegue se realiza cargando el checkpoint en PyTorch y usando el metodo `generate` del modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Dado el tamano (4,27 M de parametros) y la ventana de 256 tokens, la inferencia es muy rapida en CPU y GPU consumer, pero no se documentan cifras concretas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con otros modelos en la informacion proporcionada. Como referencia estructural, se comparan caracteristicas objetivas con alternativas de la misma categoria (modelos pequenos para NL2Bash o generacion de comandos):

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| StructLM v0.1 | ~4,27 M | 256 tokens | MIT | Checkpoint PyTorch propio | Entrenado from-scratch sobre `jiacheng-ye/nl2bash`; Exact Match 1,51 % |
| Alternativas NL2Bash de la literatura | no disponible | no disponible | no disponible | no disponible | No se proporcionan datos comparativos en la informacion disponible |
| Modelos fundacionales pequenos (p. ej. familia de <1B) | no disponible | no disponible | no disponible | no disponible | No se proporcionan datos comparativos en la informacion disponible |

## Limitaciones y advertencias

- Tasa de Exact Match muy baja (1,51 %): las rutas exactas, los estilos de entrecomillado y los pipelines equivalentes divergen con frecuencia de la referencia.
- Deriva de literales y flags: la capacidad reducida provoca cliches del dataset y argumentos desviados, como generar `find . -name "*.php" -exec grep -l "string" {} \;` para busquedas de `TODO` en Python, `df` sin `-h` o `find /var/log -size +10M` cuando se pedia `100M`.
- Alcance limitado: solo prompts en ingles mapeados a Bash; sin contexto multi-turno, sin garantias de flags especificos de sistema operativo y sin comprobaciones de seguridad integradas en la ejecucion.
- Riesgo de alucinacion: el modelo puede producir comandos sintacticamente validos pero semanticamente incorrectos o peligrosos; la model card advierte explicitamente de revisar comandos con `rm`, `chmod`, `chown`, `find -exec` o `| sh` antes de ejecutarlos.
- Sesgos conocidos: no se documentan sesgos especificos, pero el entrenamiento sobre un unico dataset de 9.304 pares limita la diversidad de estilos y comandos.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el autor la declara como artefacto educativo y no como asistente de produccion.
- Caveat para produccion: no es un checkpoint compatible con `transformers`, lo que exige cargador propio y complica la integracion en stacks estandar; no hay versiones cuantizadas ni soporte en motores de inferencia habituales.

## Enlaces

- Hugging Face: https://huggingface.co/kasunben/StructLM
- Repositorio GitHub: https://github.com/kasunben/StructLM (tag `v0.1`)
- Dataset de entrenamiento: `jiacheng-ye/nl2bash` (revision Parquet `refs/convert/parquet`)
- Documentacion del proyecto: `docs/MASTERPLAN.md` y `scripts/evaluate.py` en el repositorio de GitHub
