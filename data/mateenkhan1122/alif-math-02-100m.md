# Mateenkhan1122/alif-math-02-100m

## Resumen

alif-math-02-100m (denominado MSSE-100M-Math-2 en su model card) es un modelo de generacion de texto orientado a matematicas, desarrollado desde cero por Abdul Mateen (usuario de Hugging Face Mateenkhan1122) dentro de la familia MSSE (Multi-scale Sparse Expert). Se trata de un modelo de lenguaje causal con arquitectura de mezcla de expertos dispersa (MoE) de 98.550.272 parametros totales, de los que unos 61 millones se activan por token, con un vocabulario de 48.000 tokens y una longitud de entrenamiento de 2.048 tokens.

El modelo es una base pretrained sin etapa de instruction tuning ni alineamiento de seguridad, entrenada con un objetivo de 500 millones de tokens sobre el dataset MSSE-Dataset-Math. Su relevancia es principalmente experimental: sirve como banco de pruebas de bajo coste para investigar arquitecturas MoE pequenas con atencion multi-escala (ventana deslizante local combinada con capas de atencion global), y como punto de partida para fine-tuning en tareas matematicas.

Su huella es muy reducida (repositorio de 0,2 GB en safetensors FP16) y su licencia CC-BY-4.0 permite uso comercial y derivados con atribucion, lo que lo hace accesible para experimentacion en GPU de consumo. No obstante, al ser un modelo base de ~100 M de parametros entrenado con pocos tokens y sin benchmarks publicados, su calidad practica es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con MoE dispersa y atencion multi-escala (sliding window local + capas globales) |
| Parametros totales | 98.550.272 |
| Parametros activos | ~61 millones por token |
| Longitud de contexto | 2.048 tokens entrenados; maximo configurado 8.192 (no entrenado mas alla de 2.048) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16 safetensors; no se documentan versiones cuantizadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (FP16); requiere codigo propio (`model.py`) |

Especificaciones adicionales aportadas por el autor: 12 capas, hidden size 512, 8 cabezas de query y 2 de key-value (GQA), ventana deslizante local de 4.096 tokens con atencion global en las capas 3, 7 y 11 (indexadas desde 0), 1 experto compartido y 6 expertos enrutados por capa con top-2 por token, bloque de experto SwiGLU con tamano intermedio 512, RMSNorm pre-norm, RoPE con theta 500.000, embeddings de entrada y salida atados y sin terminos de bias en las capas lineales. Desglose de parametros: expertos 66.060.288, embedding atado 24.576.000, atencion 7.864.320, routers 36.864 y normalizacion 12.800.

## Arquitectura y entrenamiento

El modelo emplea un transformer causal de 12 capas y anchura 512 con atencion de queries agrupadas (8 cabezas Q, 2 KV) y un esquema de atencion multi-escala: la mayoria de capas usan una ventana deslizante local de 4.096 tokens, mientras que las capas 3, 7 y 11 aplican atencion global. Cada capa incorpora un bloque MoE con un experto compartido que se ejecuta siempre y seis expertos enrutados de los que se seleccionan los dos mejores por token, con una perdida auxiliar de balanceo de carga de coeficiente 0,01. El bloque de experto es SwiGLU con dimension intermedia 512. Se usa RMSNorm pre-norm, embeddings rotatorios con theta 500.000 y pesos de embedding atados entre entrada y salida.

El entrenamiento se realizo con AdamW (betas 0,9 y 0,95), learning rate pico de 6e-4 con 200 pasos de warmup y decaimiento coseno hasta el 10 % del pico, weight decay 0,1, clipping de gradiente 1,0 y precision mixta (bfloat16 o float16). Cada paso de optimizador procesa 131.072 tokens y se planificaron aproximadamente 3.815 pasos, lo que corresponde al objetivo de 500 millones de tokens. La inicializacion usa semilla 1234, compartida en toda la familia. Los datos provienen del dataset MSSE-Dataset-Math: se toma el texto de cada registro, se unen campos como instruction y answer con saltos de linea, se tokeniza cada documento anadiendo `</s>` y se empaqueta en secuencias de longitud fija. No se documenta ninguna etapa de RLHF, DPO ni instruction tuning.

## Capacidades

- Generacion de texto causal en ingles, orientada a contenido matematico (expresiones, ecuaciones, problemas).
- Modelo base pretrained: completa texto, pero no esta entrenado para seguir instrucciones.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles segun los metadatos del Hub.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.
- Compatible con decodificacion autoregresiva estandar (top-k, top-p, temperatura) mediante el codigo propio del repositorio.

