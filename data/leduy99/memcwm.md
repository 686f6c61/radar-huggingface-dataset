# leduy99/MemCWM

## Resumen

MemCWM es un modelo de mundo (world model) orientado a la renderizacion de video, desarrollado por leduy99 y descrito en el paper "MemCWM: Memory for Revisits in Code World Models" (arXiv:2612.06486). Se trata de un fine-tuning del modelo de video Lightricks/LTX-2.3 de 22B parametros, destilado mediante DMD para reducir la generacion a 4 pasos de muestreo. Su funcion concreta es renderizar como video un mundo representado en codigo, a partir de un proxy de profundidad y clases semanticas, segmento a segmento (64 fotogramas por vez, usando tres segmentos anteriores como historial).

La innovacion principal es un mecanismo de memoria sin partes entrenables: proyecta el proxy actual sobre fotogramas renderizados previamente y traslada los colores de superficies ya vistas a la referencia que lee el renderizador, de modo que los lugares mantienen su apariencia cuando la camara regresa a ellos. Esto aborda el problema de la consistencia en revisitas, tipico de los modelos de mundo generativos.

El checkpoint se distribuye en formato safetensors bf16 de 46 GB, con el layout completo de LTX-2.3 (transformer, VAE de video y audio, proyeccion de texto y vocoder). Requiere ademas el checkpoint dev de LTX-2.3 y el codificador de texto Gemma 3 12B para funcionar. La licencia es la LTX-2.x Community License, con restricciones para entidades con ingresos anuales de 10 millones de dolares o mas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion para video (base LTX-2.3), destilado con DMD a 4 pasos |
| Parametros totales | 22B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (segmentos de 64 fotogramas, con 3 segmentos previos como historial) |
| Tipos de cuantizacion | bf16 (unico formato publicado) |
| Idiomas soportados | no disponible |
| Licencia | ltx-2-community-license (LTX-2.x Community License Agreement) |
| Formato de pesos | safetensors (memcwm-22b-4step.safetensors, 46 GB) |

## Arquitectura y entrenamiento

MemCWM parte de LTX-2.3, un modelo de generacion de video de 22B parametros, y lo fine-tunea para renderizar desde un proxy de profundidad y clases semanticas. La generacion es autorregresiva por segmentos: cada segmento cubre 64 fotogramas y el modelo recibe los tres segmentos anteriores como historial. El checkpoint se destila con DMD (Distribution Matching Distillation) para operar en 4 pasos de muestreo, lo que reduce drasticamente el coste de inferencia frente al modelo base.

El componente de memoria no tiene parametros entrenables: proyecta el proxy del momento actual sobre fotogramas ya renderizados y escribe los colores de superficies vistas con anterioridad en la referencia que consume el renderizador. Los datos de entrenamiento consisten en metraje de conduccion de CARLA a 672x384, segun declara el autor. No se especifica en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de video condicionada por un proxy de profundidad y clases semanticas, con camaras y captions por segmento.
- Renderizado por segmentos de 64 fotogramas con historial de tres segmentos previos.
- Memoria de revisitas: mantiene la coherencia de color y apariencia de superficies cuando la camara vuelve a un lugar ya visitado.
- Generacion a 672x384 y 24 fps.
- Salida con audio: el checkpoint incluye VAE de audio y vocoder segun el layout de LTX-2.3.
- Inferencia en 4 pasos de muestreo gracias a la destilacion DMD.
- Modo sin memoria disponible (parametro `--memory none`) para comparativas.
- No se documentan capacidades de tool calling, function calling ni razonamiento multi-paso.

## Casos de uso

