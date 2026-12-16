# AwaleSagar/gpio-llm-lumen-5m

## Resumen

GPIO-LLM Lumen 5M es un controlador offline de 4.951.561 parámetros diseñado para iluminación simulada, desarrollado por AwaleSagar. Clasifica peticiones cortas en inglés y predice lux y temperatura con un segundo de antelación para tres ajustes posibles (off, low, high). Una política determinista combina esas predicciones con probabilidades de intención, incertidumbre y una penalización energética para seleccionar un nivel permitido.

El modelo combina un transformer causal de seis bloques y anchura 256 con un codificador separado de sensores y un predictor inspirado en JEPA que aprende representaciones futuras condicionadas a una acción candidata. Se distribuye en ONNX (fp32, int8 e int4) y en safetensors para PyTorch, con un manifiesto que define el mapeo de tokens, checksums y calibración de incertidumbre.

Es relevante como ejemplo de arquitectura híbrida de muy bajo coste computacional orientada a edge-AI: el grafo int8 ocupa 5,85 MB y resuelve una decisión completa en 0,491 ms de mediana en Apple M5 ARM64 y 1,857 ms en CPU x86 de Colab. No obstante, la propia model card advierte de que la release es solo para simulación e investigación y carece de validación de seguridad física.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido (6 bloques, anchura 256) + codificador de sensores + predictor JEPA |
| Parametros totales | 4.951.561 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP32, INT8 (24 proyecciones dinámicas), INT4 (pesos empaquetados, block size 32) |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | ONNX (fp32.onnx, int8.onnx, int4.onnx) y safetensors (model.safetensors) |

## Arquitectura y entrenamiento

El núcleo es un transformer causal de seis bloques con anchura 256 que aprende predicción de siguiente token y cinco intenciones. Un codificador independiente procesa cuatro muestras de sensores. El predictor inspirado en JEPA se condiciona a una acción candidata y aprende la representación futura a partir de un codificador objetivo congelado con media móvil. Una cabeza gaussiana diagonal estima los resultados por acción, y los residuos de validación calibran las escalas predichas. El runtime aplica la calibración, convierte unidades y ejecuta la política determinista.

El entrenamiento se realizó con una NVIDIA L4, autocast BF16, PyTorch 2.14.1, AdamW, semilla 42, batch 512 y tasa de aprendizaje máxima de 0,00035. Ambas ejecuciones completaron 1.600 actualizaciones y la validación seleccionó el paso 1.400. El dataset tiene 65.536 ejemplos de entrenamiento, 6.553 de validación y 6.553 de test, con plantillas repetidas que representan un vocabulario de iluminación limitado. El modelo no genera instrucciones GPIO generales ni respuestas libres.

## Capacidades

- Clasificación de intención sobre peticiones cortas en inglés (por ejemplo, "please set reading light" o "do not use bright light").
- Predicción de lux y temperatura a un segundo vista para tres ajustes (off, low, high), con medias y desviaciones estándar normalizadas.
- Estimación de incertidumbre calibrada mediante residuos de validación.
- Política determinista que combina intención, incertidumbre y penalización energética para elegir un nivel permitido.
- Verificación de frases aprobadas mediante allowlist independiente.
- Comprobación de confianza, antigüedad de la entrada, rangos, límites ambientales e incertidumbre predicha.
- Ejecución offline en CPU sin red ni GPU tras la configuración.
- No soporta generación de texto libre, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Simulación de control de iluminación: el modelo recibe una petición corta y el estado de cuatro sensores, y devuelve una decisión de nivel (off, low, high) para un simulador de iluminación; es adecuado porque el runtime aplica la política determinista y valida rangos antes de actuar.
- Investigación en controladores edge-AI: sirve como banco de pruebas para arquitecturas híbridas transformer + JEPA en tareas de predicción de estado físico con presupuesto de 5 MB.
- Evaluación de cuantización en ONNX Runtime: los tres grafos (fp32, int8, int4) permiten comparar latencia y precisión en ARM64 y x86 con el mismo pipeline de tokenización e inferencia.
- Prototipado de asistentes de voz para domótica en simulación: la allowlist de frases aprobadas filtra comandos no soportados antes de llegar al modelo, lo que reduce falsos positivos en entornos de laboratorio.
- Docencia sobre calibración de incertidumbre: el manifiesto incluye calibración de escalas y el modelo expone medias y desviaciones por acción, útil para explicar intervalos marginales del 95 %.
- Validación de políticas de seguridad en simulación: el runtime comprueba confianza, antigüedad de entrada y límites ambientales, lo que permite estudiar violaciones de política sin riesgo físico.
- Benchmarking de latencia en dispositivos: las mediciones publicadas (0,491 ms en M5 ARM64 con int8; 1,857 ms en CPU x86 de Colab) sirven como referencia para comparar despliegues ONNX Runtime de un solo hilo.

