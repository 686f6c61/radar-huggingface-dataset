# Mateenkhan1122/alif-urdu-05-100m

## Resumen

MSSE-100M-Urdu-5 (etiquetado en el Hub como `alif-urdu-05-100m`) es un modelo de generación de texto en urdu de la familia MSSE (Multi-scale Sparse Expert), desarrollado por Abdul Mateen (usuario `Mateenkhan1122`). Es un transformer causal con mezcla de expertos dispersa (MoE) de 98.550.272 parámetros totales, de los cuales unos 61 millones se activan por token, entrenado desde cero sin modelo base ni ajuste por instrucciones.

El modelo resuelve un caso de nicho: proporcionar una línea base pequeña y entrenable para investigación en arquitecturas MoE y para experimentación en urdu, un idioma con menos recursos que el inglés. Su relevancia actual radica en que combina varias técnicas modernas (atención agrupada por consultas, ventana deslizante local con capas globales, experto compartido más expertos enrutados con top-2 y pérdida auxiliar de balanceo) en un tamaño de 100 millones de parámetros y 0,2 GB de pesos en FP16, desplegable en cualquier GPU convencional.

La ventana de entrenamiento fue de 2048 tokens, con una configuración máxima declarada de 8192 no entrenada. Se publica como modelo base preentrenado, sin alineación de seguridad, y con una licencia permisiva CC-BY-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con mezcla de expertos dispersa (MoE), RMSNorm pre-norm, GQA, RoPE, embeddings de entrada y salida atados |
| Parametros totales | 98.550.272 |
| Parametros activos | Aproximadamente 61 millones por token |
| Longitud de contexto | 2048 tokens entrenados; 8192 configurados pero no entrenados más allá de 2048 |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16 safetensors) |
| Idiomas soportados | Urdu (código `ur`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (FP16) |
| Vocabulario | 48.000 tokens |
| Profundidad y anchura | 12 capas, dimensión oculta 512 |
| Cabezas de atención | 8 cabezas de consulta y 2 de clave-valor |
| Contexto multiescala | Capas locales con ventana deslizante de 4096 tokens; capas 3, 7 y 11 con atención global |
| Expertos | 1 experto compartido siempre activo y 6 expertos enrutados con top-2 por token en cada capa |
| Bloque de experto | SwiGLU con tamaño intermedio 512 |
| Tokenizador | MSSE-Tokenizer (repositorio propio del autor) |
| Código de inferencia | Propio (`model.py`), incompatible con `AutoModelForCausalLM` |
| Descargas y likes | 158 descargas, 0 likes |
| Fecha de creacion | 26 de diciembre de 2026 |
| Ultima actualizacion | 27 de diciembre de 2026 |

## Arquitectura y entrenamiento

El modelo tiene 12 capas con dimensión oculta 512 y emplea atención con consultas agrupadas (8 cabezas Q, 2 KV). El contexto es multiescala: las capas locales usan una ventana deslizante de 4096 tokens, mientras que las capas 3, 7 y 11 (numeradas desde 0) aplican atención global. Cada capa contiene un experto compartido que se ejecuta siempre y 6 expertos enrutados de los cuales se activan los dos mejores por token, con bloques SwiGLU de tamaño intermedio 512 y una pérdida auxiliar de balanceo de carga con coeficiente 0,01. Se usan RMSNorm en pre-norm, embeddings posicionales rotatorios con theta 500.000, embeddings de entrada y salida atados y capas lineales sin sesgo. El reparto de parámetros es: 66.060.288 en expertos, 24.576.000 en el embedding del tokenizador (atado), 7.864.320 en atención, 36.864 en routers y 12.800 en normalización.

El entrenamiento se realizó desde cero (sin modelo base) con AdamW, betas (0,9; 0,95), tasa de aprendizaje máxima de 6e-4, calentamiento de 200 pasos seguido de decaimiento coseno hasta el 10 % del pico, weight decay de 0,1, recorte de gradiente 1,0 y precisión mixta (bfloat16 o float16). Se procesaron 131.072 tokens por paso de optimizador durante unos 4.769 pasos planificados, con un objetivo de 625 millones de tokens de entrenamiento. La semilla de inicialización fue 1234, compartida en toda la familia. Los datos provienen del conjunto MSSE-Dataset-Urdu: se toma el texto de cada registro, se unen los campos de instrucción y respuesta con saltos de línea, se tokeniza cada documento terminándolo con `</s>` y se empaqueta en secuencias de longitud fija. No hubo etapa de ajuste por instrucciones ni de alineación de seguridad, ni se menciona RLHF o DPO.

## Capacidades

- Generación de texto autoregresiva en urdu como modelo base causal.
- Modelado del lenguaje y continuación de texto con contexto de hasta 2048 tokens reales de entrenamiento.
- Capacidad de razonamiento y matemáticas: no disponible (modelo base de 100 millones de parámetros sin entrenamiento específico).
- Generación de código: no disponible.
- Visión, audio u otras modalidades: no disponibles.
- Soporte de tool calling o function calling: no disponible (sin ajuste por instrucciones ni plantilla de chat documentada).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al urdu; el autor advierte de resultados débiles fuera de ese idioma.
- Capacidad especial: arquitectura MoE dispersa con enrutamiento top-2 y experto compartido, útil como objeto de estudio de eficiencia computacional.

## Casos de uso

- Investigación en arquitecturas MoE a pequeña escala: el modelo sirve como referencia reproducible de enrutamiento top-2 con experto compartido y pérdida auxiliar de balanceo, con la configuración completa documentada (semilla, recetas de entrenamiento y reparto de parámetros) para comparar variantes de la familia MSSE-100M-Urdu-1 a 8.
- Aprendizaje y docencia sobre transformers: con 12 capas y 512 de dimensión oculta, el código propio (`model.py`) permite inspeccionar atención GQA, RoPE, RMSNorm y capas de mezcla de expertos sin las capas de abstracción de bibliotecas estándar.
- Ajuste fino posterior (fine-tuning) en tareas de urdu: al ser un modelo base preentrenado con 625 millones de tokens objetivo, puede inicializarse para clasificación de texto, etiquetado o generación específica de dominio, siempre que se respete la licencia CC-BY-4.0.
- Punto de partida para experimentos de destilación o reducción de tamaño en urdu: su pequeño presupuesto de cómputo (unos 4.769 pasos con 131.072 tokens por paso) lo hace viable en entornos académicos con recursos limitados.
- Pruebas de infraestructura de inferencia en MoE: permite validar cargadores de safetensors, tokenizadores propios y rutinas de decodificación muestreada (temperatura 0,8 en el ejemplo del autor) antes de escalar a modelos mayores de la familia.
- Evaluación comparativa de tokenizadores para urdu: el modelo viene acompañado de MSSE-Tokenizer con 48.000 entradas, lo que facilita experimentos sobre compresión y cobertura léxica en ese idioma.
- Generación de texto exploratoria en entornos aislados: el ejemplo de la model card (continuar la frase "پاکستان ایک" con 100 tokens) ilustra su uso como demostración educativa de decodificación autoregresiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente informa de una pérdida aproximada de 2 a 3, sin especificar conjunto de evaluación ni métrica adicional, y advierte de que la pérdida por sí sola no indica la utilidad o exactitud de las salidas.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 200 MB en FP16 para los 98,55 millones de parámetros, más el coste de activaciones y caché KV; con cuantización de 8 o 4 bits se reduciría por debajo de 100 MB, aunque el modelo se distribuye solo en FP16.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM, incluidas RTX 3050, RTX 4060, GTX 1660 o incluso GPU integradas con soporte de PyTorch; para entrenamiento o ajuste fino se recomienda una RTX 3090 o 4090 por la memoria adicional de gradientes y estados de AdamW.
- Compatibilidad con GPU de consumo: sí, cabe holgadamente en cualquier GPU de consumo actual y en la mayoría de portátiles con GPU dedicada.
- Opciones de despliegue: no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI, ya que el modelo requiere su propio código (`model.py`) e implementación de la capa MoE; el flujo oficial es PyTorch más `safetensors` y `tokenizers` desde el repositorio local.
- Latencia y throughput estimados: no disponibles; con 61 millones de parámetros activos por token y secuencias de 2048 tokens, la inferencia debería ser rápida en cualquier GPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MSSE-100M-Urdu-5 | 98,55 M (unos 61 M activos) | 2048 entrenados, 8192 configurados | MoE dispersa, GQA, contexto multiescala | CC-BY-4.0 | Hugging Face, código propio |
| MSSE-100M-Urdu-1 a 4 y 6 a 8 | 98,55 M (misma familia) | 2048 entrenados | MoE dispersa | CC-BY-4.0 | Hugging Face, mismo autor |
| Otros modelos pequeños de urdu | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparativa directa documentada es con el resto de la familia MSSE-100M-Urdu (variantes 1 a 8), que comparten arquitectura, objetivo de 625 millones de tokens de entrenamiento, semilla de inicialización 1234 y licencia CC-BY-4.0. No se han identificado en la información disponible otros modelos comparables de tamaño y arquitectura para urdu.

## Limitaciones y advertencias

- Sesgos: el modelo puede reflejar sesgos, errores o contenido ofensivo presentes en los datos de entrenamiento del conjunto MSSE-Dataset-Urdu; no se ha aplicado ninguna fase de alineación o filtrado documentada.
- Alucinación: al ser un modelo base de 100 millones de parámetros, puede generar texto falso, repetitivo o incoherente; el autor lo advierte explícitamente.
- Instrucciones: no sigue instrucciones ni mantiene formato de chat, porque no se realizó ajuste por instrucciones.
- Idioma: entrenado únicamente para urdu; se esperan resultados débiles en cualquier otro idioma.
- Contexto: aunque la configuración admite 8192 tokens, el entrenamiento se limitó a 2048, por lo que la calidad decae previsiblemente más allá de esa longitud; además, la ventana local de 4096 tokens es mayor que la longitud de entrenamiento, por lo que las capas locales no se benefician plenamente de su ventana durante el preentrenamiento.
- Licencia: CC-BY-4.0 permite uso comercial, pero exige atribución al autor y la indicación de cambios; las peticiones de uso responsable de la model card no añaden condiciones legales.
- Uso fuera de alcance: no debe emplearse en decisiones médicas, legales, financieras o de seguridad, ni en escenarios donde un error pueda causar daño.
- Compatibilidad: el modelo no cargarlo con `AutoModelForCausalLM`; requiere el archivo `model.py` del repositorio y el tokenizador MSSE-Tokenizer descargado por separado.
- Evaluación insuficiente: solo se informa de una pérdida aproximada de 2 a 3 sin conjunto de evaluación ni métricas estandarizadas, lo que impide comparar su calidad de forma objetiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mateenkhan1122/alif-urdu-05-100m
- Tokenizador MSSE-Tokenizer: https://huggingface.co/mateenkhan1122/MSSE-Tokenizer
- Conjunto de datos MSSE-Dataset-Urdu: https://huggingface.co/datasets/mateenkhan1122/MSSE-Dataset-Urdu
- MSSE-100M-Urdu-1: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-1
- MSSE-100M-Urdu-2: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-2
- MSSE-100M-Urdu-3: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-3
- MSSE-100M-Urdu-4: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-4
- MSSE-100M-Urdu-6: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-6
- MSSE-100M-Urdu-7: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-7
- MSSE-100M-Urdu-8: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-8
