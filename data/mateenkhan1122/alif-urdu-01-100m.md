# Mateenkhan1122/alif-urdu-01-100m

## Resumen

MSSE-100M-Urdu-1 es un modelo de generacion de texto en urdu desarrollado por Abdul Mateen (publicado en el Hub bajo el usuario `Mateenkhan1122`) y perteneciente a la familia MSSE (Multi-scale Sparse Expert). Se trata de un modelo causal de tipo Mixture-of-Experts (MoE) disperso, entrenado desde cero, con 98.550.272 parametros totales y aproximadamente 61 millones de parametros activos por token. Su vocabulario es de 48.000 tokens y se entreno con secuencias de 2048 tokens, aunque la configuracion admite hasta 8192.

El modelo es una base preentrenada: no incluye etapas de ajuste por instrucciones ni alineamiento de seguridad, por lo que su uso previsto es la investigacion sobre MoE pequenos, la educacion y el punto de partida para fine-tuning. Es relevante como ejemplo de arquitectura MoE de escala reducida (menos de 100 millones de parametros) en un idioma de bajos recursos como el urdu, con pesos liberados en safetensors FP16 bajo licencia CC-BY-4.0.

El repositorio se publico el 26 de diciembre de 2026, ocupa 0,2 GB, no registra descargas ni likes en el momento de redactar esta ficha y utiliza codigo propio (`model.py`), por lo que no se carga mediante `AutoModelForCausalLM`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con Mixture-of-Experts disperso (MSSE), atencion multi-escala |
| Parametros totales | 98.550.272 |
| Parametros activos | Aproximadamente 61 millones por token |
| Longitud de contexto | 2048 tokens entrenados; maximo configurado de 8192 |
| Tipos de cuantizacion | No disponible (pesos liberados en FP16 safetensors) |
| Idiomas soportados | Urdu (ur) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (FP16) |

Desglose de parametros por componente segun la model card:

| Componente | Parametros |
|---|---|
| Expertos (todas las capas) | 66.060.288 |
| Embedding de tokens (atado) | 24.576.000 |
| Atencion | 7.864.320 |
| Routers | 36.864 |
| Normalizacion | 12.800 |
| Total | 98.550.272 |

## Arquitectura y entrenamiento

El modelo tiene 12 capas y un tamano oculto de 512. La atencion usa 8 cabezas de consulta y 2 cabezas clave-valor (grouped-query attention). El contexto es multi-escala: las capas locales aplican una ventana deslizante de 4096 tokens y las capas 3, 7 y 11 (contando desde 0) usan atencion global. Cada capa incorpora un experto compartido que siempre se ejecuta y 6 expertos enrutados de los que se seleccionan los dos mejores por token (top-2). Los bloques de experto usan SwiGLU con tamano intermedio de 512. Adicionalmente emplea RMSNorm en pre-norm, embeddings posicionales rotatorios con theta 500.000, embeddings de entrada y salida atados y capas lineales sin sesgo. El router utiliza una perdida auxiliar de balanceo de carga con coeficiente 0,01.

El entrenamiento uso AdamW con betas (0,9, 0,95), tasa de aprendizaje maxima de 6e-4, warmup de 200 pasos y decaimiento coseno hasta el 10 % del pico, weight decay de 0,1 y recorte de gradiente de 1,0. Se procesaron 131.072 tokens por paso de optimizador durante unos 4.769 pasos planificados, con un objetivo de 625 millones de tokens, en precision mixta (bfloat16 o float16) y semilla de inicializacion 1234. Los datos provienen del dataset `mateenkhan1122/MSSE-Dataset-Urdu`: el texto se extrae de cada registro, los campos como instruccion y respuesta se unen con saltos de linea, cada documento se tokeniza y termina con `</s>`, y despues se empaqueta en secuencias de longitud fija. No se menciona RLHF ni DPO; el pipeline no incluye ajuste por instrucciones.

## Capacidades

- Generacion de texto autoregresiva en urdu como modelo base preentrenado.
- Modelado causal de lenguaje y continuacion de texto.
- Capacidad de servir como punto de partida para fine-tuning o continuacion del preentrenamiento.
- Uso experimental para estudio de enrutamiento MoE y balanceo de carga entre expertos.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Multilingue: limitado al urdu; se esperan resultados debiles fuera de ese idioma.
- Modo de razonamiento o vision/audio: no disponible.

## Casos de uso

- Investigacion sobre MoE de escala reducida: permite estudiar el comportamiento del enrutamiento top-2 con 6 expertos y un experto compartido en un modelo de menos de 100 millones de parametros, con coste de entrenamiento medido en 625 millones de tokens.
- Experimentos de continuacion de preentrenamiento: al ser un modelo base sin alineamiento, sirve como inicializacion para probar corpus adicionales en urdu antes de escalar a modelos mayores.
- Fine-tuning supervisado academico: util como ejercicio de ajuste de instrucciones con un dataset reducido, dado su tamano y el reducido numero de parametros activos por token.
- Generacion de texto en entornos de muy pocos recursos: los aproximadamente 61 millones de parametros activos permiten inferencia en CPU o en GPU de gama baja, util para demostraciones docentes.
- Estudio de atencion multi-escala: la combinacion de ventana deslizante de 4096 tokens y tres capas globales permite comparar patrones de atencion local frente a global en un mismo modelo.
- Evaluacion de tokenizadores en urdu: al ir acompanado del tokenizador MSSE-Tokenizer con 48.000 entradas, permite analizar la eficiencia de compresion y la segmentacion morfologica del urdu en tareas downstream.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que la perdida reportada es aproximadamente 2 a 3, una cifra aproximada facilitada por el autor, que no permite evaluar la calidad ni la exactitud de las salidas. No hay datos de MMLU, HumanEval, GSM8K ni de evaluaciones especificas en urdu.

