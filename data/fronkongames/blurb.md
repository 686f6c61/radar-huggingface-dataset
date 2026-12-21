# FronkonGames/blurb

## Resumen

Blurb es un modelo de lenguaje de tipo GPT, de arquitectura decoder-only, desarrollado por FronkonGames (Martin Bustos Roman) como proyecto educativo y de acompanamiento del libro *Build an LLM from Scratch (The Fun Way)*. Con 5.795.840 parametros, su proposito es generar nombres de videojuegos y descripciones cortas al estilo de una ficha de tienda, entrenado exclusivamente con datos del catalogo de Steam.

El modelo se construye desde cero (sin partir de pesos preentrenados) sobre PyTorch, con un tokenizador BPE de 4.000 tokens y una ventana de contexto de solo 128 tokens. Su relevancia no reside en el rendimiento bruto, sino en servir como referencia didactica completa: pipeline de datos, arquitectura, bucle de entrenamiento y generacion, todo reproducible en una GPU de consumo en unos 6 minutos.

Se distribuye con licencia MIT, en formato safetensors, y puede ejecutarse en CPU con apenas tres dependencias (torch, tokenizers y safetensors). Es un ejemplo practico de como entrenar un LLM minimo y funcional para una tarea acotada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo GPT-2 (pre-norm, posiciones absolutas aprendidas, GELU, weight tying) |
| Parametros totales | 5.795.840 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | no disponible (entrenado y distribuido en FP32; no se documentan cuantizaciones) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (acompanado de config.json y tokenizer.json) |

Detalle adicional de la arquitectura: d_model = 256, 6 capas, 8 cabezas de atencion de 32 dimensiones, MLP con capa oculta de 1.024, vocabulario de 4.000 tokens BPE, dropout 0.1 durante entrenamiento.

## Arquitectura y entrenamiento

El modelo sigue la receta de GPT-2 a escala reducida: embeddings de token (4.000 x 256) y de posicion (128 x 256), seis bloques transformer pre-norm con atencion causal de 8 cabezas y MLP 256 → 1.024 → 256 con activacion GELU, LayerNorm final y cabeza de salida con pesos compartidos con el embedding (weight tying). Las proyecciones de salida de atencion y la ultima capa de cada MLP se inicializan a cero, de modo que cada bloque arranca como una transformacion identidad. Los embeddings se inicializan con una normal de desviacion estandar 0,02.

El entrenamiento usa prediccion del siguiente token con entropia cruzada. El dataset parte de 155.369 juegos de Steam y se limpia hasta 131.949 tras eliminar filas basura, textos no ingleses, duplicados exactos y casi duplicados (distancia de cadena con umbral 0,9). El split 90/10 deja 118.754 juegos de entrenamiento (6.836.771 tokens) y 13.195 de validacion (757.466 tokens). El tokenizador BPE de 4.000 tokens se entrena solo con el split de entrenamiento, en minusculas, con cuatro tokens especiales (UNK, BOS, SEP, EOS). Se usa AdamW con betas (0,9, 0,95), learning rate 6e-4 con warmup lineal del 5% y decaimiento coseno, batch de 64 ventanas de 128 tokens, 15.000 pasos y clipping de gradiente 1,0, todo en FP32 sobre una NVIDIA RTX 5070 Ti en aproximadamente 6 minutos. La perdida de validacion final es 3,53 (perplejidad ~34).

## Capacidades

- Generacion de texto autoregresiva en ingles: produce nombres de juego y descripciones breves de tienda a partir de una semilla o de forma completamente aleatoria.
- Generacion condicionada por nombre: el token especial de separador permite fijar un nombre y dejar que el modelo complete la descripcion.
- Control de muestreo: soporta temperatura, top_k y semilla fija para reproducibilidad.
- Ejecucion en CPU: no requiere GPU para inferencia.
- No dispone de tool calling, function calling, modo de razonamiento, vision, audio ni capacidades de agente.
- Capacidad multilingue limitada al ingles; el vocabulario y el dataset estan en ese idioma.

## Casos de uso

