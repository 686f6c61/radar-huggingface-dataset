# Mateenkhan1122/alif-english-01-100m

## Resumen
MSSE-100M-English-1 (identificador de pesos: alif-english-01-100m) es un modelo de generacion de texto en ingles de la familia MSSE (Multi-scale Sparse Expert), desarrollado y entrenado desde cero por Abdul Mateen (cuenta de Hugging Face Mateenkhan1122). Es un modelo base causal de tipo Mixture-of-Experts con 98.550.272 parametros totales, de los cuales unos 61 millones se activan por token, y un vocabulario de 48.000 tokens.

El modelo combina capas de atencion local con ventana deslizante de 4096 tokens y capas de atencion global (capas 3, 7 y 11), junto con un experto compartido y 6 expertos enrutados por capa de los que se activan los 2 mejores por token. Fue entrenado con secuencias de 2048 tokens (longitud maxima configurada de 8192, aunque no entrenada mas alla de 2048) sobre un objetivo de 500 millones de tokens procedentes del dataset MSSE-Dataset-English.

Se distribuye como modelo preentrenado sin ajuste por instrucciones ni alineamiento de seguridad, en safetensors FP16 y con licencia CC-BY-4.0. Es relevante para investigacion sobre MoE de pequeno tamano, docencia y experimentacion, y como punto de partida para fine-tuning, pero no esta pensado para tareas de produccion que requieran exactitud o seguimiento de instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con Mixture-of-Experts disperso (MSSE) y atencion multiescala |
| Parametros totales | 98.550.272 |
| Parametros activos | Aproximadamente 61 millones por token |
| Longitud de contexto | Entrenada con 2048 tokens; maximo configurado 8192 (no entrenada mas alla de 2048) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16; no se documentan cuantizaciones GGUF, int8 ni int4) |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (FP16), con codigo propio en model.py |

Otros detalles de arquitectura: 12 capas, dimension oculta 512, 8 cabezas de consulta y 2 de clave-valor (GQA), RMSNorm pre-norm, embeddings rotatorios con theta 500.000, embeddings de entrada y salida atados (24.576.000 parametros), sin sesgos en las capas lineales. Desglose de parametros: expertos 66.060.288, embeddings atados 24.576.000, atencion 7.864.320, routers 36.864 y normalizacion 12.800.

## Arquitectura y entrenamiento
La arquitectura es un transformer causal de 12 capas con dimension oculta 512. La atencion usa grouped-query attention (8 cabezas de consulta, 2 de clave-valor) y un esquema multiescala: las capas locales aplican una ventana deslizante de 4096 tokens y las capas 3, 7 y 11 (indice desde 0) usan atencion global. Cada capa incluye un experto compartido que se ejecuta siempre y 6 expertos enrutados de los que se seleccionan los 2 principales por token; el bloque de experto es SwiGLU con tamano intermedio 512 y el router se regulariza con una perdida auxiliar de balanceo de carga con coeficiente 0.01.

El entrenamiento se hizo desde cero (sin modelo base) con AdamW (betas 0.9 y 0.95), tasa de aprendizaje maxima de 6e-4, calentamiento de 200 pasos y decaimiento coseno hasta el 10 % del pico, weight decay 0.1, recorte de gradiente 1.0 y precision mixta (bfloat16 o float16). Se procesaron 131.072 tokens por paso de optimizador durante unos 3.815 pasos planificados, con un objetivo de 500 millones de tokens. Los datos provienen de MSSE-Dataset-English: cada documento se tokeniza con el tokenizador propio MSSE-Tokenizer (48.000 tokens), se cierra con el token de fin `</s>` y se empaqueta en secuencias de longitud fija. No hubo etapa de RLHF, DPO ni ajuste por instrucciones; la semilla de inicializacion fue 1234, compartida por toda la familia MSSE.

## Capacidades
- Generacion de texto autoregresiva en ingles: continuacion de prompts con muestreo (el ejemplo de la model card usa temperatura 0.8 y top-k mediante muestreo multinomial).
- Modelado de lenguaje causal y puntuacion de secuencias (logits por token) para tareas de evaluacion de perdida.
- Manejo de contexto de hasta 2048 tokens de forma efectiva; ventana configurada hasta 8192 sin entrenamiento especifico mas alla de 2048.
- Capacidades de razonamiento, codigo, matematicas, vision o audio: no disponible (es un modelo base de texto pequeno, sin datos que respalden estas capacidades).
- Tool calling / function calling: no soportado; no hay ajuste por instrucciones ni formato de herramientas.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo no sigue instrucciones de forma fiable.
- Capacidades multilingues: solo ingles; se esperan resultados debiles fuera del ingles.
- Capacidad especial: routing MoE disperso (experto compartido mas 2 de 6 expertos enrutados por token) y atencion multiescala local/global.

