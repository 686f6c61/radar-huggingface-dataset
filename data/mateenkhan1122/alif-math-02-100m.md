# Mateenkhan1122/alif-math-02-100m

## Resumen

MSSE-100M-Math-2 es un modelo de generacion de texto en ingles especializado en matematicas, desarrollado desde cero por Abdul Mateen (usuario Mateenkhan1122 en Hugging Face) dentro de la familia MSSE (Multi-scale Sparse Expert). Se trata de un modelo base causal de arquitectura Mixture-of-Experts (MoE) dispersa con 98.550.272 parametros totales y aproximadamente 61 millones activos por token, entrenado sobre secuencias de 2048 tokens con un objetivo de 500 millones de tokens.

El modelo combina varios disenos tecnicos poco habituales en este tamano: atencion con query agrupada (8 cabezas query, 2 key-value), un esquema de contexto multi-escala donde las capas 3, 7 y 11 usan atencion global y el resto ventana deslizante de 4096 tokens, y un bloque de expertos por capa con un experto compartido siempre activo mas seis expertos enrutados de los que se seleccionan los dos mejores por token. Se distribuye en safetensors FP16 con su propio codigo (`model.py`), por lo que no es cargable con `AutoModelForCausalLM`.

Es relevante como referencia abierta para investigacion en MoEs pequenos y como punto de partida para fine-tuning, pero conviene ser explicito: es un modelo base sin ajuste por instrucciones ni alineamiento de seguridad, con 0 descargas y 0 likes en el Hub en el momento de redactar esta ficha, y sin benchmarks publicados mas alla de una perdida aproximada de 1,8 a 2 reportada por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal Mixture-of-Experts dispersa, atencion multi-escala (ventana deslizante + capas globales), GQA, RMSNorm pre-norm, RoPE |
| Parametros totales | 98.550.272 |
| Parametros activos | Aproximadamente 61 millones por token |
| Longitud de contexto | 2048 tokens entrenados; maximo configurado 8192 (no entrenado mas alla de 2048); ventana deslizante de 4096 en capas locales |
| Tipos de cuantizacion | No disponible (los pesos publicados estan en FP16; no se publican cuantizaciones GGUF, AWQ ni GPTQ) |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (FP16), tamano de repo 0,2 GB |

## Arquitectura y entrenamiento

El modelo tiene 12 capas y dimension oculta 512. La atencion usa 8 cabezas query y 2 cabezas key-value (GQA). Las capas locales aplican ventana deslizante de 4096 tokens y las capas 3, 7 y 11 (numeracion desde 0) usan atencion global; como el entrenamiento fue con secuencias de 2048 tokens, la ventana local nunca llego a saturarse durante el preentrenamiento. Cada capa contiene un experto compartido que se ejecuta siempre y 6 expertos enrutados de los que se activan los 2 mejores por token, con bloque SwiGLU de tamano intermedio 512 y una perdida auxiliar de equilibrado de carga con coeficiente 0.01. Otras decisiones de diseno: RMSNorm pre-norm, embeddings posicionales rotatorios con theta 500.000, embeddings de entrada y salida compartidos (tied) y ausencia de terminos de sesgo en las capas lineales.

El desglose de parametros es: 66.060.288 en expertos de todas las capas, 24.576.000 en el embedding de tokens compartido, 7.864.320 en atencion, 36.864 en routers y 12.800 en normalizacion. El vocabulario es de 48.000 tokens y usa el tokenizer MSSE-Tokenizer. El entrenamiento emplea AdamW con betas (0,9, 0,95), learning rate pico 6e-4, warmup de 200 pasos y decaimiento coseno hasta el 10% del pico, weight decay 0,1, clipping de gradiente 1,0, 131.072 tokens por paso, aproximadamente 3.815 pasos planificados y precision mixta (bfloat16 o float16), con semilla de inicializacion 1234. Los datos provienen de MSSE-Dataset-Math: se concatenan campos como instruccion y respuesta con saltos de linea, cada documento se cierra con `</s>` y se empaqueta en secuencias de longitud fija. No hay etapa de RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generacion de texto autoregresiva en ingles con foco en contenido matematico (problemas, ecuaciones, derivaciones basicas).
- Modelo base: no esta ajustado por instrucciones, por lo que el seguimiento de instrucciones es debil o inexistente.
- Razonamiento matematico de alcance limitado, condicionado por el tamano (98,6 M de parametros) y los 500 M de tokens de entrenamiento objetivo.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni de razonamiento multi-paso estructurado.
- Capacidad multilingue limitada al ingles; sin cobertura declarada de otros idiomas.
- No hay modo de pensamiento (thinking mode), vision, audio ni otras modalidades.
- Infraestructura de inferencia propia: requiere el codigo `model.py` del repositorio, no compatible con `AutoModelForCausalLM`.

## Casos de uso