## Requisitos de hardware

- VRAM estimada para inferencia: con 98,55 millones de parametros en FP16, los pesos ocupan aproximadamente 0,19 GB; con overhead de activaciones y KV cache (12 capas, 2 cabezas KV), el consumo tipico sera de 0,5 a 1 GB.
- GPU recomendadas: no se requiere GPU dedicada; cualquier GPU consumer con 2 GB o mas de VRAM (por ejemplo RTX 3050, RTX 4060 o superiores) es mas que suficiente. En entornos profesionales funcionaria en A100, H100 o L4 sin aprovecharlos minimamente.
- Cabe en GPU consumer: si, en practicamente cualquier tarjeta actual y tambien en CPU.
- Opciones de despliegue: al usar codigo propio (`model.py`) y no ser compatible con `AutoModelForCausalLM`, no hay integracion directa documentada con vLLM, llama.cpp, Ollama o TGI. El uso documentado es cargar `model.safetensors` con `safetensors.torch.load_file` y ejecutar el forward manualmente con PyTorch.
- Latencia y throughput estimados: no disponibles. No se han publicado mediciones.

## Comparativa con modelos similares

No se dispone de datos de rendimiento que permitan una comparativa cuantitativa fiable. La siguiente tabla compara solo aspectos estructurales y de disponibilidad con alternativas de escala parecida del ecosistema abierto; los valores de los modelos de referencia son orientativos y los de MSSE-100M-Urdu-1 provienen de su model card.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MSSE-100M-Urdu-1 | 98,55 M totales, aprox. 61 M activos (MoE) | 2048 entrenados, 8192 maximo | CC-BY-4.0 | Hugging Face, codigo propio |
| SmolLM2-135M | 135 M, denso | 2048 tokens | Apache-2.0 | Hugging Face, transformers |
| Qwen2.5-0.5B | 494 M, denso | 32.768 tokens | Apache-2.0 | Hugging Face, transformers |
| GPT-2 small (124M) | 124 M, denso | 1024 tokens | MIT | Hugging Face, transformers |

Todos ellos superan ampliamente a MSSE-100M-Urdu-1 en tokens de entrenamiento (los modelos citados rondan billones de tokens), y ninguno esta especializado en urdu. La principal singularidad de MSSE-100M-Urdu-1 es su arquitectura MoE dispersa en una escala inferior a 100 millones y su enfoque exclusivo en urdu.

## Limitaciones y advertencias

- Modelo base pequeno: puede generar texto falso, repetitivo o incoherente.
- Es probable que no siga instrucciones, al no haber pasado por ajuste supervisado ni alineamiento.
- Puede reflejar sesgos, errores o contenido ofensivo presente en los datos de entrenamiento.
- Entrenado para una unica categoria e idioma (urdu); el rendimiento fuera del urdu es debil.
- La ventana configurada de 8192 tokens no implica rendimiento en longitudes superiores a 2048, que es la longitud de entrenamiento.
- No se han publicado benchmarks; la perdida aproximada de 2 a 3 no mide utilidad ni exactitud.
- Uso fuera de alcance segun el autor: decisiones medicas, legales, financieras o de seguridad, y cualquier aplicacion donde un error pueda causar dano.
- El modelo no se carga con `AutoModelForCausalLM`; hay que importar el `model.py` del repositorio, lo que anade riesgo de mantencion y de suministro de codigo.
- Licencia CC-BY-4.0: permite uso comercial y modificaciones, pero exige atribucion y no concede garantias.
- El modelo puede cambiar de licencia o desaparecer; el repositorio se publico en diciembre de 2026 y no tiene historial de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mateenkhan1122/alif-urdu-01-100m
- Tokenizador MSSE-Tokenizer: https://huggingface.co/mateenkhan1122/MSSE-Tokenizer
- Dataset MSSE-Dataset-Urdu: https://huggingface.co/datasets/mateenkhan1122/MSSE-Dataset-Urdu
- Familia MSSE-100M-Urdu-1: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-1
- Familia MSSE-100M-Urdu-2: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-2
- Familia MSSE-100M-Urdu-3: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-3
- Familia MSSE-100M-Urdu-4: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-4
- Familia MSSE-100M-Urdu-5: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-5
- Familia MSSE-100M-Urdu-6: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-6
- Familia MSSE-100M-Urdu-7: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-7
- Familia MSSE-100M-Urdu-8: enlace truncado en la model card, no disponible