- Investigacion en modelos de mundo: evaluar el efecto de la memoria de revisitas sobre la consistencia temporal en entornos simulados, comparando ejecuciones con y sin memoria.
- Renderizado de entornos de conduccion simulada: generar video a partir de proxies de CARLA para inspeccion visual de escenarios antes de entrenar agentes.
- Validacion de pipelines de mundo-en-codigo: comprobar que la representacion en codigo del mundo y su renderizado coinciden, usando el proxy como intermediario verificable.
- Generacion de demos y material visual: producir clips de 40 segundos (961 fotogramas) a 24 fps para presentaciones o articulos a partir de un clip de entrada con proxy, camaras y captions.
- Estudio de consistencia a largo plazo: los conjuntos Loop (165 s) y CARLA-Revisit permiten medir deriva visual en revisitas prolongadas.
- Benchmarking de tecnicas de memoria en video generativo: servir como linea base reproducible con metrica LPIPS sobre pares de revisita congelados.
- Prototipado de audio y video conjuntos: al incluir VAE de audio y vocoder, permite explorar la generacion multimodal dentro del ecosistema LTX.

## Benchmarks y rendimiento

Consistencia LPIPS entre una revisita y su primera visita, sobre pares congelados (menor es mejor):

| Conjunto | Sin memoria | MemCWM |
|---|---|---|
| CARLA-Revisit (48 clips, 39 s, 365 pares) | 0,542 | 0,474 |
| Loop (18 clips, 165 s, 978 pares) | 0,634 | 0,521 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros); no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada: aproximadamente 58 GB de pico en inferencia segun el autor.
- GPU recomendadas: una A100 u H100 de 80 GB para ejecutar un take completo de 961 fotogramas.
- No cabe en GPU de consumo convencionales (RTX 4090 de 24 GB) en el formato publicado; no se documentan cuantizaciones alternativas.
- Despliegue: repositorio oficial MemCWM (`pip install -e ".[bench]"`) con variables de entorno para el checkpoint, el checkpoint dev de LTX-2.3 y el directorio de Gemma 3 12B. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: un take de 961 fotogramas (40 s de video) tarda unos 13 minutos en una A100 u H100 de 80 GB.
- Dependencias adicionales: `ltx-2.3-22b-dev.safetensors` (VAE y conectores de texto) y `google/gemma-3-12b-it-qat-q4_0-unquantized` como codificador de texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / segmento | Memoria de revisitas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MemCWM (este) | 22B | 64 fotogramas por segmento, 3 previos | Si (sin parametros entrenables) | LTX-2 Community License | Hugging Face, 0 descargas |
| Lightricks/LTX-2.3 | 22B | no disponible en la informacion | No documentada | LTX-2 Community License | Hugging Face (modelo base) |
| Otros modelos de mundo de video | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos comparativos de rendimiento frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- Entrenado exclusivamente con metraje de conduccion de CARLA a 672x384; otras escenas funcionan a traves del proxy y el primer fotograma, pero quedan fuera de distribucion.
- La memoria solo ayuda donde la geometria del proxy es correcta; no puede corregir superficies que el proxy representa mal.
- Riesgo de alucinacion visual: al ser un modelo generativo, puede producir contenido plausible pero incorrecto en zonas no cubiertas por el proxy.
- No se documentan sesgos conocidos ni cobertura multilingue; los idiomas soportados figuran como no disponibles.
- Licencia derivada de LTX-2.x Community License con restricciones de uso: las entidades con ingresos anuales de 10 millones de dolares o mas necesitan una licencia comercial de Lightricks.
- El repositorio registra 0 descargas y 0 likes, por lo que no hay validacion externa de la comunidad.
- Requiere tres artefactos adicionales (checkpoint dev de LTX-2.3 y Gemma 3 12B) ademas del propio checkpoint, lo que complica el despliegue en produccion.
- El formato de entrada exige una carpeta de clip con proxy, camaras, captions por segmento y primer fotograma; no acepta prompts de texto libres de forma directa.

## Enlaces

- Hugging Face: https://huggingface.co/leduy99/MemCWM
- Paper: https://arxiv.org/abs/2612.06486
- Codigo: https://github.com/leduy99/MemCWM
- Pagina del proyecto: https://leduy99.github.io/MemCWM
- Modelo base: https://huggingface.co/Lightricks/LTX-2.3
- Codificador de texto: https://huggingface.co/google/gemma-3-12b-it-qat-q4_0-unquantized
- Licencia: LICENSE (incluido en el repositorio)
