# jejeso/TinyStories-Instruct-8M-FI-LoRA

## Resumen
TinyStories-Instruct-8M-FI-LoRA es un adaptador LoRA sobre el modelo TinyStories-Instruct-8M de Ronen Eldan, ajustado para generar texto en finlandes con datos sinteticos. Lo desarrolla el usuario jejeso y se distribuye como repositorio PEFT de 0.0 GB, sin pipeline definido y sin resultados de benchmarks publicados.

El modelo base es una red de tipo GPT-Neo de aproximadamente 8 millones de parametros, orientada originalmente a historias muy cortas y simples. Este adaptador anade capacidades minimas en finlandes mediante un ajuste LoRA de rango 16 y alpha 32 sobre los modulos de atencion y MLP.

Es relevante como caso experimental de bajo coste: el entrenamiento se hizo con NumPy puro, sin PyTorch, sobre 12000 ejemplos sinteticos durante 1 epoch, con una reduccion del loss de validacion de 10.4446 a 2.4533 y un tiempo de entrenamiento de 179.1 minutos en la CPU de un telefono. Su utilidad practica es muy limitada y la calidad del finlandes se declara explicitamente como restringida.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | GPT-Neo de Tamano reducido, con adaptador LoRA (PEFT) |
| Parametros totales | Aproximadamente 8 millones en el modelo base; numero exacto de parametros del adaptador no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Finlandes (fi) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento
El modelo base TinyStories-Instruct-8M pertenece a la familia GPT-Neo, una arquitectura transformer decoder-only de escala muy reducida. El adaptador LoRA aplica matrices de bajo rango con r=16 y alpha=32 sobre los modulos q_proj, k_proj, v_proj, out_proj, c_fc y c_proj, tanto en la atencion como en el bloque feed-forward.

El ajuste se realizo con NumPy puro, sin PyTorch, lo que constituye la innovacion tecnica destacada del proyecto. El conjunto de entrenamiento es el subconjunto de 12000 ejemplos de suomi-synth-instruct-250k, un dataset 100 % sintetico en finlandes, entrenado durante 1 epoch. No se informa de RLHF, DPO ni de datos adicionales. El loss de validacion paso de 10.4446 a 2.4533.

## Capacidades
- Generacion de texto breve en finlandes, limitada a historias o respuestas cortas.
- Seguimiento basico de instrucciones, heredado del modelo base de la serie Instruct.
- Capacidad multilingue practicamente nula: solo declara el finlandes.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales como thinking mode, vision o audio: no disponibles.

## Casos de uso
- Experimentacion educativa con PEFT: sirve para demostrar el flujo de carga de un adaptador LoRA con PeftModel desde el modelo base y comparar el comportamiento antes y despues del ajuste.
- Pruebas de inferencia en entornos sin PyTorch: al haberse entrenado con NumPy puro, el proyecto sirve como referencia para validar pipelines alternativos de ajuste.
- Prototipado de demos de texto muy corto en finlandes: permite generar frases o microhistorias para evaluar de forma cualitativa la calidad linguistica del adaptador.
- Investigacion sobre datos sinteticos: util para estudiar como un dataset sintetico pequeno transfiere capacidades limitadas a un modelo base de 8 millones de parametros.
- Evaluacion comparativa de adaptadores: el modelo fusionado esta publicado, lo que permite comparar el rendimiento del LoRA frente al modelo ya fusionado.
- Pruebas de bajo consumo en CPU: su tamano minimo permite ejecutarlo en dispositivos con muy poca memoria, como entornos de prueba o moviles.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es el loss de validacion reportado durante el entrenamiento, que paso de 10.4446 a 2.4533.

## Requisitos de hardware
- VRAM estimada para inferencia: muy baja, inferior a 1 GB para un modelo de aproximadamente 8 millones de parametros en precision completa; la cifra exacta no esta disponible.
- GPU recomendadas: no se requieren; el entrenamiento original se ejecuto en CPU de telefono.
- GPU de consumo: cabe en cualquier GPU de consumo actual, incluidas las de gama baja, e incluso en CPU.
- Opciones de despliegue: carga mediante PEFT y Transformers; no se documentan otras opciones como vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jejeso/TinyStories-Instruct-8M-FI-LoRA | ~8M (base) | No disponible | Solo loss de validacion (10.4446 -> 2.4533) | No disponible | Repositorio PEFT |
| roneneldan/TinyStories-Instruct-8M | 8M | No disponible | No disponible | No disponible | Modelo base en Hugging Face |
| jejeso/TinyStories-Instruct-8M-FI | ~8M | No disponible | No disponible | No disponible | Modelo fusionado en Hugging Face |

## Limitaciones y advertencias
- El propio autor indica que el modelo es experimental y que la calidad del finlandes es limitada.
- Los datos de entrenamiento son 100 % sinteticos, lo que puede introducir artefactos linguisticos no representativos del finlandes real.
- El modelo base de 8 millones de parametros tiene una capacidad muy reducida para tareas complejas.
- No hay una licencia declarada en la informacion disponible, por lo que el uso comercial debe considerarse no autorizado hasta verificarlo.
- La longitud de contexto no se especifica; no debe asumirse un contexto largo.
- No se han publicado benchmarks, por lo que no existe evidencia cuantitativa de calidad mas alla del loss de validacion.
- El adaptador debe combinarse con el modelo base roneneldan/TinyStories-Instruct-8M; no es autonomo.

## Enlaces
- Repositorio del modelo: https://huggingface.co/jejeso/TinyStories-Instruct-8M-FI-LoRA
- Modelo base: https://huggingface.co/roneneldan/TinyStories-Instruct-8M
- Dataset de entrenamiento: https://huggingface.co/datasets/jejeso/suomi-synth-instruct-250k
- Modelo fusionado: https://huggingface.co/jejeso/TinyStories-Instruct-8M-FI