## Benchmarks y rendimiento

| Grafo | Tamano | Mediana Apple M5 ARM64 | Mediana Colab x86 CPU | Precision de intencion |
|---|---:|---:|---:|---:|
| fp32.onnx | 19,88 MB | 0,702 ms | 3,002 ms | 80,80 % |
| int8.onnx | 5,85 MB | 0,491 ms | 1,857 ms | 80,80 % |
| int4.onnx | 3,95 MB | 1,917 ms | 4,478 ms | 83,09 % |

Cada ejecución en CPU usó ONNX Runtime 1.24.4, un hilo, 50 calentamientos y 1.000 decisiones cronometradas. Las mediciones incluyen tokenización, inferencia y política, y excluyen la carga del modelo y la E/S del dispositivo. Las dos variantes cuantizadas coincidieron con las 6.553 decisiones de acción FP32 en cada plataforma.

El baseline transformer convencional tiene 4.956.689 parámetros, con precisión de intención INT8 del 100 % y mediana de 0,587 ms en ARM64. En la CPU de Colab, el híbrido INT8 obtuvo errores absolutos medios de predicción de 7,58 lux y 0,108 °C, frente a 7,62 lux y 0,101 °C del baseline. Los intervalos marginales nominales del 95 % del híbrido cubrieron el 95,1 % de las observaciones de lux y el 96,4 % de las de temperatura. Todas las violaciones de política probadas fueron cero en simulación. No se realizaron mediciones de tiempo ni potencia en Raspberry Pi.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está diseñado para ejecutarse en CPU. El grafo int8 ocupa 5,85 MB en disco y el int4 3,95 MB.
- GPU recomendadas: no se requieren; el entrenamiento se hizo en una NVIDIA L4, pero la inferencia publicada es en CPU.
- Cabe en cualquier CPU consumer moderna: se han medido Apple M5 ARM64 y CPU x86 de Colab con ONNX Runtime 1.24.4 en un solo hilo.
- Opciones de despliegue: ONNX Runtime (grafos fp32, int8 e int4) y PyTorch con safetensors para cargar el modelo híbrido. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,491 ms de mediana por decisión con int8 en Apple M5 ARM64 y 1,857 ms en CPU x86 de Colab, incluyendo tokenización, inferencia y política, sin carga de modelo ni E/S.
- No hay mediciones de tiempo ni potencia en Raspberry Pi.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| GPIO-LLM Lumen 5M | 4.951.561 | No disponible | 80,80 % de precisión de intención (int8); MAE 7,58 lux y 0,108 °C | No disponible | ONNX y safetensors en Hugging Face |
| Baseline transformer convencional (referencia interna) | 4.956.689 | No disponible | 100 % de precisión de intención (int8); MAE 7,62 lux y 0,101 °C; 0,587 ms ARM64 | No disponible | Incluido en el notebook de reproducción |
| Modelos de la colección GPIO-LLM (request-to-JSON para Raspberry Pi) | No disponible | No disponible | No disponible | No disponible | Hugging Face (colección AwaleSagar/gpio-llm) |

No se han identificado en la información disponible otros modelos comparables de la misma categoría (controladores de iluminación simulada con predicción de estado físico).

## Limitaciones y advertencias

- La model card indica explícitamente que la release es solo para simulación e investigación y que no tiene validación de seguridad física. Nunca deben usarse predicciones en bruto para energizar hardware.
- En el split de test retenido, INT8 clasificó 1.258 de 1.337 peticiones no soportadas como "bright". La allowlist independiente de frases bloqueó esos comandos, por lo que el filtro externo es imprescindible.
- El vocabulario de iluminación es limitado: el dataset usa plantillas repetidas y el modelo no genera instrucciones GPIO generales ni respuestas libres.
- Los umbrales de la política son ilustrativos, no validados en producción.
- La precisión de intención es del 80,80 % en int8 y fp32, y del 83,09 % en int4; el baseline convencional alcanza el 100 % en int8.
- La licencia no está disponible, por lo que no puede confirmarse el uso comercial.
- Solo soporta inglés.
- No hay mediciones de latencia ni consumo en Raspberry Pi ni en otros dispositivos embebidos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AwaleSagar/gpio-llm-lumen-5m
- Dataset de transiciones: https://huggingface.co/datasets/AwaleSagar/gpio-llm-lumen-transitions
- Colección GPIO-LLM: https://huggingface.co/collections/AwaleSagar/gpio-llm
- Archivos del modelo: https://huggingface.co/AwaleSagar/gpio-llm-lumen-5m/tree/main
- Resultados ARM64: apple-m5.json (referenciado en la model card)
- Resultados CPU de Colab: colab-cpu.json (referenciado en la model card)
- Notebook de reproducción: Colab-L4.ipynb (referenciado en la model card)