- Investigacion sobre MoEs pequenos: reproducir y comparar variantes de enrutamiento top-2 con experto compartido en un modelo de menos de 100 M de parametros que cabe en una GPU consumer.
- Fine-tuning academico en matematicas: partir de los pesos FP16 y aplicar SFT sobre un corpus propio de problemas y soluciones en ingles, aprovechando la licencia CC-BY-4.0.
- Experimentos de tokenizacion y empaquetado: evaluar el tokenizer MSSE-Tokenizer (48.000 tokens) y el esquema de cierre con `</s>` en tareas de modelado de lenguaje.
- Pruebas de contexto multi-escala: medir el efecto de las capas globales frente a las de ventana deslizante, teniendo en cuenta el limite real de 2048 tokens de entrenamiento.
- Banco de pruebas de pipelines de generacion: validar codigo de inferencia propio (carga con `safetensors.torch.load_file`, muestreo con temperatura y top-k/p) antes de escalar a modelos mayores.
- Educacion y demos: ilustrar el funcionamiento interno de un MoE en asignaturas de aprendizaje profundo, con la advertencia de que la salida puede ser incorrecta y no debe usarse como tutor fiable.
- Generacion de completados de expresiones algebraicas simples en entornos controlados, siempre con revision humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta una perdida de aproximadamente 1,8 a 2, cifra aproximada y sin comparativa con otros modelos; la propia model card advierte de que la perdida por si sola no indica utilidad ni exactitud.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16 los pesos ocupan unos 197 MB (98,55 M de parametros), de modo que la inferencia cabe con holgura en GPUs de 4 GB o incluso en CPU.
- GPU recomendadas: cualquier GPU moderna es suficiente; para entrenamiento o fine-tuning se recomienda RTX 3090, RTX 4090, A100 o H100, aunque el modelo es lo bastante pequeno para GPUs consumer de gama media.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2-4 GB de VRAM (GTX 1650, RTX 3060, RTX 4060, RTX 4090, etc.).
- Opciones de despliegue: no hay integracion estandar con vLLM, TGI, llama.cpp u Ollama, ya que el modelo requiere su propio `model.py`. El despliegue documentado es mediante PyTorch con `torch`, `safetensors`, `tokenizers` y `huggingface_hub`.
- Latencia y throughput estimados: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad de benchmarks |
|---|---|---|---|---|---|
| MSSE-100M-Math-2 | 98,55 M totales / ~61 M activos (MoE) | 2048 entrenados (8192 configurados) | Matematicas en ingles, base | CC-BY-4.0 | No publicados |
| MSSE-100M-Urdu-1 a -8 (misma familia) | ~100 M (MoE) | No disponible en la informacion | Urdu, 625 M tokens objetivo | CC-BY-4.0 | No publicados |
| Modelos densos de ~100 M tipo GPT-2 small | 124 M | 1024 | Generacion de texto general en ingles | MIT (GPT-2) | Si (evaluaciones publicas) |
| Otros MoE pequenos abiertos de menos de 200 M | No disponible | No disponible | Variable | Variable | No disponible |

No se dispone de datos de rendimiento comparativos para este modelo, por lo que la comparativa se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones ni alineamiento de seguridad: no esperar seguimiento fiable de instrucciones.
- Riesgo alto de alucinacion, repeticion y texto incoherente por el tamano reducido y la perdida reportada (1,8-2).
- Entrenado solo en ingles y en una unica categoria (matematicas); el rendimiento fuera de dominio sera debil.
- La longitud de contexto efectiva es de 2048 tokens: aunque la configuracion admite 8192, no se entreno mas alla de 2048, por lo que la calidad degradara en secuencias mas largas.
- Puede reflejar sesgos, errores o contenido ofensivo presente en los datos de entrenamiento.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero conviene revisar las obligaciones de citacion y compartir-igualdad segun la version aplicable.
- No es compatible con `AutoModelForCausalLM`; requiere el codigo `model.py` del repositorio, lo que complica el despliegue en servidores de inferencia estandar.
- Uso fuera de alcance declarado por el autor: decisiones medicas, legales, financieras o de seguridad, y cualquier aplicacion donde un error pueda causar dano.
- Sin descargas ni likes registrados en el Hub y con fecha de creacion muy reciente: no existe validacion independiente de la comunidad.
- La model card incluye peticiones de uso responsable que no anaden condiciones a la licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mateenkhan1122/alif-math-02-100m
- Model card original (referencia): https://huggingface.co/Mateenkhan1122/alif-math-02-100m
- Dataset de entrenamiento: https://huggingface.co/datasets/mateenkhan1122/MSSE-Dataset-Math
- Tokenizer: https://huggingface.co/mateenkhan1122/MSSE-Tokenizer
- Familia MSSE-100M-Urdu-1: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-1
- Familia MSSE-100M-Urdu-2: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-2
- Familia MSSE-100M-Urdu-3: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-3
- Familia MSSE-100M-Urdu-4: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-4
- Familia MSSE-100M-Urdu-5: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-5
- Familia MSSE-100M-Urdu-6: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-6
- Familia MSSE-100M-Urdu-7: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-7
- Familia MSSE-100M-Urdu-8: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-8
