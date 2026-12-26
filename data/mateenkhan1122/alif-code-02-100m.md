# Mateenkhan1122/alif-code-02-100m

## Resumen

MSSE-100M-Code-2 (Alif Code 02 100M) es un modelo de lenguaje causal de la familia MSSE (Multi-scale Sparse Expert), desarrollado por Abdul Mateen (usuario Mateenkhan1122) y publicado en Hugging Face bajo licencia CC-BY-4.0. Se trata de un Mixture-of-Experts disperso de 98.550.272 parámetros totales, de los cuales aproximadamente 61 millones se activan por token, entrenado desde cero y sin instrucciones ni alineamiento de seguridad. Su especialidad declarada es la generación de texto de tipo código, con vocabulario de 48.000 tokens y secuencias de entrenamiento de 2.048 tokens.

El modelo es relevante como pieza de investigación y formación sobre arquitecturas MoE compactas: combina atención agrupada por consultas (8 cabezas de query y 2 de key-value), atención global en las capas 3, 7 y 11, y ventanas deslizantes de 4.096 tokens en el resto. No es un modelo listo para producción: es un base model sin post-entrenamiento, con una pérdida aproximada de 2 declarada por el autor y sin benchmarks publicados. Su utilidad radica en servir de punto de partida para fine-tuning y experimentos sobre enrutado de expertos, no en tareas reales de generación de código fiable.

La versión publicada incluye pesos FP16 en safetensors, un tokenizador propio (MSSE-Tokenizer) y código de inferencia propio (model.py), lo que impide cargarlo con AutoModelForCausalLM y obliga a una integración manual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con MoE disperso (1 experto compartido + 6 expertos enrutados, top-2), atención GQA con capas locales de ventana deslizante 4096 y capas globales (3, 7, 11) |
| Parametros totales | 98.550.272 |
| Parametros activos | ~61.000.000 por token |
| Longitud de contexto | 2.048 tokens de entrenamiento; máximo configurado 8.192 (no entrenado más allá de 2.048) |
| Tipos de cuantizacion | no disponible (solo pesos FP16 publicados; cuantización a GGUF o 4/8 bits no documentada) |
| Idiomas soportados | inglés (en) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors (FP16) |

Otros datos: 12 capas, hidden size 512, vocabulario 48.000, embeddings de entrada y salida atados, RMSNorm pre-norm, RoPE con theta 500.000, sin sesgos en capas lineales, SwiGLU con tamaño intermedio 512. Desglose de parámetros: expertos 66.060.288; embeddings (atados) 24.576.000; atención 7.864.320; routers 36.864; normalización 12.800. Tamaño del repositorio: 0,2 GB. Descargas y likes: 0.

## Arquitectura y entrenamiento

El modelo sigue un diseño de transformer causal con mezcla de expertos dispersa. Cada una de las 12 capas contiene un experto compartido que se ejecuta siempre y seis expertos enrutados, de los que se activan los dos con mayor puntuación por token. El bloque de experto usa SwiGLU con dimensión intermedia 512. La atención emplea 8 cabezas de query y 2 de key-value (grouped-query attention), con ventana deslizante de 4.096 tokens en las capas locales y atención global en las capas 3, 7 y 11. El enrutador se regulariza con una pérdida auxiliar de balanceo de carga con coeficiente 0,01. Se aplican RMSNorm pre-norm, RoPE con theta 500.000 y embeddings atados.

El entrenamiento se hizo con AdamW (betas 0,9 y 0,95), learning rate pico de 6e-4, warmup de 200 pasos y decaimiento coseno hasta el 10% del pico, weight decay 0,1, clipping de gradiente 1,0 y precisión mixta (bfloat16 o float16). Cada paso de optimizador procesa 131.072 tokens, con unas 3.815 iteraciones planificadas y un objetivo de 500 millones de tokens. La inicialización usa semilla 1234, compartida por toda la familia. Los datos provienen del dataset MSSE-Dataset-Code: se extrae el texto de cada registro, se unen con saltos de línea campos como instruction y answer, se tokeniza cada documento con `</s>` al final y se empaqueta en secuencias de longitud fija. No hay etapas de RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generación de texto autorregresiva orientada a código en inglés (definiciones de funciones, fragmentos de código).
- Razonamiento básico de lenguajes de programación: el modelo se entrenó exclusivamente en la categoría Code.
- Soporte multi-escala de contexto: ventana deslizante local de 4.096 tokens y atención global en tres capas, aunque entrenado solo hasta 2.048.
- Enrutado MoE disperso con activación de ~61 millones de parámetros por token sobre 98,5 millones totales.
- No dispone de tool calling, function calling ni capacidades de agente.
- No dispone de modo de razonamiento extendido ni de etiquetas think.
- No dispone de visión, audio ni multimodalidad.
- No está ajustado por instrucciones: no sigue órdenes de forma fiable.
- Capacidad multilingüe limitada al inglés; sin soporte declarado de otros idiomas.

