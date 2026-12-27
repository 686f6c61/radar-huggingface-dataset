# KrynexAI/TinyStories-Instruct-1M-FI-LoRA

## Resumen

TinyStories-Instruct-1M-FI-LoRA es un adaptador LoRA en finlandes construido sobre el modelo base `roneneldan/TinyStories-Instruct-1M`, un transformer de arquitectura GPT-Neo (familia TinyStories) de aproximadamente un millon de parametros. Lo publica el usuario KrynexAI en Hugging Face y se distribuye como pesos PEFT en formato safetensors, con licencia no especificada.

El adaptador se ha entrenado con NumPy puro, sin PyTorch, sobre un subconjunto de 24500 ejemplos del dataset sintetico `jejeso/suomi-synth-instruct-250k`, durante un epoch, con una configuracion LoRA de rango 16 y alpha 32 aplicada a las proyecciones `q_proj`, `k_proj`, `v_proj`, `out_proj`, `c_fc` y `c_proj`. La perdida de validacion paso de 11.5522 a 3.7831 en 103.3 minutos de entrenamiento en la CPU de un telefono.

Su relevancia es puramente experimental: demuestra que es posible ajustar un modelo de lenguaje muy pequeno para generar texto instructivo en finlandes con datos sinteticos y un entorno de calculo minimo. No es un modelo apto para produccion; su autor lo describe explicitamente como un experimento pequeno con calidad limitada del finlandes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer GPT-Neo (base TinyStories-Instruct-1M) con adaptador LoRA |
| Parametros totales | No disponible (base de aproximadamente 1M; adaptador r=16 sobre 6 modulos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; se distribuye en safetensors para PEFT |
| Idiomas soportados | Finlaes (fi) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (PEFT LoRA); no incluye pesos fusionados |

## Arquitectura y entrenamiento

El modelo base es `roneneldan/TinyStories-Instruct-1M`, un transformer causal de tipo GPT-Neo orientado a la generacion de cuentos cortos e instrucciones simples. Sobre el se ha insertado un adaptador LoRA con rango 16 y alpha 32 en los modulos de atencion y MLP (`q_proj`, `k_proj`, `v_proj`, `out_proj`, `c_fc`, `c_proj`), de modo que solo se entrenan los pesos del adaptador.

El entrenamiento se realizo en NumPy puro (sin PyTorch) sobre 24500 ejemplos de 1 epoch del dataset sintetico `jejeso/suomi-synth-instruct-250k`. La perdida de validacion bajo de 11.5522 a 3.7831 y el proceso completo duro 103.3 minutos en la CPU de un telefono. No se informa de un pipeline RLHF ni DPO; el dataset y el procedimiento son enteramente sinteticos y experimentales.

## Capacidades

- Generacion de texto corto e instructivo en finlandes a partir de prompts simples.
- Seguimiento basico de instrucciones del estilo TinyStories-Instruct (cuentos muy breves).
- Respuestas en un unico turno con vocabulario limitado.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Capacidad multilingue limitada: solo se declara finlandes.
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- **Pruebas de concepto de ajuste fino en entornos sin GPU**: permite validar el pipeline LoRA (rango, targets, datos sinteticos) ejecutandolo en CPU de bajo coste antes de escalar a modelos mayores.
- **Investigacion sobre datos sinteticos para idiomas con pocos recursos**: sirve como caso de estudio reproducible de que ocurre al entrenar con 24500 ejemplos sinteticos en finlandes y evaluar la perdida.
- **Generacion de micro-cuentos de juguete para demos**: el modelo puede producir fragmentos muy breves para mostrar, a modo ilustrativo, como funciona la instruccion LoRA.
- **Educacion y docencia de PEFT**: su reducido tamano permite ejemplos de carga con `PeftModel` y `AutoModelForCausalLM` en practicas sin recursos de computacion.
- **Pruebas unitarias de pipelines de inferencia**: util para verificar cargas de adaptadores, integracion con NumPy y serializacion safetensors en entornos de CI ligeros.
- **Estudio de degradacion de calidad por falta de datos**: sirve como linea base para comparar frente a modelos mas grandes cuando se mide la calidad del texto generado en finlandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida de validacion durante el entrenamiento (11.5522 -> 3.7831).

## Requisitos de hardware

- Inferencia practicamente sin requisitos: con un modelo base de aproximadamente 1M de parametros, cabe en cualquier CPU y en Raspberry Pi o telefonos moviles.
- VRAM estimada: inferior a 1 GB, en la practica puede ejecutarse en RAM de CPU.
- GPU recomendadas: ninguna especifica; funciona igualmente en CPU sin aceleracion.
- Opciones de despliegue: transformers + PEFT para cargar el adaptador; llama.cpp u Ollama solo si se convierten manualmente los pesos fusionados al formato GGUF.
- Latencia y throughput: no disponible; en el entrenamiento se reportaron 103.3 minutos de CPU movil para 1 epoch de 24500 ejemplos, pero no es una medicion de inferencia.
- El autor menciona una version fusionada del modelo en `jejeso/TinyStories-Instruct-1M-FI`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| KrynexAI/TinyStories-Instruct-1M-FI-LoRA (este) | Base ~1M + LoRA r=16 | No disponible | No disponible | Hugging Face (PEFT) |
| roneneldan/TinyStories-Instruct-1M | ~1M | No disponible | No disponible | Hugging Face |
| jejeso/TinyStories-Instruct-1M-FI | ~1M (fusionado) | No disponible | No disponible | Hugging Face |
| roneneldan/TinyStories-33M | 33M | No disponible | No disponible | Hugging Face |

Las alternativas comparten la misma familia TinyStories orientada a cuentos sinteticos y son, salvo el caso fusionado, modelos de mayor o similar tamano. No hay datos de rendimiento comparativos publicados para establecer una jerarquia de calidad; el propio autor advierte que este adaptador es experimental.

## Limitaciones y advertencias

- Modelo experimental y muy pequeno (base ~1M); no apto para produccion ni para tareas generales de lenguaje.
- El propio autor indica que la calidad del finlandes es limitada.
- Entrenado unicamente con datos sinteticos de 24500 ejemplos y 1 epoch; no hay validacion humana de la calidad ni evaluacion con benchmarks.
- Riesgo elevado de alucinacion, repeticiones y respuestas incoherentes fuera del dominio de cuentos cortos.
- No hay informacion sobre licencia; debe confirmarse antes de cualquier uso, especialmente comercial.
- El adaptador no esta cuantizado ni se ofrece en GGUF; requiere fusionarlo con el modelo base para usar en runtimes como llama.cpp.
- No se documentan sesgos especificos, pero al entrenarse con datos sinteticos puede reproducir artefactos de generacion del dataset.
- No se dispone de datos de contexto maximo ni de formato de chat; las instrucciones deben probarse empiricamente.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/KrynexAI/TinyStories-Instruct-1M-FI-LoRA
- Modelo base: https://huggingface.co/roneneldan/TinyStories-Instruct-1M
- Dataset de entrenamiento: https://huggingface.co/datasets/jejeso/suomi-synth-instruct-250k
- Version fusionada mencionada por el autor: https://huggingface.co/jejeso/TinyStories-Instruct-1M-FI
