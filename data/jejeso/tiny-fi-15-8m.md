# jejeso/Tiny-FI-15.8M

## Resumen

Tiny-FI-15.8M es un modelo de lenguage finlandes de 15,8 millones de parametros entrenado desde cero (inicializacion aleatoria, semilla 42) por el autor jejeso, sin partir de ningun modelo preentrenado. Implementa una arquitectura decoder de estilo Llama (RMSNorm, RoPE, SwiGLU y embeddings atados) y todo el ciclo de entrenamiento —forward, backward y AdamW— se ejecuto en NumPy puro, sin PyTorch.

El modelo se presenta como una demo experimental de chat en formato ChatML, no como un modelo de produccion. Su interes radica en servir como referencia reproducible de entrenamiento desde cero en un presupuesto de computo extremadamente bajo (unos 289 minutos en la CPU de un telefono movil con 4 hilos) y con un vocabulario propio de 4.258 tokens construido a partir de los textos de entrenamiento.

Es relevante para desarrolladores e investigadores que quieran estudiar el comportamiento de modelos muy pequenos, validar pipelines de entrenamiento en NumPy o disponer de una linea base finlandesa minima. Sus propios ejemplos muestran respuestas repetitivas, rotas o incorrectas, y el autor lo califica explicitamente como subentrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder estilo Llama (RMSNorm, RoPE, SwiGLU, embeddings atados) |
| Parametros totales | 15.797.376 (aprox. 15,8 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Finlandes (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (nombres compatibles con Llama) |

Detalles adicionales de configuracion: 8 capas, `hidden_size` de 384, 8 cabezas de atencion, `intermediate_size` de 1024, `vocab_size` de 4258 y `tie_word_embeddings=true`. El tokenizador es propio (palabras mas frecuentes con respaldo de caracteres) y no es cargable con `AutoTokenizer`; requiere `TinyTokenizer`.

## Arquitectura y entrenamiento

Arquitectura transformer decoder de tipo Llama con 8 capas, dimension oculta 384, 8 cabezas de atencion y FFN de 1024, con RMSNorm, RoPE, activacion SwiGLU y embeddings atados. El vocabulario es un tokenizador palabra/caracter personalizado de 4.258 tokens, construido a partir de los textos de entrenamiento. Todo el entrenamiento (forward, backward y AdamW) se implemento en NumPy puro, sin PyTorch.

Datos de entrenamiento: `jejeso/suomi-instruct-2747` (2.591 ejemplos de train) mas una muestra estratificada de `jejeso/suomi-synth-instruct-250k` (28.000 ejemplos), totalizando 30.591 conversaciones. La perdida es entropia cruzada de siguiente token sobre toda la conversacion. Se uso optimizador AdamW con learning rate 0.001 (calentamiento lineal y decaimiento coseno), weight decay 0.05, clipping global de gradiente 1.0 y batch de 4 conversaciones por paso. Se realizaron 2.585 pasos de optimizador antes de detenerse por el limite de 275 minutos durante la epoca 1 (`stopped_early=true`), con una reanudacion desde checkpoint tras la muerte del proceso. No se reporta RLHF ni DPO.

Evaluaciones registradas: eval original (156 ejemplos) con perdida de secuencia completa 2,2749 y perdida de tokens de asistente 3,1489; validacion sintetica (1.000 ejemplos) con 1,2566 y 1,7132; evaluacion combinada retenida (1.156 ejemplos) con 1,4294 y 2,0930; test sintetico (1.000 ejemplos) con 1,2651 y 1,7129.

## Capacidades

- Generacion de texto en finlandes en formato de conversacion ChatML (etiquetas `<|im_start|>` y `<|im_end|>`).
- Demo de chat con prompts sencillos en finlandes.
- Capacidad de continuar patrones y plantillas presentes en los datos sinteticos.
- No se reporta soporte de tool calling ni function calling.
- No se reporta soporte de agentes ni razonamiento multi-paso.
- No se reporta capacidad multilingue; el unico idioma declarado es finlandes.
- No dispone de vision, audio, modo de razonamiento ni decodificacion especulativa.

## Casos de uso

- Investigacion educativa sobre entrenamiento desde cero: sirve para reproducir el ciclo completo (forward, backward, AdamW) en NumPy y comprender el efecto del numero de pasos sobre la calidad.
- Estudio de tokenizadores propios: permite evaluar un vocabulario palabra/caracter de 4.258 tokens y su impacto en la generacion en finlandes.
- Linea base en experimentos comparativos: referencia de 15,8 M de parametros frente a Tiny-FI-5.9M u otros modelos diminutos para medir perdidas a igual presupuesto de computo.
- Validacion de infraestructura de entrenamiento en entornos sin GPU: el propio entrenamiento completo se ejecuto en CPU de telefono movil, lo que sirve como prueba de que el pipeline soporta hardware minimo.
- Prototipos de analisis de perdidas: las metricas de perdida por secuencia y por tokens de asistente permiten construir paneles de evaluacion internos.
- Demostracion de inferencia en NumPy: el repositorio incluye `tiny_lm.py` y `np_llama.py`, utiles como ejemplo de generacion sin dependencias de PyTorch.
- Pruebas de integracion de formato ChatML: validar el manejo de las etiquetas de inicio y fin de turno con un tokenizador no estandar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval o GSM8K). Solo constan metricas de perdida del autor:

| Evaluacion | Ejemplos | Perdida (secuencia completa) | Perdida (tokens de asistente) |
|---|---|---|---|
| Eval original | 156 | 2,2749 | 3,1489 |
| Validacion sintetica | 1.000 | 1,2566 | 1,7132 |
| Evaluacion combinada retenida | 1.156 | 1,4294 | 2,0930 |
| Test sintetico | 1.000 | 1,2651 | 1,7129 |

## Requisitos de hardware

- VRAM estimada: inferior a 0,1 GB. El tamano del repositorio es de 0,1 GB para unos 15,8 M de parametros en safetensors.
- GPU recomendadas: no se requiere GPU; la inferencia funciona en CPU con NumPy.
- Cabe en cualquier GPU consumer y tambien en CPU; no hay requisitos de memoria relevantes.
- Opciones de despliegue: scripts propios del repositorio (`tiny_lm.py`, `np_llama.py`) en NumPy puro. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y la model card indica que no se incluye codigo de PyTorch.
- Latencia y throughput estimados: no disponibles.
- Contexto maximo de inferencia: 256 tokens.
- Entrenamiento: unos 289 minutos en CPU de telefono movil con 4 hilos en NumPy puro.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado reportado |
|---|---|---|---|---|
| Tiny-FI-15.8M | 15,8 M | 256 | Apache 2.0 | Subentrenado; mejor perdida registrada que Tiny-FI-5.9M segun el autor |
| Tiny-FI-5.9M | 5,9 M (segun el autor) | No se especifica | No se especifica | Mejor rendimiento en eval que Tiny-FI-15.8M segun la model card |
| Otras alternativas | No disponible | No disponible | No disponible | No disponible |

La model card indica que Tiny-FI-15.8M es aproximadamente 2,7 veces mayor que Tiny-FI-5.9M, pero que con el presupuesto actual de pasos obtiene peores resultados en evaluacion.

## Limitaciones y advertencias

- Subentrenado: solo 2.585 pasos de optimizador con un presupuesto de unos 289 minutos, con una interrupcion y reanudacion, y parada anticipada durante la epoca 1 (`stopped_early=true`).
- Peor evaluacion que su predecesor Tiny-FI-5.9M a pesar de ser mayor, segun la model card.
- La mayor parte de los datos de entrenamiento es sintetica y basada en plantillas, lo que provoca repeticiones de patrones en contextos inadecuados.
- Alucinacion y errores factuales: los ejemplos de la model card muestran respuestas repetitivas, rotas, fuera de tema e incorrectas, incluyendo texto en otros alfabetos.
- No conoce eventos recientes; el conocimiento se limita a los datos de entrenamiento.
- No calcula de forma fiable ni programa codigo.
- Contexto de solo 256 tokens: inadecuado para conversaciones multi-turno o documentos largos.
- No apto para decisiones importantes ni como fuente fiable de informacion.
- Licencia Apache 2.0: permite uso comercial, pero el propio autor lo califica de demo experimental y no modelo de produccion.
- El tokenizador personalizado no se carga con `AutoTokenizer`; requiere los scripts del repositorio.
- Idiomas: solo finlandes declarado; no se garantiza comportamiento en otras lenguas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jejeso/Tiny-FI-15.8M
- Dataset `jejeso/suomi-instruct-2747`: https://huggingface.co/datasets/jejeso/suomi-instruct-2747
- Dataset `jejeso/suomi-synth-instruct-250k`: https://huggingface.co/datasets/jejeso/suomi-synth-instruct-250k
- Paper: no disponible
- Blog: no disponible
- Repositorios adicionales o demos: no disponibles (los ficheros `tiny_lm.py` y `np_llama.py` se encuentran en el propio repositorio del modelo)
