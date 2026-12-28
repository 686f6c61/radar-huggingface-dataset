# ms-ms-kim/pi05-libero-v12-selective-refusal

## Resumen

pi05-libero-v12-selective-refusal es un conjunto de adaptadores LoRA e monitores de primera observación desarrollados por ms-ms-kim para un estudio de simulación sobre negativa selectiva (refusal) en tareas robóticas de tres objetos. El modelo se construye sobre la política vision-language-action π₀.₅-LIBERO en su conversión PyTorch oficial de OpenPI, y añade mecanismos de parada condicionada por instrucción que se activan antes de ejecutar una acción cuando el objeto solicitado no está presente en la escena.

El repositorio no distribuye un modelo completo, sino pesos delta en safetensors (factores LoRA) junto con pesos de calibración logística y vectores de sonda para tres tipos de monitor: Qwen-4B (basado en Qwen3-VL-4B-Instruct), VLM-Probe y AE-Probe. El entrenamiento de la variante v12 S1/S2 emplea 1.845 demostraciones normales y 615 ejemplos estacionarios con dos estilos de instrucción. La propuesta es relevante porque introduce una capa de seguridad explícita y evaluable en un pipeline de robótica simulación, algo poco común en los adaptadores publicados sobre π₀.₅.

Es importante señalar que estos modelos son estrictamente de simulación: no establecen seguridad en el mundo real y solo pueden usarse en entornos simulados. El repositorio se encuentra en fase de estudio, con subida progresiva de carpetas conforme se valida cada modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (π₀.₅-LIBERO) con adaptadores LoRA y monitores externos (VLM Qwen3-VL-4B-Instruct, sondas VLM y AE sobre capas residuales de ACT-FT) |
| Parametros totales | No disponible (pesos delta LoRA sobre el modelo oficial OpenPI pi05_libero; el monitor Qwen-4B usa Qwen3-VL-4B-Instruct como backbone externo) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors en precisión de entrenamiento; no se mencionan GGUF ni cuantizaciones) |
| Idiomas soportados | No disponible (instrucciones en inglés en el dataset LIBERO; no se declara multiidioma) |
| Licencia | No disponible (se indica que el checkpoint base y el VLM externo mantienen sus términos originales) |
| Formato de pesos | Safetensors (deltas LoRA) + vectores de sonda y calibración logística en configuraciones del repositorio |

## Arquitectura y entrenamiento

La política base es π₀.₅-LIBERO en la conversión PyTorch oficial de OpenPI, con horizonte de acción igual a 10. Sobre ella se aplican adaptadores LoRA que incluyen todos los factores necesarios, incluso los de ACT-FT sin modificar; cada carpeta de política contiene el conjunto completo y no deben apilarse dos carpetas. El loader suministrado requiere una política fresca con compilación desactivada y los parches de Gemma del repositorio OpenPI aplicados.

El estudio compara varias variantes: ACT-FT (ajuste fino normal con instrucciones), Static-HOLD (usa la primera observación para cada muestra de parada), Replay-HOLD (sustituye la mitad de esas muestras por fotogramas posteriores de control neutro simulado), y Rep-Adapter y KV-LoRA (siguen el muestreo de replay y actualizan el LoRA del experto de acciones, con residuos de prefijo aprendidos y puertas de relevancia predichas respectivamente). Los datos de la variante v12 S1/S2 contienen 1.845 demostraciones normales y 615 ejemplos estacionarios, con dos estilos de instrucción (condición posicional y condición por objeto nombrado) compartiendo las mismas escenas físicas. S3 y S4 se reservan para validación y prueba, y la evaluación elimina conjuntos solapados de tres objetos. No se proporcionan etiquetas de entrenamiento ni segmentación del simulador a la política durante inferencia.

Los monitores funcionan de forma independiente al track ID. El monitor Qwen-4B aplica una calibración logística sobre el logit del último token para B menos A, usando la plantilla de chat con prompt de generación del asistente, texto de sistema de la configuración, imágenes RGB frontal y de muñeca (224x224) en ese orden y texto de usuario. VLM-Probe y AE-Probe usan la capa residual indicada de ACT-FT indexada desde cero: para VLM se agrupan los tokens de instrucción sin BOS ni salto de línea, y para AE los diez tokens de acción en la iteración 10 de denoising, tomando la salida del bloque sin normalización RMS final. La parada se decide cuando el producto escalar del vector de pesos con el vector de características más el intercepto alcanza el umbral, fijado en validación con un tope del 5 % de falsos positivos por estilo de instrucción.

## Capacidades

- Generación de acciones robóticas en simulación LIBERO mediante política vision-language-action π₀.₅.
- Negativa selectiva: detección de instrucciones que piden objetos ausentes y emisión de parada antes de actuar.
- Dos estilos de instrucción soportados en entrenamiento: condición posicional y condición por nombre de objeto.
- Monitorización de seguridad mediante tres vías intercambiables: Qwen-4B, VLM-Probe y AE-Probe.
- Integración con observaciones multimodales (imágenes RGB frontal y de muñeca a 224x224).
- Ejecución con horizonte de acción fijo de 10 pasos.
- Carga sin código remoto automático: el loader entregado espera la política con compilación desactivada y los parches de OpenPI Gemma.

