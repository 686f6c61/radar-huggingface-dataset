# Mateenkhan1122/alif-urdu-05-100m

## Resumen

MSSE-100M-Urdu-5 es un modelo de generacion de texto en urdu de la familia MSSE (Multi-scale Sparse Expert), desarrollado por Abdul Mateen y publicado en el Hub bajo el identificador Mateenkhan1122/alif-urdu-05-100m. Se trata de un modelo de lenguaje causal con arquitectura de mezcla de expertos dispersa (MoE) de 98.550.272 parametros totales y aproximadamente 61 millones de parametros activos por token, entrenado desde cero y sin modelo base de partida.

El modelo emplea 12 capas, dimension oculta de 512, atencion con 8 cabezas de consulta y 2 cabezas clave-valor (grouped-query attention), ventana deslizante de 4096 tokens en capas locales y atencion global en las capas 3, 7 y 11. La longitud de secuencia de entrenamiento fue de 2048 tokens, aunque la configuracion admite hasta 8192. El vocabulario es de 48.000 entradas con el tokenizador MSSE-Tokenizer.

Su relevancia es acotada pero clara: es un banco de pruebas abierto y ligero para investigar MoE dispersas de escala reducida sobre un idioma con pocos recursos como el urdu, asi como un punto de partida para ajuste posterior. No es un modelo alineado ni instruido, y su licencia CC-BY-4.0 permite uso comercial con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con MoE dispersa; 12 capas, hidden size 512, GQA (8 Q / 2 KV), RMSNorm pre-norm, RoPE (theta 500.000), embeddings de entrada y salida atados, sin sesgos en capas lineales |
| Parametros totales | 98.550.272 |
| Parametros activos | Aproximadamente 61 millones por token |
| Longitud de contexto | 2048 tokens entrenados; maximo configurado 8192 (no entrenado mas alla de 2048) |
| Tipos de cuantizacion | No se publican artefactos cuantizados; pesos liberados en FP16 safetensors; no disponible para GGUF o cuantizaciones de la comunidad |
| Idiomas soportados | Urdu (codigo `ur`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (FP16) con codigo propio en `model.py`; no compatible con `AutoModelForCausalLM` |

## Arquitectura y entrenamiento

El modelo es una MoE dispersa de 12 capas y dimension 512. Cada capa tiene un experto compartido que se ejecuta siempre y 6 expertos enrutados, de los cuales se seleccionan los 2 mejores por token. El bloque de experto es SwiGLU con tamano intermedio de 512. El router ademas de la seleccion top-2 aplica una perdida auxiliar de equilibrado de carga con coeficiente 0,01. El desglose de parametros es: expertos 66.060.288, embeddings atados 24.576.000, atencion 7.864.320, routers 36.864 y normalizacion 12.800.

En cuanto a la atencion, las capas locales usan una ventana deslizante de 4096 tokens y las capas 3, 7 y 11 (contando desde 0) usan atencion global, configuracion que el autor denomina multi-scale context. La secuencia de entrenamiento fue de 2048 tokens, por debajo de los 4096 de la ventana, de modo que el modelo no ha visto nunca el rango completo de su ventana deslizante ni las posiciones hasta 8192.

El entrenamiento se hizo desde cero, sin modelo base, con AdamW (betas 0,9 y 0,95), learning rate pico 6e-4, warmup de 200 pasos seguido de decaimiento coseno hasta el 10% del pico, weight decay 0,1, clipping de gradiente 1,0, 131.072 tokens por paso de optimizador y una previsión de unas 4.769 iteraciones, es decir, un objetivo de 625 millones de tokens en precision mixta (bfloat16 o float16) con semilla de inicializacion 1234, compartida por toda la familia. No se menciona fase de RLHF, DPO ni instruccion; el pipeline acaba en el modelado de lenguaje puro. Los datos provienen del dataset mateenkhan1122/MSSE-Dataset-Urdu: se toma el texto de cada registro, se unen campos como instruccion y respuesta con saltos de linea, se tokeniza cada documento con `</s>` final y se empaqueta en secuencias de longitud fija.

## Capacidades

- Generacion de texto autoregresiva en urdu a partir de una secuencia de contexto de hasta 2048 tokens.
- Continuacion de texto y modelo de lenguaje base: predice el siguiente token, sin etapa de instruccion ni de dialogo.
- Razonamiento implicito de corto alcance derivado del preentrenamiento; no hay evidencia publicada de capacidades de razonamiento estructurado.
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte de agentes ni de razonamiento multi-paso; no dispone de modo de pensamiento.
- Sin capacidades de vision, audio ni multimodalidad.
- Rendimiento multilingue limitado al urdu: el autor advierte de resultados debiles fuera de ese idioma.
- Uso de atencion multi-escala (ventana local de 4096 tokens y capas globales) como mecanica interna, aunque entrenada solo con 2048 tokens.

## Casos de uso

- Investigacion sobre MoE de escala reducida: el modelo permite experimentar con top-2 de 6 expertos enrutados, routing con perdida auxiliar y atencion multi-escala con un coste de computo y memoria moderado, en un idioma distinto del ingles.
- Experimentos academicos de entrenamiento desde cero en urdu: sirve como línea base reproducible, con receta de optimizacion, semilla y número de tokens documentados (625 millones).
- Punto de partida para fine-tuning supervisado en tareas de urdu: arquitectura pequena, pesos FP16 en safetensors y licencia CC-BY-4.0 permiten reentrenar sobre corpus propios de dominio para clasificacion, resumen o extraccion.
- Generacion de texto sintetico en urdu para ampliar datasets: el modelo puede producir continuaciones masivamente para preentrenar modelos mayores, siempre que se revise y filtre la salida por su riesgo de repeticion e incoherencia.
- Docencia y demostracion tecnica de arquitecturas MoE: 98 M de parametros totales con 61 M activos permiten explicar el concepto de parametros activos frente a totales y de router con desapareo de carga en un entorno de pocos recursos.
- Pruebas de infraestructura de inferencia personalizada: al requerir `model.py` propio y no ser compatible con `AutoModelForCausalLM`, resulta un caso practico para validar pipelines de carga de safetensors con pesos atados y tokenizadores propios.
- Estudio de degradacion de contexto: comparar calidad de generacion entre posiciones dentro del rango entrenado (2048) y fuera de el (hasta 8192) para medir el impacto de atencion local y global.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta una perdida aproximada de 2 a 3, sin evaluaciones separadas de conjuntos como MMLU, HumanEval o GSM8K, y advierte de que la perdida por si sola no indica la utilidad o la exactitud de la salida. No hay por tanto comparativa cuantitativa con modelos similares.

## Requisitos de hardware

- VRAM para inferencia: aproximadamente 0,2 GB en FP16 (coincide con el tamano del repositorio de 0,2 GB); el modelo cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con 1 GB o mas de memoria libre, incluidas RTX 3060, RTX 4090, T4, L4, A100 y H100; incluso CPU es viable a velocidad baja.
- GPU de consumo: si cabe, en practicamente todas las GPU de consumo actuales, incluidos portatiles con GPU integrada de memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, vLLM o TGI no proporcionan integracion lista al no existir conversiones GGUF ni soporte de `AutoModelForCausalLM`; el despliegue documentado es Python con PyTorch, `safetensors` y `tokenizers` cargando `model.py` del repositorio.
- Latencia y throughput: no disponible; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MSSE-100M-Urdu-5 | 98,55 M totales / ~61 M activos | 2048 entrenados (8192 configurados) | CC-BY-4.0 | Hugging Face, safetensors FP16 | MoE dispersa, urdu, base sin instruccion |
| MSSE-100M-Urdu-1 a -8 | 98,55 M (misma arquitectura) | 2048 | CC-BY-4.0 | Hugging Face | Variantes de la misma familia, mismo objetivo de 625 M de tokens |
| Modelos en urdu de 100-150 M densos (p. ej. familias tipo GPT-2 pequenas) | En torno a 100-150 M | 1024-2048 | Variable segun autor | Hugging Face | Comparativa orientativa; no se dispone de datos verificados en esta ficha |

No hay benchmarks publicados que permitan situar a MSSE-100M-Urdu-5 frente a alternativas en urdu; la comparativa es por arquitectura, tamano, contexto y licencia.

## Limitaciones y advertencias

- Es un modelo base pequeno sin instruccion ni alineacion de seguridad: puede producir texto falso, repetitivo o incoherente y no respeta instrucciones.
- Riesgo de alucinacion elevado por el tamano del modelo y la ausencia de evaluaciones independientes.
- Puede reproducir sesgos, errores u contenido ofensivo presente en el dataset de entrenamiento mateenkhan1122/MSSE-Dataset-Urdu.
- Entrenado solo para urdu y con un maximo de 2048 tokens; fuera de ese rango y en otros idiomas se esperan resultados debiles.
- La longitud maxima configurada de 8192 no se ha entrenado y no debe usarse como contexto efectivo.
- Licencia CC-BY-4.0: permite uso comercial y modificaciones con atribucion y mencion de cambios; las peticiones de uso responsable del autor no anaden condiciones legales.
- No es cargable con `AutoModelForCausalLM`; requiere copiar `model.py` y cargar los pesos manualmente, con `lm_head.weight` atado al embedding.
- El autor excluye explicitamente usos medicos, legales, financieros y de seguridad, o cualquier uso donde un error pueda causar dano.
- Sin resultados de benchmarks ni cuantizaciones publicadas: la valoracion de calidad debe hacerse con evaluacion propia.
- Repositorio con 0 descargas y 0 me gusta en el momento de la consulta, lo que implica falta de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mateenkhan1122/alif-urdu-05-100m
- Tokenizador MSSE-Tokenizer: https://huggingface.co/mateenkhan1122/MSSE-Tokenizer
- Dataset MSSE-Dataset-Urdu: https://huggingface.co/datasets/mateenkhan1122/MSSE-Dataset-Urdu
- Variante MSSE-100M-Urdu-1: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-1
- Variante MSSE-100M-Urdu-2: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-2
- Variante MSSE-100M-Urdu-3: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-3
- Variante MSSE-100M-Urdu-4: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-4
- Variante MSSE-100M-Urdu-6: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-6
- Variante MSSE-100M-Urdu-7: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-7
