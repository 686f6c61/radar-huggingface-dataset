# Mateenkhan1122/alif-arabic-03-100m

## Resumen

MSSE-100M-Arabic-3 es un modelo de generacion de texto en arabe de la familia MSSE (Multi-scale Sparse Expert), desarrollado desde cero por Abdul Mateen (cuenta de Hugging Face Mateenkhan1122). Es un modelo base causal de tipo Mixture-of-Experts con 98.550.272 parametros totales y aproximadamente 61 millones activos por token, entrenado sobre unos 625 millones de tokens de un dataset arabe propio (MSSE-Dataset-Arabic).

El interes del modelo es experimental y educativo: demuestra una arquitectura MoE esparsa de escala reducida (12 capas, hidden size 512) con atencion multi-escala (ventana deslizante local de 4096 tokens combinada con capas de atencion global) y enrutamiento top-2 sobre 6 expertos enrutados mas 1 experto compartido por capa. Se distribuye en safetensors FP16 con licencia CC-BY-4.0 y un tokenizador propio de 48.000 entradas.

Es relevante ahora por su caracter abierto y reproducible: pesos, codigo propio (model.py), configuracion de entrenamiento e inicializacion compartida dentro de una familia de modelos pequenos para arabe y urdu. No es un modelo alineado ni instruido: es un base model sin RLHF ni DPO, orientado a investigacion y fine-tuning posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con Mixture-of-Experts esparsa (top-2 de 6 expertos enrutados + 1 experto compartido por capa) y atencion multi-escala |
| Parametros totales | 98.550.272 |
| Parametros activos | ~61 millones por token |
| Longitud de contexto | 2048 tokens entrenados; maximo configurado 8192 (no entrenado mas alla de 2048); ventana deslizante local de 4096 en capas locales |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16 safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | Arabe (ar) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (FP16) |

Datos adicionales de arquitectura:

| Componente | Parametros |
|---|---|
| Expertos (todas las capas) | 66.060.288 |
| Embedding de tokens (atado con lm_head) | 24.576.000 |
| Atencion | 7.864.320 |
| Routers | 36.864 |
| Normalizacion | 12.800 |
| Total | 98.550.272 |

## Arquitectura y entrenamiento

El modelo tiene 12 capas con hidden size 512, atencion con 8 cabezas de query y 2 cabezas de key-value (grouped-query attention), RMSNorm pre-norm, embeddings posicionales rotatorios con theta 500.000, embeddings de entrada y salida atados y capas lineales sin terminos de bias. Cada capa combina un experto compartido que se ejecuta siempre con 6 expertos enrutados de los que se activan los top-2 por token; el bloque de experto es SwiGLU con tamano intermedio 512. El router se regulariza con una perdida auxiliar de load-balancing con coeficiente 0,01. En cuanto al contexto, las capas locales usan una ventana deslizante de 4096 tokens y las capas 3, 7 y 11 (contando desde 0) aplican atencion global; las secuencias de entrenamiento fueron de 2048 tokens, por debajo de la ventana.

El entrenamiento se hizo desde cero (sin modelo base) con AdamW (betas 0,9 y 0,95), learning rate pico de 6e-4, warmup de 200 pasos seguido de decaimiento coseno hasta el 10% del pico, weight decay 0,1, gradient clipping a 1,0 y precision mixta (bfloat16 o float16). Se procesaron 131.072 tokens por paso de optimizador durante unos 4.769 pasos planificados, lo que da un objetivo de 625 millones de tokens. La semilla de inicializacion es 1234, compartida en toda la familia. En el preprocesado, el texto se extrae de cada registro, se unen campos como instruction y answer con saltos de linea, se tokeniza cada documento terminandolo con `</s>` y se empaqueta en secuencias de longitud fija. No hay etapa de instruction tuning ni de alineacion de seguridad (sin RLHF ni DPO).

## Capacidades

- Generacion de texto causal en arabe como modelo base (continuacion de prefijos, no instrucciones).
- Razonamiento y conocimiento emergente limitado por escala y por el volumen de entrenamiento (625 millones de tokens).
- Codigo y matematicas: no se documentan capacidades especificas; al ser un base model pequeno y solo arabe, el rendimiento esperado en estas tareas es debil.
- Soporte de tool calling o function calling: no disponible (no hay instruccion ni formato de herramientas).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Multilingue: solo arabe; el autor advierte de resultados debiles fuera de arabe.
- Capacidades especiales: no se documentan (sin vision, audio ni modo thinking).
- Tokenizador propio MSSE-Tokenizer con vocabulario de 48.000 entradas.