## Casos de uso
- Investigacion sobre modelos MoE de pequeno tamano: el modelo permite estudiar el efecto del routing disperso, la perdida auxiliar de balanceo y la atencion multiescala en un modelo de 98,5 millones de parametros entrenado desde cero.
- Docencia y formacion: sirve para explicar de forma practica como se implementa un transformer con expertos y un router, ya que incluye codigo propio (model.py) y un tokenizador independiente.
- Punto de partida para fine-tuning: al ser un modelo base con licencia CC-BY-4.0, se puede continuar el preentrenamiento o aplicar ajuste supervisado sobre dominios concretos en ingles antes de usarlo en tareas especificas.
- Experimentos de eficiencia computacional: con unos 61 millones de parametros activos por token frente a 98,5 millones totales, permite medir el ahorro de calculo del routing en GPUs de gama media.
- Generacion de texto exploratoria en ingles: continuacion de frases o parrafos para prototipos y demostraciones academicas, asumiendo baja calidad y falta de coherencia.
- Evaluacion de pipelines de inferencia: su bajo peso (repositorio de 0,2 GB y FP16) lo hace util para probar cargadores safetensors, bucle de generacion y muestreo en entornos de desarrollo.
- Estudio de tokenizadores: el uso del tokenizador MSSE-Tokenizer de 48.000 tokens permite analizar el impacto del vocabulario en un modelo de este tamano.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

La model card indica una perdida aproximada de 2 a 3 (cifra aproximada del autor) y advierte de que la perdida por si sola no muestra la utilidad o exactitud de las salidas.

## Requisitos de hardware
- VRAM estimada para inferencia: alrededor de 0,2 GB en FP16 para los pesos (98,5 millones de parametros a 2 bytes), mas la memoria de activaciones para la longitud de contexto; en la practica cabe con holgura en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente; tarjetas como RTX 3060, RTX 4060, RTX 4090, A100 o H100 pueden ejecutarlo, aunque para un modelo de este tamano las consumer son adecuadas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: el modelo necesita su propio codigo (model.py) y no se carga con AutoModelForCausalLM; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y no se publican pesos GGUF. El despliegue documentado es mediante torch, safetensors, tokenizers y huggingface_hub.
- Latencia y throughput estimados: no disponible. Por tamano, con unos 61 millones de parametros activos y contexto limitado a 2048 tokens, la inferencia upsate es viable en consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|---|
| MSSE-100M-English-1 | 98,5 M | ~61 M | 2048 entrenado (8192 configurado) | CC-BY-4.0 | Hugging Face | Perdida ~2-3; sin benchmarks |
| MSSE-100M-Urdu-1 a 8 | ~98,5 M (familia) | ~61 M | 2048 entrenado | CC-BY-4.0 | Hugging Face | No disponible |
| GPT-2 (124M) | 124 M | 124 M | 1024 | MIT | Widely disponible | No comparable en la informacion; benchmarks publicados por el autor |
| No disponible | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La familia MSSE ofrece 8 variantes en urdu con objetivo de 625 millones de tokens frente a los 500 millones del modelo en ingles. No se proporcionan comparativas de rendimiento con otros modelos en la informacion disponible.

## Limitaciones y advertencias
- Modelo base de 98,5 millones de parametros: puede producir texto falso, repetitivo o incoherente.
- No sigue instrucciones: no tiene ajuste por instrucciones ni alineamiento de seguridad.
- Sesgos: puede reflejar sesgos, errores o contenido ofensivo presente en los datos de entrenamiento.
- Riesgo de alucinacion: alto, dado que es un modelo pequeno sin entrenamiento de factualidad ni verificacion.
- Idioma: entrenado solo en ingles; se esperan resultados debiles fuera del ingles.
- Contexto: entrenado con 2048 tokens; aunque la configuracion permite 8192, no se entreno mas alla de 2048, por lo que usar contextos mayores puede degradar la calidad.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; las peticiones de uso responsable de la model card no anaden condiciones a la licencia, pero la ley aplicable sigue vigente.
- Uso fuera de alcance: decisiones medicas, legales, financieras o de seguridad, y cualquier uso donde una respuesta incorrecta pueda causar dano.
- Produccion: no es adecuado para aplicaciones en produccion sin revision humana ni para tareas que requieran exactitud.
- Compatibilidad: no se carga con AutoModelForCausalLM; requiere el codigo propio del repositorio y el tokenizador MSSE-Tokenizer.
- No se documentan cuantizaciones ni soporte en herramientas de despliegue estandar.

## Enlaces
- Hugging Face (modelo): https://huggingface.co/Mateenkhan1122/alif-english-01-100m
- Tokenizador MSSE-Tokenizer: https://huggingface.co/mateenkhan1122/MSSE-Tokenizer
- Dataset MSSE-Dataset-English: https://huggingface.co/datasets/mateenkhan1122/MSSE-Dataset-English
- Familia MSSE-100M-Urdu-1: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-1
- Familia MSSE-100M-Urdu-2: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-2
- Familia MSSE-100M-Urdu-3: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-3
- Familia MSSE-100M-Urdu-4: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-4
- Familia MSSE-100M-Urdu-5: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-5
- Familia MSSE-100M-Urdu-6: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-6
- Familia MSSE-100M-Urdu-7: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-7
- Familia MSSE-100M-Urdu-8: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-8