## Casos de uso

- Investigación académica sobre MoE dispersos: el modelo permite estudiar el comportamiento de routers, pérdidas auxiliares de balanceo y activación top-2 en un presupuesto de cómputo reducido (98,5 M de parámetros, repositorio de 0,2 GB).
- Fine-tuning supervisado para autocompletado de código: al ser un base model preentrenado sobre código, puede adaptarse con datos propios de un dominio concreto (por ejemplo, un SDK o una API interna) mediante SFT.
- Educación y laboratorios de formación: su tamaño permite ejecutar la inferencia completa y entrenar desde cero en una GPU de consumo, con fines didácticos sobre arquitecturas transformer y MoE.
- Prototipado de routers y estudios de escala: la familia MSSE comparte semilla de inicialización 1234 y estructura, lo que facilita comparaciones controladas entre variantes (la familia incluye modelos de urdu con objetivo de 625 M de tokens).
- Generación de fragmentos cortos en pipelines experimentales: con pocos pasos de decodificación y validación posterior, como demostrador interno de un flujo de generación de código.
- Base para experimentos de cuantización y despliegue ligero: con solo 98,5 M de parámetros, es útil para medir el impacto de cuantización FP16 frente a otras precisiones en calidad de salida y memoria ocupada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta una pérdida aproximada de 2, sin métricas de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 0,2 GB por peso (98,55 M × 2 bytes), más overhead de activaciones y caché KV, que con 2.048 tokens de contexto y GQA (2 cabezas KV) es reducido; el total práctico se sitúa en torno a 0,5-1 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM, incluidas RTX 3050, RTX 3060, RTX 4060 y superiores; también cabe en A100 o H100 sin aprovechamiento de su capacidad.
- Cabe en GPU de consumo y en CPU; el repositorio completo ocupa 0,2 GB.
- Opciones de despliegue: no es compatible con AutoModelForCausalLM ni, por tanto, con vLLM o TGI de forma directa; requiere cargar model.py con safetensors y tokenizers, como describe la model card. No consta conversión a GGUF para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MSSE-100M-Code-2 | 98,55 M totales / ~61 M activos | 2.048 entrenados (8.192 configurados) | MoE dispersa | CC-BY-4.0 | Hugging Face, pesos FP16 safetensors |
| MSSE-100M-Urdu-1 a -8 | ~100 M | 2.048 (según familia) | MoE dispersa | no disponible en la ficha | Hugging Face, familia del mismo autor |
| Otros modelos pequeños de código (p. ej. 100-150 M) | no disponible | no disponible | transformer denso | no disponible | no disponible |

No se dispone de datos de benchmarks de ninguno de los modelos citados, por lo que la comparación se limita a parámetros, contexto, licencia y disponibilidad. El valor diferencial de MSSE-100M-Code-2 es su arquitectura MoE con expertos compartidos y enrutados a este tamaño, poco frecuente en modelos de menos de 100 M.

## Limitaciones y advertencias

- Base model sin ajuste por instrucciones ni alineamiento: puede no seguir directrices y producir texto repetitivo, incoherente o incorrecto.
- Riesgo elevado de alucinación y de código no ejecutable: la pérdida aproximada de 2 no garantiza utilidad práctica.
- Sesgos, errores y contenido ofensivo heredados de los datos de entrenamiento, no evaluados ni mitigados.
- Idioma único (inglés): rendimiento muy bajo fuera de ese idioma, incluido el castellano.
- Contexto efectivo de 2.048 tokens; la ventana de 4.096 y el máximo configurado de 8.192 no fueron entrenados.
- Entrenado solo en la categoría Code: fuera de ese dominio el comportamiento es débil.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el autor pide no usar el modelo para atacar sistemas, crear malware, fraude, acoso, invasión de privacidad o desinformación, y exige revisión humana antes de depender de sus salidas.
- Fuera de alcance: decisiones médicas, legales, financieras o de seguridad, y cualquier uso donde un error pueda causar daño.
- Integración manual obligatoria: no carga con AutoModelForCausalLM; requiere model.py, safetensors y tokenizers, lo que complica su uso en ecosistemas estándar.
- Sin benchmarks independientes ni información de cuantización: el rendimiento real no está verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mateenkhan1122/alif-code-02-100m
- Tokenizador: https://huggingface.co/mateenkhan1122/MSSE-Tokenizer
- Dataset de entrenamiento: https://huggingface.co/datasets/mateenkhan1122/MSSE-Dataset-Code
- Familia MSSE (ejemplo, Urdu-1): https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-1
- Paper, blog o demo: no disponible