## Casos de uso

- Investigacion sobre MoE pequenos: el modelo sirve como referencia reproducible para estudiar enrutamiento top-2, load-balancing y atencion multi-escala en un presupuesto de ~100M parametros, con codigo y pesos abiertos.
- Fine-tuning supervisado en arabe: al ser un base model sin alineacion, es un punto de partida para SFT o DPO sobre tareas concretas (clasificacion, resumen, generacion de dialogos) con la licencia CC-BY-4.0.
- Experimentos de cuantizacion y despliegue ligero: sus ~61M parametros activos y 0,2 GB de repo permiten probar tecnicas de bateria/eficiencia y conversiones (por ejemplo, a otros formatos) en hardware modesto, aunque no existen variantes cuantizadas publicadas.
- Docencia en arquitecturas de transformers: el codigo propio (model.py) y la tabla de reparto de parametros por componente lo hacen util para explicar GQA, RoPE, RMSNorm, SwiGLU y MoE en un caso real.
- Generacion de texto exploratoria en arabe: continuacion de prefijos para prototipos de texto (por ejemplo, completar frases en aplicaciones de demostracion), revisando siempre la salida.
- Comparativas de familia: sirve como miembro de la serie MSSE-100M (junto a las variantes en urdu) para evaluar el efecto de la categoria del dataset en la calidad del modelo con la misma configuracion y semilla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta una loss aproximada de 2 a 3 y advierte de que la loss por si sola no indica utilidad ni precision de la salida.

## Requisitos de hardware

- Inferencia en FP16: los 98,55 millones de parametros requieren aproximadamente 0,20 GB solo de pesos; con cache de KV y estados intermedios, el pico de VRAM estimado es de menos de 1 GB para secuencias de 2048 tokens, aunque no se publican mediciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; cabria en GPUs consumer antiguas y en CPU, si bien el autor no publica pruebas de rendimiento.
- Opciones de despliegue: el modelo requiere su propio codigo (model.py) y no carga con `AutoModelForCausalLM`; la ruta documentada es cargar con `safetensors.torch.load_file` y el tokenizador MSSE-Tokenizer. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MSSE-100M-Arabic-3 | 98,55M | ~61M | 2048 entrenados (8192 configurado) | Arabe | CC-BY-4.0 | Hugging Face, codigo propio |
| MSSE-100M-Urdu-1 a -8 | ~100M (serie MSSE) | no disponible en detalle | 2048 entrenados | Urdu | No disponible en la informacion | Hugging Face, misma familia |
| Otros modelos de ~100M en arabe | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada es con las variantes de la propia familia MSSE-100M en urdu, que comparten configuracion, semilla y objetivo de 625 millones de tokens; no se dispone de datos comparativos con modelos externos de tamano o tarea similar en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo base pequeno: puede producir texto falso, repetitivo o incoherente; no sigue instrucciones.
- Riesgo de alucinacion alto por la escala y por el volumen de datos (625 millones de tokens), muy por debajo de los modelos de uso general.
- Puede reflejar sesgos, errores o contenido ofensivo presentes en los datos de entrenamiento.
- Entrenado solo en arabe: rendimiento debil fuera de ese idioma.
- Contexto efectivo de 2048 tokens, aunque la configuracion permita hasta 8192; las capas globales existen pero el modelo no se entreno mas alla de 2048.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; el autor anade peticiones de uso responsable que no anaden condiciones a la licencia.
- Fuera de alcance: decisiones medicas, legales, financieras o de seguridad y cualquier uso donde un error pueda causar dano.
- Integracion: no es compatible con `AutoModelForCausalLM`, lo que complica el uso con bibliotecas y servidores estandar.
- No se publican benchmarks ni mediciones de latencia; solo una loss aproximada de 2 a 3.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mateenkhan1122/alif-arabic-03-100m
- Tokenizador MSSE-Tokenizer: https://huggingface.co/mateenkhan1122/MSSE-Tokenizer
- Dataset MSSE-Dataset-Arabic: https://huggingface.co/datasets/mateenkhan1122/MSSE-Dataset-Arabic
- MSSE-100M-Urdu-1: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-1
- MSSE-100M-Urdu-2: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-2
- MSSE-100M-Urdu-3: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-3
- MSSE-100M-Urdu-4: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-4
- MSSE-100M-Urdu-5: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-5
- MSSE-100M-Urdu-6: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-6
- MSSE-100M-Urdu-7: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-7
- MSSE-100M-Urdu-8: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-8