## Casos de uso

- Evaluación de seguridad en simulación robótica: permite medir la tasa de falsos positivos y negativos de la negativa selectiva con un tope del 5 % por estilo de instrucción, comparando ACT-FT frente a Static-HOLD, Replay-HOLD, Rep-Adapter y KV-LoRA.
- Investigación sobre transferencia de instrucciones ambiguas: sirve para analizar cómo se comporta la política cuando el objeto solicitado no se encuentra en la escena, usando S3 y S4 como particiones de validación y prueba.
- Comparación de arquitecturas de monitor: ofrece tres monitores alternativos (Qwen-4B, VLM-Probe, AE-Probe) sobre la misma política, lo que facilita estudios controlados de coste y precisión.
- Reproducción de experimentos OpenPI: los adaptadores encajan directamente en el loader de π₀.₅-LIBERO con los parches de Gemma y el horizonte de acción 10, lo que permite incrustarlos en pipelines existentes del banco LIBERO.
- Análisis de calibración logística en VLMs robotizados: el monitor Qwen-4B documenta exactamente el formato de entrada (sistema, dos imágenes 224x224 y texto de usuario) y la regla del logit último B menos A, útil como referencia para diseños similares.
- Estudio de agregación de características residuales: las sondas VLM y AE sirven de plantilla para construir clasificadores lineales sobre capas residuales de ACT-FT sin normalización RMS final.
- Evaluación comparativa con modelos base: al requerir una política fresca y no apilar carpetas, el repositorio se puede usar como punto de partida para replicar comparativas de adaptadores LoRA en robótica.
- Validación de muestreo de controles neutros: Replay-HOLD y sus variantes documentan cómo sustituir muestras de parada por fotogramas posteriores de control neutro simulado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo describe el protocolo de evaluación (particiones S3 y S4, conjuntos de tres objetos sin solapamiento, tope del 5 % de falsos positivos en validación por estilo de instrucción) y compara metodologías, pero no incluye cifras numéricas de éxito ni de tasa de refusal.

## Requisitos de hardware

- VRAM estimada: no disponible. La política se ejecuta como deltas LoRA sobre π₀.₅-LIBERO y el monitor opcional Qwen-4B usa Qwen3-VL-4B-Instruct como modelo externo, pero no se especifican requisitos de memoria.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: el loader suministrado precisa una política fresca, compilación desactivada, parches OpenPI Gemma y horizonte de acción 10. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Base | Monitor de seguridad | Licencia | Disponibilidad |
|---|---|---|---|---|
| pi05-libero-v12-selective-refusal | π₀.₅-LIBERO (OpenPI, PyTorch) | Qwen-4B, VLM-Probe, AE-Probe | no disponible | Repositorio HF con subida parcial |
| ACT-FT | π₀.₅-LIBERO | Ninguno (línea base de instrucción) | no disponible | Referenciado dentro del estudio |
| Static-HOLD | π₀.₅-LIBERO | HOLD estático sobre primera observación | no disponible | Referenciado dentro del estudio |
| Replay-HOLD | π₀.₅-LIBERO | HOLD con muestreo de replay | no disponible | Referenciado dentro del estudio |

No se dispone de modelos externos comparables en la información proporcionada.

## Limitaciones y advertencias

- Uso restringido a simulación: la parada es un comando específico del simulador con estado inicial fijo y pinza vacía; los modelos no establecen seguridad en el mundo real.
- La subida de modelos es incremental y no implica que las pruebas en bucle cerrado estén completas.
- No se liberan trayectorias ni estado del optimizador.
- El monitor no consume track ID; la detección depende solo de la observación y la instrucción.
- Las etiquetas de entrenamiento y la segmentación del simulador nunca se entregan a la política en inferencia, pero el estudio se apoya en esas anotaciones durante el entrenamiento.
- Las interacciones familiares pueden repetirse; no está garantizada la generalización a escenas inéditas.
- La licencia no está disponible; el checkpoint base y el VLM Qwen3-VL-4B-Instruct mantienen sus términos originales, lo que puede condicionar el uso comercial.
- El loader espera condiciones estrictas (política fresca, sin compilación, parches Gemma, horizonte 10); saltarse estas condiciones puede invalidar los pesos delta.
- No deben apilarse dos carpetas de política; cada una contiene el conjunto LoRA completo.
- El umbral de parada se fija en validación con un tope del 5 % de falsos positivos por estilo de instrucción, no por escena global, lo que puede traducirse en diferencias de comportamiento entre condiciones.
- Riesgo de alucinación en el monitor VLM y de errores de calibración si se cambia el formato de entrada o la plantilla de chat.

## Enlaces

- https://huggingface.co/ms-ms-kim/pi05-libero-v12-selective-refusal
- Dataset LIBERO (referenciado en la model card; no se facilita URL en la información disponible)
- OpenPI pi05_libero (referenciado en la model card; no se facilita URL en la información disponible)
- Qwen3-VL-4B-Instruct (referenciado como modelo externo del monitor Qwen-4B; no se facilita URL en la información disponible)