- Generacion de ideas para game jams: el modelo produce nombres y descripciones de juegos en segundos, util como disparador creativo para equipos pequenos que necesitan lluvia de conceptos.
- Prototipado de fichas de tienda: permite generar textos de relleno realistas para maquetas de paginas de Steam o tiendas indie antes de tener contenido definitivo.
- Docencia y aprendizaje de LLMs: sirve como ejemplo completo y reproducible de pipeline de datos, arquitectura transformer y bucle de entrenamiento, con codigo y libro asociados.
- Pruebas de infraestructura de inferencia: al ser un modelo de 5,8 M de parametros, es util para validar scripts de carga de safetensors, tokenizacion y generacion en entornos nuevos sin coste de GPU.
- Generacion de datos sinteticos para tareas auxiliares: puede producir pares nombre-descripcion para aumentar datasets pequenos de videojuegos en tareas de clasificacion o etiquetado.
- Demostraciones educativas en vivo: su entrenamiento de ~6 minutos en una GPU de consumo permite mostrar el ciclo completo de entrenamiento en una charla o taller.
- Bot de contenido creativo en redes: el autor lo usa para publicar un juego nuevo al dia en Bluesky, lo que ilustra un uso real de generacion periodica automatizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato cuantitativo de calidad es la perdida de validacion final de 3,53 (perplejidad ~34) sobre 200 lotes fijos de juegos reservados.

| Metrica | Valor |
|---|---|
| Perdida de validacion | 3,53 |
| Perplejidad | ~34 |
| Tamano del vocabulario | 4.000 tokens |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en FP32 (5,8 M de parametros); cabe holgadamente en cualquier GPU y en CPU.
- GPU recomendadas: ninguna en particular; el entrenamiento se realizo en una NVIDIA RTX 5070 Ti en ~6 minutos. Para inferencia basta CPU.
- Cabe en cualquier GPU de consumo, incluso integradas, y en Raspberry Pi.
- Opciones de despliegue: script propio `blurb.py` con PyTorch, tokenizers (<1.0) y safetensors. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; al ser un modelo de 6 capas y contexto de 128 tokens, la generacion en CPU es practicamente instantanea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Blurb (FronkonGames) | 5,8 M | 128 | MIT | Generacion de blurb de videojuegos, educativo |
| GPT-2 small | 124 M | 1.024 | MIT | LLM generalista en ingles |
| TinyStories (modelos ~1-10 M) | 1-10 M | 128-512 | MIT/variable | Generacion de cuentos infantiles, educativo |
| Karpathy nanoGPT (referencia) | ~10 M | 256 | MIT | Implementacion didactica de GPT |

Blurb se distingue por estar especializado en un dominio muy concreto (nombres y descripciones de juegos de Steam) y por su enfoque de libro acompanante. Frente a GPT-2 small es dos ordenes de magnitud menor y con contexto mas corto, pero cumple su tarea especifica con calidad suficiente y coste practicamente nulo.

## Limitaciones y advertencias

- Contexto muy corto (128 tokens): no admite conversaciones multi-turno ni documentos largos.
- Solo ingles: el vocabulario y el dataset estan en ese idioma; no genera texto en castellano ni en otros idiomas.
- Riesgo de memorizacion: la curva de entrenamiento muestra que la perdida de entrenamiento sigue bajando mientras la de validacion se estanca; el modelo puede recitar descripciones vistas en el dataset.
- Sesgos heredados del catalogo de Steam: dominan ciertos generos, estilos de nombre y formulas de descripcion tipicas de la plataforma.
- Alucinacion: al ser un modelo generativo pequeno, produce descripciones plausibles pero sin garantia de coherencia factual ni de originalidad.
- No apto para produccion en tareas generales: su uso previsto es educativo y creativo acotado.
- Restricciones de licencia: MIT permite uso comercial, pero el dataset de origen (Steam) puede tener condiciones propias que conviene revisar.
- Dependencia de version: requiere `tokenizers<1` por cambios en la API de la libreria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FronkonGames/blurb
- Codigo del libro: https://github.com/FronkonGames/Build-LLM-from-Scratch
- Dataset de entrenamiento: https://huggingface.co/datasets/FronkonGames/steam-games-dataset
- Cuenta de Bluesky del proyecto: https://bsky.app/profile/blurb-llm.bsky.social
- Libro *Build an LLM from Scratch (The Fun Way)*: enlace de Amazon no disponible todavia (marcado como "coming soon" en la model card)
