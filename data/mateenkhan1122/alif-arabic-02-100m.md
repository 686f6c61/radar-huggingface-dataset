# Mateenkhan1122/alif-arabic-02-100m

## Resumen
ALIF Arabic 02 100M (MSSE-100M-Arabic-2) es un modelo de generacion de texto en arabe de la familia MSSE (Multi-scale Sparse Expert), desarrollado desde cero por Abdul Mateen. Se trata de un modelo base causal de tipo Mixture-of-Experts con 98.550.272 parametros totales, de los cuales unos 61 millones estan activos por token, y un vocabulario de 48.000 tokens.

Su interes radica en combinar dos tecnicas poco habituales en modelos de este tamano: enrutamiento disperso de expertos (un experto compartido siempre activo y 6 expertos enrutados, de los que se seleccionan los 2 principales por token) y atencion multi-escala, con capas locales de ventana deslizante de 4096 tokens y capas globales en las posiciones 3, 7 y 11. Fue entrenado con unos 625 millones de tokens sobre el dataset MSSE-Dataset-Arabic, una cifra muy por debajo de los regimenes de entrenamiento de modelos comparables.

Es relevante ahora como material de investigacion reproducible para experimentar con arquitecturas MoE dispersas de baja escala y como punto de partida para fine-tuning en arabe. El propio autor lo situa como modelo de investigacion y educacion, sin ajuste por instrucciones ni alineamiento de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con Mixture-of-Experts disperso y atencion multi-escala |
| Parametros totales | 98.550.272 |
| Parametros activos | Aproximadamente 61 millones por token |
| Longitud de contexto | 2048 tokens entrenados; maximo configurado 8192 (no entrenado mas alla de 2048) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16 safetensors) |
| Idiomas soportados | Arabe (ar) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (FP16) |

Otros datos tecnicos: vocabulario de 48.000 tokens con tokenizer propio MSSE-Tokenizer; 12 capas y dimension oculta 512; 8 cabezas de consulta y 2 cabezas clave-valor (grouped-query attention); 1 experto compartido y 6 expertos enrutados por capa con top-2; bloque experto SwiGLU con tamano intermedio 512; RMSNorm con pre-norm; embeddings posicionales rotatorios con theta 500.000; embeddings de entrada y salida atados; sin terminos de sesgo en las capas lineales. Desglose de parametros: expertos 66.060.288, embedding atado 24.576.000, atencion 7.864.320, routers 36.864, normalizacion 12.800.

## Arquitectura y entrenamiento

El modelo es un transformer causal de 12 capas con dimension oculta 512 que sustituye el bloque feed-forward denso por un bloque MoE disperso: cada capa contiene un experto compartido que se ejecuta siempre y 6 expertos enrutados con activacion top-2 por token, todo con SwiGLU de tamano intermedio 512. El router se regulariza con una perdida auxiliar de balanceo de carga con coeficiente 0,01. La atencion es de tipo grouped-query con 8 cabezas de consulta y 2 de clave-valor, y combina capas locales con ventana deslizante de 4096 tokens con capas de atencion global en los indices 3, 7 y 11. Se emplean RMSNorm pre-norm, RoPE con theta 500.000, embeddings atados y ausencia de sesgos en las capas lineales.

El entrenamiento se realizo con AdamW (betas 0,9 y 0,95), tasa de aprendizaje maxima 6e-4, warmup de 200 pasos y decaimiento coseno hasta el 10 % del pico, weight decay 0,1 y recorte de gradiente 1,0. Se procesaron 131.072 tokens por paso de optimizador durante aproximadamente 4.769 pasos, con un objetivo de 625 millones de tokens en precision mixta (bfloat16 o float16) y semilla de inicializacion 1234, compartida en toda la familia. El preprocesado extrae el texto de cada registro, une campos como instruction y answer con saltos de linea, tokeniza cada documento, lo termina con el token `</s>` y empaqueta las secuencias a longitud fija. No hay etapa de instruction tuning, RLHF ni DPO: es un modelo base puro.

## Capacidades
- Generacion de texto en arabe en modo completado de secuencia, con decodificacion autorregresiva y muestreo por temperatura sobre logits.
- Modelado de lenguaje causal con contexto efectivo de 2048 tokens, ampliable teoricamente a 8192 segun configuracion, aunque no hay entrenamiento por encima de 2048.
- Enrutamiento MoE disperso con activacion de aproximadamente el 62 % de los parametros por token, lo que reduce el coste de inferencia respecto a un modelo denso del mismo tamano total.
- Atencion multi-escala con ventana deslizante de 4096 tokens y capas globales intercaladas.
- Tokenizer propio MSSE-Tokenizer con vocabulario de 48.000 piezas orientado a arabe.
- No dispone de soporte de tool calling o function calling.
- No dispone de modo de razonamiento explicito ni de etiquetas think.
- No dispone de capacidades de vision, audio ni multimodalidad.
- No es capaz de seguir instrucciones de forma fiable al no haber sido ajustado por instrucciones.