## Casos de uso

- Investigacion sobre MoE pequenas: el modelo permite estudiar el comportamiento de routers top-2 con experto compartido y perdida auxiliar de balanceo en un presupuesto de computo reducido, comparando curvas de perdida entre variantes de la familia MSSE.
- Experimentos de atencion multi-escala: al combinar ventana deslizante de 4.096 con capas globales, sirve para analizar el impacto de patrones de atencion hibridos en modelos de ~100 M de parametros.
- Punto de partida para fine-tuning matematico: al ser una base pretrained con licencia CC-BY-4.0, puede afinarse con datos etiquetados de aritmetica o algebra para tareas acotadas de resolucion de ecuaciones.
- Educacion e demostraciones: util para ilustrar en clase como funciona un MoE, la tokenizacion con vocabulario de 48.000 y la generacion autoregresiva con codigo minimo en PyTorch.
- Generacion de continuaciones de enunciados matematicos: en pipelines de aumento de datos, puede completar prefijos como "2x + 5 = 15, so x =" para generar borradores que luego se filtran y validan.
- Banco de pruebas de despliegue ligero: por su tamano (0,2 GB en FP16) es adecuado para validar scripts de carga con safetensors y tokenizers en entornos con GPU modesta antes de escalar a modelos mayores.
- Estudio de riesgos de modelos base sin alineamiento: sirve para documentar comportamientos de repeticion, incoherencia y sesgos en modelos pequenos entrenados sin RLHF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta una perdida aproximada de 1,8 a 2 durante el entrenamiento, sin evaluaciones en MMLU, GSM8K, HumanEval ni conjuntos equivalentes. La propia model card advierte de que la perdida por si sola no indica la utilidad o exactitud de las salidas.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 0,2 GB de pesos mas overhead de activaciones y cache KV; cabe holgadamente en cualquier GPU con 2 GB o mas.
- GPU recomendadas: cualquier GPU moderna, incluidas RTX 3060, RTX 4060, RTX 4090, A100 o H100; tambien es viable en CPU para pruebas.
- Cabe en GPU de consumo sin cuantizacion; no se publican versiones GGUF ni cuantizadas, aunque al ser safetensors FP16 puede convertirse a otros formatos con herramientas propias.
- Opciones de despliegue: no es compatible con AutoModelForCausalLM; requiere el `model.py` del repositorio junto con `torch`, `safetensors`, `tokenizers` y `huggingface_hub`. No se documenta integracion con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| alif-math-02-100m (MSSE-100M-Math-2) | 98,55 M totales (~61 M activos) | 2.048 entrenados (8.192 configurado) | CC-BY-4.0 | MoE propia, codigo custom, sin benchmarks |
| MSSE-100M-Urdu (familia del mismo autor) | ~100 M | No disponible en la informacion | No disponible | Variante en urdu, 625 M tokens objetivo |
| Alternativas generales de ~100 M (p. ej. GPT-2 small, distilgpt2) | 82-124 M | 1.024 | MIT / Apache-2.0 (segun variante) | Estandar de transformers, ampliamente evaluadas |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada; la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Modelo base pequeno: puede producir texto falso, repetitivo o incoherente.
- No sigue instrucciones; no debe usarse como asistente conversacional sin fine-tuning.
- Puede reflejar sesgos, errores o contenido ofensivo presente en los datos de entrenamiento.
- Entrenado para una unica categoria (matematicas); se esperan resultados debiles fuera de ese dominio.
- Ventana de contexto efectiva de 2.048 tokens, aunque la configuracion declare 8.192; no fue entrenado con secuencias mas largas.
- Idioma limitado al ingles.
- No se publican benchmarks ni evaluaciones independientes; la perdida reportada (~1,8-2) es aproximada y no mide calidad.
- No compatible con AutoModelForCausalLM: requiere cargar el codigo `model.py` del repositorio, lo que implica revisar y confiar en codigo de terceros.
- Uso fuera de alcance segun el autor: decisiones medicas, legales, financieras o de seguridad, y cualquier aplicacion donde un error pueda causar dano.
- La licencia CC-BY-4.0 permite uso comercial y obras derivadas con atribucion; las peticiones de uso responsable del autor no anaden condiciones legales.

## Enlaces

- Hugging Face: https://huggingface.co/Mateenkhan1122/alif-math-02-100m
- Tokenizer: https://huggingface.co/mateenkhan1122/MSSE-Tokenizer
- Dataset: https://huggingface.co/datasets/mateenkhan1122/MSSE-Dataset-Math
- Familia MSSE (ejemplo): https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-1