## Casos de uso
- Investigacion sobre MoE de baja escala: el modelo permite estudiar el comportamiento de routers top-2 con experto compartido y perdida de balanceo de carga en un regimen de 12 capas y 512 de dimension, con pesos abiertos y codigo propio (`model.py`) reproducible.
- Experimentos educativos de entrenamiento desde cero: como el pipeline completo (tokenizer, dataset, configuracion de optimizador y semilla) esta documentado, sirve de plantilla para cursos y practicas de preentrenamiento sobre una GPU de gama media.
- Fine-tuning especifico de dominio en arabe: el modelo se ofrece explicitamente como punto de partida para entrenamiento adicional o ajuste fino, por ejemplo para completar titulares, resumenes o texto administrativo en arabe con un presupuesto de calculo reducido.
- Generacion de texto asistida de bajo coste: con unos 61 millones de parametros activos cabe en tarjetas de consumo, por lo que resulta viable para prototipos de completado de texto en arabe en entornos sin aceleradores de datacenter.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio pesa 0,2 GB en FP16, lo que permite probar diferentes precisiones y medir su impacto en la calidad del texto generado sobre un modelo pequeno.
- Estudio de escalado de contexto: la mezcla de capas locales (ventana 4096) y globales permite analizar la evolucion de la perplejidad al extender la generacion mas alla de los 2048 tokens de entrenamiento.
- Deteccion de sesgos y calidad de datos en corpus arabes: el modelo puede emplearse como sonda para observar que patrones del MSSE-Dataset-Arabic quedan reflejados en la generacion, dado que el autor advierte de posibles sesgos y contenido ofensivo heredados del dataset.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de evaluacion reportado por el autor es una perdida de aproximadamente 2 a 3, cifra aproximada que, como el propio autor senala, no refleja por si sola la utilidad o precision de las salidas. No hay resultados de MMLU, HumanEval, GSM8K ni de evaluaciones en arabe como AraBench o ArabicMMLU.

## Requisitos de hardware
- VRAM estimada para inferencia en FP16: aproximadamente 0,2 GB de pesos mas la memoria de activaciones y la cache KV para 2048 tokens, en torno a 1 GB en total en configuraciones tipicas.
- VRAM estimada en cuantizacion de 8 bits: del orden de 0,1 GB de pesos; en 4 bits, unas decenas de megabytes, aunque el repositorio solo publica pesos FP16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente, incluidas GTX 1650, RTX 3060, RTX 4090, A100 y H100; el modelo es muy pequeno para aceleradores de datacenter.
- Cabe sin problema en GPU de consumo de gama baja y tambien en CPU, dado su tamano inferior a 100 millones de parametros.
- Opciones de despliegue: al usar codigo propio (`model.py`) y no ser compatible con `AutoModelForCausalLM`, no se puede cargar directamente con vLLM, TGI, llama.cpp u Ollama sin conversiones o implementaciones propias. El procedimiento documentado es cargar `model.safetensors` con `safetensors` y la tokenizacion con `tokenizers` desde el repositorio MSSE-Tokenizer.
- Latencia y throughput: no disponible. No se han publicado mediciones de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ALIF Arabic 02 100M | 98,55 M totales; aprox. 61 M activos | 2048 entrenados; 8192 configurado | MoE disperso, attention multi-escala | CC-BY-4.0 | Hugging Face, codigo propio |
| MSSE-100M-Urdu-1 a 8 | Aproximadamente 100 M cada uno | 2048 entrenados segun familia | MoE disperso, misma familia | CC-BY-4.0 | Hugging Face |
| Alternativas densas de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa mas directa disponible es con los ocho modelos de la familia MSSE-100M-Urdu, que comparten arquitectura, semilla de inicializacion (1234), objetivo de 625 millones de tokens y licencia, cambiando unicamente el idioma de destino (urdu frente a arabe). No se dispone de datos de benchmarks que permitan comparar rendimiento con modelos densos de tamano equivalente.

## Limitaciones y advertencias
- Es un modelo base de aproximadamente 100 millones de parametros: puede generar texto falso, repetitivo o incoherente, especialmente en generaciones largas.
- No ha recibido ajuste por instrucciones ni alineamiento de seguridad; es probable que no siga instrucciones y que produzca contenido inapropiado.
- Riesgo de alucinacion elevado por el volumen reducido de entrenamiento (625 millones de tokens) y por una perdida de entrenamiento aun alta (2 a 3).
- Esta entrenado solo en arabe: el rendimiento fuera de ese idioma es debil por diseno.
- Puede reflejar sesgos, errores o contenido ofensivo presentes en el MSSE-Dataset-Arabic.
- El contexto efectivo es de 2048 tokens; aunque la configuracion permite hasta 8192, no se entreno por encima de 2048 y la calidad mas alla de ese limite no esta garantizada.
- La licencia CC-BY-4.0 permite uso comercial con atribucion, pero el autor declara fuera de alcance los ambitos medico, legal, financiero y de seguridad, asi como cualquier uso en el que un error pueda causar dano.
- El autor solicita no emplear el modelo para ataques a sistemas, malware, fraude, acoso, invasion de privacidad o desinformacion, revisar las salidas antes de depender de ellas e indicar a las personas cuando lean texto generado por maquina.
- Integracion limitada: no es compatible con `AutoModelForCausalLM`, requiere el `model.py` del repositorio y no hay pesos en formatos GGUF ni cuantizaciones publicadas.
- Sin descargas ni likes en el momento de la consulta: no existe comunidad que haya validado el comportamiento del modelo en produccion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Mateenkhan1122/alif-arabic-02-100m
- Tokenizer MSSE: https://huggingface.co/mateenkhan1122/MSSE-Tokenizer
- Dataset de entrenamiento: https://datasets.huggingface.co/mateenkhan1122/MSSE-Dataset-Arabic
- Familia MSSE-100M-Urdu-1: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-1 (y variantes MSSE-100M-Urdu-2 a MSSE-100M-Urdu-8 en el mismo espacio de nombres)
- Paper, blog, repositorio de codigo independiente y demos: no disponibles en la informacion proporcionada.
